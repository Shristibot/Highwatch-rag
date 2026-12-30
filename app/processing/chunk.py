def chunk_text(text, chunk_size=1000, overlap=200, metadata=None):
    """
    Split text into smaller overlapping chunks.

    Args:
        text: Cleaned document text.
        chunk_size: Maximum approximate characters per chunk.
        overlap: Number of characters repeated between chunks.
        metadata: Document information such as ID and filename.

    Returns:
        A list of dictionaries containing chunk text and metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size")

    if not text or not text.strip():
        return []

    metadata = metadata or {}

    chunks = []
    start = 0
    chunk_index = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        # Try to avoid cutting a word in half
        if end < len(text):
            boundary = text.rfind(" ", start, end)

            if boundary > start:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunk_data = {
                **metadata,
                "chunk_index": chunk_index,
                "text": chunk
            }

            chunks.append(chunk_data)
            chunk_index += 1

        if end >= len(text):
            break

        # Move forward while retaining some overlapping context
        start = end - overlap

    return chunks