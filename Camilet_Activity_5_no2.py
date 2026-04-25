# Read File Content
from pathlib import Path

student_id = "2025-0614"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

file_path = documents_path / f"intro_{student_id}.txt"

content = file_path.read_text()

print(content)