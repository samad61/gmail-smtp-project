
import os
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import parseaddr

EMAIL = os.environ["EMAIL_USER"]
APP_PASSWORD = os.environ["EMAIL_PASSWORD"]

RECIPIENTS = [
    item.strip()
    for item in os.environ["RECIPIENTS"].split(",")
    if item.strip()
]

SUBJECT = os.environ["EMAIL_SUBJECT"]
BODY = os.environ["EMAIL_BODY"]

def valid_email(address):
    return (
        parseaddr(address)[1] == address
        and "@" in address
        and len(address) <= 254
    )

def send_emails():
    if not RECIPIENTS:
        raise ValueError("No recipients provided")

    if len(RECIPIENTS) > 20:
        raise ValueError("Maximum 20 recipients allowed")

    if any(not valid_email(r) for r in RECIPIENTS):
        raise ValueError("Invalid recipient email address")

    context = ssl.create_default_context()
    failures = []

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

            try:
                refused = server.send_message(msg)

                if refused:
                    failures.append(recipient)
                    print(f"Rejected: {recipient}")
                else:
                    print(f"Sent successfully: {recipient}")

            except Exception as error:
                failures.append(recipient)
                print(f"Failed: {recipient}: {error}")

    if failures:
        raise RuntimeError(
            "Some emails failed: " + ", ".join(failures)
        )

    print("All emails sent successfully!")

if __name__ == "__main__":
    send_emails()
