import smtplib
from email.message import EmailMessage

class CommunicatorAgent:
    def send(self, recipients, subject, body):
        msg = EmailMessage()
        msg["From"] = "recon@company.com"
        msg["To"] = ", ".join(recipients)
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP("mailhog", 1025) as smtp:
            smtp.send_message(msg)
