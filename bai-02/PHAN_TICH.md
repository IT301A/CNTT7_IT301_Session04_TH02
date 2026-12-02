# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (`str`, chuyển thành `int`); lãi suất (`str`, chuyển thành điểm cơ bản `int`) | `Đã lưu: gửi 100.000.000đ, lãi 6.50%/năm.` | `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân` |
| 2. Số dư sau n tháng | Số tháng (`int`, từ 1 đến 600) | `Sau 12 tháng: 106.697.178đ.` | `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; `Lỗi: Số tháng phải từ 1 đến 600` |
| 3. Số tháng để đạt mục tiêu | Tiền mục tiêu (`str`, chuyển thành `int`) | `Cần 15 tháng để đạt 110.000.000đ.` (số tháng thực tế phụ thuộc dữ liệu nhập) | `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; lỗi tiền mục tiêu không hợp lệ; `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`; `Lỗi: Cần hơn 600 tháng để đạt mục tiêu` |
| 4. Bảng số dư cuối mỗi năm | Số năm (`int`, từ 1 đến 50) | `Năm 1: 106.697.178đ` và các năm tiếp theo | `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; `Lỗi: Số năm phải từ 1 đến 50` |
| 5. Thoát | Không có | `Đã thoát chương trình.` | Không có |
| Menu | Lựa chọn (`int`, từ 1 đến 5) | Thực hiện chức năng tương ứng | `Lỗi: Vui lòng chọn số từ 1 đến 5` |

## 2. Luồng chương trình

1. Khởi tạo `principal = None` và `rate_bp = None` để xác định người dùng chưa nhập tiền gửi và lãi suất.
2. Hiển thị menu gồm 5 chức năng.
3. Nhận lựa chọn từ bàn phím và kiểm tra lựa chọn phải là số nguyên từ 1 đến 5.
4. Xử lý theo lựa chọn:
   - **Chức năng 1:** Nhập tiền gửi, kiểm tra bằng `parse_money()`, nhập lãi suất, kiểm tra bằng `parse_rate()`. Nếu hợp lệ, lưu hai giá trị vào biến `principal` và `rate_bp`.
   - **Chức năng 2:** Kiểm tra đã nhập thông tin chưa. Nhập số tháng từ 1 đến 600, gọi `balance_after()` và in số dư.
   - **Chức năng 3:** Kiểm tra đã nhập thông tin chưa. Nhập tiền mục tiêu, gọi `months_to_reach()` và in số tháng cần thiết. Nếu không thể đạt mục tiêu hoặc vượt quá 600 tháng thì xử lý `ValueError`.
   - **Chức năng 4:** Kiểm tra đã nhập thông tin chưa. Nhập số năm từ 1 đến 50, gọi `yearly_table()` và in số dư cuối mỗi năm.
   - **Chức năng 5:** In thông báo thoát và kết thúc vòng lặp.
5. Sử dụng `try-except` để bắt lỗi `ValueError`. Khi dữ liệu không hợp lệ, in thông báo lỗi và quay lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after(principal, rate_bp, months)` | Khi `months == 0`, trả về số dư hiện tại. | Tính lãi tháng: `principal * rate_bp // 120000`. Cộng lãi vào số dư rồi gọi lại hàm với `months - 1`. | Mỗi lần gọi, số tháng giảm 1. Khi số tháng bằng 0, hàm trả về kết quả. |
| `months_to_reach(principal, rate_bp, target, months)` | Khi `principal >= target`, trả về số tháng hiện tại. | Tính tiền lãi tháng, cộng vào số dư rồi gọi lại hàm với số dư mới và `months + 1`. | Số dư tăng cho đến khi đạt mục tiêu. Nếu tiền lãi bằng 0 thì báo lỗi ngay. Nếu đã dùng hết 600 tháng mà chưa đạt thì báo lỗi giới hạn. |
| `yearly_table(principal, rate_bp, years)` | Khi `years == 0`, trả về danh sách rỗng `[]`. | Gọi `balance_after()` để tính số dư sau 12 tháng, đưa kết quả vào danh sách rồi gọi lại `yearly_table()` với số dư mới và `years - 1`. | Mỗi lần gọi, số năm giảm 1. Khi số năm bằng 0, hàm trả về danh sách đã xây dựng. |

### Giải thích công thức tính lãi

Lãi suất được lưu bằng điểm cơ bản:

- 6,5%/năm tương ứng 650 điểm cơ bản.
- Lãi một tháng được tính bằng số dư nhân điểm cơ bản rồi chia nguyên cho 120000.
- Phần lãi được cộng vào gốc để làm số dư tính lãi cho tháng tiếp theo.

Ví dụ với 100.000.000đ và lãi suất 6,5%/năm:

- Lãi tháng đầu: `100000000 * 650 // 120000 = 541666`.
- Số dư sau tháng đầu: `100000000 + 541666 = 100541666`.

Việc sử dụng phép chia nguyên `//` giúp số tiền luôn là số nguyên đồng và phần lẻ được làm tròn xuống.

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Python có giới hạn độ sâu đệ quy mặc định khoảng 1000 lần gọi. Nếu đệ quy quá sâu, chương trình có thể phát sinh lỗi `RecursionError`.

Trong hàm `months_to_reach()`, đề bài quy định giới hạn tối đa 600 tháng:

- Nếu số dư ban đầu đã đạt mục tiêu, hàm trả về 0 tháng.
- Nếu số dư không tăng do tiền lãi tháng bằng 0, hàm phát sinh `ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")`.
- Nếu sau 600 tháng vẫn chưa đạt mục tiêu, hàm phát sinh `ValueError("Cần hơn 600 tháng để đạt mục tiêu")`.

Nhờ giới hạn này, số lần gọi đệ quy của `months_to_reach()` được kiểm soát, tránh đệ quy vô hạn và giảm nguy cơ `RecursionError`.

Hàm `balance_after()` cũng có giới hạn đầu vào tối đa 600 tháng nên độ sâu đệ quy được kiểm soát. Hàm `yearly_table()` nhận tối đa 50 năm, tương ứng tối đa 50 lần gọi đệ quy của chính hàm này.

**Kết luận:** Ba hàm tính toán đều sử dụng đệ quy, không sử dụng vòng lặp. Mỗi hàm có điều kiện dừng rõ ràng; riêng `months_to_reach()` có thêm cơ chế xử lý số dư không tăng và giới hạn 600 tháng để đảm bảo chương trình kết thúc an toàn.