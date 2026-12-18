"""Chương trình menu dòng lệnh thẻ thành viên WinMart. Chạy: python main.py"""
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    members = make_members()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            phone_input = input("Số điện thoại: ")
            try:
                points = find_member(members, phone_input)
                from the_thanh_vien import normalize_phone

                print(f"Thành viên {normalize_phone(phone_input)}: {points} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            phone_input = input("Số điện thoại: ")
            try:
                registered_phone = register(members, phone_input)
                print(f"Đã đăng ký {registered_phone}, điểm: 0")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            phone_input = input("Số điện thoại: ")
            amount_input = input("Số tiền hóa đơn: ")
            try:
                earned, total = add_points(members, phone_input, amount_input)
                print(f"Cộng {earned} điểm. Tổng: {total} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            phone_input = input("Số điện thoại: ")
            points_input = input("Số điểm muốn đổi: ")
            try:
                remaining = redeem(members, phone_input, points_input)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            phone_input = input("Số điện thoại: ")
            try:
                from the_thanh_vien import normalize_phone

                normalized = normalize_phone(phone_input)
                canceled_points = cancel(members, phone_input)
                print(f"Đã hủy thẻ {normalized} ({canceled_points} điểm bị hủy)")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "6":
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()