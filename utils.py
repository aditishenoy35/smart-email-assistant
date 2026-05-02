import os
import base64
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]


def get_gmail_service():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json", SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def extract_email_data(data):
    headers = data["payload"]["headers"]

    subject, sender, to = "", "", ""

    for h in headers:
        if h["name"] == "Subject":
            subject = h["value"]
        if h["name"] == "From":
            sender = h["value"]
        if h["name"] == "To":
            to = h["value"]

    # ✅ BACK TO ORIGINAL (snippet only)
    return subject, sender, to, data.get("snippet", "")


# 📥 Inbox
def get_inbox_emails(max_results=10):
    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=max_results
    ).execute()

    return process_messages(service, results)


# 📤 Sent
def get_sent_emails(max_results=10):
    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        labelIds=["SENT"],
        maxResults=max_results
    ).execute()

    return process_messages(service, results)


def process_messages(service, results):
    messages = results.get("messages", [])
    emails = []

    for msg in messages:
        data = service.users().messages().get(
            userId="me",
            id=msg["id"]
        ).execute()

        subject, sender, to, body = extract_email_data(data)

        emails.append({
            "id": msg["id"],
            "subject": subject,
            "sender": sender,
            "to": to,
            "body": body
        })

    return emails


# ✉️ Send
def send_email(to, subject, body):
    service = get_gmail_service()

    message = f"To: {to}\nSubject: {subject}\n\n{body}"
    encoded = base64.urlsafe_b64encode(message.encode()).decode()

    service.users().messages().send(
        userId="me",
        body={"raw": encoded}
    ).execute()

    return "✅ Email sent!"


def delete_email(email_id):
    service = get_gmail_service()

    service.users().messages().trash(
        userId="me",
        id=email_id
    ).execute()

    return "🗑️ Moved to Trash!"