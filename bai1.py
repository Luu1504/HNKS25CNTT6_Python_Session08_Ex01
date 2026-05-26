user_name = ""
title_video = ""
description = ""
hashtag_list = ""

check = True

while check:
    menu = """
    ("+=============================================+")
    ("|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK     |")
    ("+=============================================+")
    ("|  1. Nhập và phân tích thông tin video       |")
    ("|  2. Chuẩn hóa tên tài khoản                 |")
    ("|  3. Kiểm tra tính hợp lệ của hashtag        |")
    ("|  4. Tìm kiếm và thay thế từ khóa trong mô tả|")
    ("|  5. Thoát chương trình                      |")
    ("+=============================================+")
    """
    

    print(menu)

    choice = int(input("> Mời bạn nhập chức năng (1-5): "))

    match choice:
        case 1:
            while True:
                user_name = input("Tên tài khoản người đăng video: ")
                if user_name == "" or user_name == " ":
                    print("Lỗi: tên tài khoản không được để trống!")
                else:
                    break
            
            title_video = input("Tiêu đề video: ")

            while True:
                description = input("Mô tả video: ")
                if description == "" or description == " ":
                    print("Lỗi: Mô tả video không được để trống!")
                else:
                    break

            hashtag_list = input("Danh sách hashtag, cách nhau bởi dấu phẩy: ")

            char_count = 0
            for char in description:
                char_count += 1

            word_count = 1
            for char in description:
                if char == " ":
                    word_count += 1

            print(f"Độ dài mô tả video: {char_count}")  
            print(f"Số lượng từ trong mô tả: {word_count}")

            comma_hashtag = 0
            for char in hashtag_list:
                if char == ",":
                    comma_hashtag += 1

            total_hashtag = 0
            if hashtag_list != 0:
                total_hashtag = comma_hashtag + 1

            print(f"Số lượng hashtag: {total_hashtag}")

        case 2:
            if user_name == " " or user_name == "":
                print("Chưa có dữ liệu!")
            else:
                clean_account = "@" + user_name.lower()
                print(f"Tên tài khoản đã được chuẩn hóa: {clean_account}")
        case 3:
            new_hashtag = input("Nhập một hashtag mẫu: ")
            if new_hashtag == "" or new_hashtag == " ":
                print("Hashtag không được rỗng!")
            elif new_hashtag[0] != "#":
                print("Hashtag phải bắt đầu bằng ký tự #") 
            elif " " in new_hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif len(new_hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
            else:
                print()
        case 4:
            if description == "":
                print("Không có dữ liêu , vui lòng nhập dữ liệu")
            else:
                search_word = input("Nhập từ cần thay thế: ")
                replace_word = input("Nhập từ thay thế: ")
                
                if search_word in description:
                    description.replace(search_word , replace_word)
                    print("Thay thế thành công!")
                    print(f"Mô tả mới: {description}")
                else:
                    print("=> Không tìm thấy từ khóa này trong mô tả!")
        case 5:
            print("Đã thoát chương trình!")
            check = False
        case _:
            print("Lựa chọn không hợp lệ!")