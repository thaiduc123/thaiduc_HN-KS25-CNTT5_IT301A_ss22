
"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ."""

from kho_trang_suc import make_stock, check_code, find_item, add_item


def show_menu():
    """In menu chính."""
    print()
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def main():
    """Vòng lặp menu chính."""
    items = make_stock()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            # Xem toàn bộ kho
            for i in range(len(items)):
                print(f"{i}. {items[i][0]} | {items[i][1]}")

        elif choice == "2":
            # Tra cứu sản phẩm
            code = input("Mã sản phẩm: ")

            try:
                code = check_code(code)
                position, count = find_item(items, code)

                if position is not None:
                    item = items[position]
                    print(
                        f"Tìm thấy {item[0]} | {item[1]} "
                        f"ở vị trí {position} ({count} lần xét)"
                    )
                else:
                    print(f"Không có {code} ({count} lần xét)")

            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            # Thêm sản phẩm
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")

            try:
                code, position = add_item(items, code, name)
                print(f"Đã thêm {code} ở vị trí {position}")

            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            # Thoát chương trình
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
