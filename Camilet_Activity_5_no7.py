from pathlib import Path
import shutil

# Student details
student_id = "2025-0614"
student_name = "Keith Althea R. Camilet"

# Create working folder
documents_path = Path.home() / "Documents" / "Activity_5_Files"
documents_path.mkdir(parents=True, exist_ok=True)

# =========================
# Cell 1: Create + Write
# =========================
file_path = documents_path / f"intro_{student_id}.txt"

file_path.write_text(
    f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!"
)

print(f"File created and text written at: {file_path}")

# =========================
# Cell 2: Copy File
# =========================
src = file_path
dst = documents_path / f"intro_copy_{student_id}.txt"

shutil.copy(src, dst)

print(f"File copied successfully from {src.name} to {dst.name}")