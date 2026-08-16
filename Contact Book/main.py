from file_manager import save_data, load_data

def add_contact(contacts):

    name = input("Name: ")
    phone_no = int(input("Phone No: "))
    place = input("City: ")

    if name in contacts:
        print("Contact Already Exits!")
    else:
        contacts[name] = {
            "phone_no" : phone_no,
            "city" : place 
        }
        print("Contact Added Succesfully!")


def search_contact(contacts):

    name = input("Name: ")
    if name in contacts:
        print("Phone No:",contacts[name]["phone_no"])
        print("City:", contacts[name]["city"])
        print("Contact Found Successfully!")
    else:
        print("Contact Not Found!")  


def update_contact(contacts):

    name = input("Name: ")
    if name in contacts:
        contacts[name]["phone_no"] = int(input("Enter New Phone No: "))
        contacts[name]["city"] = input("Enter New Place: ")
        print("Contact Updated Successfully!")
    else:
        print("Contact Not Found!")       


def delete_contact(contacts):

    name = input("Enter Name: ")
    if name in contacts:
        contacts.pop(name)
        print("Contact Deleted Successfully!")
    else:
        print("Contact Not Found!")   


def show_contacts(contacts):

    if len(contacts) == 0:
        print("Contacts Not Found!")
    else:
        for name, detail in contacts.items():
            print("Name:", name)
            print("Phone:", detail["phone_no"])
            print("City:", detail["city"])


contacts = {}

while True:

    print("------ CONTACT BOOK ------")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contacts")
    print("5. Show All Contacts")
    print("6. Save Contacts")
    print("7. Load Contacts")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        search_contact(contacts) 
    elif choice == "3":
        update_contact(contacts)    
    elif choice == "4":
        delete_contact(contacts)       
    elif choice == "5":
        show_contacts(contacts)
    elif choice == "6":
        save_data(contacts)
    elif choice == "7":
        contacts = load_data()        
    elif choice == "8":
        print("Thank You!")
        break
    else:
        print("INVALID INPUT!")    
