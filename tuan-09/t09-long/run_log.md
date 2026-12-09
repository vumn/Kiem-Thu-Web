# Nhật ký chạy kiểm thử — W1, Tuần 9

- **Bài:** Chức năng 4 — Bảng dữ liệu sắp xếp được.
- **Nhánh:** `week-09`.
- **File:** `test_tables.py`.
- **Lệnh:** `pytest -v test_tables.py`.
- **Môi trường theo log:** Windows, Python 3.12.9, pytest 9.2.0.
- **Tổng quan:** 6 test được thu thập; cả 6 đều PASSED trong cả bốn lượt chạy được cung cấp.

## Kết quả từng lần chạy

| Lần | Kết quả | Thời gian | Trạng thái |
|---|---:|---:|---|
| 1 | 6 passed, 0 failed | 40.21 giây | Thành công |
| 2 | 6 passed, 0 failed | 32.76 giây | Thành công |
| 3 | 6 passed, 0 failed | 33.01 giây | Thành công |
| 4 | 6 passed, 0 failed | 32.73 giây | Thành công |

## Các test đều đạt

- `test_table_display`
- `test_table_structure`
- `test_extract_table_data`
- `test_sort_last_name`
- `test_sort_due_amount`
- `test_edit_delete_links`

Ba lần chạy liên tiếp cuối đều thành công, đáp ứng yêu cầu chạy ba lần liên tiếp theo log đã gửi. Không có lỗi hoặc nguyên nhân lỗi cần ghi nhận trong các lượt này.

## Ghi nhận

Kết quả trên xác nhận bộ sáu test hiện tại chạy ổn định qua bốn lượt trong môi trường nêu trên. Hai test sắp xếp đang kiểm tra thứ tự dữ liệu được sắp xếp bằng Python sau khi trích xuất; log này không xác nhận thao tác bấm tiêu đề để sắp xếp trực tiếp trên giao diện.
