from pathlib import Path
from datetime import datetime
import shutil

# Step 1: Working directory (CHANGE to Surname_Activity_5 as required)
backup_dir = Path.home() / "Documents" / "Camilet_Activity_5"
backup_dir.mkdir(parents=True, exist_ok=True)


def file_manager():

    file_name = input("Enter filename (e.g., notes.txt): ")
    file_path = backup_dir / file_name

    while True:

        print("\n--- MENU ---")
        print("1. Write to file")
        print("2. Append to file")
        print("3. Read file")
        print("4. Backup file")
        print("5. List backups")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        # WRITE
        if choice == "1":
            content = input("Enter content to write:\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("File written successfully.")

        # APPEND
        elif choice == "2":
            more = input("Enter content to append:\n")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write("\n" + more)
            print("Content appended.")

        # READ
        elif choice == "3":
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    print("\nFile Content:\n", f.read())
            else:
                print("File not found.")

        # BACKUP (with surname included)
        elif choice == "4":
            if file_path.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                backup_file = file_path.with_name(
                    f"{file_path.stem}_CAMILET_backup_{timestamp}{file_path.suffix}"
                )

                shutil.copy2(file_path, backup_file)
                print(f"Backup created: {backup_file.name}")
            else:
                print("Cannot backup. File does not exist.")

        # LIST BACKUPS (NEW REQUIRED OPTION)
        elif choice == "5":
            pattern = f"{file_path.stem}_CAMILET_backup*"
            print("\n--- Backup Files ---")

            found = False
            for b in backup_dir.glob(pattern):
                print("-", b.name)
                found = True

            if not found:
                print("No backups found.")

        # EXIT
        elif choice == "6":
            print("Exiting file manager.")
            break

        else:
            print("Invalid choice. Please try again.")


# Run program
if __name__ == "__main__":
    file_manager()