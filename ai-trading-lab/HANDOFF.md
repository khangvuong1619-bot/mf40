# Bàn giao: từ phiên Claude cloud sang Claude Code trên laptop

Đọc file này trước, rồi đọc AGENTS.md. Mục tiêu của chủ dự án: học và thực hành quy trình AI trading kỷ luật (giáo trình Trade Lab) cho XAUUSD, USOIL, BTCUSD, **chỉ tài khoản MT5 DEMO**.

## Vai trò
- Claude Code trên laptop: người làm chính, **duy nhất được sửa code**.
- Codex (chỉ đọc) và Antigravity/agy (plan mode): soát và phản biện, không sửa file.
- Phiên cloud: soạn kế hoạch, đối chiếu kết quả khi chủ dự án dán vào. Không truy cập được laptop.

## Đã có trong repo (nhánh claude/jolly-cray-ypidla)
- src/: lot.py, rui_ro.py, de_xuat.py, backtest_mini.py, backtest_csv.py, xuat_mt5.py (chỉ đọc, fail-closed nếu không phải demo).
- tests/ (59 test đạt khi chạy ở cloud), mql5/XAU01_Demo.mq5 (EA chỉ demo, chưa kiểm chứng đầy đủ).
- chay_tat_ca.ps1, dieu_phoi.ps1, mo_3_khung.ps1, prompts/, BAI_TAP.md, HUONG_DAN_MT5.md.

## Đã chạy trên laptop (theo báo cáo của phiên laptop, chưa commit)
- Backtest 3 mã đã chạy; Sharpe tham khảo: XAUUSD ~0,55 (còn ~0,37 nếu áp swap), BTCUSD ~0,70 (còn ~0,62). CSV XAUUSD và USOIL thiếu nến thứ Sáu 27/11.
- QUAN TRỌNG: backtest chạy khi specs/XAU-01.md và reports/dieu-kien-dung.md còn trống => kết quả chỉ là **thăm dò**, không phải kiểm chứng "viết trước". Cần điền ngưỡng, ghi rõ đã thấy kết quả thăm dò, rồi kiểm trên dữ liệu MỚI hoặc demo tiến về phía trước.
- Thư mục MT5 Experts của máy có EA khác (AI_CENT_*, SweepH4_EA): không đụng.

## Việc đang chờ chủ dự án quyết
1. Commit reports/bao-cao-chay-may.md và reports/so-thu.md (không commit bien-dich-ea.log, data/*_chi_phi.txt; thêm vào .gitignore). Xóa thông tin cá nhân nếu có.
2. Push: chỉ lên nhánh claude/jolly-cray-ypidla, sau khi chủ dự án đọc báo cáo.
3. Sửa lỗi EA (đã nêu trong báo cáo laptop). Kill switch: khóa lệnh MỚI khi lỗ ngày >= 2%, giữ SL; đóng cả vị thế là tầng khác do chủ dự án quyết. Chọn một cách tính vốn đầu ngày, ghi vào đặc tả và có test.

## Chưa làm
Strategy Tester; spec riêng USOIL và BTC; tỉ trọng giữa các mã; kiểm rollover dầu; 6 phương pháp định lượng khác của giáo trình; 3 AI Skills; luồng đề xuất -> duyệt Telegram -> lệnh demo.

## Luật cứng
Chỉ DEMO. Không đặt lệnh ngoài EA demo. Không đọc mật khẩu/.env. Không sửa config/nguong.json, tests/, AGENTS.md để qua bài. Không báo "có lợi thế" khi chưa có dữ liệu mới và Strategy Tester. Không commit/push khi chưa hỏi chủ dự án. Không bật chế độ auto.
