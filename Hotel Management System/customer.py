class Customer:

    next_customer_id = 1001

    def __init__(self, name, phone_no):
        self.name = name
        self.phone_no = phone_no
        self.room_id = None
        self.__customer_id = Customer.next_customer_id
        Customer.next_customer_id += 1
    
    def get_customer_id(self):
        return self.__customer_id

    def book_room(self, room_id):
        self.room_id = room_id

    def check_out(self):
        self.room_id = None        

    def show_details(self):
        print("------ CUSTOMER DETAILS ------")
        print("Customer ID:", self.get_customer_id())
        print("Name:", self.name)    
        print("Phone:", self.phone_no)
        print("Room ID:", self.room_id)
        print("------------------------------")

    def load_data(self, customer_id, room_id):
          self.__customer_id = customer_id   
          self.room_id = room_id
      