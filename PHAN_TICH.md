# Phân tích và thiết kế: thẻ thành viên WinMart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tra điểm | Số điện thoại (`str`) | `Thành viên <số_chuẩn_hóa>: <điểm> điểm` | - Sai dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Không tồn tại / đã hủy: `Lỗi: Không có thành viên <số_chuẩn_hóa>` |
| 2. Đăng ký thành viên | Số điện thoại (`str`) | `Đã đăng ký <số_chuẩn_hóa>, điểm: 0` | - Sai dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Trùng số (kể cả khác dấu/khoảng trắng): `Lỗi: Số điện thoại đã là thành viên` |
| 3. Tích điểm theo hóa đơn | Số điện thoại (`str`), số tiền (`str` chuyển sang `int` $\ge 1000$) | `Cộng <điểm_cộng> điểm. Tổng: <tổng_điểm> điểm` | - Sai dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Không tồn tại / đã hủy: `Lỗi: Không có thành viên <số_chuẩn_hóa>`<br>- Tiền `< 1000`, âm, thập phân, chữ, rỗng: `Lỗi: Số tiền phải là số nguyên từ 1000 trở lên` |
| 4. Đổi điểm | Số điện thoại (`str`), số điểm đổi (`str` chuyển sang `int` $> 0$) | `Đổi điểm thành công. Còn lại: <điểm_còn_lại> điểm` | - Sai dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Không tồn tại / đã hủy: `Lỗi: Không có thành viên <số_chuẩn_hóa>`<br>- Điểm đổi $\le 0$, thập phân, chữ: `Lỗi: Số điểm đổi phải là số nguyên dương`<br>- Đổi vượt điểm hiện có: `Lỗi: Không đủ điểm (hiện có <điểm>)` |
| 5. Hủy thẻ | Số điện thoại (`str`) | `Đã hủy thẻ <số_chuẩn_hóa> (<điểm_bị_hủy> điểm bị hủy)` | - Sai dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Không tồn tại / đã hủy trước đó: `Lỗi: Không có thành viên <số_chuẩn_hóa>` |
| 6. Thoát | Lựa chọn `"6"` (`str`) | `Đang có <số_thành_viên> thành viên. Tạm biệt!` | - Lựa chọn khác `1-6`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `members = make_members()` (`dict` ánh xạ `phone -> points`).
2. Vào vòng lặp `while True`:
   - In menu chính bằng `show_menu()`.
   - Đọc lựa chọn người dùng (`input("Chọn chức năng (1-6): ").strip()`).
   - Nếu chọn `1..5`:
     - Nhận dữ liệu đầu vào tương ứng.
     - Gọi hàm nghiệp vụ trong `the_thanh_vien.py` (hàm tự gọi `normalize_phone` -> `check_phone` -> kiểm tra tồn tại / kiểm tra số nguyên).
     - Nếu thành công: in kết quả đúng mẫu; `members` được cập nhật trực tiếp (với đăng ký, tích điểm, đổi điểm, hủy thẻ).
     - Nếu phát sinh `ValueError`: bắt ngoại lệ và in `Lỗi: <thông báo>`, giữ nguyên trạng thái `members` và tiếp tục vòng lặp.
   - Nếu chọn `6`: in tổng số thành viên hiện tại và `break` thoát chương trình.
   - Nếu nhập giá trị khác `1..6`: in thông báo lựa chọn không hợp lệ và quay lại menu.

## 3. Dict hay list

- **Độ phức tạp thời gian mỗi lần tra / cập nhật / xóa:**
  - `dict` trong Python sử dụng bảng băm (hash table), nên tra cứu khóa (`phone in members`, `members[phone]`), chèn và xóa có độ phức tạp trung bình là **$O(1)$** (trường hợp xấu nhất hi hữu là $O(n)$ khi đụng độ băm nhiều).
  - `list` lưu các bản ghi/cặp `(phone, points)` phải duyệt tuần tự từ đầu đến cuối để tìm khớp khóa, nên mỗi lần tra có độ phức tạp **$O(n)$**.
- **Ước lượng số phép so sánh cho $100.000$ lần tra trên $200.000$ thành viên:**
  - Với `dict`: mỗi lần tra chỉ tốn khoảng **$1$ phép so sánh khóa** (sau khi tính hash và định vị bucket), tổng cộng $\approx 100.000$ phép so sánh — chạy hoàn tất trong vài mili-giây.
  - Với `list`: trung bình mỗi lần tra khớp tốn khoảng $\frac{200.000}{2} = 100.000$ phép so sánh (trường hợp không tìm thấy tốn tới $200.000$ phép so sánh). Với $100.000$ lần tra, tổng số phép so sánh trung bình lên tới **$100.000 \times 100.000 = 10^{10}$ (10 tỷ) phép so sánh** (tối đa $2 \times 10^{10}$ phép so sánh), gây trễ rõ rệt ở giờ cao điểm.

## 4. Chuẩn hóa số điện thoại

- `normalize_phone(text)` loại bỏ khoảng trắng và dấu chấm (`"0912 345 678"`, `"0912.345.678"`, `"0912345678"` đều thành `"0912345678"`) trước khi kiểm tra định dạng (`check_phone`) và truy cập `dict`.
- **Nếu bỏ bước chuẩn hóa:**
  - Cùng một khách hàng gõ khác kiểu sẽ bị coi là các chuỗi khóa khác nhau trong `dict` -> có thể đăng ký trùng nhiều thẻ cho cùng một số điện thoại, hoặc tra điểm/tích điểm/đổi điểm không thấy điểm cũ.
  - Ngược lại, một số nhập hợp lệ nhưng có khoảng trắng hoặc dấu chấm (ví dụ `"0912 345 678"`) sẽ bị đánh trượt ở bước kiểm tra 10 chữ số nếu không chuẩn hóa trước.