"""Optional Cloudinary media storage for serverless deployments.

Activated automatically when CLOUDINARY_URL is present in the environment.
"""
import io
from urllib.request import urlopen

import cloudinary
import cloudinary.api
import cloudinary.uploader
import cloudinary.utils
from django.core.files.base import ContentFile
from django.core.files.storage import Storage

IMAGE_EXTENSIONS = {
    "jpg", "jpeg", "png", "gif", "webp", "svg", "avif", "bmp", "heic", "ico"
}
VIDEO_EXTENSIONS = {"mp4", "mov", "webm", "m4v", "avi", "mkv"}


def _resource_type(name: str) -> str:
    extension = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    if extension in IMAGE_EXTENSIONS:
        return "image"
    if extension in VIDEO_EXTENSIONS:
        return "video"
    return "raw"


class CloudinaryMediaStorage(Storage):
    """Store uploads in Cloudinary and serve them over HTTPS."""

    def __init__(self, folder: str = "portfolio"):
        self.folder = folder.strip("/")
        cloudinary.config(secure=True)

    def _public_id(self, name: str) -> str:
        return f"{self.folder}/{name.lstrip('/')}" if self.folder else name

    def _save(self, name: str, content) -> str:
        content.seek(0)
        result = cloudinary.uploader.upload(
            io.BytesIO(content.read()),
            public_id=self._public_id(name),
            resource_type=_resource_type(name),
            overwrite=True,
        )
        return result["public_id"]

    def url(self, name: str) -> str:
        if not name:
            return ""
        return cloudinary.utils.cloudinary_url(
            name, resource_type=_resource_type(name), secure=True
        )[0]

    def exists(self, name: str) -> bool:
        if not name:
            return False
        try:
            cloudinary.api.resource(name, resource_type=_resource_type(name))
            return True
        except Exception:
            return False

    def _open(self, name: str, mode: str = "rb"):
        with urlopen(self.url(name)) as response:
            return ContentFile(response.read(), name=name)

    def delete(self, name: str) -> None:
        if name:
            cloudinary.uploader.destroy(name, resource_type=_resource_type(name))

    def size(self, name: str):
        try:
            info = cloudinary.api.resource(name, resource_type=_resource_type(name))
            return info.get("bytes", 0)
        except Exception:
            return 0
