from app.connectors.google_drive import list_drive_files


# Nimbus_RAG_Test folder ID (used only for testing)
FOLDER_ID = "1az8gFucRF6-PO9GvwSjfoC2PPqoguQue"


def test_google_drive_connection():

    print("\nConnecting to Google Drive...")

    files = list_drive_files(FOLDER_ID)

    print("\nFiles retrieved:", len(files))
    print("-" * 60)

    for file in files:
        print("Name:", file["name"])
        print("File ID:", file["id"])
        print("Type:", file["mimeType"])
        print("Modified:", file.get("modifiedTime"))
        print("-" * 60)

    assert len(files) > 0, "No supported files found in Google Drive!"

    print("\nGoogle Drive connection test passed!")


if __name__ == "__main__":
    test_google_drive_connection()
