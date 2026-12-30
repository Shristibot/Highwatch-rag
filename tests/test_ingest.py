from app.processing.ingest import ingest_drive_folder


# Nimbus is our current evaluation dataset.
FOLDER_ID = "1az8gFucRF6-PO9GvwSjfoC2PPqoguQue"


def test_ingestion():

    print("\nStarting end-to-end ingestion test...")

    result = ingest_drive_folder(
        folder_id=FOLDER_ID,
        chunk_size=1000,
        overlap=200
    )

    print("\n" + "=" * 60)
    print("INGESTION SUMMARY")
    print("=" * 60)

    print("Total files:", result["total_files"])
    print("Successfully processed:", result["successful_files"])
    print("Empty files:", result["empty_files"])
    print("Failed files:", result["failed_files"])
    print("Total chunks:", result["total_chunks"])
    print("Total vectors:", result["total_vectors"])

    print("\nEmpty documents:")
    for name in result["empty"]:
        print("-", name)

    print("\nFailed documents:")
    for file in result["failed"]:
        print("-", file["file_name"], "|", file["error"])

    assert result["total_chunks"] > 0
    assert result["total_vectors"] == result["total_chunks"]

    print("\nEnd-to-end ingestion test passed!")


if __name__ == "__main__":
    test_ingestion()
