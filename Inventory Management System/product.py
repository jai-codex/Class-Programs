from datetime import datetime


class Product:

    next_product_id = 1001

    def __init__(self, name, category, price, stock):
        self.name = name
        self.category = category
        self.__price = int(price)
        self.__stock = int(stock)
        self.__product_id = Product.next_product_id
        Product.next_product_id += 1
        self.created_at = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    def get_product_id(self):
        return self.__product_id

    def get_stock(self):
        return self.__stock

    def set_stock(self, stock):
        self.__stock = stock

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        self.__price = new_price    

    def show_details(self):
        print("\n------ PRODUCT DETAILS ------")
        print("Name:", self.name)
        print("Category:", self.category)
        print("Product ID:", self.get_product_id())
        print("Price:", self.get_price())
        print("Stock Quantity:", self.get_stock())
        print("Product Added At:", self.created_at)
        print("-------------------------------")
    
    def load_data(self, book_id, stock, created_at):
        self._Product__book_id = int(book_id)
        self._Product__stock = int(stock)
        self.created_at = created_at

