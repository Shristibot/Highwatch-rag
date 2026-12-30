from app.search.search import search_documents
from app.rag.generator import generate_answer


def test_gemini():
    query = "What is our refund policy?"

    print("\nSearching FAISS for relevant documents...")

    retrieved_chunks = search_documents(query, top_k=5)

    print(f"Retrieved {len(retrieved_chunks)} chunks.")

    print("\nSending context to Gemini...")

    result = generate_answer(query, retrieved_chunks)

    print("\n========== GEMINI RESPONSE ==========")
    print("Question:", query)
    print("Answer:", result["answer"])
    print("Sources:", result["sources"])


if __name__ == "__main__":
    test_gemini()
