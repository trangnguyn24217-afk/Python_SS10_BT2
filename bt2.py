list_music = []

while True:
    print("""
        =========== MENU QUẢN LÝ DANH SÁCH PHÁT ============
        1. Thêm bài hát vào danh sách phát
        2. Xem danh sách phát
        3. Xoá bài hát ra khỏi danh sách
        4. Sắp xếp và trích xuất danh sách
        5. Thoát chương trình.
        """)
    choose = input("Mời nhập lựa chọn: ")
    match choose:
        case "1":
            while True:
                print("""
                    ----- THÊM BÀI HÁT -----
                    1. Thêm vào cuối danh sách
                    2. Chèn vào vị trí cụ thể
                    3. Thoát chương trình thêm bài hát
                    """)
                choose_mini = input("Mời nhập lựa chọn: ")
                match choose_mini:
                    case "1":
                        name_music = input("Nhập tên bài hát: ")
                        list_music.append(name_music)
                        print("Đã thêm bài hát vào danh sách cuối cùng!!!!")
                    case "2":
                        name_music = input("Nhập tên bài hát: ")
                        add_index = int(input("Mời nhập vị trí cần thêm vào danh sách: "))
                        list_music.insert(add_index, name_music)
                    case "3":
                        print("Chương trình thêm bài hát kết thúc !!!!!")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ !")
        case "2":
            count = 0
            print("\n----- DANH SÁCH PHÁT -----")
            for index, value in enumerate(list_music):
                count += 1
                print(f"{index + 1}. {value}")
            print(f"Tổng số bài hát: {count}")
        
        case "3":
            while True:
                print("\n----- XOÁ BÀI HÁT -----")
                print("\n1. Xoá theo tên bài hát.")
                print("\n2. Xoá theo số thứ tự.")
                print("\n3. Thoát chương trình.")
                choose_mini = input("Mời nhập lựa chọn: ")
                match choose_mini:
                    case "1":
                        del_name = input("Mời nhập tên bài hát cần xoá: ")
                        tim_thay = False
                        for ms in range(len(list_music)):
                            if list_music[ms] == del_name:
                                list_music.remove(list_music[ms])
                                tim_thay = True
                                print("\n Đã xoá bài hát ra khỏi danh sách")
                                break
                        if not tim_thay:
                            print("\nKhongo tìm thấy sản phẩm!\n")
                    case "2":
                        index_delete = int(input("Nhập vị trí cần xoá: "))
                        tim_thay = False
                        for index, value in enumerate(list_music):
                            if index == index_delete:
                                list_music.pop(index + 1)
                                tim_thay = True
                                print("\n Đã xoá bài hát ra khỏi danh sách")
                        if not tim_thay:
                            print("\n Không tìm thấy sản phẩm!\n")
                    case "3":
                        print("\nChương trình xoá kết thúc")
                        break
                    case _:
                        print("\n Lựa chọn không hợp lệ!\n")
        case "4":
            while True:
                print("\n----- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH -----")
                print("\n1. Sắp xếp danh sách theo bảng chữ cái A - Z")
                print("\n2. Hiện thị 3 bài hát đầu tiên")
                print("\n3. Thoát chương trình")
                choose_mini = input("Mời ")
            