"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def check_menu():
    """Chức năng 3, menu phụ: 1 chỉ báo đúng/sai, 2 chi tiết lỗi."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    choice = input("Chọn cách kiểm tra: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Mẫu in: ").strip()
    if choice == "1":
        print("Hợp lệ" if is_balanced(text) else "Không hợp lệ")
    else:
        error_message = check_template(text)
        print("Hợp lệ" if error_message is None else error_message)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            for index, template in enumerate(templates, start=1):
                print(f"{index}. {template}")
        elif choice == "2":
            text = input("Mẫu in mới: ")
            try:
                add_template(templates, text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue
            print(f"Đã thêm mẫu {len(templates)}.")
        elif choice == "3":
            check_menu()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
