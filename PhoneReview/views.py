from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import ReviewSubmissionForm
from .models import Brand, PhoneModel, Review


def review_list(request):
    reviews = Review.objects.prefetch_related("models_reviewed__brand", "resources").select_related("author")
    context = {
        "reviews": reviews,
        "brand_count": Brand.objects.count(),
        "phone_count": PhoneModel.objects.count(),
    }
    return render(request, "PhoneReview/review_list.html", context)


def brand_list(request):
    brands = Brand.objects.prefetch_related("models__gallery_images")
    return render(request, "PhoneReview/brand_list.html", {"brands": brands})


def phone_list(request):
    phones = PhoneModel.objects.select_related("brand").prefetch_related("reviews", "gallery_images")
    return render(request, "PhoneReview/phone_list.html", {"phones": phones})


def phone_detail(request, pk):
    phone = get_object_or_404(
        PhoneModel.objects.select_related("brand").prefetch_related(
            "reviews__author", "reviews__resources", "gallery_images"
        ),
        pk=pk,
    )
    reviews = phone.reviews.select_related("author").prefetch_related("resources").all()

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        form = ReviewSubmissionForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.author = request.user
            review.date_published = timezone.localdate()
            review.save()
            review.models_reviewed.add(phone)
            messages.success(request, "Your review has been published.")
            return redirect("phone-detail", pk=phone.pk)
    else:
        form = ReviewSubmissionForm()

    context = {
        "phone": phone,
        "reviews": reviews,
        "form": form,
    }
    return render(request, "PhoneReview/phone_detail.html", context)


@login_required
def member_area(request):
    recent_reviews = Review.objects.prefetch_related("models_reviewed__brand").order_by("-date_published")[:5]
    context = {
        "recent_reviews": recent_reviews,
        "brand_count": Brand.objects.count(),
        "phone_count": PhoneModel.objects.count(),
        "review_count": Review.objects.count(),
    }
    return render(request, "PhoneReview/member_area.html", context)
