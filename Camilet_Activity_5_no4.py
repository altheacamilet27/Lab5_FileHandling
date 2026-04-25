from pathlib import Path

student_id = "2025-0614"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

file_path = documents_path / f"lines_{student_id}.txt"

lines = ["Line 1", "Line 2", "Line 3"]

with file_path.open("w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Multiple lines written to: {file_path}")