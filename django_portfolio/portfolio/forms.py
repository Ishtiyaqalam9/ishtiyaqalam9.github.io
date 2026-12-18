from django import forms

from .models import Feedback


class FeedbackForm(forms.ModelForm):
    # Hidden honeypot: bots fill it, humans never see it.
    website = forms.CharField(required=False, widget=forms.HiddenInput())

    class Meta:
        model = Feedback
        fields = ("name", "email", "rating", "message")
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "message": forms.Textarea(
                attrs={"placeholder": "Share your experience…", "rows": 4}
            ),
            "rating": forms.RadioSelect(),
        }

    def clean_website(self):
        value = self.cleaned_data.get("website", "")
        if value:
            raise forms.ValidationError("Spam detected.")
        return value
