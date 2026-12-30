import json

from app.connectors.google_drive import list_drive_files
from app.processing.extract import extract_text
from app.processing.clean import clean_text

from app.processing.chunk import chunk_text
from app.processing.structured_chunk import chunk_structured_text

from app.embeddings.embed import generate_embeddings, model
from app.vector_store.store import build_vector_store

import numpy as np
import faiss


FOLDER_ID = "1az8gFucRF6-PO9GvwSjfoC2PPqoguQue"

CHUNK_SIZE = 1000
OVERLAP = 200
TOP_K = 3


def retrieve(query, index, metadata, top_k=3):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.array(
        query_embedding,
        dtype=np.float32
    )

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        result = metadata[idx].copy()
        result["similarity_score"] = float(score)

        results.append(result)

    return results



def prepare_chunks(files, strategy):

    all_chunks = []
    failed_files = []

    for file in files:

        print("Processing:", file["name"])

        try:
            raw_text = extract_text(file)
            cleaned_text = clean_text(raw_text)

            if not cleaned_text:
                print("Skipped: Empty document")
                continue

            metadata = {
                "doc_id": file["id"],
                "file_name": file["name"],
                "source": "gdrive",
                "mime_type": file["mimeType"],
                "modified_time": file.get("modifiedTime")
            }

            if strategy == "character":

                chunks = chunk_text(
                    cleaned_text,
                    chunk_size=CHUNK_SIZE,
                    overlap=OVERLAP,
                    metadata=metadata
                )

            else:

                chunks = chunk_structured_text(
                    cleaned_text,
                    chunk_size=CHUNK_SIZE,
                    metadata=metadata
                )

            all_chunks.extend(chunks)

        except Exception as error:

            failed_files.append({
                "file_name": file["name"],
                "error": str(error)
            })

            print("Skipped:", error)

    print("\nSuccessfully generated chunks:", len(all_chunks))
    print("Failed documents:", len(failed_files))

    for failed in failed_files:
        print(f"- {failed['file_name']}: {failed['error']}")

    return all_chunks


def evaluate_strategy(files, dataset, strategy):

    print("\n" + "=" * 70)
    print("STRATEGY:", strategy.upper())
    print("=" * 70)

    chunks = prepare_chunks(files, strategy)

    print("\nTotal chunks:", len(chunks))

    embedded_chunks = generate_embeddings(chunks)

    index, metadata = build_vector_store(embedded_chunks)

    total_precision = 0
    total_recall = 0

    for item in dataset:

        question = item["question"]
        expected_sources = set(item["expected_sources"])

        results = retrieve(
            question,
            index,
            metadata,
            TOP_K
        )

        retrieved_sources = {
            result["file_name"] for result in results
        }

        relevant = expected_sources & retrieved_sources

        precision = (
            len(relevant) / len(retrieved_sources)
            if retrieved_sources else 0
        )

        recall = len(relevant) / len(expected_sources)

        total_precision += precision
        total_recall += recall

        print("\nQuestion:", question)
        print("Expected:", expected_sources)
        print("Retrieved:", retrieved_sources)
        print("Precision:", round(precision, 2))
        print("Recall:", round(recall, 2))

        for rank, result in enumerate(results, 1):

            print(
                f"  Rank {rank}: {result['file_name']} "
                f"| Chunk {result['chunk_index']} "
                f"| Score {result['similarity_score']:.4f}"
            )

    count = len(dataset)

    average_precision = total_precision / count
    average_recall = total_recall / count

    print("\nAverage Precision:", round(average_precision, 2))
    print("Average Recall:", round(average_recall, 2))

    return {
        "chunks": len(chunks),
        "precision": average_precision,
        "recall": average_recall
    }


def main():

    with open(
        "tests/evaluation_dataset.json",
        "r",
        encoding="utf-8"
    ) as file:
        dataset = json.load(file)

    files = list_drive_files(FOLDER_ID)

    print("Total Drive files:", len(files))

    character_results = evaluate_strategy(
        files,
        dataset,
        "character"
    )

    structured_results = evaluate_strategy(
        files,
        dataset,
        "structured"
    )

    print("\n" + "=" * 70)
    print("FINAL COMPARISON")
    print("=" * 70)

    print("Character-based:", character_results)
    print("Structured:", structured_results)


if __name__ == "__main__":
    main()
