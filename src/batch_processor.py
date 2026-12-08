
from src.email_fetcher import fetch_emails
from src.email_normalizer import normalize_email
from src.email_repository import insert_email
from src.email_repository import insert_processing_log
from src.categorizer import categorize_email
from src.email_prioritizer import prioritize_email
from database import get_connection


def process_emails(service, max_results=10, query="in:inbox"):

    stats = {
        "fetched": 0,
        "inserted": 0,
        "duplicates": 0,
        "failed": 0
    }

    emails = fetch_emails(service, max_results, query)
    add_category_id(emails)
    stats["fetched"] = len(emails)

    for email in emails:

        message_id = email.get("id", "")

        try:
            normalized_email = normalize_email(email)

            if not normalized_email or not normalized_email.get("id"):
                status = "Failed"
                error_message = "Email normalization failed"
                stats["failed"] += 1

            else:

                normalized_email["priority"] = prioritize_email(normalized_email)

                result = insert_email(normalized_email)

                if result == "inserted":
                    status = "Inserted"
                    error_message = None
                    stats["inserted"] += 1

                elif result == "duplicate":
                    status = "Duplicate"
                    error_message = None
                    stats["duplicates"] += 1

                else:
                    status = "Failed"
                    error_message = "Email insertion failed"
                    stats["failed"] += 1

        except Exception as ex:
            status = "Failed"
            error_message = str(ex)
            stats["failed"] += 1

        try:
            insert_processing_log(message_id, status, error_message)
        except Exception as ex:
            print(f"Logging failed for {message_id}: {ex}")

    print("\n========== Batch Processing Summary ==========")
    print(f"Emails fetched:  {stats['fetched']}")
    print(f"Emails inserted: {stats['inserted']}")
    print(f"Duplicates:      {stats['duplicates']}")
    print(f"Emails failed:   {stats['failed']}")
    print("================================================")

    return stats


def add_category_id(emails):
    try:
        connection = get_connection()
        cursor = connection.cursor()
        for email in emails:
            category = categorize_email(email)

            cursor.execute("SELECT CategoryID FROM dbo.Categories WHERE CategoryName = ?", (category,))

            category_id = cursor.fetchone()[0]
            email["category_id"] = category_id
        cursor.close()
        connection.close()
    except Exception as e:
        print(f"An Exception Occurred in add_category_id due to {e}")
