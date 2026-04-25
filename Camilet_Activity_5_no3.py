from pathlib import Path

student_id = "2025-0614"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

with file_path.open("a", encoding="utf-8") as f:
    f.write("\nThis is a new line.")

print(f"Line appended to: {file_path}")