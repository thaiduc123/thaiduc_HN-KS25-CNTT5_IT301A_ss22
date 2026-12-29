
"""Chương trình menu lọc sản phẩm theo giá Nguyễn Kim."""

from loc_gia import (
    make_catalog, money, check_price,
    in_range, below, at_least, suggest, add_product
)


def show_menu():
    """In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách sản phẩm."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))

    print("Có %d sản phẩm" % len(rows))



def filter_menu(catalog):
    """Menu phụ lọc sản phẩm."""

    while True:
        print("1. Trong khoảng giá")
        print("2. Dưới mức giá")
        print("3. Từ mức giá trở lên")
        print("4. Quay lại")

        choice = input("Chọn cách lọc (1-4): ").strip()

        try:
            if choice == "1":
                low = check_price(input("Giá từ: "))
                high = check_price(input("Giá đến: "))

                show_rows(in_range(catalog, low, high))

            elif choice == "2":
                price = check_price(input("Giá: "))
                show_rows(below(catalog, price))

            elif choice == "3":
                price = check_price(input("Giá: "))
                show_rows(at_least(catalog, price))

            elif choice == "4":
                return

            else:
                raise ValueError("Lựa chọn lọc phải từ 1 đến 4")

        except ValueError as error:
            print("Lỗi: " + str(error))


def main():
    """Vòng lặp menu chính."""

    catalog = make_catalog()
    codes = {item[1] for item in catalog}

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_rows(catalog)

            elif choice == "2":
                filter_menu(catalog)

            elif choice == "3":
                budget = check_price(input("Ngân sách: "))

                best, nxt = suggest(catalog, budget)

                if best is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    print(
                        "Vừa túi tiền nhất: %s | %s | %s"
                        % (best[1], best[2], money(best[0]))
                    )

                if nxt is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    print(
                        "Rẻ nhất vượt ngân sách: %s | %s | %s"
                        % (nxt[1], nxt[2], money(nxt[0]))
                    )

            elif choice == "4":
                price_text = input("Giá sản phẩm: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")

                product, position = add_product(
                    catalog, codes, price_text, code, name
                )

                print(
                    "Đã thêm %s ở vị trí %d"
                    % (product[1], position + 1)
                )

            elif choice == "5":
                print("Danh mục có %d sản phẩm. Tạm biệt!" % len(catalog))
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print("Lỗi: " + str(error))
