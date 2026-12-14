from unittest.mock import Mock, patch

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import ImproperlyConfigured
from django.core.mail import EmailMultiAlternatives
from django.test import SimpleTestCase, TestCase
from django.test.utils import override_settings
from django.template.loader import render_to_string
from django.urls import reverse

from allauth.account.models import EmailAddress, EmailConfirmationHMAC

from apps.accounts.email_backend import ResendEmailBackend


class ResendEmailSettingsTests(SimpleTestCase):
    def test_django_email_uses_the_project_resend_backend(self):
        self.assertEqual(
            settings.RESEND_EMAIL_BACKEND,
            "apps.accounts.email_backend.ResendEmailBackend",
        )
        self.assertEqual(settings.DEFAULT_FROM_EMAIL, settings.RESEND_FROM_EMAIL)


class LocalSignupVerificationSettingsTests(SimpleTestCase):
    def test_local_signup_requires_an_email_verification_link(self):
        self.assertEqual(settings.ACCOUNT_EMAIL_VERIFICATION, "mandatory")
        self.assertIn("email*", settings.ACCOUNT_SIGNUP_FIELDS)


class EmailVerificationPageTests(TestCase):
    def test_verification_sent_page_explains_the_next_step_in_traditional_chinese(self):
        response = self.client.get(reverse("account_email_verification_sent"))

        self.assertContains(response, "驗證信已寄出")
        self.assertContains(response, "垃圾郵件")

    def test_invalid_confirmation_link_offers_recovery_without_disclosing_the_key(self):
        response = self.client.get(
            reverse("account_confirm_email", args=["not-a-valid-key"])
        )

        self.assertContains(response, "重新申請驗證信")
        self.assertContains(response, reverse("account_email"))
        self.assertNotContains(response, "not-a-valid-key")


class SignupVerificationEmailTemplateTests(SimpleTestCase):
    context = {
        "user": get_user_model()(username="learner"),
        "activate_url": "https://test.studytrack.fun/accounts/confirm-email/example-key/",
    }

    def test_signup_email_has_traditional_chinese_text_and_html_with_same_link(self):
        subject = render_to_string(
            "account/email/email_confirmation_signup_subject.txt", self.context
        )
        text = render_to_string(
            "account/email/email_confirmation_signup_message.txt", self.context
        )
        html = render_to_string(
            "account/email/email_confirmation_signup_message.html", self.context
        )

        confirmation_url = self.context["activate_url"]
        self.assertIn("驗證", subject)
        self.assertIn("StudyTrack", text)
        self.assertIn(confirmation_url, text)
        self.assertIn("StudyTrack", html)
        self.assertIn("驗證信箱", html)
        self.assertIn(confirmation_url, html)


@override_settings(
    ACCOUNT_EMAIL_VERIFICATION="mandatory",
    ACCOUNT_SIGNUP_FIELDS=["username*", "email*", "password1*", "password2*"],
)
class LocalSignupVerificationFlowTests(TestCase):
    def test_registration_stays_pending_until_its_confirmation_link_is_used(self):
        response = self.client.post(
            reverse("account_signup"),
            {
                "username": "learner",
                "email": "learner@example.com",
                "password1": "a-strong-test-password",
                "password2": "a-strong-test-password",
                "display_name": "學習者",
            },
        )

        self.assertRedirects(response, reverse("account_email_verification_sent"))
        user = get_user_model().objects.get(username="learner")
        address = EmailAddress.objects.get(user=user, email="learner@example.com")
        self.assertFalse(address.verified)

        login_before_confirmation = self.client.post(
            reverse("account_login"),
            {"login": "learner", "password": "a-strong-test-password"},
        )
        self.assertRedirects(
            login_before_confirmation,
            reverse("account_email_verification_sent"),
        )
        self.assertNotIn("_auth_user_id", self.client.session)

        confirmation_path = reverse(
            "account_confirm_email", args=[EmailConfirmationHMAC(address).key]
        )
        confirmation_page = self.client.get(confirmation_path)
        self.assertContains(confirmation_page, "確認你的信箱")
        self.client.post(confirmation_path)

        address.refresh_from_db()
        self.assertTrue(address.verified)
        login_after_confirmation = self.client.post(
            reverse("account_login"),
            {"login": "learner", "password": "a-strong-test-password"},
        )
        self.assertEqual(login_after_confirmation.status_code, 302)




@override_settings(
    RESEND_API_KEY="re_test_key",
    RESEND_FROM_EMAIL="StudyTrack <noreply@example.com>",
    DEFAULT_FROM_EMAIL="StudyTrack <noreply@example.com>",
)
class ResendEmailBackendTests(SimpleTestCase):
    def message(self):
        message = EmailMultiAlternatives(
            subject="請驗證你的 StudyTrack 信箱",
            body="請開啟：https://test.studytrack.fun/accounts/confirm-email/example-key/",
            to=["learner@example.com"],
            cc=["helper@example.com"],
            bcc=["private@example.com"],
        )
        message.attach_alternative(
            '<a href="https://test.studytrack.fun/accounts/confirm-email/example-key/">驗證信箱</a>',
            "text/html",
        )
        return message

    @patch("apps.accounts.email_backend.requests.post")
    def test_sends_django_text_and_html_message_to_resend(self, post):
        post.return_value = Mock()
        post.return_value.raise_for_status.return_value = None

        sent = ResendEmailBackend().send_messages([self.message()])

        self.assertEqual(sent, 1)
        post.assert_called_once_with(
            "https://api.resend.com/emails",
            headers={
                "Authorization": "Bearer re_test_key",
                "Content-Type": "application/json",
            },
            json={
                "from": "StudyTrack <noreply@example.com>",
                "to": ["learner@example.com"],
                "cc": ["helper@example.com"],
                "bcc": ["private@example.com"],
                "subject": "請驗證你的 StudyTrack 信箱",
                "text": "請開啟：https://test.studytrack.fun/accounts/confirm-email/example-key/",
                "html": '<a href="https://test.studytrack.fun/accounts/confirm-email/example-key/">驗證信箱</a>',
            },
            timeout=20,
        )

    @patch("apps.accounts.email_backend.requests.post", side_effect=OSError("offline"))
    def test_raises_delivery_failure_when_sending_is_not_silent(self, post):
        with self.assertRaises(OSError):
            ResendEmailBackend().send_messages([self.message()])

        post.assert_called_once()

    @patch("apps.accounts.email_backend.requests.post", side_effect=OSError("offline"))
    def test_returns_zero_when_sending_is_silent(self, post):
        sent = ResendEmailBackend(fail_silently=True).send_messages([self.message()])

        self.assertEqual(sent, 0)
        post.assert_called_once()

    @override_settings(RESEND_API_KEY="", RESEND_FROM_EMAIL="")
    def test_missing_resend_configuration_fails_without_sending(self):
        with self.assertRaisesRegex(ImproperlyConfigured, "RESEND_API_KEY"):
            ResendEmailBackend().send_messages([self.message()])
