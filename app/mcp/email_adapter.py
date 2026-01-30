import smtplib
from email.message import EmailMessage
from app.config import settings

class EmailAdapter:
    def send(self, to, subject, body):
        msg = EmailMessage()
        msg["From"] = settings.EMAIL_FROM
        msg["To"] = ", ".join(to)
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT) as smtp:
            smtp.send_message(msg)
