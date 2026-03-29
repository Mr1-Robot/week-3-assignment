from django import forms

from .models import Review


class ReviewSubmissionForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["title", "article"]
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "Summarize your take on this phone"}
            ),
            "article": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "Write a short review covering strengths, weaknesses, and overall value.",
                }
            ),
        }
