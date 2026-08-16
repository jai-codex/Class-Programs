def add_stock(products):
    product_id = int(input("Enter Product ID: "))
    found = False
    for product in products:
        if product.get_product_id() == product_id:
            add_stock = int(input("Enter stocks: "))
            total_stock = add_stock + product.get_stock()
            product.set_stock(total_stock)
            print("Stock updated successfully!")
            found = True
            break
    if not found:
        print("Product not found!")

def reduce_stock(products):
    product_id = int(input("Enter Product ID: "))
    found = False
    for product in products:
        if product.get_product_id() == product_id:
            reduce_stock = int(input("Enter stocks: "))
            if product.get_stock() < reduce_stock:
                print("Low quatity!")
                found = True
                break
            else:
                total_stock = product.get_stock() - reduce_stock
                product.set_stock(total_stock)
                print("Stock updated successfully!")
                found = True
                break
    if not found:
        print("Product not found!")    
            
          


