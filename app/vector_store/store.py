import faiss
import numpy as np
import json
import os


def build_vector_store(embedded_chunks):
    """
    Build a FAISS index from embedded document chunks.

    Args:
        embedded_chunks: List of chunks containing text, metadata,
                         and embeddings.

    Returns:
        FAISS index and corresponding metadata.
    """

    if not embedded_chunks:
        raise ValueError("No embedded chunks provided")

    # Extract embeddings and convert them to float32
    embeddings = np.array(
        [chunk["embedding"] for chunk in embedded_chunks],
        dtype=np.float32
    )

    # Normalize vectors for cosine similarity
    faiss.normalize_L2(embeddings)

    # Get the number of dimensions in each embedding
    dimension = embeddings.shape[1]

    # Create a FAISS index using inner product
    index = faiss.IndexFlatIP(dimension)

    # Add embeddings to the index
    index.add(embeddings)

    # Keep metadata separately from the FAISS index
    metadata = [
        {key: value for key, value in chunk.items() if key != "embedding"}
        for chunk in embedded_chunks
    ]

    return index, metadata


def save_vector_store(index, metadata):
    """
    Save the FAISS index and metadata to disk.
    """

    os.makedirs("vector_store", exist_ok=True)

    # Save the FAISS index
    faiss.write_index(index, "vector_store/faiss.index")

    # Save the corresponding metadata
    with open("vector_store/metadata.json", "w") as file:
        json.dump(metadata, file, indent=4)

def load_vector_store():
    """
    Load the FAISS index and metadata from disk.
    """

    index = faiss.read_index("vector_store/faiss.index")

    with open("vector_store/metadata.json", "r") as file:
        metadata = json.load(file)

    return index, metadata
