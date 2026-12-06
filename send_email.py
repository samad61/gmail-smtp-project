
def send_emails():
    if not EMAIL or not APP_PASSWORD:
        raise ValueError("Gmail credentials are missing")

    # Remove accidental spaces from copied App Password
    password = "".join(APP_PASSWORD.split())

    if len(password) != 16:
        raise ValueError(
            "Google App Password should contain 16 characters. "
            "Check your GitHub EMAIL_PASSWORD secret."
        )

    if not RECIPIENTS:
        raise ValueError("No recipients provided")

    if len(RECIPIENTS) > 20:
        raise ValueError("Maximum 20 recipients allowed")

    context = ssl.create_default_context()
    failures = []

    print("Connecting to Gmail SMTP using STARTTLS...")

    with smtplib.SMTP(
        "smtp.gmail.com",
        587,
        timeout=30
    ) as server:

        server.ehlo()
        server.starttls(context=context)
        server.ehlo()

        print("TLS connection successful.")

        try:
            server.login(EMAIL.strip(), password)
            print("Gmail authentication successful!")

        except smtplib.SMTPAuthenticationError as error:
            raise RuntimeError(
                "Gmail rejected authentication. "
                "Check your Gmail address and App Password."
            ) from error

        except smtplib.SMTPServerDisconnected as error:
            raise RuntimeError(
                "Gmail disconnected during authentication. "
                "Check App Password, Google account restrictions, "
                "and SMTP access."
            ) from error

        for recipient in RECIPIENTS:
            msg = EmailMessage()
            msg["Subject"] = SUBJECT
            msg["From"] = EMAIL.strip()
            msg["To"] = recipient
            msg.set_content(BODY)

            try:
                refused = server.send_message(msg)
                print(f"SMTP accepted email for: {recipient}")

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
            "Failed recipients: " + ", ".join(failures)
        )

    print("All emails sent successfully!")
