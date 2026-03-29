from django.conf import settings
from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=100)
    origin = models.CharField(max_length=100)
    manufacturing_since = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class PhoneModel(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="models")
    model_name = models.CharField(max_length=120)
    launch_date = models.DateField()
    platform = models.CharField(max_length=120)
    chipset = models.CharField(max_length=120, blank=True)
    operating_system = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["brand__name", "model_name"]
        unique_together = ("brand", "model_name")

    def __str__(self):
        return f"{self.brand.name} {self.model_name}"

    @property
    def primary_image(self):
        primary = self.gallery_images.filter(is_primary=True).first()
        if primary:
            return primary
        return self.gallery_images.first()


class Review(models.Model):
    title = models.CharField(max_length=150)
    article = models.TextField()
    date_published = models.DateField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="phone_reviews",
    )
    models_reviewed = models.ManyToManyField(PhoneModel, related_name="reviews")

    class Meta:
        ordering = ["-date_published", "title"]

    def __str__(self):
        return self.title


class ReviewResource(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name="resources")
    title = models.CharField(max_length=120)
    url = models.URLField()
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class PhoneImage(models.Model):
    phone = models.ForeignKey(PhoneModel, on_delete=models.CASCADE, related_name="gallery_images")
    image = models.ImageField(upload_to="phone_gallery/", blank=True, null=True)
    caption = models.CharField(max_length=140, blank=True)
    is_primary = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.caption or f"Image for {self.phone}"
