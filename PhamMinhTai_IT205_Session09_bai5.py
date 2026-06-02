order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n1. Hien thi")
    print("2. Gan tai xe")
    print("3. Cap nhat trang thai")
    print("4. Huy don")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        for i in range(len(order_list)):
            print(i + 1, ".", order_list[i], sep="")

    elif choice == "2":
        code = input("Nhap ma don: ").strip().upper()

        for i in range(len(order_list)):
            if code in order_list[i]:
                if "PENDING" in order_list[i]:
                    order_list[i] = code + " - ASSIGNED"
                    print("Gan tai xe thanh cong")
                else:
                    print("Chi co the gan tai xe cho don hang dang cho xu ly")
                break
        else:
            print("Khong tim thay ma don hang")

    elif choice == "3":
        code = input("Nhap ma don: ").strip().upper()

        for i in range(len(order_list)):
            if code in order_list[i]:

                if "ASSIGNED" in order_list[i]:
                    order_list[i] = code + " - DELIVERING"

                elif "DELIVERING" in order_list[i]:
                    order_list[i] = code + " - COMPLETED"

                elif "PENDING" in order_list[i]:
                    print("Don hang chua duoc gan tai xe")

                elif "COMPLETED" in order_list[i]:
                    print("Don hang da hoan tat")

                elif "CANCELLED" in order_list[i]:
                    print("Don hang da bi huy")

                break
        else:
            print("Khong tim thay ma don hang")

    elif choice == "4":
        code = input("Nhap ma don: ").strip().upper()

        for i in range(len(order_list)):
            if code in order_list[i]:

                if "PENDING" in order_list[i] or "ASSIGNED" in order_list[i]:
                    order_list[i] = code + " - CANCELLED"
                    print("Huy don thanh cong")

                elif "DELIVERING" in order_list[i]:
                    print("Don hang dang duoc giao, khong the huy")

                elif "COMPLETED" in order_list[i]:
                    print("Don hang da hoan tat, khong the huy")

                else:
                    print("Don hang da duoc huy truoc do")

                break
        else:
            print("Khong tim thay ma don hang")

    elif choice == "5":
        print("Thoat chuong trinh")
        break

    else:
        print("Lua chon khong hop le")