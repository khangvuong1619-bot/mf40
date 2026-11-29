# Điều kiện dừng (tự viết, tự commit TRƯỚC khi nhìn kết quả; agent không được sửa)

Điền số của bạn. Dưới đây là ví dụ cấu trúc lấy từ giáo trình, chỉ để tham khảo.

## Dừng nghiên cứu (backtest)
- Nửa sau dữ liệu có Sharpe sau phí ___ bp ≤ 0 → dừng ý tưởng.
- Sharpe trên nến ngày > 2 → nghi bug nhìn trước, kiểm lại trước khi tin.
- Số lệnh < ___ → không đủ mẫu để kết luận.

## Dừng vận hành demo (kill switch)
- Lỗ trong ngày ≥ 2% vốn đầu ngày → khoá lệnh mới (đã có trong `config/nguong.json`).
- Sụt từ đỉnh ≥ ___% → dừng toàn bộ, kiểm lại hệ thống.
- Dữ liệu cũ hơn ___ giờ, hoặc không đọc được thông số mã → fail-closed, dừng.
- Độ hụt thực tế (Implementation Shortfall) tăng liên tục ___ tuần → dừng, kiểm giờ chốt nến.

## Khi nào được nghĩ tới bước tiếp theo
- Chỉ sau ít nhất ___ tháng demo có kỷ luật, nhật ký đầy đủ. Quyết định do **bạn** viết, không do AI.
