from datetime import datetime, timezone
from email.utils import parsedate_to_datetime


def normalize_email(email):
    normalized_email = {}
    try:
        internal_date = email.get("internal_date")

        if internal_date:
            received_at = datetime.fromtimestamp(int(internal_date) / 1000, tz=timezone.utc)
        else:
            received_at = None

        email_date = email.get("date")

        if email_date:
            try:
                email_date = parsedate_to_datetime(email_date)
            except (ValueError, TypeError):
                email_date = None

        normalized_email = {
            "id": email.get("id", ""),
            "thread_id": email.get("thread_id", ""),
            "sender": email.get("sender", "").strip(),
            "recipient": email.get("recipient", "").strip(),
            "subject": email.get("subject", "").strip(),
            "date": email_date,
            "received_at": received_at,
            "snippet": email.get("snippet", "").strip(),
            "body_text": email.get("body_text", "").strip(),
            "body_html": email.get("body_html", "").strip(),
            "category_id": email.get("category_id", "")
        }

    except Exception as e:
        print(f"An Exception Occurred in normalize_email due to {e}")
    return normalized_email
