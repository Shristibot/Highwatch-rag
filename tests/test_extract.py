from app.connectors.google_drive import list_drive_files
from app.processing.extract import extract_text


# Nimbus is our test dataset, not a hardcoded system dependency.
FOLDER_ID = "1az8gFucRF6-PO9GvwSjfoC2PPqoguQue"


files = list_drive_files(FOLDER_ID)

print(f"Total files discovered: {len(files)}")
print("\nTesting document extraction...\n")

successful = []
empty = []
failed = []

for file in files:

    print("=" * 60)
    print("File:", file["name"])

    try:
        text = extract_text(file)

        if text and text.strip():

            successful.append(file["name"])

            print("Status: SUCCESS")
            print("Extracted characters:", len(text))
            print("\nPreview:")
            print(text[:500])

        else:

            empty.append(file["name"])

            print("Status: EMPTY")
            print("No extractable text found.")

    except Exception as error:

        failed.append(file["name"])

        print("Status: FAILED")
        print("Error:", error)


print("\n\n" + "=" * 60)
print("EXTRACTION SUMMARY")
print("=" * 60)

print("Total files:", len(files))
print("Successfully extracted:", len(successful))
print("Empty:", len(empty))
print("Failed:", len(failed))

print("\nSuccessful files:")
for name in successful:
    print("-", name)

print("\nEmpty files:")
for name in empty:
    print("-", name)

print("\nFailed files:")
for name in failed:
    print("-", name)
