from django.test import TestCase

from .models import ContactMessage


class ContactFormTests(TestCase):
    def test_homepage_renders_portfolio_and_contact_form(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Designing a future")
        self.assertContains(response, 'name="message"')
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_valid_contact_submission_is_saved(self):
        response = self.client.post(
            "/",
            {
                "name": "Avery Example",
                "email": "avery@example.com",
                "message": "I would love to connect.",
            },
        )

        self.assertRedirects(response, "/#contact", fetch_redirect_response=False)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().email, "avery@example.com")

    def test_invalid_email_is_not_saved(self):
        response = self.client.post(
            "/",
            {"name": "Avery Example", "email": "not-an-email", "message": "Hello."},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid email address.")
        self.assertEqual(ContactMessage.objects.count(), 0)
