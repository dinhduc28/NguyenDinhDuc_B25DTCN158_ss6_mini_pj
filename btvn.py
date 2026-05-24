laptop = 0
phone = 0
tablet = 0

while True:
    print("\n===== MENU =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        print("\n===== TỒN KHO =====")
        print("Laptop:", laptop)
        print("Phone:", phone)
        print("Tablet:", tablet)

        print("Laptop (" + str(laptop) + "):", "*" * laptop)
        print("Phone (" + str(phone) + "):", "*" * phone)
        print("Tablet (" + str(tablet) + "):", "*" * tablet)

    elif choice == "2":
        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        item = input("Chọn mặt hàng: ")

        while True:
            qty = int(input("Nhập số lượng: "))

            if qty < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if item == "1":
            laptop += qty
        elif item == "2":
            phone += qty
        elif item == "3":
            tablet += qty
        else:
            print("Mặt hàng không hợp lệ")

    elif choice == "3":
        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        item = input("Chọn mặt hàng: ")

        while True:
            qty = int(input("Nhập số lượng: "))

            if qty < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if item == "1":
            if qty > laptop:
                print("Không đủ hàng")
            else:
                laptop -= qty

        elif item == "2":
            if qty > phone:
                print("Không đủ hàng")
            else:
                phone -= qty

        elif item == "3":
            if qty > tablet:
                print("Không đủ hàng")
            else:
                tablet -= qty

        else:
            print("Mặt hàng không hợp lệ")

    elif choice == "4":
        print("\n===== CẢNH BÁO =====")

        if laptop < 10:
            print("[CẢNH BÁO] Laptop sắp hết (Chỉ còn", laptop, "sản phẩm)")

        if phone < 10:
            print("[CẢNH BÁO] Phone sắp hết (Chỉ còn", phone, "sản phẩm)")

        if tablet < 10:
            print("[CẢNH BÁO] Tablet sắp hết (Chỉ còn", tablet, "sản phẩm)")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")