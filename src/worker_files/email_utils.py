from typing import Optional
from email.message import EmailMessage
import asyncio
import aiosmtplib

from src.config.settings import get_settings


async def _send_email_async(
    subject: str,
    content: str,
    to_address: str,
    *,
    host: str,
    port: int,
    username: str,
    password: str,
    from_address: str,
):
    msg = EmailMessage()
    msg["From"] = from_address
    msg["To"] = to_address
    msg["Subject"] = subject

    msg.add_alternative(content, subtype="html")

    await aiosmtplib.send(
        msg,
        hostname=host,
        port=port,
        start_tls=True,
        username=username,
        password=password,
    )


def send_email(subject: str, content: str, to_address: Optional[str] = None) -> dict:
    """
    Safe, synchronous entrypoint for tasks. No-op if email is disabled.
    """
    settings = get_settings().email
    to_addr = to_address or settings.to_address
    if not settings.enabled:
        print(f"[email] Skipped (disabled). To: {to_addr}, Subject: {subject}")
        return {"sent": False, "disabled": True, "to": to_addr}

    missing = [
        name
        for name, value in (
            ("EMAIL__USERNAME", settings.username),
            ("EMAIL__PASSWORD", settings.password),
            ("EMAIL__TO_ADDRESS", to_addr),
        )
        if not value
    ]
    if missing:
        raise RuntimeError(
            f"Email is enabled but missing settings: {', '.join(missing)}"
        )

    asyncio.run(
        _send_email_async(
            subject,
            content,
            to_addr,
            host=settings.smtp_host,
            port=settings.smtp_port,
            username=settings.username,
            password=settings.password.get_secret_value(),
            from_address=settings.from_address or settings.username,
        )
    )
    return {"sent": True, "to": to_addr}

def render_fraud_email(transaction, llm_explanation_text):
    html = f"""
    <html>
      <body style="font-family: Arial, sans-serif; color: #333;">
        <p>Dear <strong>{transaction.get('user_name', 'Customer')}</strong>,</p>
        <p>We detected a transaction that appears to be potentially fraudulent on your account.</p>
        <h3>Transaction Details:</h3>
        <ul>
          <li><strong>Transaction ID:</strong> {transaction.get('TransactionID','N/A')}</li>
          <li><strong>Amount:</strong> {transaction.get('TransactionAmt','N/A')} {transaction.get('currency','')}</li>
        </ul>
        <h3>Reason for Flagging (AI Explanation):</h3>
        <p style="background-color: #f9f9f9; padding: 10px; border-left: 4px solid #007BFF;">
          {llm_explanation_text}
        </p>
        <p>This means the model identified patterns in this transaction that differ from your usual spending behavior.</p>
        <p>If this transaction was made by you, no action is needed.</p>
        <p>If you do not recognize this transaction, please contact our fraud support team immediately</p>
        <p>Thank you for helping us keep your account secure.</p>
        <p>Best regards,<br>
        <strong>The Fraud Detection Team</strong><br>
      </body>
    </html>
    """
    return html