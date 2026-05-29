product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ").strip()
    
    if choice == '1':
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i, p in enumerate(product_list, 1):
                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")

    elif choice == '2':
        prod_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        
        product = None
        for p in product_list:
            if p["product_id"] == prod_id:
                product = p
                break
                
        if not product:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue

        qty_str = input("Nhập số lượng khách mua: ")
        if not qty_str.isdigit() or int(qty_str) <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
        
        qty = int(qty_str)
        if qty > product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue
        
        product["quantity"] -= qty
        product["sold"] += qty
        total_price = qty * product["price"]
        print(f"Thanh toán thành công. Tổng tiền khách cần thanh toán: {total_price}")

    elif choice == '3':
        prod_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        product = None
        for p in product_list:
            if p["product_id"] == prod_id:
                product = p
                break
                
        if not product:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue

        qty_str = input("Nhập số lượng nhập thêm: ")
        if not qty_str.isdigit() or int(qty_str) <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
        
        qty = int(qty_str)
        product["quantity"] += qty
        print("Nhập kho thành công.")

    elif choice == '4':
        total_revenue = 0
        best_seller = None
        max_sold = 0
        has_sales = False

        print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
        for i, p in enumerate(product_list, 1):
            revenue = p["price"] * p["sold"]
            if p["sold"] > 0:
                has_sales = True
            total_revenue += revenue
            print(f"{i}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue}")
            
            if p["sold"] > max_sold:
                max_sold = p["sold"]
                best_seller = p["product_name"]

        if not has_sales:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {total_revenue}")
            if best_seller:
                print(f"Sản phẩm bán chạy nhất: {best_seller}")

    elif choice == '5':
        print("Thoát chương trình.")
        break
        
    else:
        print("\"Lựa chọn không hợp lệ\", vui lòng nhập lại!")
