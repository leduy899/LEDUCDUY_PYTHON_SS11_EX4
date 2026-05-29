product_list = [
    {
        "product_id": "SP001",
        "product_name": "Men's polo shirt",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Men's khaki pants",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Women's office dress",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== YODY STORE OPERATION SYSTEM =====")
    print("1. Display product list and inventory warning")
    print("2. Sell product")
    print("3. Restock product")
    print("4. View revenue report")
    print("5. Exit program")
    
    choice = input("Enter your choice: ").strip()
    
    if choice == '1':
        if not product_list:
            print("Product list is currently empty.")
        else:
            print("Current product list:")
            for i, p in enumerate(product_list, 1):
                if p["quantity"] == 0:
                    status = "Out of stock"
                elif p["quantity"] <= 5:
                    status = "Running low"
                else:
                    status = "In stock"
                
                print(f"{i}. ID: {p['product_id']} | Name: {p['product_name']} | Price: {p['price']} | Stock: {p['quantity']} | Sold: {p['sold']} | Status: {status}")

    elif choice == '2':
        prod_id = input("Enter product ID to buy: ").strip().upper()
        
        product = None
        for p in product_list:
            if p["product_id"] == prod_id:
                product = p
                break
                
        if not product:
            print("Product not found.")
            continue

        qty_str = input("Enter quantity to buy: ")
        if not qty_str.isdigit() or int(qty_str) <= 0:
            print("Invalid quantity.")
            continue
        
        qty = int(qty_str)
        if qty > product["quantity"]:
            print("Insufficient stock.")
            continue
        
        product["quantity"] -= qty
        product["sold"] += qty
        total_price = qty * product["price"]
        print(f"Sale successful. Total amount to pay: {total_price}")

    elif choice == '3':
        prod_id = input("Enter product ID to restock: ").strip().upper()
        
        product = None
        for p in product_list:
            if p["product_id"] == prod_id:
                product = p
                break
                
        if not product:
            print("Product not found.")
            continue

        qty_str = input("Enter quantity to restock: ")
        if not qty_str.isdigit() or int(qty_str) <= 0:
            print("Invalid quantity.")
            continue
        
        qty = int(qty_str)
        product["quantity"] += qty
        print("Restock successful.")

    elif choice == '4':
        total_revenue = 0
        best_seller = None
        max_sold = 0
        has_sales = False

        print("===== YODY STORE REVENUE REPORT =====")
        for i, p in enumerate(product_list, 1):
            revenue = p["price"] * p["sold"]
            if p["sold"] > 0:
                has_sales = True
            total_revenue += revenue
            print(f"{i}. {p['product_name']} | Sold: {p['sold']} | Revenue: {revenue}")
            
            if p["sold"] > max_sold:
                max_sold = p["sold"]
                best_seller = p["product_name"]

        if not has_sales:
            print("No revenue yet.")
        else:
            print(f"\nTotal revenue: {total_revenue}")
            if best_seller:
                print(f"Best-selling product: {best_seller}")

    elif choice == '5':
        print("Exiting program.")
        break
        
    else:
        print("Invalid choice, please try again!")
