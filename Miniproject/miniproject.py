laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:
    print("\n=== HỆ THỐNG QUẢN LÝ KHO HÀNG CÔNG NGHỆ ===")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    choice = int(input("Vui lòng nhập lựa chọn của bạn (1-5): "))
    
    if choice == 1:
        print("\n--- BÁO CÁO TỒN KHO CHI TIẾT ---")
        
        print(f"Laptop ({laptop_stock}): ", end="")
        for _ in range(laptop_stock):
            print("*", end="")
        print()
        
        print(f"Phone ({phone_stock}): ", end="")
        for _ in range(phone_stock):
            print("*", end="")
        print()
        
        print(f"Tablet ({tablet_stock}): ", end="")
        for _ in range(tablet_stock):
            print("*", end="")
        print()

    elif choice == 2:
        print("\n--- NHẬP KHO HÀNG HÓA ---")
        item_type = int(input("Chọn mặt hàng muốn nhập (1-Laptop, 2-Phone, 3-Tablet): "))
        
        if item_type in [1, 2, 3]:
            while True:
                amount = int(input("Nhập số lượng cần thêm: "))
                if amount >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                
            if item_type == 1:
                laptop_stock += amount
            elif item_type == 2:
                phone_stock += amount
            elif item_type == 3:
                tablet_stock += amount
            print("=> Cập nhật dữ liệu nhập kho thành công!")
        else:
            print("Mặt hàng lựa chọn không tồn tại!")

    elif choice == 3:
        print("\n--- XUẤT KHO HÀNG HÓA ---")
        item_type = int(input("Chọn mặt hàng muốn xuất (1-Laptop, 2-Phone, 3-Tablet): "))
        
        if item_type in [1, 2, 3]:
            while True:
                amount = int(input("Nhập số lượng cần xuất: "))
                if amount >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                
            if item_type == 1:
                if amount > laptop_stock:
                    print("Không đủ hàng! Hủy bỏ giao dịch xuất kho.")
                else:
                    laptop_stock -= amount
                    print("=> Xuất kho thành công!")
            elif item_type == 2:
                if amount > phone_stock:
                    print("Không đủ hàng! Hủy bỏ giao dịch xuất kho.")
                else:
                    phone_stock -= amount
                    print("=> Xuất kho thành công!")
            elif item_type == 3:
                if amount > tablet_stock:
                    print("Không đủ hàng! Hủy bỏ giao dịch xuất kho.")
                else:
                    tablet_stock -= amount
                    print("=> Xuất kho thành công!")
        else:
            print("Mặt hàng lựa chọn không tồn tại!")

    elif choice == 4:
        print("\n--- HỆ THỐNG KIỂM TRA HÀNG TỒN THẤP (<10) ---")
        has_warning = False
        
        if laptop_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm).")
            has_warning = True
        if phone_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone_stock} sản phẩm).")
            has_warning = True
        if tablet_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet_stock} sản phẩm).")
            has_warning = True
            
        if not has_warning:
            print("Không có mặt hàng nào ở mức cảnh báo nguy hiểm.")

    elif choice == 5:
        print("Thoát chương trình quản lý kho.")
        break
        
    else:
        print("Lựa chọn sai danh mục chức năng. Vui lòng nhập lại số từ 1 đến 5!")