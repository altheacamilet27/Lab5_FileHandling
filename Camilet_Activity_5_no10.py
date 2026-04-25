from pathlib import Path

student_id = "2025-0614"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

new_dir = documents_path / f"data_{student_id}"

new_dir.mkdir(parents=True, exist_ok=True)

print(f"Subdirectory created at: {new_dir}")