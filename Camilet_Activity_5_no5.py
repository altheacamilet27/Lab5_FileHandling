from pathlib import Path

student_id = "2025-0614"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

with file_path.open("r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())