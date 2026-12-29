
"""Lọc sản phẩm theo giá Nguyễn Kim."""

from bisect import bisect_left, bisect_right


def make_catalog():
    """Có sẵn. Dữ liệu mẫu đã xếp theo (giá, mã)."""
    return [(2490000, "NK1007", "Nồi chiên không dầu"),
            (3990000, "NK1002", "Máy lọc không khí"),
            (3990000, "NK1005", "Lò vi sóng"),
            (6490000, "NK1001", "Máy giặt 8kg"),
            (8990000, "NK1004", "Tủ lạnh 300L"),
            (8990000, "NK1008", "Điều hòa 1HP"),
            (12990000, "NK1003", "Tivi 55 inch"),
            (24990000, "NK1006", "Laptop văn phòng")]


def money(value):
    """Có sẵn. Định dạng tiền."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_price(text):
    """Có sẵn. Kiểm tra giá."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or int(t) > 200000000:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return int(t)


def in_range(catalog, low, high):
    """Lọc sản phẩm trong khoảng giá."""
    if low > high:
        raise ValueError(
            "Khoảng giá không hợp lệ: %s - %s"
            % (money(low), money(high))
        )

    start = bisect_left(catalog, (low, "", ""))
    end = bisect_right(catalog, (high, "\uffff", "\uffff"))

    return catalog[start:end]


def below(catalog, price):
    """Lọc sản phẩm có giá nhỏ hơn price."""
    end = bisect_left(catalog, (price, "", ""))

    return catalog[:end]


def at_least(catalog, price):
    """Lọc sản phẩm có giá lớn hơn hoặc bằng price."""
    start = bisect_left(catalog, (price, "", ""))

    return catalog[start:]


def suggest(catalog, budget):
    """Gợi ý sản phẩm theo ngân sách."""
    pos = bisect_right(catalog, (budget, "\uffff", "\uffff"))

    best = catalog[pos - 1] if pos > 0 else None
    nxt = catalog[pos] if pos < len(catalog) else None

    return best, nxt


def add_product(catalog, codes, price_text, code, name):
    """Thêm sản phẩm theo thứ tự giá và mã."""

    price = check_price(price_text)

    code = code.strip().upper()

    if len(code) != 6 or not code.startswith("NK") or not code[2:].isdigit():
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")

    if code in codes:
        raise ValueError("Mã sản phẩm đã có: %s" % code)

    name = name.strip()

    if len(name) < 1 or len(name) > 40:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")

    product = (price, code, name)

    position = bisect_right(catalog, product)

    catalog.insert(position, product)
    codes.add(code)

    return product, position
