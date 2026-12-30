import re
from datetime import datetime


def extract_document_metadata(text):
    """
    Extract policy code, version and effective date.
    """

    metadata = {
        "policy_code": None,
        "version": None,
        "effective_date": None
    }

    if not text:
        return metadata

    # Extract policy code, e.g. POL-REF-002
    code_match = re.search(
        r"\bPolicy\s+code\s+([A-Z0-9-]+)",
        text,
        re.IGNORECASE
    )

    if code_match:
        metadata["policy_code"] = code_match.group(1)

    # Extract version, e.g. Version 2.0
    version_match = re.search(
        r"\bVersion\s+(\d+(?:\.\d+)*)",
        text,
        re.IGNORECASE
    )

    if version_match:
        metadata["version"] = version_match.group(1)

    # Extract effective date, e.g. Effective 1 April 2026
    date_match = re.search(
        r"\bEffective\s+(\d{1,2}\s+[A-Za-z]+\s+\d{4})",
        text,
        re.IGNORECASE
    )

    if date_match:
        try:
            effective_date = datetime.strptime(
                date_match.group(1),
                "%d %B %Y"
            )

            metadata["effective_date"] = (
                effective_date.strftime("%Y-%m-%d")
            )

        except ValueError:
            pass

    return metadata