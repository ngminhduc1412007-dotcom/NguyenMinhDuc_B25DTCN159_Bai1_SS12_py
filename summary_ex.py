cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print('''
================================================
        SHOPEE CART MANAGEMENT SYSTEM
================================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
=================================================       
          ''')
    choice = input("Mời bạn chọn chức năng (1-5): ")
    if not choice.isdigit():
        print("Lỗi: Mời bạn nhập số nguyên từ 1-5!")
        continue
    choice = int(choice)
    match choice:
        case 1:
            print("--- CHI TIET GIO HANG ---")
            total_amount = 0
            total_num = 0
            if len(cart_items) == 0:
                print("Loi: Khong co thong tin san pham!")
            else:
                print(f"{'STT':<3}| {'Ma SP':<7}| {'Ten San Pham':<20}| {'SL':<3}| {'Don Gia':<12}| {'Thanh tien'}")
                print("-"*70)
                for i, item in enumerate(cart_items):
                    total_price = item['number'] * item['price']
                    total_num += item['number']
                    total_amount += total_price
                    print(f"{i+1:<3}| {item['id']:<7}| {item['name']:<20}| {item['number']:<3}| {item['price']:<10}đ | {total_price}đ")
                print("-"*70)
                print(f"=> Tong so luong san pham trong gio: {total_num}")
                print(f"=> TONG TIEN THANH TOAN: {total_amount}đ")
        
        case 2:
            print("Vui long nhap thong tin san pham moi:")
            new_id = input("- Nhập mã sản phẩm: ").strip().upper()
            new_name = input("- Nhập tên sản phẩm: ").strip()
            new_number = input("- Nhập so luong: ").strip()
            new_price = input("- Nhập don gia: ").strip()
            
            is_exists = False
            for item in cart_items:
                if item['id'] == int(new_id):
                    item['number'] += new_number
                    is_exists = True
                    print("Da cong don so luong san pham!")
                    break
                
            if (not new_number.isdigit()) or (not new_price.isdigit()) or int(new_number) <= 0 or int(new_price) <= 0:
                print('So luong/gia nhap vao khong hop le!')
                continue
            
            if is_exists == False:
                new_item = {
                    "id": new_id,
                    "name": new_name,
                    "number": int(new_number),
                    "price": int(new_price)
                }
                    
                cart_items.append(new_item)
                print("Them san pham moi thanh cong!")
                
        case 3:
            update_id = input("Nhap ma san pham can cap nhat: ").strip().upper()
            found = False
            for item in cart_items:
                if item['id'] == update_id:
                    found = True
                    update_number = input("Nhap so luong san pham moi: ")
                    if (not update_number.isdigit()) or int(update_number) <= 0:
                        print("So luong nhap vao khong hop le!")
                    else:
                        item['number'] = int(update_number)
                        print("Da cap nhat so luong san pham thanh cong!")
                    break
            if not found:
                print("Khong tim thay san pham!")
                
        case 4:
            del_id = input("Nhap ma san pham can xoa: ").strip().upper()
            found = False
            for item in cart_items:
                if item['id'] == del_id:
                    found = True
                    break
            if found:
                cart_items.remove(item)
                print('Xoa thanh cong san pham!')
            else:
                print('Khong tim thay san pham!') 
                
        case 5:
            print("Thoat chuong trinh...")
            break
        
        case _:
            print("Lua chon khong hop le, vui long chon lai!")