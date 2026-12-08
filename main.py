from src.gmail_client import get_gmail_service
from src.batch_processor import *
from src.categorizer import categorize_email

def main():
    service = get_gmail_service()

    process_emails(service, max_results=20)


if __name__ == "__main__":
    main()