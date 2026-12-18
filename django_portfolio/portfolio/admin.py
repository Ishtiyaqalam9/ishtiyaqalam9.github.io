from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Achievement,
    Feedback,
    Profile,
    Project,
    Skill,
    SkillGroup,
    TimelineItem,
    WishItem,
)

admin.site.site_header = "Ishtiyaq Alam — Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your portfolio content"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Basic info", {"fields": ("name", "headline", "tagline", "about", "hero_roles")}),
        ("Media", {"fields": ("profile_image", "cv")}),
        ("Contact", {"fields": ("email", "phone", "location", "permanent_address")}),
        ("Social links", {"fields": ("github", "linkedin", "codeforces", "leetcode")}),
        ("Home numbers", {"fields": ("problems_solved", "technologies_count", "competitions_count")}),
    )
    list_display = ("name", "headline", "email", "updated_at")

    def has_add_permission(self, request):
        return not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "sort_order", "is_published", "updated_at")
    list_editable = ("sort_order", "is_published")
    list_filter = ("is_published", "category")
    search_fields = ("title", "description", "technologies")
    prepopulated_fields = {"slug": ("title",)}
    fieldsets = (
        (None, {"fields": ("title", "slug", "category", "description", "technologies", "image")}),
        ("Links", {"fields": ("live_url", "source_url")}),
        ("Display", {"fields": ("sort_order", "is_published")}),
    )


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ("title", "kind", "issuer", "achieved_on", "sort_order", "is_published")
    list_editable = ("sort_order", "is_published")
    list_filter = ("kind", "is_published")
    search_fields = ("title", "issuer", "description")
    date_hierarchy = "achieved_on"
    fieldsets = (
        (None, {"fields": ("title", "issuer", "kind", "achieved_on", "description")}),
        ("Media", {"fields": ("image", "document", "video_url", "external_url")}),
        ("Display", {"fields": ("sort_order", "is_published")}),
    )


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ("name", "sort_order")


@admin.register(SkillGroup)
class SkillGroupAdmin(admin.ModelAdmin):
    list_display = ("title", "sort_order", "skill_count")
    list_editable = ("sort_order",)
    inlines = [SkillInline]

    @admin.display(description="Skills")
    def skill_count(self, obj):
        return obj.skills.count()


@admin.register(TimelineItem)
class TimelineItemAdmin(admin.ModelAdmin):
    list_display = ("title", "date_label", "sort_order", "is_published")
    list_editable = ("sort_order", "is_published")
    search_fields = ("title", "subtitle", "description")


@admin.register(WishItem)
class WishItemAdmin(admin.ModelAdmin):
    list_display = ("title", "emoji", "sort_order", "is_published")
    list_editable = ("sort_order", "is_published", "emoji")


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "rating", "is_approved", "created_at", "preview")
    list_editable = ("is_approved",)
    list_filter = ("is_approved", "rating")
    search_fields = ("name", "email", "message")
    readonly_fields = ("created_at", "updated_at", "name", "email", "rating", "message")
    actions = ["approve_selected"]

    @admin.display(description="Message")
    def preview(self, obj):
        return format_html("<span title='{}'>{}</span>", obj.message, obj.message[:60])

    @admin.action(description="Approve selected reviews")
    def approve_selected(self, request, queryset):
        updated = queryset.update(is_approved=True)
        self.message_user(request, f"{updated} review(s) are now public.")
