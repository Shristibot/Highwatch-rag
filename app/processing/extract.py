import io

from pypdf import PdfReader
from app.connectors.google_drive import get_drive_service


def download_drive_file(file_id, mime_type):
    """Download a file or export a Google Doc from Drive."""

    service = get_drive_service()

    if mime_type == "application/vnd.google-apps.document":
        # Google Docs cannot be downloaded directly.
        # Export them as plain text instead.
        request = service.files().export_media(
            fileId=file_id,
            mimeType="text/plain"
        )

    else:
        # Download PDF or TXT file.
        request = service.files().get_media(
            fileId=file_id
        )

    file_content = request.execute()

    return file_content


def extract_text(file):
    """Extract readable text from a Google Drive file."""

    file_id = file["id"]
    mime_type = file["mimeType"]

    # Download or export the file
    content = download_drive_file(file_id, mime_type)

    # Extract text from PDF
    if mime_type == "application/pdf":

        pdf_file = io.BytesIO(content)
        reader = PdfReader(pdf_file)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    # Extract text from Google Docs
    elif mime_type == "application/vnd.google-apps.document":

        return content.decode("utf-8", errors="replace")

    # Extract text from TXT files
    elif mime_type == "text/plain":

        return content.decode("utf-8", errors="replace")

    else:
        raise ValueError(f"Unsupported file type: {mime_type}")
