
from unittest.mock import patch
import numpy as np

from app.search.search import search_documents


# Simulated metadata from the FAISS index.
MOCK_METADATA = [
    {
        "file_name": "Refund_Policy_2024.pdf",
        "policy_code": "POL-REF-002",
        "version": "1.0",
        "effective_date": "2024-01-01",
        "chunk_index": 0
    },
    {
        "file_name": "Refund_Policy.pdf",
        "policy_code": "POL-REF-002",
        "version": "2.0",
        "effective_date": "2026-04-01",
        "chunk_index": 0
    },
    {
        "file_name": "Supplier_Email.txt",
        "policy_code": None,
        "version": None,
        "effective_date": None,
        "chunk_index": 0
    }
]


class MockIndex:
    """Simulate a FAISS index."""

    ntotal = 3

    def search(self, query_embedding, candidate_k):
        scores = np.array(
            [[0.4839, 0.4818, 0.3541]],
            dtype=np.float32
        )

        indices = np.array(
            [[0, 1, 2]],
            dtype=np.int64
        )

        return scores[:, :candidate_k], indices[:, :candidate_k]


def run_test(query, expected_order):
    """Run search with mocked FAISS and metadata."""

    mock_index = MockIndex()

    with patch(
        "app.search.search.load_vector_store",
        return_value=(mock_index, MOCK_METADATA)
    ), patch(
        "app.search.search.model.encode",
        return_value=np.array([[0.1, 0.2, 0.3]], dtype=np.float32)
    ), patch(
        "app.search.search.faiss.normalize_L2"
    ):

        results = search_documents(query, top_k=3)

    retrieved_order = [
        result["file_name"]
        for result in results
    ]

    print("\nQuery:", query)
    print("Retrieved order:", retrieved_order)

    assert retrieved_order == expected_order

    return results


def test_latest_policy_ranking():
    """Latest policy should rank Version 2.0 first."""

    results = run_test(
        "What is the latest refund policy?",
        [
            "Refund_Policy.pdf",
            "Refund_Policy_2024.pdf",
            "Supplier_Email.txt"
        ]
    )

    assert results[0]["version"] == "2.0"


def test_ordinary_query_preserves_similarity():
    """Ordinary queries should preserve semantic ranking."""

    results = run_test(
        "What is the refund policy?",
        [
            "Refund_Policy_2024.pdf",
            "Refund_Policy.pdf",
            "Supplier_Email.txt"
        ]
    )

    assert results[0]["version"] == "1.0"


def test_latest_version_outside_candidates():
    """Find the latest version even if FAISS did not retrieve it."""

    metadata_with_extra_version = [
        MOCK_METADATA[0],
        MOCK_METADATA[2],
        {
            "file_name": "Refund_Policy_2026_Dec.pdf",
            "policy_code": "POL-REF-002",
            "version": "3.0",
            "effective_date": "2026-12-01",
            "chunk_index": 0
        }
    ]

    mock_index = MockIndex()

    with patch(
        "app.search.search.load_vector_store",
        return_value=(mock_index, metadata_with_extra_version)
    ), patch(
        "app.search.search.model.encode",
        return_value=np.array([[0.1, 0.2, 0.3]], dtype=np.float32)
    ), patch(
        "app.search.search.faiss.normalize_L2"
    ):

        results = search_documents(
            "What is the latest refund policy?",
            top_k=3
        )

    retrieved_order = [
        result["file_name"]
        for result in results
    ]

    print("\nLatest version outside candidates:")
    print("Retrieved order:", retrieved_order)

    assert retrieved_order[0] == "Refund_Policy_2026_Dec.pdf"
    assert results[0]["version"] == "3.0"


if __name__ == "__main__":

    print("\nVERSION-AWARE RETRIEVAL TESTS")
    print("=" * 55)

    test_latest_policy_ranking()
    test_ordinary_query_preserves_similarity()
    test_latest_version_outside_candidates()

    print("\nAll version-ranking tests passed!")
