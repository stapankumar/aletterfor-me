import logging
from datetime import datetime, timezone
from apscheduler.schedulers.background import BackgroundScheduler
from models import SessionLocal, Letter
from email_service import send_letter

logger = logging.getLogger(__name__)

def send_due_letters():
    db = SessionLocal()
    try:
        now = datetime.now(timezone.utc)
        due_letters = db.query(Letter).filter(
            Letter.deliver_on <= now,
            Letter.is_sent == False
        ).all()

        logger.info(f"Found {len(due_letters)} letters to send")

        for letter in due_letters:
            success = send_letter(
                to_email=letter.email,
                content=letter.content,
                created_at=letter.created_at.strftime("%B %d, %Y")
            )
            if success:
                letter.is_sent = True
                db.commit()
                logger.info(f"Letter {letter.id} marked as sent")
            else:
                logger.error(f"Letter {letter.id} failed to send")

    except Exception as e:
        logger.error(f"Scheduler error: {e}")
    finally:
        db.close()

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        send_due_letters,
        trigger="cron",
        hour=9,
        minute=0,
        timezone="Asia/Kolkata"
    )
    scheduler.start()
    logger.info("Scheduler started — checking daily at 9AM IST")
    return scheduler


# **What this does:**

# Every day at 9AM IST →
#   query DB for letters where deliver_on <= today AND is_sent = False →
#   send each one via email →
#   mark as sent →
#   log everything