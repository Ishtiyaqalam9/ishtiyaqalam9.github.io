from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Profile(TimeStampedModel):
    """Single editable profile row used across the whole site."""

    name = models.CharField(max_length=120, default="Ishtiyaq Alam")
    headline = models.CharField(max_length=180, default="CSE student & Django developer")
    tagline = models.CharField(
        max_length=240,
        default="I build practical web applications and solve problems with code.",
    )
    about = models.TextField(
        blank=True,
        help_text="One paragraph per line. Each line is rendered as a paragraph.",
    )
    hero_roles = models.TextField(
        blank=True,
        help_text="Roles for the animated hero text, one per line.",
        default="CSE Student\nCompetitive Programmer\nSoftware Developer\nDjango Enthusiast",
    )
    profile_image = models.ImageField(upload_to="profile/", blank=True)
    cv = models.FileField(upload_to="cv/", blank=True)

    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=180, blank=True)
    permanent_address = models.CharField(max_length=240, blank=True)

    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    codeforces = models.URLField(blank=True)
    leetcode = models.URLField(blank=True)

    problems_solved = models.PositiveIntegerField(default=0)
    technologies_count = models.PositiveIntegerField(default=0)
    competitions_count = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile (edit this one row)"

    def __str__(self):
        return self.name

    @property
    def about_paragraphs(self):
        return [line.strip() for line in self.about.splitlines() if line.strip()]

    @property
    def roles(self):
        return [line.strip() for line in self.hero_roles.splitlines() if line.strip()]

    @property
    def social_links(self):
        links = [
            ("GitHub", self.github, "fa-brands fa-github"),
            ("LinkedIn", self.linkedin, "fa-brands fa-linkedin"),
            ("Codeforces", self.codeforces, "fa-solid fa-code"),
            ("LeetCode", self.leetcode, "fa-solid fa-terminal"),
        ]
        return [(label, url, icon) for label, url, icon in links if url]

    @property
    def stats(self):
        return [
            (self.problems_solved, "Problems Solved"),
            (self.technologies_count, "Technologies"),
            (self.competitions_count, "Competitions"),
        ]


class Project(TimeStampedModel):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True)
    category = models.CharField(max_length=80, default="Web Application")
    description = models.TextField()
    technologies = models.CharField(
        max_length=300,
        blank=True,
        help_text="Comma separated, e.g. Django, PostgreSQL, React",
    )
    image = models.ImageField(upload_to="projects/", blank=True)
    live_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "-created_at"]
        verbose_name_plural = "Projects"

    def __str__(self):
        return self.title

    @property
    def technology_list(self):
        return [item.strip() for item in self.technologies.split(",") if item.strip()]


class Achievement(TimeStampedModel):
    KIND_CHOICES = [
        ("certificate", "Certificate"),
        ("award", "Award"),
        ("competition", "Competition"),
        ("milestone", "Milestone"),
    ]

    title = models.CharField(max_length=180)
    issuer = models.CharField(max_length=180, blank=True)
    kind = models.CharField(max_length=20, choices=KIND_CHOICES, default="certificate")
    description = models.TextField(blank=True)
    achieved_on = models.DateField(blank=True, null=True)
    image = models.ImageField(
        upload_to="achievements/",
        blank=True,
        help_text="Photo or scan of the certificate/achievement.",
    )
    document = models.FileField(
        upload_to="achievements/documents/", blank=True, help_text="Optional PDF."
    )
    video_url = models.URLField(
        blank=True,
        help_text="YouTube/Vimeo link. A playable embed is shown on the site.",
    )
    external_url = models.URLField(blank=True, help_text="Verification or result link.")
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "-achieved_on", "-created_at"]
        verbose_name_plural = "Achievements"

    def __str__(self):
        return self.title

    @property
    def embed_url(self):
        """Turn common YouTube/Vimeo links into an embeddable URL."""
        url = self.video_url.strip()
        if not url:
            return ""
        if "youtu.be/" in url:
            video_id = url.split("youtu.be/", 1)[1].split("?")[0].split("/")[0]
            return f"https://www.youtube.com/embed/{video_id}"
        if "youtube.com/watch" in url:
            from urllib.parse import parse_qs, urlparse

            video_id = parse_qs(urlparse(url).query).get("v", [""])[0]
            if video_id:
                return f"https://www.youtube.com/embed/{video_id}"
        if "youtube.com/shorts/" in url:
            video_id = url.split("youtube.com/shorts/", 1)[1].split("?")[0].split("/")[0]
            return f"https://www.youtube.com/embed/{video_id}"
        if "vimeo.com/" in url:
            video_id = url.rstrip("/").rsplit("/", 1)[-1]
            return f"https://player.vimeo.com/video/{video_id}"
        return url


class SkillGroup(TimeStampedModel):
    title = models.CharField(max_length=100)
    icon = models.CharField(
        max_length=80,
        default="fa-solid fa-star",
        help_text="Font Awesome class, e.g. fa-solid fa-code",
    )
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "title"]
        verbose_name_plural = "Skill groups"

    def __str__(self):
        return self.title


class Skill(TimeStampedModel):
    group = models.ForeignKey(
        SkillGroup, on_delete=models.CASCADE, related_name="skills"
    )
    name = models.CharField(max_length=80)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class TimelineItem(TimeStampedModel):
    title = models.CharField(max_length=180)
    subtitle = models.CharField(max_length=240, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=80, default="fa-solid fa-star")
    date_label = models.CharField(max_length=80, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "-created_at"]
        verbose_name_plural = "Education & roles"

    def __str__(self):
        return self.title


class WishItem(TimeStampedModel):
    title = models.CharField(max_length=140)
    emoji = models.CharField(max_length=12, default="✨")
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "title"]
        verbose_name_plural = "Wishlist"

    def __str__(self):
        return self.title


class Feedback(TimeStampedModel):
    RATINGS = [(str(i), str(i)) for i in range(1, 6)]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    rating = models.CharField(max_length=1, choices=RATINGS, default="5")
    message = models.TextField()
    is_approved = models.BooleanField(
        default=False,
        help_text="Only approved reviews are shown publicly.",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Feedback & reviews"

    def __str__(self):
        return f"{self.name} ({self.rating}/5)"
