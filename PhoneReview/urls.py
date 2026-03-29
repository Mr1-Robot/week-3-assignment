from django.urls import path

from .views import brand_list, member_area, phone_detail, phone_list, review_list

urlpatterns = [
    path("", review_list, name="review-list"),
    path("brands/", brand_list, name="brand-list"),
    path("phones/", phone_list, name="phone-list"),
    path("phones/<int:pk>/", phone_detail, name="phone-detail"),
    path("member-area/", member_area, name="member-area"),
]
