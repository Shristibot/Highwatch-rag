import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Google Drive permissions
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


# Project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")


# Supported document types
SUPPORTED_TYPES = {
    "application/pdf",
    "application/vnd.google-apps.document",
    "text/plain"
}

FOLDER_MIME_TYPE = "application/vnd.google-apps.folder"


def get_drive_service():
    """
    Authenticate with Google Drive and return the Drive API service.
    """

    credentials = None

    # Reuse existing authentication token.
    if os.path.exists(TOKEN_FILE):
        credentials = Credentials.from_authorized_user_file(
            TOKEN_FILE, SCOPES
        )

    # Refresh or request authentication if necessary.
    if not credentials or not credentials.valid:

        if (
            credentials
            and credentials.expired
            and credentials.refresh_token
        ):
            credentials.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )

            credentials = flow.run_local_server(port=0)

        # Save the authentication token.
        with open(TOKEN_FILE, "w") as token:
            token.write(credentials.to_json())

    service = build(
        "drive",
        "v3",
        credentials=credentials
    )

    return service


def list_drive_files(folder_id):
    """
    Fetch supported documents recursively from a Google Drive folder.

    Args:
        folder_id: Google Drive folder ID to scan.

    Returns:
        List of dictionaries containing file metadata.
    """

    if not folder_id:
        raise ValueError("A Google Drive folder ID is required")

    service = get_drive_service()

    all_files = []

    def fetch_folder(current_folder_id):
        """
        Fetch files inside a folder and recursively explore subfolders.
        """

        page_token = None

        while True:

            results = service.files().list(
                q=(
                    f"'{current_folder_id}' in parents "
                    "and trashed = false"
                ),
                pageSize=100,
                pageToken=page_token,
                fields=(
                    "nextPageToken,"
                    "files(id, name, mimeType, modifiedTime, parents)"
                )
            ).execute()

            files = results.get("files", [])

            for file in files:

                # Recursively explore nested folders.
                if file["mimeType"] == FOLDER_MIME_TYPE:
                    fetch_folder(file["id"])

                # Collect supported documents.
                elif file["mimeType"] in SUPPORTED_TYPES:
                    all_files.append(file)

            # Handle pagination.
            page_token = results.get("nextPageToken")

            if not page_token:
                break

    # Start scanning from the supplied folder.
    fetch_folder(folder_id)

    return all_files
