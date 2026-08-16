from room import Room
from customer import Customer

def save_data(rooms, customers):

    with open("Rooms.txt", "w") as file:
        for room in rooms:
            file.write(f"{room.get_room_id()}:{room.room_type}:{room.price}:{room.status}\n")
    print("Rooms Saved Successfully!")

    with open("Customers.txt", "w") as file:
        for customer in customers:
            file.write(f"{customer.get_customer_id()}:{customer.name}:{customer.phone_no}:{customer.room_id}\n") 
    print("Customers Saved Successfully!")        

def load_data():
    rooms = []

    try:
        with open("Rooms.txt", "r") as file:
            for line in file:
                room_id, room_type, price, status = line.strip().split(":")  
                room = Room(room_type, price)
                room.load_data(room_id, status) 
                rooms.append(room)
        print("Rooms Loaded Successfully!")        
    except FileNotFoundError:
        print("Rooms.txt NOT Found!")
    
    customers = []

    try:
        with open("Customers.txt", "r") as file:
            for line in file:
                customer_id, name, phone_no, room_id = line.strip().split(":")
                customer = Customer(name, phone_no)
                customer.load_data(customer_id, room_id)
                customers.append(customer)
        print("Customers Loaded Succeffully!")
    except FileNotFoundError:
        print("Customers.txt NOT Found!")                
    
    return rooms, customers
