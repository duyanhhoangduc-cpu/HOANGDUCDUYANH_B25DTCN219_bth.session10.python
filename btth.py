cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n===== SHOPEE CART MANAGEMENT CLI =====")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        total_quantity = 0
        total_price = 0

        print("\n===== CHI TIẾT GIỎ HÀNG =====")
        print(f"{'Mã SP':<10}{'Tên sản phẩm':<30}{'SL':<10}{'Đơn giá':<15}{'Thành tiền'}")

        for item in cart_items:
            product_id = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]

            subtotal = quantity * price

            total_quantity += quantity
            total_price += subtotal

            print(
                f"{product_id:<10}"
                f"{product_name:<30}"
                f"{quantity:<10}"
                f"{price:<15,}"
                f"{subtotal:,}"
            )

        print("-" * 80)
        print("Tổng số lượng sản phẩm:", total_quantity)
        print("Tổng tiền:", format(total_price, ","), "VNĐ")

    elif choice == "2":
        try:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()

            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0:
                print("Số lượng hoặc đơn giá không hợp lệ!")
            else:
                found = False

                for item in cart_items:
                    if item[0] == product_id:
                        item[2] += quantity
                        found = True

                        print("Sản phẩm đã tồn tại, đã cộng dồn số lượng!")
                        break

                if found == False:
                    new_item = [product_id, product_name, quantity, price]
                    cart_items.append(new_item)

                    print("Đã thêm sản phẩm mới vào giỏ hàng!")

        except:
            print("Dữ liệu nhập không hợp lệ!")

    elif choice == "3":
        try:
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            new_quantity = int(input("Nhập số lượng mới: "))

            if new_quantity <= 0:
                print("Số lượng không hợp lệ!")
            else:
                found = False

                for item in cart_items:
                    if item[0] == product_id:
                        item[2] = new_quantity
                        found = True

                        print("Cập nhật số lượng thành công!")
                        break

                if found == False:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        except:
            print("Dữ liệu nhập không hợp lệ!")

    elif choice == "4":
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

        found = False

        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                found = True

                print("Đã xóa sản phẩm khỏi giỏ hàng!")
                break
        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


#Nếu không dùng while thì menu chỉ chạy 1 lần rồi kết thúc chương trình
#Nếu không kiểm tra số lượng hoặc đơn giá âm, dữ liệu giỏ hàng sẽ sai
#Nếu không kiểm tra mã sản phẩm tồn tại trước khi cập nhật hoặc xóa sẽ gây lỗi nghiệp vụ
#Nếu không dùng append() thì không thể thêm sản phẩm mới vào giỏ hàng
#Nếu không duyệt List bằng vòng lặp for sẽ không tìm được sản phẩm cần xử lý
#Nếu không cộng dồn số lượng khi mã đã tồn tại sẽ tạo ra nhiều dòng sản phẩm trùng nhau