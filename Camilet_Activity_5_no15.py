from pathlib import Path

student_id = "2025-0614"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"missing_file_{student_id}.txt"

try:
    print(file_path.read_text())
except FileNotFoundError:
    print(f"File not found for Student ID: {student_id}")