"""
Project 1: Send Email Using Python (SMTP)
Uses Python's built-in smtplib and email.message modules.
Set SENDER_EMAIL and SENDER_APP_PASSWORD as environment variables before sending.
"""

import os
import smtplib
from email.message import EmailMessage


def create_email(sender: str, recipient: str, subject: str, body: str, attachment_path: str = None) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body)

    if attachment_path and os.path.isfile(attachment_path):
        with open(attachment_path, "rb") as f:
            data = f.read()
        filename = os.path.basename(attachment_path)
        msg.add_attachment(data, maintype="application", subtype="octet-stream", filename=filename)
    return msg


def send_email(sender: str, app_password: str, recipient: str, subject: str, body: str,
               attachment_path: str = None, smtp_host: str = "smtp.gmail.com", smtp_port: int = 465):
    msg = create_email(sender, recipient, subject, body, attachment_path)
    with smtplib.SMTP_SSL(smtp_host, smtp_port) as server:
        server.login(sender, app_password)
        server.send_message(msg)
    print(f"Email sent successfully to {recipient}!")


if __name__ == "__main__":
    print("=== Python Email Sender ===")
    sender_email = os.getenv("SENDER_EMAIL") or input("Enter your Gmail address: ").strip()
    app_pwd = os.getenv("SENDER_APP_PASSWORD") or input("Enter your Gmail App Password: ").strip()
    to_email = input("Enter recipient email: ").strip()
    subj = input("Enter email subject: ").strip()
    content = input("Enter email message: ").strip()
    attach = input("Attachment file path (press Enter to skip): ").strip() or None

    try:
        send_email(sender_email, app_pwd, to_email, subj, content, attachment_path=attach)
    except Exception as exc:
        print(f"Failed to send email: {exc}")
        print("Tip: For Gmail, enable 2-Step Verification and generate an App Password.")
