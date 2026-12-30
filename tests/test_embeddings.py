from app.embeddings.embed import generate_embeddings
from app.processing.chunk import chunk_text


def test_embeddings():

    sample_text = """
    HeadlineGuard is an AI-powered financial news verification system.
    It checks company names, verifies stock exchange listings,
    and identifies potentially misleading financial news.
    """

    chunks = chunk_text(
        sample_text,
        chunk_size=100,
        overlap=20,
        metadata={"document_name": "HeadlineGuard"}
    )

    embedded_chunks = generate_embeddings(chunks)

    print("\nTesting embeddings...\n")

    for chunk in embedded_chunks:
        print("Document:", chunk["document_name"])
        print("Chunk index:", chunk["chunk_index"])
        print("Embedding dimensions:", chunk["embedding"].shape)
        print("First 5 values:", chunk["embedding"][:5])
        print("-" * 50)

    assert len(embedded_chunks) == len(chunks)

    for chunk in embedded_chunks:
        assert chunk["embedding"].shape == (384,)


if __name__ == "__main__":
    test_embeddings()