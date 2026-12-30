import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")


def get_drive_service():
    """Authenticate and return Google Drive API service."""

    credentials = None

    if os.path.exists(TOKEN_FILE):
        credentials = Credentials.from_authorized_user_file(
            TOKEN_FILE, SCOPES
        )

    if not credentials or not credentials.valid:

        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )
            credentials = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "w") as token:
            token.write(credentials.to_json())

    service = build("drive", "v3", credentials=credentials)

    return service


def list_drive_files():
    """Fetch supported documents from Google Drive."""

    service = get_drive_service()

    supported_types = [
        "application/pdf",
        "application/vnd.google-apps.document",
        "text/plain"
    ]

    all_files = []
    page_token = None

    while True:

        results = service.files().list(
            pageSize=100,
            pageToken=page_token,
            fields="nextPageToken, files(id, name, mimeType, modifiedTime)",
            q="trashed = false"
        ).execute()

        files = results.get("files", [])

        for file in files:
            if file["mimeType"] in supported_types:
                all_files.append(file)

        page_token = results.get("nextPageToken")

        if not page_token:
            break

    return all_files
