from pathlib import Path

output_dir = Path(__file__).parent
output_dir.mkdir(exist_ok=True)

file_path = output_dir / "Act5_example.txt"

with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello, Welcome to Python Programming!\n")
    file.write("File saved safely with pathlib.\n")
    file.write("Python makes file handling easy!")

print(f"File saved to: {file_path.resolve()}")