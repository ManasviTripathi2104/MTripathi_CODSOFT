def display_menu():
    print("\n==============================")
    print("        CONTACT BOOK          ")
    print("==============================")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("==============================")

def contact_book():
    # Dictionary to store contacts. Schema: {phone: {name, email, address}}
    # Phone is used as a unique key since multiple people can share a name.
    contacts = {}

    while True:
        display_menu()
        choice = input("Choose an option (1-6): ").strip()

        # 1. ADD CONTACT
        if choice == '1':
            print("\n--- Add New Contact ---")
            name = input("Enter Name: ").strip()
            phone = input("Enter Phone Number: ").strip()
            email = input("Enter Email: ").strip()
            address = input("Enter Address: ").strip()

            if not name or not phone:
                print("❌ Error: Name and Phone Number are required!")
            elif phone in contacts:
                print("❌ Error: A contact with this phone number already exists.")
            else:
                contacts[phone] = {
                    "name": name,
                    "email": email,
                    "address": address
                }
                print(f"🎉 Contact for '{name}' added successfully!")

        # 2. VIEW CONTACT LIST
        elif choice == '2':
            print("\n--- Contact List ---")
            if not contacts:
                print("Your contact book is empty.")
            else:
                # Displays name and phone number as requested
                for index, (phone, details) in enumerate(contacts.items(), start=1):
                    print(f"{index}. Name: {details['name']} | Phone: {phone}")

        # 3. SEARCH CONTACT
        elif choice == '3':
            print("\n--- Search Contact ---")
            query = input("Enter Name or Phone Number to search: ").strip().lower()
            found = False

            for phone, details in contacts.items():
                if query in details['name'].lower() or query in phone:
                    print(f"\n✅ Contact Found:")
                    print(f"👤 Name: {details['name']}")
                    print(f"📞 Phone: {phone}")
                    print(f"📧 Email: {details['email']}")
                    print(f"🏠 Address: {details['address']}")
                    found = True
            
            if not found:
                print("❌ No matching contacts found.")

        # 4. UPDATE CONTACT
        elif choice == '4':
            print("\n--- Update Contact ---")
            phone = input("Enter the Phone Number of the contact to update: ").strip()

            if phone in contacts:
                print(f"\nUpdating details for {contacts[phone]['name']}. Leave blank to keep current value.")
                
                new_name = input(f"New Name [{contacts[phone]['name']}]: ").strip()
                new_email = input(f"New Email [{contacts[phone]['email']}]: ").strip()
                new_address = input(f"New Address [{contacts[phone]['address']}]: ").strip()

                if new_name:
                    contacts[phone]['name'] = new_name
                if new_email:
                    contacts[phone]['email'] = new_email
                if new_address:
                    contacts[phone]['address'] = new_address
                
                print("🎉 Contact updated successfully!")
            else:
                print("❌ Error: Phone number not found.")

        # 5. DELETE CONTACT
        elif choice == '5':
            print("\n--- Delete Contact ---")
            phone = input("Enter the Phone Number of the contact to delete: ").strip()

            if phone in contacts:
                deleted_name = contacts.pop(phone)['name']
                print(f"🗑️ Contact for '{deleted_name}' has been deleted.")
            else:
                print("❌ Error: Phone number not found.")

        # 6. EXIT
        elif choice == '6':
            print("\nExiting Contact Book. Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please select an option between 1 and 6.")

if __name__ == "__main__":
    contact_book()