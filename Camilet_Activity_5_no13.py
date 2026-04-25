import csv
from pathlib import Path

student_id = "2025-0614"
student_name = "Keith Althea R. Camilet"

documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"students_{student_id}.csv"

rows = [
    ["Name", "Student ID", "Score"],
    [student_name, student_id, 95],
    ["Juan Dela Cruz", "2025-0001", 88],
    ["Maria Santos", "2025-0002", 92]
]

with file_path.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"CSV file written at: {file_path}")