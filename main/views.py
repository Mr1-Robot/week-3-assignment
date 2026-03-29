from django.contrib.auth import login
from django.shortcuts import redirect, render

from PhoneReview.models import Brand, PhoneModel, Review
from .forms import SignUpForm

def index(request):
    featured_review = (
        Review.objects.prefetch_related("models_reviewed__brand", "resources")
        .select_related("author")
        .first()
    )
    context = {
        "brand_count": Brand.objects.count(),
        "phone_count": PhoneModel.objects.count(),
        "review_count": Review.objects.count(),
        "featured_review": featured_review,
        "latest_phones": PhoneModel.objects.select_related("brand")[:3],
        "latest_brands": Brand.objects.all()[:4],
        "required_message": "This is the main page for Phone Radar website",
    }
    return render(request, "main/index.html", context)


def signup(request):
    if request.user.is_authenticated:
        return redirect("member-area")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("member-area")
    else:
        form = SignUpForm()

    return render(request, "registration/signup.html", {"form": form})
