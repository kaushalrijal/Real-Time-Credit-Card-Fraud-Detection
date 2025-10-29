from typing import Optional
from email.message import EmailMessage
import asyncio
import aiosmtplib

# Feature-flag to enable/disable sending without touching call sites
ENABLE_EMAIL = False  # flip to True when SMTP creds are ready

# Temporary hardcoded SMTP config (move to settings/env later)
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USERNAME = "you@example.com"
SMTP_PASSWORD = "app_password_or_smtp_password"
SMTP_FROM = "fraud-alerts@example.com"
DEFAULT_TO = "security@example.com"

async def _send_email_async(subject: str, content: str, to_address: str):
    msg = EmailMessage()
    msg["From"] = SMTP_FROM
    msg["To"] = to_address
    msg["Subject"] = subject
    msg.set_content(content)
    await aiosmtplib.send(
        msg,
        hostname=SMTP_HOST,
        port=SMTP_PORT,
        start_tls=True,
        username=SMTP_USERNAME,
        password=SMTP_PASSWORD,
    )

def send_email(subject: str, content: str, to_address: Optional[str] = None) -> dict:
    """
    Safe, synchronous entrypoint for tasks. No-op if ENABLE_EMAIL is False.
    """
    to_addr = to_address or DEFAULT_TO
    if not ENABLE_EMAIL:
        print(f"[email] Skipped (disabled). To: {to_addr}, Subject: {subject}")
        return {"sent": False, "disabled": True, "to": to_addr}

    asyncio.run(_send_email_async(subject, content, to_addr))
    return {"sent": True, "to": to_addr}