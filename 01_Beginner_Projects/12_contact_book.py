
"""
CONTACT BOOK

A simple contact management system.
"""

contacts = {}


def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("Name and phone cannot be empty!")
        return

    if name in contacts:
        print("Contact already exists!")
    else:
        contacts[name] = phone
        print("Contact added successfully!")


def view_contacts():
    if not contacts:
        print("No contacts found!")
    else:
        print("\n--- CONTACT LIST ---")
        for name, phone in contacts.items():
            print(f"Name: {name} | Phone: {phone}")


def search_contact():
    name = input("Enter name to search: ").strip()

    if name in contacts:
        print("Name:", name)
        print("Phone:", contacts[name])
    else:
        print("Contact not found!")


def update_contact():
    name = input("Enter name to update: ").strip()

    if name in contacts:
        phone = input("Enter new phone number: ").strip()

        if not phone:
            print("Phone number cannot be empty!")
            return

        contacts[name] = phone
        print("Contact updated successfully!")
    else:
        print("Contact not found!")


def delete_contact():
    name = input("Enter name to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")


while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please try again.")
