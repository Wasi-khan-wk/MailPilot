from googleapiclient.errors import HttpError
from src.email_parser import extract_email_body

def fetch_emails(service, max_results=10, query="in:inbox"):
    # Fetch emails from Gmail with pagination support.
    emails = []
    page_token = None

    try:
        while len(emails) < max_results:

            remaining = max_results - len(emails)

            response = service.users().messages().list(
                userId="me", q=query, maxResults=min(remaining, 100),
                pageToken=page_token, fields="messages(id,threadId),nextPageToken,resultSizeEstimate").execute()

            messages = response.get("messages", [])

            if not messages:
                break

            for message in messages:
                message_data = service.users().messages().get(
                    userId="me", id=message.get("id", ""), format="full",
                    metadataHeaders=["From", "To", "Subject", "Date"],
                    fields="id,threadId,internalDate,snippet,payload").execute()

                headers = {header.get("name", "").lower(): header.get("value", "") for header in message_data.get("payload", {}).get("headers", [])}
                body = extract_email_body(message_data.get("payload", {}))
                emails.append({
                    "id": message_data.get("id", ""),
                    "thread_id": message_data.get("threadId", ""),
                    "sender": headers.get("from", ""),
                    "recipient": headers.get("to", ""),
                    "subject": headers.get("subject", ""),
                    "date": headers.get("date", ""),
                    "internal_date": message_data.get("internalDate", ""),
                    "snippet": message_data.get("snippet", ""),
                    "body_text": body.get("plain_text", ""),
                    "body_html": body.get("html", "")
                })

                if len(emails) >= max_results:
                    break

            page_token = response.get("nextPageToken", "")

            if not page_token:
                break

    except HttpError as error:
        raise RuntimeError(f"Gmail API retrieval failed: {error}") from error
    return emails
