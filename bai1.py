cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000],
]

running = True

while running:
    select = input("""
===== HỆ THỐNG QUẢN LÝ GIỎ HÀNG SHOPEE =====
1. Xem chi tiết giỏ hàng và tổng tiền
2. Thêm sản phẩm mới hoặc tăng số lượng
3. Cập nhật số lượng sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
Nhập lựa chọn của bạn (1-5): """)

    match select:
        case "1":
            tong_so_luong = 0
            tong_tien = 0
            print("\nMÃ SP | TÊN SẢN PHẨM | SỐ LƯỢNG | ĐƠN GIÁ | THÀNH TIỀN")
            print("-" * 80)

            for item in cart_items:
                thanh_tien = item[2] * item[3]
                tong_so_luong += item[2]
                tong_tien += thanh_tien
                print(f"{item[0]} | {item[1]} | {item[2]} | {item[3]} | {thanh_tien}")
            print("-" * 80)
            print(f"Tổng số lượng sản phẩm: {tong_so_luong}")
            print(f"Tổng tiền giỏ hàng: {tong_tien}")

        case "2":
            product_id = input("Nhập mã sản phẩm: ").strip()
            product_name = input("Nhập tên sản phẩm: ").strip()
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0:
                print("Số lượng hoặc đơn giá không hợp lệ")

            else:
                is_found = False

                for item in cart_items:
                    if item[0] == product_id:
                        item[2] += quantity
                        is_found = True
                        print("Đã cộng dồn số lượng sản phẩm")

                if not is_found:
                    cart_items.append([product_id, product_name, quantity, price])
                    print("Đã thêm sản phẩm mới")

        case "3":
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
            new_quantity = int(input("Nhập số lượng mới: "))

            if new_quantity <= 0:
                print("Số lượng không hợp lệ")

            else:
                is_found = False

                for item in cart_items:
                    if item[0] == product_id:
                        item[2] = new_quantity
                        is_found = True
                        print("Đã cập nhật số lượng sản phẩm")

                if not is_found:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip()
            is_found = False

            for item in cart_items:
                if item[0] == product_id:
                    cart_items.remove(item)
                    is_found = True
                    print("Đã xóa sản phẩm khỏi giỏ hàng")

            if not is_found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "5":
            print("Thoát chương trình")
            running = False

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5")