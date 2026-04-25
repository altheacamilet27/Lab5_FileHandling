from pathlib import Path

student_id = "2025-0614"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

file_path = documents_path / f"intro_renamed_{student_id}.txt"

if file_path.exists():
    file_path.unlink()
    print(f"File deleted successfully from: {file_path}")
else:
    print(f"No file found to delete at: {file_path}")