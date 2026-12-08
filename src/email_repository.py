
from database import get_connection


def insert_email(email_data):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        received_at = email_data.get("received_at", "") or email_data.get("date", "")


        query = """
                INSERT INTO dbo.Emails 
                (
                GmailMessageID,
                GmailThreadID,
                Sender,
                Recipient,
                Subject,
                Body,
                ReceivedDate,
                CategoryID,
                Priority
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """

        cursor.execute(
            query,
            (
                email_data.get("id", ""),
                email_data.get("thread_id", ""),
                email_data.get("sender", ""),
                email_data.get("recipient", ""),
                email_data.get("subject", ""),
                email_data.get("body_text", "") or email_data.get("body_html", "") or email_data.get("snippet", ""),
                received_at,
                email_data.get("category_id", ""),
                email_data.get("priority", ""),
            )
        )

        connection.commit()
        return "inserted"

    except Exception as ex:
        if hasattr(ex, "args") and any(code in str(ex) for code in ["2627", "2601"]):
            return "duplicate"
        else:
            print(f"An Exception Occurred in get_connection due to {ex}")
    finally:
        connection.close()


from database import get_connection


def insert_processing_log(message_id, status, error_message=None):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO dbo.EmailProcessingLog (
                GmailMessageID,
                ProcessingStatus,
                ErrorMessage
            )
            VALUES (?, ?, ?)
        """

        cursor.execute(
            query,
            (message_id, status, error_message)
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
