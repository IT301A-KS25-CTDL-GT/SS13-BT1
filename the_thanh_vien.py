"""Thẻ thành viên WinMart: tra, đăng ký, tích điểm, đổi điểm, hủy thẻ theo số điện thoại."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Số đã chuẩn hóa: 10 chữ số, bắt đầu bằng 0; sai thì ValueError."""
    # Kiểm tra chuỗi gồm đúng 10 ký tự số và bắt đầu bằng '0'
    if not isinstance(phone, str) or len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def _parse_positive_int(raw_value, error_message):
    """Chuyển giá trị nhập sang số nguyên hợp lệ, báo ValueError nếu sai định dạng."""
    if isinstance(raw_value, bool):
        raise ValueError(error_message)
    if isinstance(raw_value, int):
        return raw_value
    if isinstance(raw_value, str):
        cleaned = raw_value.strip()
        if not cleaned:
            raise ValueError(error_message)
        # Chỉ chấp nhận chuỗi số nguyên (có thể có dấu '-' để kiểm tra số âm, nhưng loại số thập phân/chữ)
        if cleaned.startswith("-"):
            digits_part = cleaned[1:]
            if not digits_part.isdigit():
                raise ValueError(error_message)
            return -int(digits_part)
        if cleaned.startswith("+"):
            cleaned = cleaned[1:]
        if not cleaned.isdigit():
            raise ValueError(error_message)
        return int(cleaned)
    raise ValueError(error_message)


def find_member(members, text):
    """Điểm của thành viên; không có thì ValueError("Không có thành viên <số>")."""
    normalized_phone = check_phone(normalize_phone(text))
    if normalized_phone not in members:
        raise ValueError(f"Không có thành viên {normalized_phone}")
    return members[normalized_phone]


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm; trả số đã chuẩn hóa."""
    normalized_phone = check_phone(normalize_phone(text))
    if normalized_phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[normalized_phone] = 0
    return normalized_phone


def add_points(members, text, amount_text):
    """Tích điểm: mỗi 1.000 đồng hóa đơn được 1 điểm; trả (điểm cộng, tổng điểm)."""
    normalized_phone = check_phone(normalize_phone(text))
    if normalized_phone not in members:
        raise ValueError(f"Không có thành viên {normalized_phone}")

    amount = _parse_positive_int(amount_text, "Số tiền phải là số nguyên từ 1000 trở lên")
    if amount < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")

    earned_points = amount // 1000
    updated_points = members[normalized_phone] + earned_points
    members[normalized_phone] = updated_points
    return earned_points, updated_points


def redeem(members, text, points_text):
    """Đổi điểm; trả số điểm còn lại."""
    normalized_phone = check_phone(normalize_phone(text))
    if normalized_phone not in members:
        raise ValueError(f"Không có thành viên {normalized_phone}")

    points_to_redeem = _parse_positive_int(points_text, "Số điểm đổi phải là số nguyên dương")
    if points_to_redeem <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")

    current_points = members[normalized_phone]
    if points_to_redeem > current_points:
        raise ValueError(f"Không đủ điểm (hiện có {current_points})")

    remaining_points = current_points - points_to_redeem
    members[normalized_phone] = remaining_points
    return remaining_points


def cancel(members, text):
    """Hủy thẻ; trả số điểm bị hủy theo thẻ."""
    normalized_phone = check_phone(normalize_phone(text))
    if normalized_phone not in members:
        raise ValueError(f"Không có thành viên {normalized_phone}")

    # pop giúp xóa khóa khỏi dict trong O(1) trung bình và trả về điểm hiện tại
    canceled_points = members.pop(normalized_phone)
    return canceled_points