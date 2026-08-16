def show_statistics(products):
    if not products:
        print("\nNo products available.")
        return

    total_products = len(products)
    total_stock = 0
    total_value = 0

    most_expensive = products[0]
    cheapest = products[0]
    out_of_stock = 0
    low_stock = 0

    for product in products:
        total_stock += product.get_stock()
        total_value += product.get_price() * product.get_stock()

        if product.get_price() > most_expensive.get_price():
            most_expensive = product

        if product.get_price() < cheapest.get_price():
            cheapest = product

        if product.get_stock() == 0:
            out_of_stock += 1

        if product.get_stock() < 5:
            low_stock += 1

    print("\n========== INVENTORY STATISTICS ==========")
    print(f"Total Products       : {total_products}")
    print(f"Total Stock          : {total_stock}")
    print(f"Total Inventory Value: ₹{total_value}")

    print(
        f"Most Expensive       : {most_expensive.name} "
        f"(₹{most_expensive.get_price()})"
    )

    print(
        f"Cheapest Product     : {cheapest.name} "
        f"(₹{cheapest.get_price()})"
    )

    print(f"Out of Stock Products: {out_of_stock}")
    print(f"Low Stock (<5)       : {low_stock}")
    print("==========================================")