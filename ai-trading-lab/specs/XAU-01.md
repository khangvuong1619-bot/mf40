# Bản đặc tả chiến lược XAU-01 (điền TRƯỚC khi nhìn kết quả)

> Mẫu theo bài 21/27. Mọi chỗ trống phải điền bằng SỐ. Không dùng từ "mạnh", "yếu", "đẹp".

- **Giả thuyết kinh tế (vì sao có lợi thế?):** ...
- **Dữ liệu:** XAUUSD D1 từ MT5 demo, múi giờ máy chủ = UTC+__ (đã đo ngày __/__/____).
- **Tín hiệu (nến đã đóng):** ...
- **Khớp lệnh:** ở mở phiên kế tiếp (shift(1)), không dùng giá đóng cửa của chính nến tín hiệu.
- **SL / TP:** SL = ___ × ATR(__); TP = ___.
- **Cỡ lệnh:** rủi ro ___% vốn tại SL; lot làm tròn XUỐNG; dưới volume_min thì bỏ.
- **Chi phí giả định:** spread+trượt giá ___ bp mỗi vòng; chạy thêm bản gấp đôi.
- **Chia dữ liệu:** huấn luyện __–__, kiểm __–__ (không đụng vào trước khi chốt tham số).
- **Số biến thể sẽ thử tối đa:** ___ (ghi sổ mọi lần thử, kể cả xấu).
- **Điều kiện dừng nghiên cứu:** xem `reports/dieu-kien-dung.md`.
