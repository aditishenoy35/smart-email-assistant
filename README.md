# Smart Email Assistant

AI-powered email assistant that helps you summarize, categorize, and manage Gmail inbox using LLMs.

---

## Features

* Summarize emails
* Generate smart replies
* Gmail API integration
* Streamlit UI

---

## Tech Stack

* Python
* Streamlit
* LangChain
* Groq / LLM APIs
* Gmail API

---

## Setup

```bash
git clone https://github.com/aditishenoy35/smart-email-assistant.git
cd smart-email-assistant
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env` file:

```env
GROQ_API_KEY=your_key
EMAIL_USER=your_email@gmail.com
```

Run app:

```bash
streamlit run app.py
```

---

## Note

Keep `.env`, `credentials.json`, and `token.json` private (already in `.gitignore`).

---

## Author

Aditi Shenoy

---

## 📄 License

MIT License

Copyright (c) 2026 Aditi Shenoy

Permission is hereby granted, free of charge, to use, copy, modify, and distribute this software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
