# Tổng kết Tuần 11 — Page Object Model & Kết thúc môn (HoangNH - W1)

## 1. Cấu trúc Page Object Model đã tổ chức lại (T5–T10)
Toàn bộ các bài kiểm thử của **HoangNH (W1)** từ Tuần 5 đến Tuần 10 đã được tái cấu trúc theo **Page Object Model (POM)** trong `tuan-11/t11-HoangNH/`:
- `conftest.py`: Fixture `driver` dùng chung cho toàn bộ test suite.
- `locators.py`: Tập trung toàn bộ locator của 8 màn hình (`LoginPageLocators`, `InputsPageLocators`, `KeyPressesPageLocators`, `DynamicLoadingPageLocators`, `HoversPageLocators`, `HorizontalSliderPageLocators`, `TablesPageLocators`, `JQueryMenuPageLocators`).
- `pages/`: `BasePage` và các lớp trang (`LoginPage`, `InputsPage`, `KeyPressesPage`, `DynamicLoadingPage`, `HoversPage`, `HorizontalSliderPage`, `TablesPage`, `JQueryMenuPage`).
- `tests/`: 23 test case phủ đủ Đăng nhập (T5) + 5 chức năng (T6–T10), bao gồm cả các trường hợp âm tính/biên.

## 2. Kết quả chạy ổn định 3 lần liên tiếp & Báo cáo HTML
Lệnh chạy:
```bash
pytest -v tuan-11/t11-HoangNH/tests --html=tuan-11/t11-HoangNH/report.html --self-contained-html
```
- **Lần 1:** `23 passed in 225.03s (0:03:45)`
- **Lần 2:** `23 passed in 258.86s (0:04:18)`
- **Lần 3:** `23 passed in 232.76s (0:03:52)`
- **Báo cáo HTML:** `tuan-11/t11-HoangNH/report.html`

## 3. Tổng kết cá nhân (HoangNH)

### 3 điều học được
1. **Chờ tường minh (`WebDriverWait` + `expected_conditions`) là yếu tố quyết định độ ổn định:** Các lỗi `NoSuchElementException` hoặc `ElementNotInteractableException` khi trang tải lại hoặc phần tử xuất hiện động đều được giải quyết triệt để khi dùng đúng điều kiện chờ (`visibility_of_element_located`, `element_to_be_clickable`, `url_contains`, kiểm tra đổi `class` khi sort bảng).
2. **Tổ chức theo Page Object Model giúp bảo trì code rất gọn:** Khi tách riêng `locators.py`, `BasePage` và từng `<Trang>Page`, file test chỉ còn mô tả kịch bản nghiệp vụ dễ đọc; nếu giao diện web đổi `id`/selector thì chỉ cần sửa đúng 1 chỗ trong `locators.py`.
3. **Kiểm thử cần cả trường hợp đúng lẫn trường hợp sai/biên:** Bổ sung các test case âm tính (đăng nhập sai, timeout khi chờ ngắn, click link ẩn chưa hover, giới hạn biên slider, email không tồn tại trong bảng, menu disabled) giúp phát hiện hành vi ngoài mong đợi thực tế hơn.

### 1 điều còn khó
- Một số tương tác phụ thuộc vào hệ điều hành/trình duyệt (như `ActionChains` kéo slider theo pixel hoặc gửi phím đặc biệt `Keys.ENTER` trên form `<input>`) dễ cho kết quả khác nhau giữa các phiên bản Chrome/OS nếu không kiểm thử kỹ và chuẩn hóa.

### 1 điều muốn tìm hiểu thêm
- Tích hợp **GitHub Actions (CI/CD)** chạy tự động bộ `pytest` ở chế độ `headless` mỗi khi team push code hoặc tạo Pull Request, kèm lưu `report.html` làm artifact để kiểm tra hồi quy tự động.

## 4. Trả lời câu hỏi phần đọc (GitHub Actions – Quickstart)
- **Câu hỏi:** *Làm thế nào để bài kiểm thử tự chạy mỗi lần team đẩy code?*
- **Trả lời:** Tạo file workflow YAML trong thư mục `.github/workflows/` (ví dụ `.github/workflows/ci.yml`) với trigger `on: [push, pull_request]`, cài đặt Python + các thư viện (`selenium`, `pytest`, `pytest-html`), cấu hình Chrome chạy chế độ `--headless=new` và chạy lệnh `pytest`. Khi đó mỗi lần thành viên push code lên GitHub, workflow sẽ tự động chạy toàn bộ bộ kiểm thử và báo kết quả Pass/Fail ngay trên commit/PR.
