from sentence_transformers import SentenceTransformer

# Load the embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(chunks):
    """
    Generate embeddings for document chunks.

    Args:
        chunks: List of dictionaries containing text and metadata.

    Returns:
        List of dictionaries containing metadata and embeddings.
    """

    if not chunks:
        return []

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True
    )

    embedded_chunks = []

    for chunk, embedding in zip(chunks, embeddings):

        embedded_chunk = {
            **chunk,
            "embedding": embedding
        }

        embedded_chunks.append(embedded_chunk)

    return embedded_chunks