import os
import base64
import re
from bs4 import BeautifulSoup
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def get_service():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
        creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token_file:
            token_file.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def decode(data):
    if not data:
        return ""
    padding = "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding).decode("utf-8", "ignore")


def extract_text(msg):
    payload = msg.get("payload", {})
    text = ""

    if "parts" in payload:
        for part in payload["parts"]:
            body = part.get("body", {})
            data = body.get("data")
            if not data:
                continue

            decoded = decode(data)

            if part["mimeType"] == "text/html":
                soup = BeautifulSoup(decoded, "html.parser")
                text += soup.get_text(" ")
            else:
                text += decoded
    else:
        data = payload.get("body", {}).get("data")
        if data:
            text += decode(data)

    return re.sub(r"\s+", " ", text).strip()


def fetch_emails(label="INBOX", max_results=5):
    service = get_service()

    response = service.users().messages().list(
        userId="me",
        labelIds=[label],
        maxResults=max_results
    ).execute()

    messages = response.get("messages", [])
    emails = []

    for m in messages:
        msg = service.users().messages().get(
            userId="me",
            id=m["id"],
            format="full"
        ).execute()

        subject = ""
        for header in msg.get("payload", {}).get("headers", []):
            if header["name"] == "Subject":
                subject = header["value"]

        emails.append({
            "subject": subject,
            "body": extract_text(msg)
        })

    return emails
