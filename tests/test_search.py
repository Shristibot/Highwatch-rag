from app.search.search import search_documents


questions = [
    "What is our refund policy?",
    "How many earned leaves does an intern get?",
    "What is the annual learning budget?",
    "What should I do if I lose my laptop?",
    "What is the hotel limit for grade G7 in a Tier 2 city?"
]


def test_nimbus_retrieval():

    for question in questions:

        print("\n" + "=" * 70)
        print("QUESTION:", question)
        print("=" * 70)

        results = search_documents(question, top_k=3)

        if not results:
            print("No relevant documents found.")
            continue

        for i, result in enumerate(results, start=1):

            print(f"\nResult {i}")
            print("Source:", result["file_name"])
            print("Chunk:", result["chunk_index"])
            print("Similarity:", round(result["similarity_score"], 4))
            print("Text:")
            print(result["text"][:500])


if __name__ == "__main__":
    test_nimbus_retrieval()
