from pathlib import Path
from datetime import datetime
import shutil

# Step 1: Working directory (same folder as script)
backup_dir = Path.home() / "Documents" / "PythonFiles"
backup_dir.mkdir(parents=True, exist_ok=True)


# Step 2: Write file with backup (overwrite/append)
def write_with_backup(filename: str, content: str):

    file_path = backup_dir / filename

    mode = input("Overwrite or append? (w/a): ").lower()

    # Create backup only if overwriting existing file
    if file_path.exists() and mode == "w":
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        backup_path = file_path.with_name(
            f"{file_path.stem}_CAMILET_backup_{timestamp}{file_path.suffix}"
        )

        shutil.copy2(file_path, backup_path)
        print(f"Backup saved: {backup_path.name}")

    # Write or append
    with open(file_path, mode, encoding="utf-8") as file:
        if mode == "a":
            file.write(content + "\n")
        else:
            file.write(content)

    print(f"File saved: {file_path.name}")


# Step 3: Read file
def read_file(filename: str):

    file_path = backup_dir / filename

    if not file_path.exists():
        return "File not found."

    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


# Step 4: List backups for a specific file (FIXED REQUIREMENT)
def list_backups(filename: str):

    print(f"\n--- Backups for {filename} ---")

    pattern = f"{Path(filename).stem}_CAMILET_backup*"

    found = False

    for backup in backup_dir.glob(pattern):
        print("-", backup.name)
        found = True

    if not found:
        print("No backups found for this file.")


# Step 5: Menu system
print("=== Safe File Operations with Backup ===")

while True:

    print("\n1 - Write file")
    print("2 - Read file")
    print("3 - List backups for a file")
    print("4 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Filename: ")
        text = input("Content: ")
        write_with_backup(name, text)

    elif choice == "2":
        name = input("Filename: ")
        print("\nFile Content:\n")
        print(read_file(name))

    elif choice == "3":
        name = input("Filename: ")
        list_backups(name)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")