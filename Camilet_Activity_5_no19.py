from pathlib import Path

# Personal details
student_id = "2025-0614"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists before processing
if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

# Read file
lines = file_path.read_text().splitlines()

# Reverse lines
lines.reverse()

# Write reversed content back to file
with file_path.open("w") as f:
    f.write("\n".join(lines))

print(f"File lines reversed for Student ID: {student_id}")