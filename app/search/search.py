
from app.embeddings.embed import model
from app.vector_store.store import load_vector_store

import numpy as np
import faiss


def asks_for_latest(query):
    """
    Detect whether the user wants the latest policy version.
    """

    latest_keywords = [
        "latest",
        "current",
        "currently applicable",
        "most recent",
        "newest",
        "updated policy",
        "current policy"
    ]

    query = query.lower()

    return any(
        keyword in query
        for keyword in latest_keywords
    )


def search_documents(query, top_k=3):
    """
    Search for relevant unique documents.

    For latest-policy queries:
    - Retrieve relevant documents using FAISS.
    - Find all versions of their policy codes.
    - Prioritise the latest effective version.
    """

    if top_k <= 0:
        raise ValueError("top_k must be greater than 0")

    # Load FAISS index and complete metadata.
    index, metadata = load_vector_store()

    if index.ntotal == 0:
        return []

    # Generate query embedding.
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.array(
        query_embedding,
        dtype=np.float32
    )

    # Normalize query embedding.
    faiss.normalize_L2(query_embedding)

    # Retrieve candidate chunks.
    candidate_k = min(top_k * 5, index.ntotal)

    scores, indices = index.search(
        query_embedding,
        candidate_k
    )

    results = []
    seen_documents = set()

    # Keep the highest-scoring chunk per document.
    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        result = metadata[idx].copy()

        document_name = result["file_name"]

        if document_name in seen_documents:
            continue

        seen_documents.add(document_name)

        result["similarity_score"] = float(score)

        results.append(result)

    # Apply version-aware retrieval when requested.
    if asks_for_latest(query):

        # Identify policy codes in the retrieved results.
        relevant_policy_codes = {
            result.get("policy_code")
            for result in results
            if result.get("policy_code")
        }

        # Find every indexed version of those policies.
        latest_policy_documents = {}

        for item in metadata:

            policy_code = item.get("policy_code")

            if policy_code not in relevant_policy_codes:
                continue

            document_name = item["file_name"]

            # Keep one chunk per document.
            if document_name not in latest_policy_documents.get(
                policy_code, {}
            ):

                latest_policy_documents.setdefault(
                    policy_code, {}
                )[document_name] = item.copy()

        # Sort all versions by effective date.
        for policy_code, documents in latest_policy_documents.items():

            sorted_documents = sorted(
                documents.values(),
                key=lambda item: (
                    item.get("effective_date") or ""
                ),
                reverse=True
            )

            # Preserve the original similarity score when available.
            original_scores = {
                result["file_name"]: result["similarity_score"]
                for result in results
            }

            for document in sorted_documents:

                document["similarity_score"] = original_scores.get(
                    document["file_name"],
                    0.0
                )

            latest_policy_documents[policy_code] = sorted_documents

        # Rebuild results, replacing each policy group
        # with all its indexed versions.
        reordered_results = []
        processed_policy_codes = set()

        for result in results:

            policy_code = result.get("policy_code")

            if (
                policy_code
                and policy_code in latest_policy_documents
            ):

                if policy_code not in processed_policy_codes:

                    reordered_results.extend(
                        latest_policy_documents[policy_code]
                    )

                    processed_policy_codes.add(policy_code)

            else:
                reordered_results.append(result)

        results = reordered_results

    return results[:top_k]
