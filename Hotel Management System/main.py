from menu import show_menu
from room import Room
from customer import Customer
from file_manager import save_data, load_data
from statistics import show_statistics
from operations import book_room, check_out

rooms = []
customers = []

while True:

    show_menu()

    choice = input("Enter Choice: ")

    if choice == "1":
        room_type = input("Enter Room Type (Single/Double): ")
        price = int(input("Price: "))

        room = Room(room_type, price)
        rooms.append(room)
        print("Room Added Successfully!")
    elif choice == "2":
        if len(rooms) == 0:
            print("Rooms NOT Available!")
        else:
            for room in rooms:
                room.show_details()
    elif choice == "3":
        name = input("Enter Name: ")
        phone_no = int(input("Enter Phone No: "))

        customer = Customer(name, phone_no)
        customers.append(customer)
        print("Customer Added Successfully!")
    elif choice == "4":
        if len(customers) == 0:
            print("Customers NOT Available!")
        else:
            for customer in customers:
                customer.show_details()
    elif choice == "5":
        book_room(rooms, customers)
    elif choice == "6":
        check_out(rooms, customers)        
    elif choice == "7":
        show_statistics(rooms, customers)
    elif choice == "8":
        save_data(rooms, customers)  
    elif choice == "9":
        rooms, customers = load_data()    
    elif choice == "10":
        print("Thank You!")
        break            
    else:
        print("INVALID INPUT!")                


