import os
from dotenv import load_dotenv
from utils import get_inbox_emails, get_sent_emails, send_email, delete_email
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)


# ---------- SUMMARY ----------
def summarize_emails():
    emails = get_inbox_emails()

    text = "\n\n".join([
        f"From: {e['sender']}\nSubject: {e['subject']}\nBody: {e['body']}"
        for e in emails
    ])

    return llm.invoke(
        f"""
        Summarize clearly in bullet points:
        - Who sent it
        - What it is about
        - Any action required

        Emails:
        {text}
        """
    ).content


# ---------- DRAFT ----------
def generate_draft(to, topic):
    return llm.invoke(
        f"Write a professional email to {to} about {topic}"
    ).content


# ---------- REPLY ----------
def generate_reply(email):
    return llm.invoke(
        f"""
        Write a professional reply to this email.

        Email:
        From: {email['sender']}
        Subject: {email['subject']}
        Body: {email['body']}
        """
    ).content


def send_reply(email, body):
    return send_email(email["sender"], f"Re: {email['subject']}", body)


# ---------- SEND ----------
def send_email_action(to, subject, body):
    return send_email(to, subject, body)


# ---------- DELETE ----------
def delete_email_action(email_id):
    return delete_email(email_id)


# ---------- VIEW ----------
def get_inbox():
    return get_inbox_emails()


def get_sent():
    return get_sent_emails()