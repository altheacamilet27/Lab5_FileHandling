from pathlib import Path

student_id = "2025-0614"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists
if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

# Read file
lines = file_path.read_text().splitlines()

# Rewrite file with uppercase + numbering
with file_path.open("w") as f:
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")

print(f"Lines formatted and updated in file: {file_path}")