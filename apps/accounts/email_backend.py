import requests
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.mail.backends.base import BaseEmailBackend


class ResendEmailBackend(BaseEmailBackend):
    endpoint = "https://api.resend.com/emails"
    timeout = 20

    def send_messages(self, email_messages):
        if not email_messages:
            return 0

        api_key, from_email = self._configuration()
        sent_count = 0

        for message in email_messages:
            if not message.recipients():
                continue

            try:
                response = requests.post(
                    self.endpoint,
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json",
                    },
                    json=self._payload(message, from_email),
                    timeout=self.timeout,
                )
                response.raise_for_status()
            except (requests.RequestException, OSError):
                if self.fail_silently:
                    continue
                raise
            else:
                sent_count += 1

        return sent_count

    @staticmethod
    def _configuration():
        missing = [
            name
            for name in ("RESEND_API_KEY", "RESEND_FROM_EMAIL")
            if not getattr(settings, name, "")
        ]
        if missing:
            raise ImproperlyConfigured(
                "Resend email delivery requires: " + ", ".join(missing)
            )
        return settings.RESEND_API_KEY, settings.RESEND_FROM_EMAIL

    @staticmethod
    def _payload(message, from_email):
        payload = {
            "from": message.from_email or from_email,
            "to": message.to,
            "subject": message.subject,
            "text": message.body,
        }
        if message.cc:
            payload["cc"] = message.cc
        if message.bcc:
            payload["bcc"] = message.bcc

        for alternative in message.alternatives:
            if alternative.mimetype == "text/html":
                payload["html"] = alternative.content
                break
        return payload
