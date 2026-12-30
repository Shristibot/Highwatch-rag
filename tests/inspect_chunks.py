from app.vector_store.store import load_vector_store

index, metadata = load_vector_store()

keywords = ["learning", "G7", "Tier 2"]

print("Total stored chunks:", len(metadata))

for keyword in keywords:

    print("\n" + "=" * 70)
    print("SEARCHING FOR:", keyword)
    print("=" * 70)

    found = False

    for chunk in metadata:

        if keyword.lower() in chunk["text"].lower():

            found = True

            print("\nFile:", chunk["file_name"])
            print("Chunk:", chunk["chunk_index"])
            print("-" * 50)
            print(chunk["text"])

    if not found:
        print("No matching chunks found.")
