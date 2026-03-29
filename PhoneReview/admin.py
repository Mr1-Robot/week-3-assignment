from django.contrib import admin

from .models import Brand, PhoneImage, PhoneModel, Review, ReviewResource


class ReviewResourceInline(admin.TabularInline):
    model = ReviewResource
    extra = 1


class PhoneImageInline(admin.TabularInline):
    model = PhoneImage
    extra = 1


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "origin", "manufacturing_since")
    search_fields = ("name", "origin")


@admin.register(PhoneModel)
class PhoneModelAdmin(admin.ModelAdmin):
    list_display = ("model_name", "brand", "launch_date", "platform")
    list_filter = ("brand", "platform")
    search_fields = ("model_name", "brand__name", "platform")
    inlines = [PhoneImageInline]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("title", "date_published", "author")
    list_filter = ("date_published", "models_reviewed__brand")
    search_fields = ("title", "article", "models_reviewed__model_name", "models_reviewed__brand__name")
    filter_horizontal = ("models_reviewed",)
    inlines = [ReviewResourceInline]


@admin.register(ReviewResource)
class ReviewResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "review", "url")
    search_fields = ("title", "review__title", "url")


@admin.register(PhoneImage)
class PhoneImageAdmin(admin.ModelAdmin):
    list_display = ("phone", "caption", "is_primary", "display_order")
    list_filter = ("is_primary", "phone__brand")
    search_fields = ("phone__model_name", "phone__brand__name", "caption")
