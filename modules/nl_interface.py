import os
import json
from google.oauth2 import service_account
from googleapiclient.discovery import build
import streamlit as st
import requests

GOOGLE_DOC_ID = st.secrets["google_doc_id"]
OPENROUTER_API_KEY = st.secrets["openrouter_api_key"]

# Path to service account JSON file in credentials folder
SERVICE_ACCOUNT_FILE = os.path.join("credentials", "google_service_account.json")

def get_google_doc_content():
    if "doc_content" in st.session_state:
        return st.session_state.doc_content

    creds = service_account.Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE)
    service = build('docs', 'v1', credentials=creds)
    doc = service.documents().get(documentId=GOOGLE_DOC_ID).execute()

    content = ""
    for element in doc.get("body", {}).get("content", []):
        paragraph = element.get("paragraph")
        if paragraph:
            for elem in paragraph.get("elements", []):
                text_run = elem.get("textRun")
                if text_run:
                    content += text_run.get("content", "")
    st.session_state.doc_content = content
    return content

def get_answer_from_question(question: str) -> str:
    context = get_google_doc_content()

    prompt = f"""You are an AI assistant answering questions about a credit policy document. \
Use the following content to answer the question as accurately as possible.

Context:
{context}

Question:
{question}

Answer:"""

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "mistralai/mistral-small-3.1-24b-instruct:free",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 500,
    }

    response = requests.post("https://api.openrouter.ai/v1/chat/completions", json=data, headers=headers)
    response.raise_for_status()
    response_json = response.json()
    return response_json["choices"][0]["message"]["content"]
