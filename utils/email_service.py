
import os
import smtplib

from pathlib import Path
from email.message import EmailMessage
from dotenv import load_dotenv


# Locate the project root directory.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load email credentials from the .env file.
load_dotenv(BASE_DIR / ".env")

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


# Send an email using Gmail SMTP.
def send_email(receiver, subject, body, html_body):

    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        print("Email credentials are missing.")
        return False

    message = EmailMessage()

    message["From"] = EMAIL_ADDRESS
    message["To"] = receiver
    message["Subject"] = subject

    message.set_content(body)
    message.add_alternative(html_body, subtype="html")

    try:
        print("\nSending email...")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:

            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

            server.send_message(message)

        print("Email sent successfully!")
        return True

    except Exception as error:

        print(f"Failed to send email: {error}")
        return False
