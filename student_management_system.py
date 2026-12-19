# Week 2 Mini Project: Student Management System (CSV File)

import csv
import os

FILE_NAME = "students.csv"
FIELDNAMES = ["roll_number", "name", "marks"]

def ensure_file_exists():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()

def load_students():
    ensure_file_exists()
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def add_student():
    students = load_students()
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll number cannot be empty.")
        return
    if any(student["roll_number"] == roll for student in students):
        print("A student with this roll number already exists.")
        return
    name = input("Enter student name: ").strip()
    try:
        marks = float(input("Enter marks (0-100): "))
        if not name or not 0 <= marks <= 100:
            print("Enter a valid name and marks between 0 and 100.")
            return
    except ValueError:
        print("Marks must be a number.")
        return
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow({"roll_number": roll, "name": name, "marks": marks})
    print("Student added successfully.")

def search_student():
    roll = input("Enter roll number to search: ").strip()
    for student in load_students():
        if student["roll_number"] == roll:
            print(f"Roll: {student['roll_number']} | Name: {student['name']} | Marks: {student['marks']}")
            return
    print("Student not found.")

def delete_student():
    roll = input("Enter roll number to delete: ").strip()
    students = load_students()
    updated_students = [student for student in students if student["roll_number"] != roll]
    if len(updated_students) == len(students):
        print("Student not found.")
        return
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(updated_students)
    print("Student deleted successfully.")

def display_students():
    students = load_students()
    if not students:
        print("No student records found.")
        return
    print("\nRoll Number | Name | Marks")
    print("-" * 32)
    for student in students:
        print(f"{student['roll_number']} | {student['name']} | {student['marks']}")

def main():
    ensure_file_exists()
    while True:
        print("\n--- STUDENT MANAGEMENT SYSTEM ---")
        print("1. Add student")
        print("2. Search student")
        print("3. Delete student")
        print("4. Display all students")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Student records are saved in students.csv. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")

if __name__ == "__main__":
    main()
