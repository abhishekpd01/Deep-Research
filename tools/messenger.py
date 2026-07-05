import requests
import smtplib
from email.message import EmailMessage

from config import EMAIL_ADDRESS, EMAIL_PASSWORD, EMAIL_SMTP_SERVER, pushover_token, pushover_user, pushover_url

def send_email(subject, text_body, html_body):
    msg = EmailMessage()
    msg["from"] = EMAIL_ADDRESS
    msg["to"] = EMAIL_ADDRESS
    msg["subject"] = subject
    msg.set_content(text_body)
    msg.add_alternative(html_body, subtype="html")

    with smtplib.SMTP(EMAIL_SMTP_SERVER, 587) as server:
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(msg)


def push(message):
    print(f"push: {message}")
    payload = {
        "user": pushover_user,
        "token": pushover_token,
        "message": message
    }

    requests.post(pushover_url, data = payload)