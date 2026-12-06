
import os
import smtplib
import ssl
from email.message import EmailMessage

# Gmail credentials from GitHub Secrets
EMAIL = os.environ["EMAIL_USER"]
APP_PASSWORD = os.environ["EMAIL_PASSWORD"]

# Multiple recipients
RECIPIENTS = [
    "person1@example.com",
    "person2@example.com",
    "person3@example.com"
]

# Email content
SUBJECT = "Important Notification"

BODY = """
Hello,

This is an automated email sent using Python
and GitHub Actions.

Thank you!
"""

def send_emails():
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=context,
        timeout=30
    ) as server:

        print("Connecting to Gmail SMTP...")

        server.login(EMAIL, APP_PASSWORD)

        print("Gmail authentication successful!")

        for recipient in RECIPIENTS:
            msg = EmailMessage()
            msg["Subject"] = SUBJECT
            msg["From"] = EMAIL
            msg["To"] = recipient
            msg.set_content(BODY)

            server.send_message(msg)

            print(f"Email sent successfully to {recipient}")

    print("All emails processed!")

if __name__ == "__main__":
    send_emails()
