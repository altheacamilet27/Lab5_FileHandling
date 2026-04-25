from pathlib import Path

student_id = "2025-0614"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

txt_files = list(documents_path.glob("*.txt"))

print(f"Student ID: {student_id}")
print(f"Found {len(txt_files)} .txt files in {documents_path}")

for file in txt_files:
    print(file.name)