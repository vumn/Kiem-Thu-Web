# Ghi chú Tuần 9 — Hoàn thiện bộ kiểm thử & Tập dượt Demo

## Phần của HoangNH (W1)

### 1. Các lỗi đã phát hiện và cách sửa

1. **Lỗi thiếu lệnh chờ sau khi submit form đăng nhập (`tuan-05/t05-HoangNH/test_login.py`)**
   - **Hiện tượng:** `test_login_failed_username` và `test_login_failed_password` bị lỗi `NoSuchElementException` khi tìm phần tử `#flash` ngay sau `submit_button.click()`.
   - **Nguyên nhân:** `click()` kích hoạt gửi form và tải lại trang; `find_element(By.ID, "flash")` chạy ngay lập tức trước khi trang mới render xong thông báo lỗi.
   - **Cách sửa:** Bổ sung `WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "flash")))` cho cả hai test case đăng nhập thất bại (đồng bộ với `test_login_success`).

2. **Thiếu test case trường hợp sai ở Chức năng 2 (`tuan-07/t07-HoangNH/test_dynamic_loading_2.py`)**
   - **Hiện tượng:** Chỉ có test case thành công, test case minh họa lỗi đang bị comment.
   - **Cách sửa:** Bổ sung `test_timeout_when_wait_too_short` kiểm tra `pytest.raises(TimeoutException)` khi đặt `WebDriverWait(driver, 1)` cho phần tử mất ~5 giây mới render.

3. **Thiếu Explicit Wait sau hover và thiếu trường hợp sai ở Chức năng 3 (`tuan-08/t08-HoangNH/test_hover.py`, `test_slider.py`)**
   - **Cách sửa (`test_hover.py`):** Dùng `WebDriverWait(driver, 10).until(EC.element_to_be_clickable(...))` trước khi click link profile và `EC.url_contains(expected_url)` trước khi assert URL. Bổ sung `test_hover_link_not_clickable_without_hover` kiểm tra `ElementNotInteractableException` khi cố click link khi chưa hover.
   - **Cách sửa (`test_slider.py`):** Bổ sung `test_slider_boundary_clamp` kiểm tra giá trị slider không giảm xuống dưới `0` hoặc vượt quá `5` khi nhấn phím mũi tên liên tục.

### 2. Trả lời câu hỏi phần đọc tài liệu

1. **Selenium Python – Waits (`expected_conditions`):** *Bài kiểm thử nào của team đang chờ chưa đúng điều kiện, nên đổi sang điều kiện nào?*
   - Trong `test_login.py` (tuần 5), các test case đăng nhập sai không dùng `WebDriverWait` mà gọi thẳng `find_element`, cần đổi sang `EC.visibility_of_element_located((By.ID, "flash"))`.
   - Trong `test_hover.py` (tuần 8), sau khi rê chuột vào `.figure`, thay vì `find_element(...).click()` ngay, nên chờ `EC.element_to_be_clickable(...)` để đảm bảo link thực sự hiển thị và bấm được trước khi click, đồng thời chờ `EC.url_contains(...)` sau khi chuyển trang.

2. **Selenium – Chrome options (`headless`):** *Chạy không mở cửa sổ có giúp demo nhanh và ổn định hơn không?*
   - Chạy `--headless=new` giúp giảm chi phí vẽ giao diện của trình duyệt, chạy nhanh hơn một chút và tránh bị ảnh hưởng khi người dùng vô tình bấm nhầm vào cửa sổ trình duyệt đang test (ổn định hơn khi chạy CI/chạy nền). Tuy nhiên khi **demo trực tiếp trên lớp**, nên chạy chế độ có cửa sổ để người xem quan sát được thao tác thực tế, còn headless phù hợp để chạy kiểm tra nhanh hoặc chạy tự động.

3. **Selenium – Page Object Models:** *Tách code theo từng trang có giúp bài kiểm thử dễ sửa hơn khi giao diện thay đổi không?*
   - Có. Khi tách locator và thao tác của từng trang vào lớp Page Object riêng (ví dụ `LoginPage`, `DynamicLoadingPage`), nếu giao diện đổi `id`/`css selector` của một nút, ta chỉ cần sửa đúng 1 chỗ trong file Page Object thay vì phải tìm và sửa ở tất cả các file test case.

### 3. Ghi chú sử dụng AI

- Đã dùng AI để rà soát toàn bộ test case của `HoangNH`, phát hiện nguyên nhân `NoSuchElementException` do thiếu `WebDriverWait` ở `test_login.py`, bổ sung các test case âm tính/biên còn thiếu, và chạy kiểm chứng 3 lần liên tiếp bằng `pytest`. Kết quả đã được xác minh trực tiếp qua terminal (14/14 passed ở cả 3 lần chạy).

---

<!-- Các thành viên khác bổ sung phần ghi chú của mình bên dưới khi gộp vào week-09 -->
