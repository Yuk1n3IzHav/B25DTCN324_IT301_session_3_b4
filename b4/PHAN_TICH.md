# PHÂN TÍCH TGDĐ SALES BOARD CLI

## 1. Input / Output

| Chức năng / hàm | Input | Output |
|---|---|---|
| `make_staff()` | Không có | Bản sao dữ liệu 5 nhân viên mẫu |
| `find_staff(staff, code)` | Bảng nhân viên, mã cần tìm | Nhân viên tương ứng hoặc `None` |
| `add_sales(staff, code, amount_text)` | Mã nhân viên, doanh số đơn mới dạng chuỗi | Nhân viên sau cập nhật; báo lỗi nếu mã không tồn tại hoặc doanh số không phải số nguyên dương |
| `remove_staff(staff, code)` | Mã nhân viên nghỉ việc | Nhân viên bị xóa; báo lỗi nếu không tìm thấy |
| `ranking(staff)` | Bảng nhân viên | Danh sách mới xếp doanh số giảm dần, không đổi bảng gốc |
| `best_and_worst(staff)` | Bảng nhân viên | Cặp nhân viên cao nhất và thấp nhất; bảng rỗng trả `(None, None)` |
| `count_kpi(staff, threshold_text)` | Ngưỡng KPI dạng chuỗi | Số nhân viên có doanh số lớn hơn hoặc bằng ngưỡng |
| `average_sales(staff)` | Bảng nhân viên | Doanh số trung bình; bảng rỗng trả `None` |

## 2. Xử lý trường hợp thường và bẫy dữ liệu

- **Xem bảng:** chọn thứ tự gốc thì in trực tiếp `staff`; chọn xếp hạng thì in kết quả `ranking(staff)`. Khi doanh số bằng nhau, người đứng trước trong bảng gốc đứng trước trong xếp hạng.
- **Cập nhật:** nhập mã và doanh số mới. Mã được chuẩn hóa bằng cách bỏ khoảng trắng hai đầu và chuyển thành chữ hoa. Nếu không có mã, báo `Không có nhân viên <MÃ>`. Nếu doanh số là `0`, số âm, số thập phân hoặc chữ, báo `Doanh số phải là số nguyên dương`; bảng không bị thay đổi.
- **Xóa:** xóa đúng nhân viên theo mã và giữ nguyên thứ tự các nhân viên còn lại. Mã không tồn tại thì báo `Không có nhân viên <MÃ>`.
- **Cao nhất / thấp nhất:** duyệt bảng một lần. Chỉ cập nhật khi gặp doanh số lớn hơn hoặc nhỏ hơn, vì vậy nếu bằng nhau sẽ giữ người xuất hiện trước.
- **Thống kê KPI:** đếm cả nhân viên có doanh số đúng bằng ngưỡng. Ngưỡng không phải số nguyên dương thì báo `Ngưỡng KPI phải là số nguyên dương`.
- **Doanh số trung bình:** tính tổng chia số nhân viên và hiển thị một chữ số thập phân, đổi dấu chấm thành dấu phẩy, ví dụ `104,0 triệu`.
- **Bảng rỗng:** xem bảng, tìm cao nhất/thấp nhất và thống kê đều in `Chưa có nhân viên nào.`; không thực hiện phép chia cho 0.
- **Menu phụ sai:** in `Lựa chọn không hợp lệ.`. **Menu chính sai:** in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Chương trình tiếp tục chạy sau lỗi.
- **Thoát:** in `Đã chốt bảng doanh số. Tạm biệt!`.

## 3. Luồng chương trình

1. Khởi tạo `staff = make_staff()`.
2. Hiển thị menu chính và nhận lựa chọn.
3. Gọi menu phụ tương ứng với chức năng xem, cập nhật hoặc thống kê; xử lý riêng chức năng tìm cao nhất/thấp nhất.
4. Nếu dữ liệu nhập sai, in thông báo lỗi và quay lại menu.
5. Nếu bảng rỗng ở chức năng xem, tìm cao nhất/thấp nhất hoặc thống kê, in thông báo bảng rỗng.
6. Chọn chức năng 5 thì in lời chào tạm biệt và kết thúc.

## 4. Xếp hạng: `sort()` và `sorted()`

- `list.sort()` sắp xếp trực tiếp list ban đầu, làm thay đổi thứ tự bảng gốc; trả về `None`.
- `sorted()` tạo và trả về một list mới, không thay đổi list ban đầu; cần bộ nhớ phụ cho danh sách kết quả.
- Chọn `sorted(staff, key=lambda person: person[2], reverse=True)` vì yêu cầu không thay đổi thứ tự bảng gốc. `sorted()` ổn định nên các nhân viên có doanh số bằng nhau vẫn giữ thứ tự ban đầu.
- Độ phức tạp sắp xếp: thời gian `O(n log n)`, bộ nhớ phụ `O(n)` cho danh sách kết quả.

## 5. Cao nhất và thấp nhất trong một lượt

`best_and_worst()` khởi tạo cả hai biến bằng nhân viên đầu tiên, sau đó duyệt từng nhân viên còn lại. Mỗi nhân viên chỉ cần tối đa hai phép so sánh. Dùng điều kiện `>` và `<` thay vì `>=` và `<=` để giữ người đứng trước khi bằng doanh số.

- **Thời gian:** `O(n)` vì mỗi nhân viên được xét đúng một lần.
- **Bộ nhớ phụ:** `O(1)` vì chỉ lưu hai tham chiếu `best` và `worst`.
- **So với sắp xếp rồi lấy đầu/cuối:** sắp xếp tốn `O(n log n)` thời gian và bộ nhớ phụ cho danh sách kết quả; cách duyệt một lượt nhanh hơn, ít bộ nhớ hơn và đúng yêu cầu không sắp xếp.

