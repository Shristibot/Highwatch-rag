from app.connectors.google_drive import list_drive_files
from app.processing.extract import extract_text
from app.processing.clean import clean_text


files = list_drive_files()

print("Testing text cleaning...\n")

for file in files[:3]:

    print("=" * 60)
    print("File:", file["name"])

    raw_text = extract_text(file)
    cleaned_text = clean_text(raw_text)

    print("Original characters:", len(raw_text))
    print("Cleaned characters:", len(cleaned_text))

    print("\nCleaned preview:")
    print(cleaned_text[:500])
