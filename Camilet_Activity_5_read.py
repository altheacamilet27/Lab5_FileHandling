from pathlib import Path

# File path (same as Procedure #1)
file_path = Path.home() / "Documents" / "Camilet_Activity_5" / "Act5_example.txt"

# Step 1: Read the entire file content if it exists
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("File content:\n", content)

    print("\n--- Line by Line ---")

    # Step 2: Read line-by-line
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            print(f"Line {line_number}: {line.strip()}")

    print("\n--- Lines with 'Python' ---")

    # Try It #1: Print only lines with "Python"
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            if "Python" in line:
                print(f"Line {line_number}: {line.strip()}")

    print("\n--- Word Count per Line ---")

    # Try It #2: Count words in each line
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            words = line.split()
            print(f"Line {line_number} has {len(words)} words")

else:
    print("File does not exist. Please run Procedure #1 first.")