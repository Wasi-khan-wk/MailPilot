-- MailPilot database schema (SQL Server)
-- NOTE: reconstructed from the application's INSERT/SELECT queries.
-- Compare with your actual tables and adjust types or sizes if needed.

CREATE TABLE dbo.Categories (
    CategoryID   INT IDENTITY(1,1) PRIMARY KEY,
    CategoryName NVARCHAR(50) NOT NULL UNIQUE
);

INSERT INTO dbo.Categories (CategoryName)
VALUES ('Finance'), ('Career'), ('Meetings'), ('Marketing'), ('Custom');

CREATE TABLE dbo.Emails (
    EmailID        INT IDENTITY(1,1) PRIMARY KEY,
    GmailMessageID NVARCHAR(100) NOT NULL UNIQUE,   -- unique: used for duplicate detection
    GmailThreadID  NVARCHAR(100) NULL,
    Sender         NVARCHAR(500) NULL,
    Recipient      NVARCHAR(500) NULL,
    Subject        NVARCHAR(1000) NULL,
    Body           NVARCHAR(MAX) NULL,
    ReceivedDate   DATETIME2 NULL,
    CategoryID     INT NULL,
    Priority       NVARCHAR(10) NULL,               -- High / Medium / Low
    CONSTRAINT FK_Emails_Categories
        FOREIGN KEY (CategoryID) REFERENCES dbo.Categories (CategoryID)
);

CREATE TABLE dbo.EmailProcessingLog (
    LogID            INT IDENTITY(1,1) PRIMARY KEY,
    GmailMessageID   NVARCHAR(100) NOT NULL,
    ProcessingStatus NVARCHAR(20) NOT NULL,         -- Inserted / Duplicate / Failed
    ErrorMessage     NVARCHAR(MAX) NULL,
    ProcessedAt      DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
);