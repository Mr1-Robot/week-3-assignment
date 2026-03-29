from datetime import date
import shutil
import tempfile

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from django.test.utils import override_settings

from .models import Brand, PhoneImage, PhoneModel, Review


TEST_IMAGE_BYTES = (
    b"\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x80\x00\x00"
    b"\x00\x00\x00\xff\xff\xff\x21\xf9\x04\x01\x00\x00\x00\x00"
    b"\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02\x44\x01"
    b"\x00\x3b"
)
TEST_MEDIA_ROOT = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEST_MEDIA_ROOT)
class ReviewListViewTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEST_MEDIA_ROOT, ignore_errors=True)

    def setUp(self):
        self.brand = Brand.objects.create(
            name="Example",
            origin="Malaysia",
            manufacturing_since=2005,
            description="Demo brand",
        )
        self.phone = PhoneModel.objects.create(
            brand=self.brand,
            model_name="X1",
            launch_date=date(2026, 1, 15),
            platform="Android",
            chipset="Tensor",
            operating_system="Android 16",
        )
        PhoneImage.objects.create(
            phone=self.phone,
            image=SimpleUploadedFile("x1-front.gif", TEST_IMAGE_BYTES, content_type="image/gif"),
            caption="Front view",
            is_primary=True,
            display_order=1,
        )

    def test_review_list_shows_published_review(self):
        review = Review.objects.create(
            title="Example X1 Review",
            article="Strong battery life and display quality.",
            date_published=date(2026, 3, 28),
        )
        review.models_reviewed.add(self.phone)

        response = self.client.get(reverse("review-list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Example X1 Review")
        self.assertContains(response, "Example X1")
        self.assertTemplateUsed(response, "PhoneReview/review_list.html")

    def test_member_area_requires_login(self):
        response = self.client.get(reverse("member-area"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_member_area_renders_for_logged_in_user(self):
        user = get_user_model().objects.create_user(username="tester", password="Secret12345")
        self.client.login(username="tester", password="Secret12345")

        response = self.client.get(reverse("member-area"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Member Control Deck")
        self.assertTemplateUsed(response, "PhoneReview/member_area.html")

    def test_logout_redirects_home_after_post(self):
        user = get_user_model().objects.create_user(username="tester2", password="Secret12345")
        self.client.login(username="tester2", password="Secret12345")

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("index"))

    def test_brand_and_phone_pages_render(self):
        brand_response = self.client.get(reverse("brand-list"))
        phone_response = self.client.get(reverse("phone-list"))

        self.assertEqual(brand_response.status_code, 200)
        self.assertEqual(phone_response.status_code, 200)
        self.assertContains(brand_response, "Example")
        self.assertContains(phone_response, "X1")
        self.assertContains(phone_response, "x1-front")

    def test_logged_in_user_can_submit_review_on_phone_page(self):
        user = get_user_model().objects.create_user(username="writer", password="Secret12345")
        self.client.login(username="writer", password="Secret12345")

        response = self.client.post(
            reverse("phone-detail", args=[self.phone.pk]),
            {"title": "Reader verdict", "article": "Fast and reliable with a clean UI."},
        )

        self.assertRedirects(response, reverse("phone-detail", args=[self.phone.pk]))
        created_review = Review.objects.get(title="Reader verdict")
        self.assertEqual(created_review.author, user)
        self.assertIn(self.phone, created_review.models_reviewed.all())

    def test_anonymous_user_is_redirected_when_submitting_review(self):
        response = self.client.post(
            reverse("phone-detail", args=[self.phone.pk]),
            {"title": "Blocked", "article": "Should not be created."},
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_phone_detail_renders_gallery_image(self):
        response = self.client.get(reverse("phone-detail", args=[self.phone.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "x1-front")
        self.assertContains(response, "Front view")

# Create your tests here.
