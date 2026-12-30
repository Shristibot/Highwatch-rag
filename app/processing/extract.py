
import io

from pypdf import PdfReader
from app.connectors.google_drive import get_drive_service


GOOGLE_DOCS_MIME_TYPE = "application/vnd.google-apps.document"
PDF_MIME_TYPE = "application/pdf"
TXT_MIME_TYPE = "text/plain"


def download_drive_file(file_id, mime_type):
    """
    Download a file or export a Google Doc from Google Drive.

    Args:
        file_id: Google Drive file ID.
        mime_type: MIME type of the file.

    Returns:
        Downloaded file content as bytes.
    """

    service = get_drive_service()

    if mime_type == GOOGLE_DOCS_MIME_TYPE:

        request = service.files().export_media(
            fileId=file_id,
            mimeType="text/plain"
        )

    else:

        request = service.files().get_media(
            fileId=file_id
        )

    return request.execute()


def decode_text(content):
    """
    Decode text using common encodings.

    Tries UTF-8 first, followed by common alternatives.
    """

    encodings = ["utf-8-sig", "cp1252", "latin-1"]

    for encoding in encodings:

        try:
            return content.decode(encoding)

        except UnicodeDecodeError:
            continue

    return content.decode("utf-8", errors="replace")


def extract_pdf_text(content, file_name):
    """
    Extract text from a PDF file.

    Handles encrypted, corrupt and scanned PDFs.
    """

    try:
        pdf_file = io.BytesIO(content)
        reader = PdfReader(pdf_file)

        # Check whether the PDF is password protected.
        if reader.is_encrypted:

            try:
                reader.decrypt("")

            except Exception as error:
                raise ValueError(
                    f"PDF is encrypted: {file_name}"
                ) from error

        text_parts = []

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text_parts.append(page_text)

        extracted_text = "\n".join(text_parts)

        # A scanned PDF may not contain selectable text.
        if not extracted_text.strip():
            print(
                f"WARNING: No extractable text found in {file_name}. "
                "This may be a scanned PDF requiring OCR."
            )

        return extracted_text

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            f"Could not extract PDF text from {file_name}: {error}"
        ) from error


def extract_text(file):
    """
    Extract readable text from a Google Drive file.

    Args:
        file: Dictionary containing Google Drive file metadata.

    Returns:
        Extracted text as a string.
    """

    file_id = file["id"]
    file_name = file["name"]
    mime_type = file["mimeType"]

    if mime_type not in {
        GOOGLE_DOCS_MIME_TYPE,
        PDF_MIME_TYPE,
        TXT_MIME_TYPE
    }:
        raise ValueError(
            f"Unsupported file type: {mime_type}"
        )

    # Download or export the file.
    content = download_drive_file(file_id, mime_type)

    # Extract PDF text.
    if mime_type == PDF_MIME_TYPE:

        return extract_pdf_text(content, file_name)

    # Extract Google Docs or TXT content.
    elif mime_type in {GOOGLE_DOCS_MIME_TYPE, TXT_MIME_TYPE}:

        return decode_text(content)
