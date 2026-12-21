# Phân tích và thiết kế thẻ thành viên WinMart

## 1. Input / Output

Chương trình khởi tạo 4 thành viên bằng `make_members()`. Mỗi khóa là số điện thoại đã chuẩn hóa (str), mỗi giá trị là số điểm (int). Số điện thoại được giữ ở dạng chuỗi để bảo toàn số 0 đầu tiên.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tra điểm | `"1"` và `"0912 345 678"` (str) | `Thành viên 0912345678: 120 điểm` | Số chưa đăng ký hoặc đã hủy sẽ báo `Lỗi: Không có thành viên 0999999999` nếu nhập `0999999999` |
| 2. Đăng ký | `"2"` và `"0977.888.999"` (str) | `Đã đăng ký 0977888999, điểm: 0` | Đăng ký lại bằng `0977 888 999` sẽ báo `Lỗi: Số điện thoại đã là thành viên` |
| 3. Tích điểm | `"3"`, `"0977888999"`, `"125900"` (str) | `Cộng 125 điểm. Tổng: 125 điểm` | `Lỗi: Số tiền phải là số nguyên từ 1000 trở lên` |
| 4. Đổi điểm | `"4"`, `"0977888999"`, `"100"` (str) | `Đổi điểm thành công. Còn lại: 25 điểm` | Đổi 200 khi có 125 điểm sẽ báo `Lỗi: Không đủ điểm (hiện có 125)`. Đổi 0 sẽ báo `Lỗi: Số điểm đổi phải là số nguyên dương` |
| 5. Hủy thẻ | `"5"` và `"0901112223"` (str) | `Đã hủy thẻ 0901112223 (0 điểm bị hủy)` | Hủy lại sẽ báo `Lỗi: Không có thành viên 0901112223` |
| 6. Thoát | `"6"` (str) | Sau khi thêm một và hủy một thẻ, in `Đang có 4 thành viên. Tạm biệt!` | Nếu chọn `7`, chữ hoặc để trống, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi hiện lại menu |

**Năm trường hợp cần kiểm tra**

| Bẫy dữ liệu | Cách xử lý và kết quả |
|---|---|
| Một số được viết nhiều kiểu | `0912 345 678`, `0912.345.678` và `0912345678` cùng trả về 120 điểm ở dữ liệu ban đầu. Đăng ký lại bị từ chối, số thẻ không tăng. |
| Số điện thoại sai | Các chức năng 1–5 đều báo `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0` nếu số có 9 hoặc 11 chữ số, sai chữ số đầu, có chữ cái hoặc trống. |
| Tiền hoặc điểm sai | Từ chối hóa đơn `999`, `-5000`, `12.5`, `abc` hoặc trống. Từ chối đổi 0, số âm, số thập phân, chữ hoặc số vượt mức hiện có. Mọi lần thất bại đều giữ nguyên điểm. Hóa đơn `1000` và `1999` đều được 1 điểm. Đổi hết điểm vẫn giữ thẻ. |
| Thẻ đã hủy | Sau khi hủy `0901112223`, thao tác tra, tích, đổi và hủy lại đều báo `Lỗi: Không có thành viên 0901112223`. Có thể đăng ký lại với 0 điểm. |
| 200.000 thành viên | Tra trực tiếp theo khóa. Khi chạy 5 lần, mỗi lần 100.000 lượt tra theo kịch bản gốc, thời gian trung vị trên máy thử là 0,185 giây. Cả 5 lần đều dưới 2 giây và trả đúng tổng 24.900.000 điểm. |

## 2. Luồng chương trình

1. Gọi `make_members()` một lần trước vòng lặp để giữ các thay đổi giữa các lượt chọn.
2. In menu và đọc lựa chọn. Nếu chọn 6, in số lượng bằng `len(members)` rồi dừng. Nếu lựa chọn sai, báo lỗi và quay lại menu.
3. Với lựa chọn 1–5, đọc số điện thoại. Chức năng 3 đọc thêm tiền hóa đơn, chức năng 4 đọc thêm số điểm cần đổi.
4. Hàm nghiệp vụ gọi `normalize_phone` rồi `check_phone` trước khi dùng số điện thoại làm khóa.
   - **Tra điểm** dùng `members.get(phone)`. Giá trị `None` cho biết không tìm thấy thẻ. Giá trị `0` vẫn là thẻ hợp lệ.
   - **Đăng ký** kiểm tra `phone in members`. Nếu chưa có khóa, gán `members[phone] = 0`.
   - **Tích điểm** kiểm tra thẻ và số tiền, sau đó cộng `amount // 1000`. Hóa đơn 125.900 đồng được 125 điểm, phần dư 900 đồng không tạo thêm điểm.
   - **Đổi điểm** kiểm tra thẻ, số nguyên dương và số dư. Chỉ trừ khi đủ điểm.
   - **Hủy thẻ** lấy số điểm hiện tại, xóa khóa bằng `del members[phone]` và trả về số điểm bị hủy.
5. Hàm nghiệp vụ trả kết quả hoặc báo `ValueError`. Menu in kết quả hoặc `Lỗi: <thông báo>`, sau đó quay lại bước 2.

## 3. Dict hay list

Gọi `n` là số thành viên. Xét các số điện thoại đã chuẩn hóa có độ dài cố định 10 chữ số.

| Cách lưu | Một lần tra | Ước lượng cho 100.000 lần tra trên 200.000 thành viên |
|---|---|---|
| List các cặp số điện thoại và điểm | O(n) trung bình và xấu nhất | Khoảng 10 tỷ lần so sánh nếu các vị trí được tra phân bố đều. Tối đa 20 tỷ nếu luôn tra số ở cuối hoặc không tồn tại. |
| Dict dùng số điện thoại làm khóa | O(1) trung bình, O(n) khi va chạm nghiêm trọng | Khoảng 100.000 lần so sánh khóa nếu mỗi lượt tìm đúng khóa ngay lần đầu. Va chạm băm có thể làm tăng số lần kiểm tra. |

Với list, nếu mỗi thành viên có cơ hội được tra như nhau thì một lần tra thành công cần trung bình `(200.000 + 1) / 2 = 100.000,5` phép so sánh. Nhân với 100.000 lượt được **10.000.050.000** phép so sánh.

Riêng bộ kiểm tra gốc tra các mã có chỉ số chẵn từ 0 đến 199.998. Nếu giữ nguyên thứ tự tạo thành viên trong list, số phép so sánh là `1 + 3 + ... + 199.999 = 10.000.000.000`. Với dict, hàm băm giúp tìm đến vị trí cần kiểm tra mà không phải duyệt từ đầu. Thời gian đo ở mục 1 chỉ tính vòng tra cứu sau khi tạo dữ liệu.

## 4. Chuẩn hóa số điện thoại

Dict so sánh khóa theo nội dung chuỗi. Nếu dùng thẳng dữ liệu nhập, `"0912345678"` và `"0912.345.678"` là hai khóa khác nhau. Thu ngân có thể không tìm thấy thẻ cũ, tạo thêm thẻ hoặc cộng điểm vào hai nơi. Nếu kiểm tra độ dài trước khi bỏ dấu phân cách, số hợp lệ cũng có thể bị từ chối.

Vì vậy, cả năm thao tác đều dùng `normalize_phone` để bỏ khoảng trắng và dấu chấm trước khi kiểm tra định dạng và tra dict. Ba cách viết trong ví dụ đều dùng chung khóa `"0912345678"`.
