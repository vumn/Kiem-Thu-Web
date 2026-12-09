# Ghi chú Tuần 10 — Trình bày Vòng 2 và Chức năng 5 (HoangNH - W1)

## 1. Chức năng 5 (W1): Menu nhiều cấp (JQuery UI Menus)

- **Trang kiểm thử:** `https://the-internet.herokuapp.com/jqueryui/menu`
- **File kiểm thử:** `tuan-10/t10-HoangNH/test_jquery_ui_menu.py`
- **Kỹ thuật sử dụng:** `ActionChains` để rê chuột, `WebDriverWait` kết hợp `EC.visibility_of_element_located` để chờ phần tử hiển thị, cùng các thao tác `get_attribute(...)` và `click`.
- **Các trường hợp đã kiểm thử:**
  1. Rê chuột vào `Enabled`, chọn `Back to JQuery UI` và xác nhận trang được chuyển đến `/jqueryui`.
  2. Di chuyển lần lượt qua `Enabled` và `Downloads`, sau đó xác nhận các mục `PDF`, `CSV`, `Excel` xuất hiện và có `href` hợp lệ.
  3. Kiểm tra mục `Disabled` có các thuộc tính `ui-state-disabled` và `aria-disabled="true"`, đồng thời không hiển thị menu con khi rê chuột vào.

## 2. Trả lời câu hỏi về Page Object Model

- **Câu hỏi:** Nếu trang web thay đổi `id` của một phần tử, cần cập nhật những vị trí nào trong code?
- **Trả lời:** Khi locator được khai báo riêng trong từng file `test_*.py`, mọi file và hàm kiểm thử sử dụng `id` đó đều cần được cập nhật. Nếu áp dụng Page Object Model (POM), locator của từng trang được tập trung trong Page Object tương ứng, chẳng hạn `locators.py` hoặc lớp `LoginPage`. Khi `id` thay đổi, chỉ cần sửa locator tại đó; các test case có thể giữ nguyên.

## 3. Những điểm cần cải thiện sau Vòng 2 để chuẩn bị cho Tuần 11

1. **Áp dụng Page Object Model:** Các test hiện còn lặp lại phần khởi tạo `webdriver.Chrome()` và khai báo locator. Trong Tuần 11, nên tập trung phần dùng chung vào `BasePage`, các lớp page tương ứng như `LoginPage` và `<Trang>Page`, cùng fixture trong `conftest.py`.
2. **Chuẩn hóa tên file và cách khởi chạy test:** Một số file, như `dynamic_loading_1.py` và `test.py`, chưa theo quy ước `test_*.py`. Ngoài ra, việc khởi tạo `webdriver.Chrome()` ở cấp cao nhất thay vì dùng fixture có thể khiến `pytest` lỗi khi thu thập test từ toàn bộ thư mục.
3. **Điều chỉnh cấu hình `pytest` để tránh trùng tên module:** Khi chạy test của nhiều tuần cùng lúc, các file cùng tên như `test_login.py` hoặc `test_hover.py` có thể gây lỗi `import file mismatch`. Có thể xử lý bằng cách cấu hình `--import-mode=importlib` trong `pytest.ini` hoặc đặt tên file phân biệt theo thành viên hay chức năng.
