CATEGORY_RULES = {
    "Finance": {
        "subject": ["invoice", "payment", "receipt", "transaction"],
        "body": ["amount due", "payment received"]
    },
    "Career": {
        "subject": ["job application", "interview", "vacancy"],
        "body": ["career opportunity", "application received"]
    },
    "Meetings": {
        "subject": ["meeting", "invitation", "schedule"],
        "body": ["meeting invitation"]
    },
    "Marketing": {
        "subject": ["offer", "discount", "promotion", "newsletter"],
        "body": ["unsubscribe"]
    }
}


def categorize_email(email):
    try:
        subject = (email.get("subject") or "").lower()
        body = (email.get("body_text") or "").lower()

        for category, rules in CATEGORY_RULES.items():
            for field, keywords in rules.items():
                content = subject if field == "subject" else body

                if any(keyword in content for keyword in keywords):
                    return category
    except Exception as e:
        print(f"An Exception Occurred in categorize_email due to {e}")
    return "Custom"