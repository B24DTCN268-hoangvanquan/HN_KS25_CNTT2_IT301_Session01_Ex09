"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    if not isinstance(text, str):
        return None

    s = text.strip()
    if len(s) != 5 or s[2] != ":":
        return None

    gio_str = s[:2]
    phut_str = s[3:]
    if not (gio_str.isdigit() and phut_str.isdigit()):
        return None

    gio = int(gio_str)
    phut = int(phut_str)
    if gio < 0 or gio > 23 or phut < 0 or phut > 59:
        return None

    return gio


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    counts = [0] * 24  
    invalid = 0

    for t in times:
        gio = parse_hour(t)
        if gio is None:
            invalid += 1
        else:
            counts[gio] += 1

    return counts, invalid


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid = count_by_hour(times)

    max_don = 0
    gio_cao_diem = -1
    for h in range(24):
        if counts[h] > max_don:
            max_don = counts[h]
            gio_cao_diem = h

    if max_don == 0 or gio_cao_diem == -1:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."

    hh = f"{gio_cao_diem:02d}"
    return f"Giờ cao điểm: {hh}:00 - {hh}:59 ({max_don} đơn). Bỏ qua {invalid} dòng lỗi."


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))