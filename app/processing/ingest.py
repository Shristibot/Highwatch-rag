
from app.connectors.google_drive import list_drive_files
from app.processing.extract import extract_text
from app.processing.clean import clean_text
from app.processing.chunk import chunk_text
from app.processing.document_metadata import extract_document_metadata
from app.embeddings.embed import generate_embeddings
from app.vector_store.store import build_vector_store, save_vector_store


def ingest_drive_folder(folder_id, chunk_size=1000, overlap=200):
    """
    Ingest documents from a Google Drive folder.

    Pipeline:
    Drive -> Extraction -> Cleaning -> Metadata Extraction
    -> Chunking -> Embeddings -> FAISS

    Args:
        folder_id: Google Drive folder ID.
        chunk_size: Maximum approximate chunk size.
        overlap: Overlapping characters between chunks.

    Returns:
        Dictionary containing ingestion statistics.
    """

    print("\nStarting document ingestion...")

    # Step 1: Discover files.
    files = list_drive_files(folder_id)

    print(f"Files discovered: {len(files)}")

    all_chunks = []
    successful_files = []
    failed_files = []
    empty_files = []

    # Step 2: Process each document.
    for file in files:

        file_id = file["id"]
        file_name = file["name"]

        print(f"\nProcessing: {file_name}")

        try:
            # Extract text.
            extracted_text = extract_text(file)

            # Clean text.
            cleaned_text = clean_text(extracted_text)

            if not cleaned_text:
                empty_files.append(file_name)
                print("Skipped: No extractable text.")
                continue

            # Extract document-level metadata.
            document_metadata = extract_document_metadata(cleaned_text)

            # Prepare metadata shared by all chunks of this document.
            metadata = {
                "doc_id": file_id,
                "file_name": file_name,
                "source": "gdrive",
                "mime_type": file["mimeType"],
                "modified_time": file.get("modifiedTime"),
                **document_metadata
            }

            print("Document metadata:", document_metadata)

            # Split document into chunks.
            document_chunks = chunk_text(
                cleaned_text,
                chunk_size=chunk_size,
                overlap=overlap,
                metadata=metadata
            )

            all_chunks.extend(document_chunks)

            successful_files.append(file_name)

            print(f"Chunks created: {len(document_chunks)}")

        except Exception as error:

            failed_files.append({
                "file_name": file_name,
                "error": str(error)
            })

            print(f"Failed: {error}")

    # Step 3: Generate embeddings.
    if not all_chunks:
        raise ValueError("No valid chunks were generated.")

    print("\nGenerating embeddings...")

    embedded_chunks = generate_embeddings(all_chunks)

    # Step 4: Build FAISS index.
    print("\nBuilding FAISS vector store...")

    index, metadata = build_vector_store(embedded_chunks)

    # Step 5: Save vector store.
    save_vector_store(index, metadata)

    print("\nIngestion completed!")

    return {
        "total_files": len(files),
        "successful_files": len(successful_files),
        "empty_files": len(empty_files),
        "failed_files": len(failed_files),
        "total_chunks": len(all_chunks),
        "total_vectors": index.ntotal,
        "successful": successful_files,
        "empty": empty_files,
        "failed": failed_files
    }

