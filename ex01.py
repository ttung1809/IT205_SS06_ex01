# ==============================
# HỆ THỐNG QUẢN LÝ KHO
# ==============================

# Phần I: Khởi tạo tồn kho ban đầu
laptop_stock = 0
phone_stock = 0
tablet_stock = 0


# Vòng lặp menu chính
while True:
    print("\n========== MENU QUẢN LÝ KHO ==========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = int(input("Nhập lựa chọn của bạn: "))

    # Chức năng 1: Xem báo cáo tồn kho
    if choice == 1:
        print("\n========== BÁO CÁO TỒN KHO ==========")

        print(f"Laptop ({laptop_stock}): ", end="")
        for i in range(laptop_stock):
            print("*", end="")
        print()

        print(f"Điện thoại ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end="")
        print()

        print(f"Máy tính bảng ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end="")
        print()

    # Chức năng 2: Nhập kho
    elif choice == 2:
        print("\n========== NHẬP KHO ==========")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = int(input("Chọn mặt hàng muốn nhập: "))

        # Validation số lượng nhập
        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                continue

            break

        if product_choice == 1:
            laptop_stock += quantity
            print("Nhập kho Laptop thành công!")

        elif product_choice == 2:
            phone_stock += quantity
            print("Nhập kho Phone thành công!")

        elif product_choice == 3:
            tablet_stock += quantity
            print("Nhập kho Tablet thành công!")

        else:
            print("Mặt hàng không hợp lệ!")

    # Chức năng 3: Xuất kho
    elif choice == 3:
        print("\n========== XUẤT KHO ==========")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = int(input("Chọn mặt hàng muốn xuất: "))

        # Validation số lượng xuất
        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                continue

            break

        if product_choice == 1:
            if quantity > laptop_stock:
                print("Không đủ hàng")
            else:
                laptop_stock -= quantity
                print("Xuất kho Laptop thành công!")

        elif product_choice == 2:
            if quantity > phone_stock:
                print("Không đủ hàng")
            else:
                phone_stock -= quantity
                print("Xuất kho Phone thành công!")

        elif product_choice == 3:
            if quantity > tablet_stock:
                print("Không đủ hàng")
            else:
                tablet_stock -= quantity
                print("Xuất kho Tablet thành công!")

        else:
            print("Mặt hàng không hợp lệ!")

    # Chức năng 4: Cảnh báo tồn kho thấp
    elif choice == 4:
        print("\n========== CẢNH BÁO TỒN KHO THẤP ==========")

        has_warning = False

        if laptop_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")
            has_warning = True

        if phone_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone_stock} sản phẩm)")
            has_warning = True

        if tablet_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet_stock} sản phẩm)")
            has_warning = True

        if not has_warning:
            print("Tất cả mặt hàng đều đang ở mức an toàn.")

    # Chức năng 5: Thoát chương trình
    elif choice == 5:
        print("Thoát chương trình.")
        break

    # Nhập sai menu
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")