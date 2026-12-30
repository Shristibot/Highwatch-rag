from app.connectors.google_drive import list_drive_files
from app.processing.extract import extract_text


files = list_drive_files()

print("Testing document extraction...\n")

for file in files[:3]:

    print("=" * 60)
    print("File:", file["name"])

    try:
        text = extract_text(file)

        print("Extracted characters:", len(text))
        print("\nPreview:")
        print(text[:500])

    except Exception as error:
        print("Error:", error)
