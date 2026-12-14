# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text` (`str` hoặc kiểu khác) | Số nguyên `0..23` (VD: `"20:15"` -> `20`, `" 09:05 "` -> `9`) | `None` với `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`, chuỗi sai độ dài/thiếu `:` hoặc không phải `str` |
| `count_by_hour(times)` | `times` (iterable/list các chuỗi thời điểm) | Bộ `(counts, invalid)` với `counts` là list 24 `int` và `invalid` là `int` | Vẫn trả list 24 số `0` và đếm cộng dồn `invalid`; danh sách rỗng trả `([0]*24, 0)` |
| `peak_hour_message(times)` | `times` (iterable/list các chuỗi thời điểm) | `"Giờ cao điểm: HH:00 - HH:59 (<m> đơn). Bỏ qua <k> dòng lỗi."` | Bằng số đơn -> chọn giờ sớm hơn; giờ 0/8 định dạng `00:00 - 00:59` / `08:00 - 08:59`; không có đơn hợp lệ -> `"Chưa có đơn hàng hợp lệ. Bỏ qua <k> dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Một ngày chỉ có 24 khung giờ tròn (`0` đến `23`), và mọi đơn cùng giờ đều góp vào cùng một ô đếm nên ta chỉ cần biết tổng số đơn theo từng giờ chứ không cần lưu từng chuỗi thời điểm hay từng đơn hàng.
Sau khi chạy `count_by_hour(times)` trên danh sách ở kịch bản chạy thử (`invalid = 3`), các ô khác `0` là:

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra `text` có phải `str` không; nếu không thì trả về `None`.
2. Cắt khoảng trắng hai đầu bằng `text.strip()`.
3. Kiểm tra độ dài chuỗi sau khi cắt có đúng bằng `5` và ký tự ở vị trí `2` có đúng là `":"` không; nếu sai thì trả về `None`.
4. Tách phần giờ `s[:2]` và phần phút `s[3:]`, kiểm tra cả hai đều chỉ gồm chữ số (`.isdigit()`); nếu sai thì trả về `None`.
5. Ép kiểu `int` cho giờ và phút, kiểm tra `0 <= gio <= 23` và `0 <= phut <= 59`; nếu ngoài khoảng thì trả về `None`.
6. Trả về `gio` (kiểu `int`).

Phải kiểm tra độ dài bằng `5` và dấu `":"` ở vị trí `2` trước khi gọi `int()` để tránh cắt lát sai vị trí, lọt chuỗi dài/ngắn bất thường và tránh lỗi `ValueError` khi ép kiểu trên chuỗi sai cấu trúc.

## 4. Mã giả của peak_hour_message

```text
ham peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    max_don = 0
    gio_cao_diem = -1
    for h tu 0 den 23:
        # Dùng dấu '>' nghiêm ngặt nên nếu counts[h] == max_don thì giữ giờ nhỏ (sớm hơn) đã gặp trước đó
        if counts[h] > max_don:
            max_don = counts[h]
            gio_cao_diem = h
    if max_don == 0 hoặc gio_cao_diem == -1:
        tra ve "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid + " dòng lỗi."
    hh = dinh_dang_2_chu_so(gio_cao_diem)
    tra ve "Giờ cao điểm: " + hh + ":00 - " + hh + ":59 (" + max_don + " đơn). Bỏ qua " + invalid + " dòng lỗi."
```

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | $O(1)$ | $O(1)$ |
| `count_by_hour` | $O(n)$ | $O(1)$ |
| `peak_hour_message` | $O(n)$ | $O(1)$ |

So với cách lưu tất cả các giờ hợp lệ vào một `list` rồi sắp xếp:
- **Thời gian**: cách 24 ô đếm chỉ duyệt một lượt qua $n$ phần tử rồi quét cố định 24 ô nên là $O(n)$; cách lưu vào `list` rồi sắp xếp tốn thêm chi phí sắp xếp $O(k \log k)$ (với $k \le n$ là số đơn hợp lệ).
- **Bộ nhớ phụ**: cách 24 ô đếm luôn dùng đúng 24 ô nguyên nên bộ nhớ phụ là $O(1)$, không phình theo số lượng đơn; cách lưu tất cả các giờ vào `list` tốn thêm $O(n)$ bộ nhớ.

## 6. Thêm khung giờ vắng nhất

Khi duyệt 24 ô `counts[0..23]`, ta theo dõi thêm `min_don` và `gio_vang_nhat` chỉ trên các giờ có `counts[h] > 0`. Độ phức tạp thời gian vẫn là $O(n)$ và bộ nhớ phụ vẫn là $O(1)$ vì chỉ duyệt thêm trên mảng 24 phần tử có kích thước cố định.