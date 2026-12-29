
"""Tra cứu mã sản phẩm trong kho trang sức PNJ."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Kiểm tra mã PNJ và 4 chữ số, trả về mã viết hoa."""
    code = code.strip().upper()

    if len(code) != 7:
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")

    if code[:3] != "PNJ":
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")

    if not code[3:].isdigit():
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")

    return code


def find_item(items, code):
    """Tìm kiếm nhị phân, trả về (vị trí, số lần xét)."""
    code = check_code(code)

    lo = 0
    hi = len(items) - 1
    count = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        count += 1

        if items[mid][0] == code:
            return mid, count

        elif items[mid][0] < code:
            lo = mid + 1

        else:
            hi = mid - 1

    return None, count


def insert_position(items, code):
    """Tìm vị trí đầu tiên có mã lớn hơn hoặc bằng code."""
    lo = 0
    hi = len(items)

    while lo < hi:
        mid = (lo + hi) // 2

        if items[mid][0] < code:
            lo = mid + 1
        else:
            hi = mid

    return lo


def add_item(items, code, name):
    """Thêm sản phẩm đúng vị trí và giữ thứ tự tăng dần."""
    code = check_code(code)
    name = name.strip()

    if len(name) < 1 or len(name) > 30:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")

    position = insert_position(items, code)

    if position < len(items) and items[position][0] == code:
        raise ValueError(f"Mã sản phẩm đã có: {code}")

    items.insert(position, (code, name))

    return code, position
