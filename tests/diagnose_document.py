from app.connectors.google_drive import list_drive_files
from app.processing.extract import extract_text
from app.processing.clean import clean_text

# Replace with the same Drive folder ID used for ingestion.
FOLDER_ID = "1az8gFucRF6-PO9GvwSjfoC2PPqoguQue"

files = list_drive_files(FOLDER_ID)

for file in files:

    if file["name"] == "Employee_Handbook.pdf":

        extracted = extract_text(file)
        cleaned = clean_text(extracted)

        print("FILE:", file["name"])
        print("Extracted characters:", len(extracted))
        print("Cleaned characters:", len(cleaned))

        print("\nFIRST 3000 CHARACTERS OF EXTRACTED TEXT:")
        print(extracted[:3000])

        print("\nFIRST 3000 CHARACTERS OF CLEANED TEXT:")
        print(cleaned[:3000])

        break
