import csv
from pathlib import Path

student_id = "2025-0614"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"students_{student_id}.csv"

with file_path.open("r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)