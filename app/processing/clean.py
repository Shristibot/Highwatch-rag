import re
import unicodedata


def clean_text(text):
    """
    Clean extracted document text while preserving its meaning
    and useful paragraph structure.
    """

    if not text:
        return ""

    # Normalize Unicode characters.
    text = unicodedata.normalize("NFKC", text)

    # Normalize Windows and Mac line endings.
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove unwanted null and zero-width characters.
    text = text.replace("\x00", "")
    text = text.replace("\u200b", "")
    text = text.replace("\ufeff", "")

    # Normalize horizontal whitespace without destroying newlines.
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces at the beginning and end of each line.
    lines = [
        line.strip()
        for line in text.split("\n")
    ]

    text = "\n".join(lines)

    # Reduce excessive blank lines while preserving paragraphs.
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove leading and trailing whitespace.
    text = text.strip()

    return text
