"""Thẻ thành viên WinMart: tra, đăng ký, tích điểm, đổi điểm, hủy thẻ theo số điện thoại."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Số đã chuẩn hóa: 10 chữ số, bắt đầu bằng 0; sai thì ValueError."""
    if (len(phone) != 10 or not phone.startswith("0")
            or not phone.isascii() or not phone.isdigit()):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")


def _member_info(members, text):
    """Trả về khóa đã chuẩn hóa và số điểm hiện tại của thẻ."""
    phone = normalize_phone(text)
    check_phone(phone)
    points = members.get(phone)
    # Thành viên có 0 điểm vẫn có thẻ hợp lệ.
    if points is None:
        raise ValueError(f"Không có thành viên {phone}")
    return phone, points


def _read_integer(text, minimum, message):
    """Đọc một số nguyên thập phân và kiểm tra giá trị tối thiểu."""
    text = text.strip()
    if not text.isascii() or not text.isdigit():
        raise ValueError(message)
    try:
        value = int(text)
    except ValueError:
        # Python giới hạn độ dài chuỗi khi chuyển sang số nguyên.
        raise ValueError(message) from None
    if value < minimum:
        raise ValueError(message)
    return value


def find_member(members, text):
    """Điểm của thành viên; không có thì ValueError("Không có thành viên <số>")."""
    _, points = _member_info(members, text)
    return points


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm; trả số đã chuẩn hóa."""
    phone = normalize_phone(text)
    check_phone(phone)
    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone


def add_points(members, text, amount_text):
    """Tích điểm: mỗi 1.000 đồng hóa đơn được 1 điểm; trả (điểm cộng, tổng điểm)."""
    phone, points = _member_info(members, text)
    amount = _read_integer(amount_text, 1000, "Số tiền phải là số nguyên từ 1000 trở lên")
    earned = amount // 1000
    total = points + earned
    members[phone] = total
    return earned, total


def redeem(members, text, points_text):
    """Đổi điểm; trả số điểm còn lại."""
    phone, points = _member_info(members, text)
    requested = _read_integer(points_text, 1, "Số điểm đổi phải là số nguyên dương")
    if requested > points:
        raise ValueError(f"Không đủ điểm (hiện có {points})")

    # Chỉ cập nhật số dư sau khi mọi điều kiện đều hợp lệ.
    remaining = points - requested
    members[phone] = remaining
    return remaining


def cancel(members, text):
    """Hủy thẻ; trả số điểm bị hủy theo thẻ."""
    phone, points = _member_info(members, text)
    del members[phone]
    return points
