# Phân tích và thiết kế: khung giờ cao điểm

1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| :--- | :--- | :--- | :--- |
| `parse_hour(text)` | `text` (`str`) | Số nguyên `int` từ `0` đến `23` (ví dụ `"20:15"` -> `20`) | Có khoảng trắng hai đầu (`" 09:05 "`): vẫn trả về `9`. Sai định dạng/ngoài khoảng (`"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`): trả về `None`. |
| `count_by_hour(times)` | `times` (`list` các `str`) | `(counts, invalid)` với `counts` là `list` 24 số `int`, `invalid` là số `int` dòng lỗi | Dòng có khoảng trắng vẫn tính đúng giờ; dòng lỗi tăng `invalid` thêm 1 và không làm crash; danh sách rỗng hoặc toàn lỗi thì `counts` toàn `0`. |
| `peak_hour_message(times)` | `times` (`list` các `str`) | Chuỗi thông báo dạng `Giờ cao điểm: HH:00 - HH:59 (X đơn). Bỏ qua Y dòng lỗi.` | Hai khung giờ bằng nhau: chọn giờ nhỏ hơn (sớm hơn). Giờ 0 hoặc 8: in đủ 2 chữ số (`00:00 - 00:59`, `08:00 - 08:59`). Không có đơn hợp lệ: `Chưa có đơn hàng hợp lệ. Bỏ qua Y dòng lỗi.` |

2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Vì đề chỉ cần đếm số lượng đơn theo từng khung giờ tròn từ `0` đến `23` chứ không cần giữ lại từng đơn hay sắp xếp, nên chỉ cần 1 mảng gồm 24 ô đếm là đủ. Mỗi lần gặp một đơn hợp lệ thì cộng `1` vào đúng ô giờ tương ứng, vừa không tốn bộ nhớ lưu nhiều đơn vừa chỉ cần duyệt qua danh sách một lần.

Với danh sách `times` trong đoạn chạy thử (`["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]`), các ô khác `0` là:

| Giờ | Số đơn |
| :--- | :--- |
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

*(Các giờ còn lại đều bằng `0`, và có `3` dòng lỗi bị bỏ qua.)*

3. Các bước kiểm tra trong parse_hour

Mình kiểm tra theo thứ tự sau:
1. Gọi `.strip()` để bỏ khoảng trắng thừa ở hai đầu chuỗi.
2. Kiểm tra độ dài chuỗi có đúng bằng `5` và ký tự ở vị trí thứ `2` có phải là dấu `:` hay không.
3. Kiểm tra 2 ký tự đầu (`s[:2]`) và 2 ký tự cuối (`s[3:]`) có toàn là chữ số (`.isdigit()`) không.
4. Ép kiểu sang `int` cho giờ và phút, rồi kiểm tra `0 <= gio <= 23` và `0 <= phut <= 59`. Nếu ổn thì trả về `gio`, sai chỗ nào thì trả về `None`.

Lý do phải kiểm tra độ dài và dấu `:` trước khi gọi `int()` là để tránh lỗi `ValueError` hoặc lọt mấy chuỗi lạ (như chuỗi rỗng, chữ cái, ký tự đặc biệt hay dấu `+`/`-`) khi ép kiểu trực tiếp.

4. Mã giả của peak_hour_message

```text
ham peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    max_don = 0
    gio_cao_diem = -1

    voi h tu 0 den 23:
        # Dung '>' chu khong dung '>=' de khi bang nhau thi giu khung gio som hon
        neu counts[h] > max_don:
            max_don = counts[h]
            gio_cao_diem = h

    neu max_don == 0:
        tra ve "Chua co don hang hop le. Bo qua " + invalid + " dong loi."

    tra ve "Gio cao diem: " + dinh_dang_2_so(gio_cao_diem) + ":00 - " + dinh_dang_2_so(gio_cao_diem) + ":59 (" + max_don + " don). Bo qua " + invalid + " dong loi."