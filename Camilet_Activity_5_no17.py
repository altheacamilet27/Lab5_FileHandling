import os
import time
from pathlib import Path

student_id = "2025-0614"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

if file_path.exists():
    stat = file_path.stat()
    print(f"Student ID: {student_id}")
    print(f"File: {file_path.name}")
    print(f"Size: {stat.st_size} bytes")
    print(f"Last Modified: {time.ctime(stat.st_mtime)}")
else:
    print(f"File {file_path.name} not found for Student ID: {student_id}")