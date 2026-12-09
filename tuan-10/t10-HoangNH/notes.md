# Ghi chú Tuần 10 — Trình bày Vòng 2 & Chức năng 5 (HoangNH - W1)

## 1. Chức năng 5 (W1): Menu nhiều cấp (JQuery UI Menus)
- **Trang kiểm thử:** `https://the-internet.herokuapp.com/jqueryui/menu`
- **File code:** `tuan-10/t10-HoangNH/test_jquery_ui_menu.py`
- **Kỹ thuật áp dụng:** `ActionChains` (`move_to_element`, `perform`), `WebDriverWait` + `EC.visibility_of_element_located`, `get_attribute("href" / "class" / "aria-disabled")`, `click`.
- **Các kịch bản đã kiểm thử:**
  1. Rê chuột vào `Enabled` -> bấm `Back to JQuery UI` -> kiểm tra điều hướng sang `/jqueryui`.
  2. Rê chuột qua 2 cấp `Enabled -> Downloads` -> kiểm tra 3 mục con `PDF`, `CSV`, `Excel` hiển thị và có `href` hợp lệ.
  3. Trường hợp âm tính: kiểm tra mục `Disabled` có `ui-state-disabled`, `aria-disabled="true"` và không mở menu con khi rê chuột vào.

## 2. Trả lời câu hỏi phần đọc tài liệu (Page Object Models)
- **Câu hỏi:** *Nếu trang web đổi id của một phần tử, team phải sửa những chỗ nào trong code?*
- **Trả lời:**
  - Nếu viết test theo cách thông thường (đặt locator trực tiếp trong từng file `test_*.py`), khi một phần tử đổi `id`, team phải tìm và sửa ở **tất cả các file test và các hàm test** có sử dụng `id` đó.
  - Nếu tổ chức code theo **Page Object Model (POM)**, toàn bộ locator của mỗi trang được gom vào một lớp/file riêng (ví dụ `locators.py` hoặc `LoginPage`). Khi giao diện đổi `id`, team **chỉ cần sửa đúng 1 chỗ duy nhất** trong Page Object tương ứng mà không phải chạm vào các file test case.

## 3. Góp ý & Điểm cần hoàn thiện sau Vòng 2 (chuẩn bị cho Tuần 11)
1. **Tổ chức lại code theo Page Object Model (POM):** Hiện tại các file test của từng tuần đang lặp lại nhiều đoạn khởi tạo `webdriver.Chrome()` và khai báo locator rời rạc; sang Tuần 11 cần gom về `BasePage`, `LoginPage`, `<Trang>Page` và `conftest.py` dùng chung.
2. **Thống nhất cách đặt tên file test và loại bỏ code chạy ở top-level:** Một số file của team (như `dynamic_loading_1.py`, `test.py`) chưa theo chuẩn `test_*.py` hoặc đặt `webdriver.Chrome()` ngoài fixture khiến `pytest` gặp lỗi thu thập khi chạy chung cả thư mục.
3. **Chuẩn hóa cấu hình `pytest` (`--import-mode=importlib` hoặc đặt tên file không trùng):** Khi chạy toàn bộ test của nhiều tuần bằng một lệnh duy nhất, một số thư mục trùng tên file (`test_login.py`, `test_hover.py`) dễ gây lỗi `import file mismatch` nếu không cấu hình `pytest.ini` hoặc đổi tên file phân biệt theo thành viên/chức năng.
