"""
Command-Line Contact Book Application
Features: Add, View, and Search contacts
Data is stored in a text file
"""

import os

# File to store contacts
CONTACTS_FILE = "contacts.txt"

def load_contacts():
    """Load contacts from the text file"""
    contacts = []
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            for line in file:
                contact = line.strip().split(",")
                if len(contact) >= 4:
                    contacts.append({
                        "name": contact[0].strip(),
                        "phone": contact[1].strip(),
                        "email": contact[2].strip(),
                        "address": contact[3].strip()
                    })
    return contacts

def save_contacts(contacts):
    """Save contacts to the text file"""
    with open(CONTACTS_FILE, "w") as file:
        for contact in contacts:
            file.write(f"{contact['name']},{contact['phone']},{contact['email']},{contact['address']}\n")

def add_contact():
    """Add a new contact"""
    print("\n" + "="*50)
    print("ADD NEW CONTACT")
    print("="*50)
    
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    address = input("Enter Address: ").strip()
    
    if not name or not phone:
        print("\n❌ Error: Name and Phone Number are required!")
        return
    
    contacts = load_contacts()
    
    # Check if contact already exists
    for contact in contacts:
        if contact["phone"] == phone:
            print("\n❌ Error: Contact with this phone number already exists!")
            return
    
    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })
    
    save_contacts(contacts)
    print(f"\n✅ Success: Contact '{name}' added successfully!")

def view_all_contacts():
    """View all contacts"""
    print("\n" + "="*50)
    print("ALL CONTACTS")
    print("="*50)
    
    contacts = load_contacts()
    
    if not contacts:
        print("\n📭 No contacts found! Add some contacts first.")
        return
    
    print(f"\nTotal Contacts: {len(contacts)}\n")
    print("-" * 70)
    print(f"{'Name':<20} {'Phone':<15} {'Email':<25} {'Address':<20}")
    print("-" * 70)
    
    for contact in contacts:
        print(f"{contact['name']:<20} {contact['phone']:<15} {contact['email']:<25} {contact['address']:<20}")
    
    print("-" * 70)

def search_contact():
    """Search for a contact"""
    print("\n" + "="*50)
    print("SEARCH CONTACT")
    print("="*50)
    
    search_term = input("Enter name or phone number to search: ").strip().lower()
    
    if not search_term:
        print("\n❌ Error: Please enter a search term!")
        return
    
    contacts = load_contacts()
    results = []
    
    for contact in contacts:
        if (search_term in contact["name"].lower() or 
            search_term in contact["phone"] or 
            search_term in contact["email"].lower()):
            results.append(contact)
    
    if not results:
        print(f"\n😕 No contacts found matching '{search_term}'")
        return
    
    print(f"\nFound {len(results)} contact(s):\n")
    print("-" * 70)
    print(f"{'Name':<20} {'Phone':<15} {'Email':<25} {'Address':<20}")
    print("-" * 70)
    
    for contact in results:
        print(f"{contact['name']:<20} {contact['phone']:<15} {contact['email']:<25} {contact['address']:<20}")
    
    print("-" * 70)

def delete_contact():
    """Delete a contact"""
    print("\n" + "="*50)
    print("DELETE CONTACT")
    print("="*50)
    
    phone = input("Enter phone number of contact to delete: ").strip()
    
    if not phone:
        print("\n❌ Error: Please enter a phone number!")
        return
    
    contacts = load_contacts()
    initial_count = len(contacts)
    
    contacts = [c for c in contacts if c["phone"] != phone]
    
    if len(contacts) < initial_count:
        save_contacts(contacts)
        print(f"\n✅ Success: Contact with phone '{phone}' deleted successfully!")
    else:
        print(f"\n❌ Error: Contact with phone '{phone}' not found!")

def update_contact():
    """Update an existing contact"""
    print("\n" + "="*50)
    print("UPDATE CONTACT")
    print("="*50)
    
    phone = input("Enter phone number of contact to update: ").strip()
    
    if not phone:
        print("\n❌ Error: Please enter a phone number!")
        return
    
    contacts = load_contacts()
    found = False
    
    for contact in contacts:
        if contact["phone"] == phone:
            found = True
            print(f"\nCurrent Details:")
            print(f"  Name: {contact['name']}")
            print(f"  Phone: {contact['phone']}")
            print(f"  Email: {contact['email']}")
            print(f"  Address: {contact['address']}")
            
            print("\nEnter new details (press Enter to keep current value):")
            new_name = input(f"Name [{contact['name']}]: ").strip()
            new_phone = input(f"Phone [{contact['phone']}]: ").strip()
            new_email = input(f"Email [{contact['email']}]: ").strip()
            new_address = input(f"Address [{contact['address']}]: ").strip()
            
            contact["name"] = new_name if new_name else contact["name"]
            contact["phone"] = new_phone if new_phone else contact["phone"]
            contact["email"] = new_email if new_email else contact["email"]
            contact["address"] = new_address if new_address else contact["address"]
            
            save_contacts(contacts)
            print(f"\n✅ Success: Contact updated successfully!")
            break
    
    if not found:
        print(f"\n❌ Error: Contact with phone '{phone}' not found!")

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("   📒 CONTACT BOOK APPLICATION")
    print("="*50)
    print("  1. ➕  Add Contact")
    print("  2. 👀  View All Contacts")
    print("  3. 🔍  Search Contact")
    print("  4. ✏️  Update Contact")
    print("  5. 🗑️  Delete Contact")
    print("  6. 🚪  Exit")
    print("="*50)

def main():
    """Main function to run the contact book application"""
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_all_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("\n👋 Thank you for using Contact Book Application!")
            print("   Goodbye!")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 6.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
