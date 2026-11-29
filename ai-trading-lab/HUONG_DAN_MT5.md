# Từ backtest sang MT5 DEMO (chạy trên máy Windows của bạn)

Trạng thái thật: Python backtest đã có test; EA `mql5/XAU01_Demo.mq5` **chưa biên dịch và chưa chạy thử** (viết ở môi trường Linux, không có MT5). Đừng tin cho tới khi bạn tự biên dịch và kiểm.

## 1. Lấy dữ liệu thật
MT5 → View → Symbols → tab **Bars** → chọn XAUUSD, D1, càng nhiều năm càng tốt → **Export Bars** (CSV). Đặt file vào `data/XAUUSD_D1.csv` (thư mục `data/*.csv` đã bị `.gitignore`).

## 2. Viết điều kiện dừng TRƯỚC khi nhìn kết quả
Điền `specs/XAU-01.md` và `reports/dieu-kien-dung.md`, commit, rồi mới chạy bước 3.

## 3. Backtest Python (phí gấp đôi tự chạy)
```
cd ai-trading-lab
python3 -m src.backtest_csv data/XAUUSD_D1.csv 3     # 3 bp mỗi chiều; thay bằng số đo từ deal demo của bạn
```
Đọc kết quả: Sharpe nửa sau ≤ 0 thì **dừng ý tưởng**; Sharpe > 2 trên nến ngày thì nghi bug. Lưu ý (đã đo bằng test): quy tắc "nửa sau Sharpe ≤ 0" một mình chặn được chưa tới nửa số trường hợp ngẫu nhiên, nên đừng coi "qua" là bằng chứng có lợi thế. Cần thêm: dữ liệu dài, nhiều giai đoạn, và ghi sổ mọi biến thể đã thử.

## 4. Đối chiếu bằng MT5 Strategy Tester
- Copy `mql5/XAU01_Demo.mq5` vào `MQL5\Experts\`, mở MetaEditor, **F7** biên dịch, phải **0 error**.
- Strategy Tester: XAUUSD, **D1**, chế độ **Every tick based on real ticks**, cùng khoảng thời gian với CSV, tài khoản demo.
- So số lệnh, ngày vào/ra với Python. Lệch nhiều thì tìm nguyên nhân (giờ máy chủ, phí/spread, gap, cách MT5 tính ATR/SMA) **trước khi** chạy demo.

## 5. Chạy demo
Gắn EA lên chart XAUUSD **D1** của tài khoản demo. EA tự từ chối nếu không phải demo hoặc khung khác D1. Dừng khẩn: tạo file `STOP.txt` trong thư mục `Common\Files` của MT5.
Kỷ luật theo giáo trình: xem nhật ký mỗi tuần, so thực tế với backtest, và chỉ nghĩ tới bước tiếp theo sau **ít nhất 3 tháng** demo.

## Chưa làm (và vì sao)
- Chưa có kết quả backtest thật: container không có dữ liệu XAUUSD.
- Chưa có USOIL/BTCUSD: cần đọc `trade_contract_size` thật của broker trước (USOIL) và dữ liệu riêng.
- Không có tiền thật. Đừng đổi sang tài khoản thật khi chưa qua điều kiện dừng và ít nhất 3 tháng demo.
