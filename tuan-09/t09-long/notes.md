# W1 — Tuần 9: Bảng dữ liệu sắp xếp được

## Thông tin bài
- Chức năng 4: Dữ liệu và trạng thái đặc biệt.
- Bài: Bảng dữ liệu sắp xếp được (Sortable Data Tables).
- Trang demo: https://the-internet.herokuapp.com/tables
- Nhánh tuần: `week-09`.
- Nhóm: W1.
- Nội dung: Selenium Python, `find_elements`, `By.XPATH`, `By.CSS_SELECTOR`, `By.TAG_NAME`, đọc `text`, `click` và sắp xếp dữ liệu.

## Mục tiêu
Kiểm tra bảng hiển thị, cấu trúc hàng/cột, khả năng đọc dữ liệu, thứ tự dữ liệu và liên kết thao tác. Bộ kiểm thử cần chạy ổn định trên Chrome headless.

## Các test hiện có trong `test_tables.py`
1. `test_table_display`: kiểm tra có hai bảng và chúng đều hiển thị.
2. `test_table_structure`: kiểm tra mỗi bảng có sáu cột, bốn dòng và sáu ô mỗi dòng.
3. `test_extract_table_data`: kiểm tra tiêu đề và các họ Smith, Bach, Doe, Conway.
4. `test_sort_last_name`: sắp xếp họ lấy từ bảng bằng Python.
5. `test_sort_due_amount`: chuyển Due thành số và kiểm tra thứ tự tăng dần.
6. `test_edit_delete_links`: kiểm tra mỗi dòng có liên kết `edit` và `delete`.

## Việc cần rà soát
- Hai test `sort` hiện sắp xếp dữ liệu bằng Python, chưa bấm tiêu đề cột để kiểm tra chức năng sắp xếp trực tiếp trên trang. Xác nhận yêu cầu bài và bổ sung thao tác giao diện nếu cần.
- Rà soát trường hợp nhập dữ liệu sai hoặc thao tác sai phù hợp với chức năng; ghi nhận lỗi, nguyên nhân và cách sửa.
- Chạy toàn bộ bài kiểm thử ba lần liên tiếp, ghi kết quả vào `run_log.md`.

## Chạy kiểm thử
Tại PowerShell trong thư mục `t09-long`, chạy:

```powershell
pytest -v test_tables.py
```

Pytest nhận diện hàm bắt đầu bằng `test_`. Nếu báo `collected 0 items`, kiểm tra nội dung file và tên hàm.
