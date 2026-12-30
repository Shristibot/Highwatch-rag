
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.search.search import search_documents
from app.rag.generator import generate_answer

router = APIRouter()


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=1)
    top_k: int = Field(default=3, ge=1, le=10)


@router.post("/ask")
def ask_question(request: QueryRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        # Step 1: Retrieve relevant documents.
        retrieved_chunks = search_documents(
            query=request.question,
            top_k=request.top_k
        )

        # Step 2: Generate a grounded answer.
        result = generate_answer(
            query=request.question,
            retrieved_chunks=retrieved_chunks
        )

        # Step 3: Prepare source metadata.
        sources = []

        for chunk in retrieved_chunks:

            sources.append({
                "file_name": chunk.get("file_name"),
                "policy_code": chunk.get("policy_code"),
                "version": chunk.get("version"),
                "effective_date": chunk.get("effective_date"),
                "similarity_score": chunk.get("similarity_score")
            })

        # Step 4: Return the final response.
        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"],
            "retrieved_chunks": len(retrieved_chunks),
            "source_details": sources
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
