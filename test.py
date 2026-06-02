parking_vehicle = [
         {
         	"id": 1, 
         	"type": "Xe máy",
         	"owner": "Anh",
         },
]
id = 1
while True:
    print("\n" + "="*40)
    print("     QUẢN LÝ BÃI XE - SMART PARKING   ")
    print("="*40)
    print(" 1. Thêm xe mới vào bãi")
    print(" 2. Hiển thị danh sách xe trong bãi")
    print(" 3. Tìm kiếm xe theo mã (id)")
    print(" 4. Xoá xe khỏi bãi (khi xe ra)")
    print(" 5. Thoát chương trình")
    print("="*40)
    choice = input("Lựa chọn của bạn (1-5): ")
    
    match choice:
        case "1":
            while True:
                vehicle_type = input("Nhập loại phương tiện: ").strip()
                vehicle_owner = input("Nhập tên chủ sở hữu: ").strip()
                if vehicle_type == "" or vehicle_owner == "":
                    print("\nLoại xe và Chủ xe không được để trống!")
                    continue
                else:
                    id += 1
                    parking_vehicle.append([id, vehicle_type, vehicle_owner])
                    print("=> Thêm xe vào bãi thành công")
                    break
        case "2":
            if len(parking_vehicle) == 0:
                print("\nBãi xe hiện đang trống!")
            else:
                print(f"\n{"ID":<5} | {"Loại xe":<20} | {"Chủ xe":<20}")
                print("-"*40)
                for vehicle in parking_vehicle:
                    print(f"{vehicle["id"]:<5} | {vehicle["type"]:<20} | {vehicle["owner"]:<20}")
        case "3":
            found = False
            try:
              while True:
                vehicle_id = int(input("\nNhập id phương tiện cần tìm: "))
                if vehicle_id <= 0:
                    print("\nID phải bắt đầu từ số 1!")
                    continue
                else:
                    break
            except ValueError:
                print("\nID không hợp lệ! Vui lòng nhập số nguyên!")
            for vehicle in parking_vehicle:
                if vehicle_id == vehicle["id"]:
                    print("-"*15 + " Thông tin của phương tiện " + "-"*15)
                    print(f"{vehicle["id"]:<5} | {vehicle["type"]:<15} | {vehicle["owner"]:<15}")
                    found = True
                    break
            if not found:
                print("\nKhông tìm thấy xe có ID trên!")
        case "4":
            found = False
            try:
              while True:
                remove_id = int(input("\nNhập id phương tiện cần xoá: "))
                if vehicle_id <= 0:
                    print("\nID phải bắt đầu từ số 1!")
                    continue
                else:
                    break
            except ValueError:
                print("\nID không hợp lệ! Vui lòng nhập số nguyên!")
            for vehicle in parking_vehicle:
                if remove_id == vehicle["id"]:
                    parking_vehicle.remove(vehicle)
                    print("=> Đã xóa xe có ID thành công!")
                    found = True
                    break
            if not found:
                print("\nKhông tìm thấy xe để xóa!")
        case "5":
            print("\n=> Thoát chương trình <=")
            break
        case _:
            print("\nLựa chọn không hợp lệ")
            continue