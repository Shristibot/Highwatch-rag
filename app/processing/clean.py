
import re


def clean_text(text):
    """Clean extracted document text."""

    if not text:
        return ""

    # Normalize Windows and Mac line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove unwanted null characters
    text = text.replace("\x00", "")

    # Remove extra spaces and tabs within lines
    lines = []
    for line in text.split("\n"):
        line = re.sub(r"[ \t]+", " ", line)
        lines.append(line.strip())

    # Rejoin lines
    text = "\n".join(lines)

    # Replace 3 or more consecutive newlines with 2
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
