product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")

                for index, product in enumerate(product_list, start=1):
                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(
                        f"{index}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Đổi trả: {product['returned']} | "
                        f"Giảm giá: {product['discount']}% | "
                        f"Trạng thái: {status}"
                    )

        case "2":
            product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

            product = None

            for item in product_list:
                if item["product_id"] == product_id:
                    product = item
                    break

            if product is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue

            buy_quantity = input("Nhập số lượng khách mua: ")

            if not buy_quantity.isdigit() or int(buy_quantity) <= 0:
                print("Số lượng mua không hợp lệ")
                continue

            buy_quantity = int(buy_quantity)

            if buy_quantity > product["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue

            final_price = product["price"] * (100 - product["discount"]) / 100
            total_amount = int(final_price * buy_quantity)

            product["quantity"] -= buy_quantity
            product["sold"] += buy_quantity

            print("Bán sản phẩm thành công")
            print("Tổng tiền khách cần thanh toán:", total_amount)

        case "3":
            product_id = input( "Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()

            product = None

            for item in product_list:
                if item["product_id"] == product_id:
                    product = item
                    break

            if product is None:
                print("Không tìm thấy sản phẩm cần đổi trả")
                continue

            return_quantity = input( "Nhập số lượng đổi/trả: ")

            if not return_quantity.isdigit() or int(return_quantity) <= 0:
                print("Số lượng đổi/trả không hợp lệ")
                continue

            return_quantity = int(return_quantity)

            if return_quantity > product["sold"]:
                print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                continue

            final_price = product["price"] * (100 - product["discount"]) / 100
            refund_amount = int(final_price * return_quantity)

            product["sold"] -= return_quantity
            product["quantity"] += return_quantity
            product["returned"] += return_quantity

            print("Đổi trả sản phẩm thành công")
            print("Số tiền hoàn lại:", refund_amount)

        case "4":
            product_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()

            product = None

            for item in product_list:
                if item["product_id"] == product_id:
                    product = item
                    break

            if product is None:
                print("Không tìm thấy sản phẩm")
                continue

            discount = input("Nhập phần trăm giảm giá: ")

            if not discount.isdigit():
                print("Phần trăm giảm giá không hợp lệ")
                continue

            discount = int(discount)

            if discount < 0 or discount > 70:
                print("Phần trăm giảm giá không hợp lệ")
                continue

            product["discount"] = discount

            print("Áp dụng giảm giá thành công")

        case "5":
            product_id = input( "Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

            product = None

            for item in product_list:
                if item["product_id"] == product_id:
                    product = item
                    break

            if product is None:
                print("Không tìm thấy sản phẩm cần nhập kho")
                continue

            import_quantity = input( "Nhập số lượng nhập thêm: ")

            if not import_quantity.isdigit() or int(import_quantity) <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue

            product["quantity"] += int(import_quantity)

            print("Nhập kho thành công")

        case "6":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")