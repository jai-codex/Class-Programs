class Room:

    next_room_id = 101

    def __init__(self, room_type, price):
        self.room_type = room_type
        self.price = price
        self.status = "Available"
        self.__room_id = Room.next_room_id
        Room.next_room_id += 1
    
    def get_room_id(self):
        return self.__room_id

    def book_room(self):
        self.status = "Booked"

    def check_out(self):
        self.status = "Available"    

    def show_details(self):
        print("------ ROOM DETAILS ------")
        print("Room ID:", self.get_room_id())
        print("Room Type:", self.room_type)
        print("Price:", self.price)
        print("Status:", self.status)
        print("--------------------------")

    def load_data(self, room_id, status):
        self.__room_id = room_id
        self.status = status    
