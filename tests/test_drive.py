from app.connectors.google_drive import list_drive_files

files = list_drive_files()

print("\nFiles found in Google Drive:\n")

for file in files:
    print("Name:", file["name"])
    print("ID:", file["id"])
    print("Type:", file["mimeType"])
    print("-" * 40)
