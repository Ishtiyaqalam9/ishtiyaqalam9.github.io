from django.contrib import messages
from django.shortcuts import redirect, render
from django.views import View

from .forms import FeedbackForm
from .models import Achievement, Feedback, Profile, Project, SkillGroup, TimelineItem, WishItem


class HomeView(View):
    template_name = "home.html"

    def get_context(self):
        # An unsaved instance keeps the page usable before the first seed/admin edit.
        profile = Profile.objects.first() or Profile()
        return {
            "profile": profile,
            "projects": Project.objects.filter(is_published=True),
            "achievements": Achievement.objects.filter(is_published=True),
            "skill_groups": SkillGroup.objects.prefetch_related("skills"),
            "timeline": TimelineItem.objects.filter(is_published=True),
            "wishes": WishItem.objects.filter(is_published=True),
            "reviews": Feedback.objects.filter(is_approved=True)[:12],
        }

    def get(self, request):
        context = self.get_context()
        context["form"] = FeedbackForm()
        return render(request, self.template_name, context)

    def post(self, request):
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thank you! Your feedback has been submitted and will appear after review.",
            )
            return redirect("home")
        context = self.get_context()
        context["form"] = form
        return render(request, self.template_name, context)
