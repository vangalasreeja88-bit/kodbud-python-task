contacts = []

def add_contact():
    print("\n--- Add New Contact ---")

    name = input("Enter Name: ").title()
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contact = {
        "Name": name,
        "Phone": phone,
        "Email": email
    }

    contacts.append(contact)
    print(f"\n✅ Contact '{name}' added successfully!")


def view_contacts():
    print("\n--- Contact List ---")

    if not contacts:
        print("📭 No contacts found.")
        return

    print("-" * 50)
    print(f"{'Name':<15}{'Phone':<15}{'Email'}")
    print("-" * 50)

    for contact in contacts:
        print(f"{contact['Name']:<15}{contact['Phone']:<15}{contact['Email']}")


def search_contact():
    print("\n--- Search Contact ---")

    search_name = input("Enter Name to Search: ").title()

    found = False

    for contact in contacts:
        if contact["Name"] == search_name:
            print("\n✅ Contact Found")
            print(f"Name  : {contact['Name']}")
            print(f"Phone : {contact['Phone']}")
            print(f"Email : {contact['Email']}")
            found = True
            break

    if not found:
        print("❌ Contact not found.")


def delete_contact():
    print("\n--- Delete Contact ---")

    delete_name = input("Enter Name to Delete: ").title()

    for contact in contacts:
        if contact["Name"] == delete_name:
            contacts.remove(contact)
            print(f"✅ Contact '{delete_name}' deleted successfully!")
            return

    print("❌ Contact not found.")


while True:
    print("\n" + "=" * 50)
    print("📒 CONTACT BOOK MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("\nEnter Your Choice (1-5): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("\n👋 Thank you for using Contact Book!")
        break

    else:
        print("❌ Invalid Choice! Please select between 1 and 5.")
