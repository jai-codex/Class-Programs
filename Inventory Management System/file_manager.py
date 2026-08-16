from product import Product


def save_products(products):
    file = open("Products.txt", "w")
    for product in products:
        file.write(
            f"{product.name}:{product.category}:{product.get_price()}:{product.get_stock()}:{product.get_product_id()}:{product.created_at}\n"
        )
    file.close()
    print("Saved successfully!")


def load_products():
    products = []
    try:
        file = open("Products.txt", "r")
        for line in file:
            name, category, price, stock, product_id, created_at = line.strip().split(":")
            product = Product(name, category, int(price), int(stock))
            product.load_data(product_id, int(stock), created_at)
            products.append(product)
        file.close()
        print("Loaded successfully!")
    except FileNotFoundError:
        print("Products.txt not found!")

    return products
