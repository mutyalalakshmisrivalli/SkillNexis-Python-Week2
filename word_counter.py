# Week 2 Assignment 2: Word Counter from a Text File

file_name = input("Enter text file name (press Enter for sample_text.txt): ").strip()
if not file_name:
    file_name = "sample_text.txt"

try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()

    words = content.split()
    lines = content.splitlines()
    print("\n--- FILE COUNT ---")
    print("Words:", len(words))
    print("Lines:", len(lines))
    print("Characters:", len(content))
except FileNotFoundError:
    print("File not found. Check the file name and try again.")
except OSError as error:
    print("Unable to read the file:", error)
