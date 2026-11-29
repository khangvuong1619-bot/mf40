# Bản đặc tả XAU-01 (XAUUSD, D1) — BẢN NHÁP để chủ dự án chốt

> Lưu ý trung thực (bắt buộc đọc): các con số backtest thăm dò đã được xem ngày 29/11/2026 TRƯỚC khi điền file này.
> Vì vậy ngưỡng dưới đây KHÔNG còn là "viết trước" đối với dữ liệu cũ. Nó chỉ có giá trị đối với **dữ liệu mới**
> (từ nến 30/11/2026 trở đi) và với demo tiến về phía trước. Không chỉnh ngưỡng sau khi thấy kết quả mới.
> Mọi dòng có chữ **[CHỐT]** là chỗ bạn xác nhận hoặc đổi.

- **Giả thuyết kinh tế:** giá vàng có xu hướng dai dẳng theo chu kỳ vĩ mô (lãi suất thực, USD, rủi ro địa chính trị);
  khi giá đóng cửa duy trì trên trung bình 200 phiên thì xu hướng tăng có khả năng tiếp diễn. **[CHỐT]** (đây mới là giả thuyết, chưa có bằng chứng.)
- **Dữ liệu:** XAUUSD D1 từ MT5 demo, chỉ nến đã đóng; múi giờ máy chủ đã đo ngày __/__/____ **[CHỐT]**.
- **Tín hiệu (nến đã đóng i-1):** `close > SMA(200)` thì giữ mua; ngược lại đứng ngoài. Chỉ mua (long-only).
- **Khớp lệnh:** giá mở nến i (shift(1)); thoát khi tín hiệu hết cũng ở giá mở.
- **SL:** 3 × ATR(20) tại nến tín hiệu, cố định suốt lệnh. Chạm SL thì đứng ngoài tới khi có tín hiệu mới ở phiên sau.
- **Cỡ lệnh (EA):** rủi ro 1% equity tại SL, làm tròn XUỐNG theo `volume_step`; dưới `volume_min` thì bỏ.
- **Chi phí:** nửa spread trung bình + 1 bp mỗi chiều; luôn chạy thêm bản **gấp đôi**; swap tính riêng nếu có số liệu thật. **[CHỐT con số bp từ spread nến thật]**
- **Mốc so sánh bắt buộc:** Buy & Hold (đã có trong `backtest_csv.py`).
- **Chia dữ liệu:** kiểm cũ = toàn bộ CSV đã tải đến 27/11/2026 (đã bị xem). Kiểm mới = nến từ 30/11/2026 trở đi (chưa xem). **[CHỐT ngày bắt đầu]**
- **Số biến thể được phép thử:** 1 (SMA200, ATR20, ×3). Không dò tham số khác trên dữ liệu đã xem. Mọi lần chạy ghi vào `reports/so-thu.md`.
- **Điều kiện dừng nghiên cứu:** xem `reports/dieu-kien-dung.md`.
