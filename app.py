import streamlit as st
from agent import (
    summarize_emails,
    generate_draft,
    send_email_action,
    delete_email_action,
    get_inbox,
    get_sent,
    generate_reply,
    send_reply
)

st.set_page_config(page_title="Smart Email Assistant", layout="wide")

st.title("📧 Smart Email Assistant")

# ---------- SESSION ----------
if "view" not in st.session_state:
    st.session_state.view = "home"

if "draft" not in st.session_state:
    st.session_state.draft = ""

if "replies" not in st.session_state:
    st.session_state.replies = {}


# ---------- SIDEBAR ----------
with st.sidebar:
    st.title("⚡ Quick Actions")

    if st.button("📨 Summarize Emails"):
        st.session_state.view = "summary"

    st.markdown("---")

    if st.button("📥 Inbox"):
        st.session_state.view = "inbox"

    if st.button("📤 Sent"):
        st.session_state.view = "sent"

    st.markdown("---")

    if st.button("✉️ Send Email"):
        st.session_state.view = "send"

    st.markdown("---")
    st.markdown("Built with Streamlit + Groq 🚀")


# ---------- SUMMARY ----------
if st.session_state.view == "summary":
    st.subheader("📨 Email Summary")
    st.write(summarize_emails())


# ---------- INBOX ----------
elif st.session_state.view == "inbox":
    st.subheader("📥 Inbox Emails")

    inbox = get_inbox()

    for i, e in enumerate(inbox):
        with st.expander(f"{i+1}. {e['subject']}"):
            st.write(f"From: {e['sender']}")
            st.write(e["body"])

            # Reply
            if st.button("Reply", key=f"reply_btn_{i}"):
                st.session_state.replies[i] = generate_reply(e)

            if i in st.session_state.replies:
                reply_text = st.text_area(
                    "Edit Reply",
                    st.session_state.replies[i],
                    key=f"reply_box_{i}"
                )

                if st.button("Send Reply", key=f"send_reply_{i}"):
                    st.success(send_reply(e, reply_text))
                    del st.session_state.replies[i]

            # Delete
            if st.button("Delete", key=f"del_{i}"):
                st.success(delete_email_action(e["id"]))
                st.rerun()


# ---------- SENT ----------
elif st.session_state.view == "sent":
    st.subheader("📤 Sent Emails")

    sent = get_sent()

    for i, e in enumerate(sent):
        with st.expander(f"{i+1}. {e['subject']}"):
            st.write(f"To: {e['to']}")
            st.write(e["body"])


# ---------- SEND ----------
elif st.session_state.view == "send":
    st.subheader("✉️ Send Email")

    to = st.text_input("To")
    subject = st.text_input("Subject")
    topic = st.text_input("Topic")

    if st.button("Generate Draft"):
        st.session_state.draft = generate_draft(to, topic)

    if st.session_state.draft:
        body = st.text_area("Edit Email", st.session_state.draft, height=200)

        if st.button("Send Email"):
            st.success(send_email_action(to, subject, body))
            st.session_state.draft = ""


# ---------- HOME ----------
else:
    st.info("👈 Use the sidebar to choose an action")