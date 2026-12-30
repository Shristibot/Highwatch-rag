
import json

from app.search.search import search_documents


def evaluate_retrieval(
    dataset_path="tests/evaluation_dataset.json",
    top_k=3
):

    # Load evaluation questions.
    with open(dataset_path, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    if not dataset:
        raise ValueError("Evaluation dataset is empty.")

    total_legacy_precision = 0
    total_document_precision = 0
    total_document_recall = 0

    print("\nRETRIEVAL EVALUATION")
    print("=" * 65)

    for item in dataset:

        question = item["question"]
        expected_sources = set(item["expected_sources"])

        # Retrieve the top K chunks.
        results = search_documents(
            question,
            top_k=top_k
        )

        # Extract unique document names.
        retrieved_sources = {
            result["file_name"] for result in results
        }

        # Find relevant documents.
        relevant_retrieved = (
            expected_sources & retrieved_sources
        )

        # Metric 1: Original unique-document precision.
        legacy_precision = (
            len(relevant_retrieved) / len(retrieved_sources)
            if retrieved_sources else 0
        )

        # Metric 2: Document Precision@K.
        document_precision = (
            len(relevant_retrieved) / top_k
        )

        # Metric 3: Document Recall@K.
        document_recall = (
            len(relevant_retrieved) / len(expected_sources)
            if expected_sources else 0
        )

        total_legacy_precision += legacy_precision
        total_document_precision += document_precision
        total_document_recall += document_recall

        print("\nQuestion:", question)
        print("Expected documents:", sorted(expected_sources))
        print("Retrieved documents:", sorted(retrieved_sources))
        print("Relevant documents:", sorted(relevant_retrieved))

        print(
            f"Legacy unique-document precision: "
            f"{legacy_precision:.2f}"
        )

        print(
            f"Document Precision@{top_k}: "
            f"{document_precision:.2f}"
        )

        print(
            f"Document Recall@{top_k}: "
            f"{document_recall:.2f}"
        )

        print("\nRetrieved chunks:")

        for rank, result in enumerate(results, 1):

            print(
                f"  Rank {rank}: {result['file_name']} "
                f"| Chunk {result['chunk_index']} "
                f"| Score {result['similarity_score']:.4f}"
            )

    # Calculate average metrics.
    count = len(dataset)

    average_legacy_precision = (
        total_legacy_precision / count
    )

    average_document_precision = (
        total_document_precision / count
    )

    average_document_recall = (
        total_document_recall / count
    )

    print("\n" + "=" * 65)
    print("FINAL RESULTS")
    print("=" * 65)

    print(
        "Average legacy unique-document precision:",
        f"{average_legacy_precision:.2f}"
    )

    print(
        f"Average Document Precision@{top_k}:",
        f"{average_document_precision:.2f}"
    )

    print(
        f"Average Document Recall@{top_k}:",
        f"{average_document_recall:.2f}"
    )


if __name__ == "__main__":
    evaluate_retrieval()
