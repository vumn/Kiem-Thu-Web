import os
import time


def wait_for_file(directory: str, filename: str, timeout: float = 15.0, poll_interval: float = 0.5) -> str | None:
    """Chờ đến khi file tải xuống hoàn tất (không còn đuôi .crdownload) trong thư mục đích."""
    file_path = os.path.join(directory, filename)
    temp_path = f"{file_path}.crdownload"
    end_time = time.time() + timeout

    while time.time() < end_time:
        if os.path.exists(file_path) and not os.path.exists(temp_path) and os.path.getsize(file_path) > 0:
            return file_path
        time.sleep(poll_interval)
    return None

