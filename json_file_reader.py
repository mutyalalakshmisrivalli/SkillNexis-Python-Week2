# Week 2 Assignment 3: JSON File Reader

import json

file_name = input("Enter JSON file name (press Enter for sample_data.json): ").strip()
if not file_name:
    file_name = "sample_data.json"

try:
    with open(file_name, "r", encoding="utf-8") as file:
        data = json.load(file)

    print("\n--- JSON DATA ---")
    print(json.dumps(data, indent=4, ensure_ascii=False))
except FileNotFoundError:
    print("JSON file not found. Check the file name and try again.")
except json.JSONDecodeError:
    print("The file does not contain valid JSON data.")
except OSError as error:
    print("Unable to read the file:", error)
