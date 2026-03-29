from django.test import TestCase
from django.urls import reverse


class MainViewTests(TestCase):
    def test_index_page_returns_required_message(self):
        response = self.client.get(reverse("index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This is the main page for Phone Radar website")
        self.assertTemplateUsed(response, "main/index.html")

    def test_signup_creates_user_and_logs_them_in(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "newmember",
                "password1": "ComplexPass123",
                "password2": "ComplexPass123",
            },
        )

        self.assertRedirects(response, reverse("member-area"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

# Create your tests here.
