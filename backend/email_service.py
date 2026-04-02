import resend
import os
from dotenv import load_dotenv
import logging

load_dotenv()

resend.api_key = os.getenv("RESEND_API_KEY")

logger = logging.getLogger(__name__)

def send_letter(to_email: str, content: str, created_at: str):
    try:
        response = resend.Emails.send({
            "from": "aletterfor.me <letters@aletterfor.me>",
            "to": to_email,
            "subject": "A letter you wrote to yourself 💌",
            "html": f"""
                <div style="max-width: 600px; margin: 0 auto; font-family: Georgia, serif; padding: 40px;">
                    <p style="color: #888; font-size: 14px;">You wrote this on {created_at}</p>
                    <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
                    <div style="font-size: 18px; line-height: 1.8; color: #222;">
                        {content}
                    </div>
                    <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
                    <p style="color: #888; font-size: 12px;">aletterfor.me — write now, receive later.</p>
                </div>
            """
        })
        logger.info(f"Email sent to {to_email} | id: {response['id']}")
        return True
    except Exception as e:
        logger.error(f"Failed to send email to {to_email}: {e}")
        return False


# **What this does:**

# Takes email + letter content + date written
# Sends a beautiful simple email via Resend
# Logs success or failure
# Returns True/False so scheduler knows if it worked