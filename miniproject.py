qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print('=== QUẢN LÝ KHO HÀNG ===\n'
        '1. Xem báo cáo tồn kho hiện tại.\n'
        '2. Thực hiện Nhập kho.\n'
        '3. Thực hiện Xuất kho.\n'
        '4. Cảnh báo hàng tồn kho thấp.\n'
        '5. Thoát chương trình.\n')
    
    choice = int(input("Mời bạn nhập lựa chọn: "))

    if choice == 5:
        print("Thoát chương trình!")
        break

    if choice == 1:

        star_laptop = "*"*qty_laptop
        star_phone = "*"*qty_phone
        star_tablet = "*"*qty_tablet

        print(f"Laptop ({qty_laptop}): {"*" * qty_laptop}")
        print(f"Phone ({qty_phone}): {"*" * qty_phone}")
        print(f"Tablet ({qty_tablet}): {"*" * qty_tablet}")

    elif choice == 2:
        while True:
            print("== LỰA CHỌN NHẬP HÀNG ==\n"
                "1. Laptop\n"
                "2. Phone\n"
                "3. Tablet\n"
            )
            input_choice = int(input("Bạn muốn nhập hàng nào: "))
            if input_choice in range(1, 4):
                break
            else:
                print("Lựa chọn nhập hàng không hợp lệ. Nhập lại!")
                continue

        while True:
            input_qty = int(input("Nhập số lượng thêm vào: "))
            if input_qty < 0:
                print("Số lượng nhập hàng không hợp lệ. Vui lòng nhập lại!")
                continue
            else:
                break
        
        match input_choice:
            case 1:
                qty_laptop += input_qty
            case 2:
                qty_phone += input_qty
            case 3:
                qty_tablet += input_qty
        print("Đã nhập hàng thành công!")
            
    elif choice == 3:
        while True:
            print("== LỰA CHỌN XUẤT HÀNG ==\n"
                "1. Laptop\n"
                "2. Phone\n"
                "3. Tablet\n"
            )
            output_choice = int(input("Bạn muốn xuất hàng nào: "))
            if output_choice in range(1, 4):
                break
            else:
                print("Lựa chọn xuất hàng không hợp lệ. Nhập lại!")
                continue
        while True:
            output_qty = int(input("Nhập số lượng xuất ra: "))
            if output_qty < 0:
                print("Số lượng xuất hàng không hợp lệ. Vui lòng nhập lại!")
                continue
            else:
                break
        isOut = False
        match output_choice:
            case 1:
                if output_qty > qty_laptop:
                    print("Số lượng mặt hàng Laptop không đủ để xuất ra!")
                else:
                    qty_laptop -= output_qty
                    isOut = True
            case 2:
                if output_qty > qty_phone:
                    print("Số lượng mặt hàng Phone không đủ để xuất ra!")
                else:
                    qty_phone -= output_qty
                    isOut = True
            case 3:
                if output_qty > qty_tablet:
                    print("Số lượng mặt hàng Tablet không đủ để xuất ra!")
                else:
                    qty_tablet -= output_qty
                    isOut = True
            case _:
                print("Lựa chọn xuất hàng không hợp lệ!")
        if isOut:
            print("Đã xuất hàng thành công!")
    elif choice == 4:
        if qty_laptop < 10:
            print(f"Mặt hàng Laptop sắp hết. Chỉ còn {qty_laptop} sản phẩm")
        if qty_phone < 10:
            print(f"Mặt hàng Phone sắp hết. Chỉ còn {qty_phone} sản phẩm")
        if qty_tablet < 10:
            print(f"Mặt hàng Tablet sắp hết. Chỉ còn {qty_tablet} sản phẩm")
        if qty_laptop >= 10 and qty_phone >= 10 and qty_tablet >= 10:
            print("Không có mặt hàng nào sắp hết!")

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")