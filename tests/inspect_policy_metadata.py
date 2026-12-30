
from app.connectors.google_drive import list_drive_files

FOLDER_ID = "1az8gFucRF6-PO9GvwSjfoC2PPqoguQue"

files = list_drive_files(FOLDER_ID)

target_files = {
    "Refund_Policy.pdf",
    "Refund_Policy_2024.pdf"
}

for file in files:

    if file["name"] in target_files:

        print("\n" + "=" * 60)
        print("FILE:", file["name"])
        print("=" * 60)

        for key, value in file.items():
            print(f"{key}: {value}")
