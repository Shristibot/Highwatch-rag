from app.embeddings.embed import model
from app.vector_store.store import load_vector_store
import numpy as np
import faiss


def search_documents(query, top_k=3):
    """
    Search for the most relevant document chunks.

    Args:
        query: User's question.
        top_k: Number of relevant chunks to retrieve.

    Returns:
        List of matching chunks with similarity scores.
    """

    # Load the saved FAISS index and metadata
    index, metadata = load_vector_store()

    if index.ntotal == 0:
        return []

    # Convert the user's question into an embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    # Convert embedding to float32
    query_embedding = np.array(
        query_embedding,
        dtype=np.float32
    )

    # Normalize the query vector
    faiss.normalize_L2(query_embedding)

    # Search for the top_k closest vectors
    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        result = metadata[idx].copy()
        result["similarity_score"] = float(score)

        results.append(result)

    return results
