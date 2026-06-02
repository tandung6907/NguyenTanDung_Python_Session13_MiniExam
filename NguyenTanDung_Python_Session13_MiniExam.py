smart_parking = []

while True:
    print("=" * 50)
    print("\n       QUẢN LÝ BÃI XE - SMART PARKING      \n")
    print("=" * 50)
    print("\n1. Thêm mới vào bãi xe")
    print("\n2. Hiển thị danh sách xe trong bãi")
    print("\n3. Tìm kiếm xe theo mã (id)")
    print("\n4. Xóa xe khỏi bãi (khi xe đi ra)")
    print("\n5. Thoát chương trình\n")
    print("=" * 50)

    try:
        choice = int(input("\nNhập vào lựa chọn của bạn: "))

        match choice:
            case 1:
                """
                [Chức năng 1] Thêm xe mới: 
                Tự động gán ID tăng dần (mặc định bắt đầu từ 1).
                Loại xe và Chủ xe không được để trống. Nếu trường nào để trống yêu cầu người dùng nhập lại.
                """
                vehicle_type = ""
                owner_name = ""

                while not vehicle_type.strip():
                    vehicle_type = input("Nhập loại xe: ").strip()
                    if not vehicle_type:
                        print("Loại xe không được để trống. Vui lòng nhập lại.")

                while not owner_name.strip():
                    owner_name = input("Nhập tên chủ xe: ").strip()
                    if not owner_name:
                        print("Tên chủ xe không được để trống. Vui lòng nhập lại.")

                vehicle_id = len(smart_parking) + 1
                smart_parking.append({
                    "id": vehicle_id,
                    "type": vehicle_type,
                    "owner": owner_name
                })

                print(f"Xe đã được thêm vào bãi với ID {vehicle_id} !!!")

            case 2:
                """
                [Chức năng 2] Hiển thị danh sách: 
                Nếu List rỗng, thông báo: "Bãi xe hiện đang trống!".
                Nếu có dữ liệu, trình bày dưới dạng bảng:
                """
                if not smart_parking:
                    print("Bãi xe hiện đang trống!")
                else:
                    print(f"{'ID':<5} | {'Loại xe':<15} | {'Chủ xe':<20}")
                    print("-" * 40)
                    for vehicle in smart_parking:
                        print(f"{vehicle['id']:<5} | {vehicle['type']:<15} | {vehicle['owner']:<20}")
            case 3:
                """
                [Chức năng 3] Tìm kiếm theo ID: 
                Nhập ID từ bàn phím. Thực hiện tìm kiếm trong List
                Nếu tìm thấy, in thông tin chi tiết của xe. Ví dụ: {'id': 1, 'type': 'Xe may', 'owner': 'Nguyen Van A'}.
                Nếu không tìm thấy: Thông báo "Không tìm thấy xe có ID [id]!".
                """
                search_id = int(input("Nhập ID của xe cần tìm: "))
                found_vehicle = next((vehicle for vehicle in smart_parking if vehicle['id'] == search_id), None)
                if found_vehicle:
                    print(f"Thông tin xe: {found_vehicle}")
                else:            
                    print(f"Không tìm thấy xe có ID {search_id}!")
            case 4:
                """
                [Chức năng 4] Xóa xe khỏi bãi: 
                Tìm kiếm ID, nếu tồn tại thì xóa khỏi List và in ra thông báo “Đã xóa xe ID [id] thành công!”.
                Nếu không tồn tại: Thông báo "Không tìm thấy xe để xóa!".
                """
                delete_id = int(input("Nhập ID của xe cần xóa: "))
                found_vehicle = next((vehicle for vehicle in smart_parking if vehicle['id'] == delete_id), None)
                if found_vehicle:
                    smart_parking.remove(found_vehicle)
                    print(f"Đã xóa xe ID {delete_id} thành công!")
                else:
                    print(f"Không tìm thấy xe có ID {delete_id} để xóa!")
            case 5:
                print("Chương trình đã thoát!..Hẹn gặp lại!")
                break
            case _:
                print("Vui lòng nhập lựa chọn hợp lệ!!!")            
    except ValueError:
        print("Vui lòng nhập số hợp lệ!")