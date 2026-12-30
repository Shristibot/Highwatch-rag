from app.connectors.google_drive import list_drive_files
from app.processing.extract import extract_text
from app.processing.clean import clean_text
from app.processing.chunk import chunk_text


files = list_drive_files()

print("Testing document chunking...\n")

for file in files[:3]:

    print("=" * 60)
    print("Document:", file["name"])

    # Step 1: Extract text
    raw_text = extract_text(file)

    # Step 2: Clean text
    cleaned_text = clean_text(raw_text)

    # Step 3: Create chunks
    chunks = chunk_text(
        text=cleaned_text,
        chunk_size=1000,
        overlap=200,
        metadata={
            "doc_id": file["id"],
            "file_name": file["name"],
            "source": "gdrive"
        }
    )

    print("Total characters:", len(cleaned_text))
    print("Total chunks:", len(chunks))

    for chunk in chunks:
        print("\nChunk index:", chunk["chunk_index"])
        print("Document:", chunk["file_name"])
        print("Chunk length:", len(chunk["text"]))
        print("Preview:", chunk["text"][:150])

    print("\n")
