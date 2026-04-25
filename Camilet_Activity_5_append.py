from pathlib import Path

# File path (same file from Procedure 1 and 2)
file_path = Path.home() / "Documents" / "Camilet_Activity_5" / "Act5_example.txt"

# Step 1: Append a single line
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nThis line was added!")

print("Data appended successfully.")

# Step 2: Append multiple lines
lines = [
    "\nSecond appended line",
    "\nThird appended line"
]

with open(file_path, "a", encoding="utf-8") as file:
    file.writelines(lines)

print("Multiple lines appended successfully.")

# Step 3: Append user input
user_input = input("Enter a line to add to the file: ")

with open(file_path, "a", encoding="utf-8") as file:
    file.write("\n" + user_input)

print("Your input was added to the file.")