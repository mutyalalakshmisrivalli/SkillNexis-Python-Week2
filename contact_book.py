# Week 2 Assignment 1: Contact Book using Dictionary

contacts = {}

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. Display all contacts")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        name = input("Enter name: ").strip()
        phone = input("Enter phone number: ").strip()
        if name and phone:
            contacts[name] = phone
            print("Contact added successfully.")
        else:
            print("Name and phone number cannot be empty.")

    elif choice == "2":
        name = input("Enter name to search: ").strip()
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print("Contact not found.")

    elif choice == "3":
        name = input("Enter name to update: ").strip()
        if name in contacts:
            contacts[name] = input("Enter new phone number: ").strip()
            print("Contact updated successfully.")
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter name to delete: ").strip()
        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    elif choice == "5":
        if contacts:
            for name, phone in contacts.items():
                print(f"{name}: {phone}")
        else:
            print("Contact book is empty.")

    elif choice == "6":
        print("Thank you for using the Contact Book.")
        break
    else:
        print("Invalid choice. Please select 1 to 6.")
