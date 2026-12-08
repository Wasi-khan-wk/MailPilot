
def prioritize_email(email):
    try:
        subject = email.get("subject", "").lower()
        body = email.get("body_text", "").lower()

        high_keywords = [
            "urgent", "immediately", "overdue",
            "payment due", "action required",
            "deadline", "asap"
        ]

        medium_keywords = [
            "meeting", "reminder", "follow up",
            "invoice", "schedule", "application"
        ]

        text = subject + " " + body

        if any(word in text for word in high_keywords):
            return "High"

        elif any(word in text for word in medium_keywords):
            return "Medium"

    except Exception as e:
        print(f"An Exception Occurred in prioritize_email due to {e}")
    return "Low"