from typing import Optional
from email.message import EmailMessage
import asyncio
import aiosmtplib

# Feature-flag to enable/disable sending without touching call sites
ENABLE_EMAIL = True  # flip to True when SMTP creds are ready

# Temporary hardcoded SMTP config (move to settings/env later)
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USERNAME = "***REMOVED***"
SMTP_PASSWORD = "***REMOVED***"
SMTP_FROM = "***REMOVED***"
DEFAULT_TO = "acharyaprabin1025y@gmail.com"

async def _send_email_async(subject: str, content: str, to_address: str):
    msg = EmailMessage()
    msg["From"] = SMTP_FROM
    msg["To"] = to_address
    msg["Subject"] = subject

    msg.add_alternative(content, subtype="html")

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

def render_fraud_email(transaction, llm_explanation_text):
    html = f"""
    <html>
      <body style="font-family: Arial, sans-serif; color: #333;">
        <p>Dear <strong>{transaction.get('user_name', 'Customer')}</strong>,</p>
        <p>We detected a transaction that appears to be potentially fraudulent on your account.</p>
        <h3>Transaction Details:</h3>
        <ul>
          <li><strong>Transaction ID:</strong> {transaction.get('TransactionID','N/A')}</li>
          <li><strong>Date:</strong> {transaction.get('transaction_date','N/A')}</li>
          <li><strong>Amount:</strong> {transaction.get('TransactionAmt','N/A')} {transaction.get('currency','')}</li>
          <li><strong>Merchant:</strong> {transaction.get('merchant_name','N/A')}</li>
        </ul>
        <h3>Reason for Flagging (AI Explanation):</h3>
        <p style="background-color: #f9f9f9; padding: 10px; border-left: 4px solid #007BFF;">
          {llm_explanation_text}
        </p>
        <p>This means the model identified patterns in this transaction that differ from your usual spending behavior.</p>
        <p>If this transaction was made by you, no action is needed.</p>
        <p>If you do not recognize this transaction, please contact our fraud support team immediately at 
          <a href="mailto:[support_email]">[support_email]</a> or call <strong>[support_phone]</strong>.
        </p>
        <p>Thank you for helping us keep your account secure.</p>
        <p>Best regards,<br>
        <strong>The Fraud Detection Team</strong><br>
        [company_name]</p>
      </body>
    </html>
    """
    return html