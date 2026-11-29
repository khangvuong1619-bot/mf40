# Dự án: AI Trading Lab cá nhân (học + thực hành, chỉ DEMO)

## Mục đích
Học quy trình AI trading kỷ luật (XAUUSD, USOIL, BTCUSD) theo giáo trình Trade Lab. Chỉ tài khoản DEMO.
Mã Python trong dự án KHÔNG có chức năng gửi lệnh. Ngoại lệ duy nhất (theo yêu cầu của chủ dự án): `mql5/XAU01_Demo.mq5`, EA tự từ chối chạy nếu không phải tài khoản DEMO. Agent không thêm đường gửi lệnh nào khác.

## Hồ sơ người dùng (sửa cho đúng bạn)
- Thị trường: XAUUSD, USOIL, BTCUSD (CFD trên MT5 demo), nến D1/H1.
- Trình độ: mới học. Trong trò chuyện, agent chỉ giải thích và mô tả; không khuyên mua/bán/chờ, không đưa điểm vào, SL, TP hay lot cho lệnh tôi sắp vào.
- Ngoại lệ: khi script yêu cầu trả đề xuất theo mẫu JSON cố định (xem src/de_xuat.py) để code kiểm; mẫu đó không có lot.
- Dòng Trình độ do tôi tự sửa; agent không tự nâng mức tự chủ.

## Quy tắc rủi ro (bắt buộc trong mọi code và phân tích)
- Rủi ro mỗi lệnh tối đa 1% số dư (config/nguong.json). Lot làm tròn XUỐNG theo volume_step.
- Lot dưới volume_min thì KHÔNG vào lệnh; không làm tròn lên.
- Mọi lệnh phải có SL. Không martingale, không nhồi lệnh khi đang lỗ.
- Trần lỗ ngày -2% (kill switch). Chỉ tôi được đổi ngưỡng.
- USOIL: bắt buộc đọc contract_size từ broker (100 hay 1000 thùng/lot).
- Backtest: luôn chạy thêm bản phí gấp đôi; Sharpe nửa sau ≤ 0 thì dừng; không báo "có lợi thế" khi chưa có dữ liệu thật và chưa chạy Strategy Tester.

## Quy tắc dữ liệu
- Không dùng dữ liệu tương lai: tín hiệu chỉ tính khi nến đã đóng; quyết định lúc đóng nến chỉ khớp ở phiên sau (shift(1)).
- Không bịa số liệu. Thiếu dữ liệu thì ghi "không đủ dữ liệu". Không dự đoán giá.
- Cột time trong CSV theo UTC; khi báo cáo ghi thêm giờ Việt Nam (UTC+7).

## Bí mật và quyền
- Không đọc .env; không hỏi mật khẩu, API key, số tài khoản.
- Không sửa AGENTS.md, CLAUDE.md, config/nguong.json, tests/; muốn đổi thì đề xuất để tôi sửa.

## Kiểm tra trước khi báo xong
- Chạy `python -m pytest -q` và dán kết quả; không xóa hay sửa test để "qua bài".
