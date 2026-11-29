# Điều kiện dừng XAU-01 — BẢN NHÁP để chủ dự án chốt (mục **[CHỐT]**)

> Dữ liệu thăm dò đã được xem ngày 29/11/2026 trước khi viết file này. Ngưỡng chỉ có hiệu lực với dữ liệu mới
> (từ 30/11/2026) và với demo tiến về phía trước. Không sửa ngưỡng sau khi thấy kết quả mới. Agent không được sửa file này.

## A. Dừng nghiên cứu (đo bằng `python -m src.backtest_csv`, bản phí gấp đôi, dữ liệu MỚI)
1. Sharpe nửa sau sau phí gấp đôi ≤ 0 → **dừng ý tưởng**.
2. Sharpe toàn kỳ (phí gấp đôi) < Sharpe Buy & Hold **và** MaxDD không thấp hơn Buy & Hold → **dừng** (không có lý do giữ chiến lược phức tạp hơn).
3. Sharpe > 2 trên nến ngày → **nghi bug nhìn trước**, kiểm lại trước khi tin bất cứ điều gì.
4. Số lần vào lệnh < 30 trên dữ liệu mới → **chưa đủ mẫu**, không kết luận gì, tiếp tục chờ. **[CHỐT]** (bộ đếm số lần vào lệnh chưa có trong code.)
5. Qua cả 4 điều trên **vẫn chưa phải bằng chứng có lợi thế** (đã đo: luật 1 một mình bỏ lọt nhiều trường hợp ngẫu nhiên).

## B. Dừng vận hành demo (kill switch)
- Lỗ ngày ≥ 2% equity đầu ngày → khóa lệnh MỚI hết ngày; SL của lệnh đang có giữ nguyên (đã có trong EA, chưa biên dịch/kiểm chứng).
- Sụt từ đỉnh đường vốn demo ≥ 20% → dừng toàn bộ, xem lại hệ thống. **[CHỐT]**
- Không đọc được thông số mã, hoặc dữ liệu cũ hơn 2 phiên → không vào lệnh (fail-closed).
- Độ hụt thực tế so với backtest (Implementation Shortfall) tăng liên tục 4 tuần liền → dừng, kiểm giờ chốt nến và phí. **[CHỐT]**

## C. Khi nào được nghĩ tới bước tiếp theo
- Chỉ sau ít nhất **3 tháng** demo có nhật ký đầy đủ, không chạm điều kiện dừng nào ở trên. Quyết định do bạn viết và ký, không do AI.
- Không chuyển sang tài khoản thật chỉ vì kết quả đẹp ngắn hạn.
