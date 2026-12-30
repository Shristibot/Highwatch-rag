from app.embeddings.embed import generate_embeddings
from app.processing.chunk import chunk_text
from app.vector_store.store import (
    build_vector_store,
    save_vector_store,
    load_vector_store
)


def test_vector_store():

    sample_text = """
    HeadlineGuard is an AI-powered financial news verification system.
    It verifies company names and stock exchange listings.
    It uses independent verification and sentiment voting.
    """

    chunks = chunk_text(
        sample_text,
        chunk_size=100,
        overlap=20,
        metadata={"document_name": "HeadlineGuard"}
    )

    embedded_chunks = generate_embeddings(chunks)

    index, metadata = build_vector_store(embedded_chunks)

    print("Number of vectors:", index.ntotal)
    print("Embedding dimensions:", index.d)

    save_vector_store(index, metadata)

    loaded_index, loaded_metadata = load_vector_store()

    print("Loaded vectors:", loaded_index.ntotal)
    print("Loaded metadata:", len(loaded_metadata))

    assert loaded_index.ntotal == len(chunks)
    assert len(loaded_metadata) == len(chunks)


if __name__ == "__main__":
    test_vector_store()
