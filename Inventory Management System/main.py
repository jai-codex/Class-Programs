from menu import show_menu
from product import Product
from inventory import add_stock, reduce_stock
from file_manager import save_products, load_products
from statistics import show_statistics

products = []

while True:

    show_menu()

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("\nEnter product name: ")
        category = input("Enter product category: ")
        price = int(input("Enter product price: "))
        stock = int(input("Enter product stock quantity: "))

        product = Product(name, category, price, stock)
        products.append(product)
        print("Producted added successfully!")
    elif choice == "2":
        if len(products) == 0:
            print("Empty!")
        else:
            for product in products:
                product.show_details()
    elif choice == "3":
        name = input("Enter product name to search: ")
        found = False
        for product in products:
            if product.name.lower() == name.lower():
                product.show_details()
                found = True
                break
        if not found:
            print("Product not found!")
    elif choice == "4":
        name = input("Enter product name to update: ")
        found = False
        for product in products:
            if product.name.lower() == name.lower():
                product.name = input("Enter product name: ")
                product.category = input("Enter product category: ")
                new_price = input("Enter product price: ")
                stock = int(input("Enter product stock quantity: "))
                product.set_stock(stock) 
                product.set_price(new_price)
                print("Product updated successfully!")
                found = True
                break
        if not found:
            print("Product not found!")
    elif choice == "5":
        name = input("Enter product name to delete: ")
        found = False
        for product in products:
            if product.name.lower() == name.lower():
                products.remove(product)
                print("Product deleted successfully!")
                found = True
                break
        if not found:
            print("Product not found!")
    elif choice == "6": 
        add_stock(products)  
    elif choice == "7":
        reduce_stock(products)
    elif choice == "8":
        show_statistics(products)
    elif choice == "9":
        save_products(products)
    elif choice == "10":
        products = load_products() 
    elif choice == "11":
        print("Thank you!")
        break                    
    else:
        print("Invalid input!")     