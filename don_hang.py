"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    count = len(orders)
    total = 0
    i = 0

    while i < count:
        total += orders[i][3]
        i += 1

    return count, total


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    normalized_code = str(code).strip().upper()
    checked = 0
    i = 0

    while i < len(orders):
        checked += 1
        if str(orders[i][0]).strip().upper() == normalized_code:
            return orders[i], checked
        i += 1

    return None, checked


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    normalized_code = str(code).strip().upper()
    normalized_name = str(name).strip()
    normalized_district = str(district).strip()

    if normalized_code == "":
        raise ValueError("Mã đơn không được để trống")

    i = 0
    while i < len(orders):
        if str(orders[i][0]).strip().upper() == normalized_code:
            raise ValueError(f"Mã đơn {normalized_code} đã tồn tại")
        i += 1

    if normalized_name == "":
        raise ValueError("Người nhận không được để trống")
    if normalized_district == "":
        raise ValueError("Quận không được để trống")

    if isinstance(cod_text, bool):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if isinstance(cod_text, int):
        cod = cod_text
    elif isinstance(cod_text, str):
        try:
            cod = int(cod_text.strip())
        except (TypeError, ValueError):
            raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    else:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    if cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    order = [normalized_code, normalized_name, normalized_district, cod]
    orders.append(order)
    return order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    normalized_district = str(district).strip().casefold()
    count = 0
    i = 0

    while i < len(orders):
        if str(orders[i][2]).strip().casefold() == normalized_district:
            count += 1
        i += 1

    return count
