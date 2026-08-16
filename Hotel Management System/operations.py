def book_room(rooms, customers):
    customer_id = input("Enter Customer ID: ")
    room_id = input("Enter Room ID: ")
    customer_found = None
    room_found = None
    for customer in customers:
        if customer.get_customer_id() == customer_id:
            customer_found = customer
            break
    if customer_found is None:
        print("Customer NOT found!")
        return
    
    for room in rooms:
        if room.get_room_id() == room_id:
            room_found = room
            break
    if room_found is None:
        print("Room NOT Found!")
        return
    
    if room_found.status == "Available":
         room_found.status = "Booked"
         customer_found.room_id = room_found.get_room_id()
         print("Room Booked Sucessfully!")
    else:
        print("Room Already Booked!")

def check_out(rooms, customers):
    customer_id = input("Enter Customer ID: ")
    room_id = input("Enter Room ID: ")
    customer_found = None
    room_found = None
    for customer in customers:
        if customer.get_customer_id() == customer_id:
            customer_found = customer
            break
    if customer_found is None:
        print("Customer NOT found!")
        return
    
    for room in rooms:
        if room.get_room_id() == room_id:
            room_found = room
            break
    if room_found is None:
        print("Room NOT Found!")
        return
    
    if room_found.status == "Booked":
         room_found.status = "Available"
         customer_found.room_id = None
         print("Check Out Successfully!")
    else:
        print("Room Already Available!")
    
