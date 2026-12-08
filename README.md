# MailPilot

MailPilot is a Python tool that pulls emails from Gmail, cleans them up, sorts them into categories, assigns a priority, and stores everything in SQL Server. Every run is logged, so you can see exactly what was inserted, skipped, or failed.

It is built as a small, modular pipeline, so each step (fetching, parsing, categorizing, storing) can be changed or replaced without touching the others.

## Features

- **Gmail API integration** with OAuth2 and automatic token refresh (read-only access)
- **Paginated fetching** with a configurable email count and Gmail search query (e.g. `in:inbox`, `is:unread`)
- **Robust body parsing** of nested multipart emails, with attachments skipped and plain text and HTML extracted separately
- **Normalization** of dates (UTC timestamps), whitespace, and missing fields
- **Rule-based categorization**: Finance, Career, Meetings, Marketing, and a Custom fallback
- **Priority scoring**: High, Medium, or Low, based on urgency keywords
- **SQL Server storage** through `pyodbc`, with duplicate detection so re-running never creates double entries
- **Processing log** that records the status of every email (Inserted, Duplicate, or Failed) with the error message
- **Batch summary** printed after each run

## How it works

```
Gmail API
   │
   ▼
email_fetcher    →  fetches message list and full messages (paginated)
   │
   ▼
email_parser     →  decodes base64 bodies, extracts plain text / HTML
   │
   ▼
email_normalizer →  cleans fields, converts dates
   │
   ▼
categorizer      →  assigns a category
email_prioritizer→  assigns High / Medium / Low
   │
   ▼
email_repository →  inserts into SQL Server, detects duplicates, writes the log
```

## Project structure

```
MailPilot/
├── Config/
│   └── credentials.json      # Google OAuth client file (not committed)
├── src/
│   ├── batch_processor.py    # orchestrates the full pipeline
│   ├── categorizer.py        # category rules
│   ├── email_fetcher.py      # Gmail API calls
│   ├── email_normalizer.py   # field cleanup
│   ├── email_parser.py       # MIME body extraction
│   ├── email_prioritizer.py  # priority rules
│   ├── email_repository.py   # database inserts and logging
│   └── gmail_client.py       # authentication and service setup
├── docs/
│   └── emails_table.png      # README screenshot
├── database.py               # SQL Server connection
├── main.py                   # entry point
├── schema.sql                # database tables and seed categories
├── requirements.txt
├── .env.example
└── .gitignore
```

## Tech stack

- Python 3.10+
- Gmail API (`google-api-python-client`, `google-auth-oauthlib`)
- SQL Server with `pyodbc`

## Setup

### 1. Clone and install

```bash
git clone https://github.com/<your-username>/MailPilot.git
cd MailPilot
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

### 2. Create Gmail API credentials

1. Go to the [Google Cloud Console](https://console.cloud.google.com/) and create a project.
2. Enable the **Gmail API**.
3. Configure the OAuth consent screen and add your Gmail address as a test user.
4. Create an **OAuth client ID** of type *Desktop app* and download the JSON file.
5. Save it as `Config/credentials.json`.

The first run opens a browser window for consent and creates `token.json` automatically. The app only requests the `gmail.readonly` scope, so it can never modify or send mail.

### 3. Set up the database

Create a database in SQL Server, then run:

```bash
sqlcmd -S <server> -d <database> -i schema.sql
```

(or paste `schema.sql` into SQL Server Management Studio). This creates the `Emails`, `Categories`, and `EmailProcessingLog` tables and inserts the default categories.

### 4. Configure environment variables

Copy `.env.example` to `.env` and fill in your values:

```env
# TODO: match these names to what database.py reads
DB_SERVER=localhost
DB_NAME=MailPilot
DB_USER=
DB_PASSWORD=
```

### 5. Run

```bash
python main.py
```

## Example output

```
========== Batch Processing Summary ==========
Emails fetched:  10
Emails inserted: 8
Duplicates:      2
Emails failed:   0
================================================
```

Processed emails stored in the `Emails` table (personal details redacted):

![Emails table in SQL Server](docs/emails_table.png)

## Customizing the rules

- **Categories:** edit `CATEGORY_RULES` in `src/categorizer.py`. Each category has keywords for the subject and the body. Add a category by adding a dictionary entry and a matching row in the `Categories` table.
- **Priority:** edit the `high_keywords` and `medium_keywords` lists in `src/email_prioritizer.py`.

## Known limitations

- Categorization and priority are keyword-based, so they are fast and transparent but not context-aware.
- Emails with no plain-text part (HTML-only) are categorized from the subject only.
- Only the Gmail inbox query is fetched by default; change the `query` argument to fetch other mail.

## Roadmap

- [ ] Summary report: counts by category and priority
- [ ] Replied vs. not-replied tracking per thread
- [ ] ML-based categorization
- [ ] Scheduled runs
- [ ] Simple dashboard

## Security

`token.json`, `Config/credentials.json`, and `.env` are listed in `.gitignore` and must never be committed. If you accidentally commit any of them, revoke the credentials in the Google Cloud Console and remove them from git history.

## License

MIT
