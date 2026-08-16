def show_statistics(rooms, customers):

    print("------ HOTEL STATISTICS ------")
    print("Total Rooms:", len(rooms))
    print("Total Customers:", len(customers))
    available = 0
    booked = 0
    for room in rooms:
        if room.status == "Available":
            available += 1
        else:
            booked += 1
    print("Available Rooms:", available)
    print("Booked Rooms:", booked)
    print("------------------------------")            