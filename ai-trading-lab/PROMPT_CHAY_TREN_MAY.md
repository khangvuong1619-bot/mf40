# CÁCH NHANH NHẤT: một lệnh PowerShell (khuyến nghị)

Mở MT5, đăng nhập tài khoản **DEMO** (script tự dừng nếu không phải demo), rồi dán vào PowerShell:
```
git clone https://github.com/khangvuong1619-bot/mf40.git; cd mf40; git checkout claude/jolly-cray-ypidla; cd ai-trading-lab; powershell -ExecutionPolicy Bypass -File .\chay_tat_ca.ps1
```
Muốn Claude Code (đã cài) nhận xét kết quả luôn: thêm `-ChayClaude` vào cuối lệnh.
Script tự: kiểm Python và cài thư viện, chạy test, xuất dữ liệu D1 của XAUUSD/USOIL/BTCUSD từ MT5 demo (chỉ đọc), backtest từng mã (phí gấp đôi tự chạy), biên dịch EA nếu tìm thấy MetaEditor, rồi ghi `reports\bao-cao-chay-may.md`. Nó **không đặt lệnh và không gắn EA lên chart**.

Lưu ý trung thực: phần Python đã có test (có MT5 giả lập), còn `chay_tat_ca.ps1` và việc nối MT5 thật **chưa chạy thử trên Windows**. Nếu có lỗi, copy nguyên văn thông báo cho tôi. Tên mã khác nhau theo broker (ví dụ dầu có thể là `XTIUSD`); script thử các tên thay thế và dừng nếu không thấy.

---

# Prompt giao việc cho Claude Code chạy trên laptop Windows (làm trọn gói)

## Khởi động (bạn chỉ làm một lần, trong PowerShell)
```
git clone https://github.com/khangvuong1619-bot/mf40.git
cd mf40
git checkout claude/jolly-cray-ypidla
cd ai-trading-lab
claude
```
Rồi dán toàn bộ khối prompt bên dưới. Khi Claude Code xin quyền, chọn cho phép từng lệnh (hoặc chế độ cho phép sửa file trong thư mục này).

---

## PROMPT (dán nguyên khối)

Bạn đang chạy trên laptop Windows của tôi, thư mục `ai-trading-lab`. Hãy làm TRỌN GÓI các việc dưới đây, tự quyết định chi tiết, chỉ hỏi tôi khi bị chặn thật sự. Trước hết đọc `AGENTS.md`, `HUONG_DAN_MT5.md`, `specs/XAU-01.md`, `reports/dieu-kien-dung.md`, `src/backtest_csv.py`, `mql5/XAU01_Demo.mq5`.

### Ràng buộc bắt buộc
- CHỈ tài khoản MT5 DEMO. Tuyệt đối không đăng nhập, không chuyển, không giao dịch tài khoản thật. Nếu không chắc tài khoản đang mở là demo thì dừng và báo tôi.
- Không đọc, không hỏi, không ghi mật khẩu, API key hay số tài khoản. Không đọc file `.env`.
- Không đụng tới thư mục `quant_bot_v1` hay bất kỳ thư mục nào ngoài `mf40`, trừ thư mục dữ liệu và `MQL5\Experts` của MT5.
- Không sửa `config/nguong.json` và không nới ngưỡng rủi ro (1%/lệnh, lỗ ngày 2%).
- Không sửa test để qua bài; test đỏ thì sửa code. Không bịa số liệu; thiếu dữ liệu thì ghi "không đủ dữ liệu".
- Mọi báo cáo phải trung thực: chưa chạy thì nói chưa chạy; không kết luận "có lợi thế" nếu chưa đủ bằng chứng.

### Phạm vi: 3 thị trường, mỗi mã làm riêng và báo cáo riêng
XAUUSD, USOIL, BTCUSD (CFD trên MT5 demo). Mọi bước dưới đây lặp cho từng mã, không dùng chung cấu hình:
- **XAUUSD:** 1 lot thường = 100 oz; nghỉ cuối tuần; spread giãn lúc đổi ngày máy chủ; có swap ×3 tối thứ Tư.
- **USOIL:** BẮT BUỘC đọc `trade_contract_size` thật từ broker (100 hay 1.000 thùng/lot). Nếu không đọc được thì fail-closed, KHÔNG đoán. Kiểm các khoảng nhảy khi hợp đồng đáo hạn (rollover) trong CSV.
- **BTCUSD:** chạy 24/7; đếm nến thứ Bảy/Chủ nhật so với chart MT5, không tự lấp nến thiếu; biến động lớn hơn nên SL và lot phải tính theo ATR riêng. Lịch báo cáo tách riêng khỏi vàng và dầu. Nếu lot tính ra dưới `volume_min` thì không vào lệnh.
- Mỗi mã có một file đặc tả riêng: `specs/XAU-01.md`, `specs/USOIL-01.md`, `specs/BTC-01.md` (tạo hai file sau từ mẫu XAU-01) và điều kiện dừng riêng.
- Tỉ trọng giữa các mã (nếu chạy chung tài khoản) dùng `src/rui_ro.py::inverse_vol`; tổng phơi nhiễm không vượt 100% vốn; kill switch lỗ ngày 2% tính trên toàn tài khoản.
- Chiến lược mẫu (long-only trên SMA200) chỉ là ví dụ của bài tập. Với mỗi mã, nếu thấy luật này không hợp lý về mặt kinh tế thì nói rõ và đề xuất giả thuyết khác để tôi duyệt, đừng tự đổi âm thầm.

### Việc cần làm (theo thứ tự; mỗi bước làm cho cả 3 mã)
1. Kiểm môi trường: Python 3.11+ (`python --version` hoặc `py --version`), cài `pytest` trong môi trường ảo `.venv`, chạy `python -m pytest -q` và dán kết quả (kỳ vọng 53 passed). Tìm thư mục dữ liệu của MT5 (File → Open Data Folder) và cài đặt MT5 nếu thiếu.
2. Lấy dữ liệu: xuất nến D1 của XAUUSD, USOIL, BTCUSD từ MT5 demo (View → Symbols → Bars → Export Bars; hoặc script Python `MetaTrader5` đăng nhập bằng mật khẩu investor, chỉ đọc) ra `data\XAUUSD_D1.csv`, `data\USOIL_D1.csv`, `data\BTCUSD_D1.csv`, càng nhiều năm càng tốt. Kiểm số nến, nến thiếu, múi giờ máy chủ.
3. Đo chi phí thật: từ spread của từng mã trên demo (hoặc lịch sử deal demo) ước tính phí theo bp mỗi chiều; ghi rõ nguồn con số.
4. Điền `specs/XAU-01.md` và `reports/dieu-kien-dung.md` bằng số cụ thể TRƯỚC khi chạy backtest, rồi commit riêng hai file này. Điều kiện dừng nghiên cứu phải có: Sharpe nửa sau sau phí ≤ 0; Sharpe > 2 nghi bug; số lệnh tối thiểu.
5. Chạy `python -m src.backtest_csv data\<MA>_D1.csv <phí_bp>` cho từng mã (phí riêng từng mã). Ghi sổ MỌI lần chạy (kể cả xấu) vào `reports/so-thu.md`: lệnh, tham số, ngày, kết quả. Không dò tham số rồi chỉ giữ cái đẹp nhất. Nếu chạm điều kiện dừng thì DỪNG ý tưởng và báo tôi, đừng đổi luật cho qua.
6. Biên dịch EA: copy `mql5\XAU01_Demo.mq5` vào `MQL5\Experts`, biên dịch bằng MetaEditor (`metaeditor64.exe /compile:"..."`). Phải 0 error; có lỗi thì sửa file EA, giữ nguyên các chốt an toàn (chỉ demo, chỉ D1, SL bắt buộc, lot làm tròn xuống, kill switch).
7. Đối chiếu Strategy Tester (D1, "Every tick based on real ticks", cùng khoảng thời gian CSV). So số lệnh và ngày vào/ra với Python; tìm nguyên nhân mọi chỗ lệch (giờ máy chủ, spread, gap, cách tính ATR/SMA) và báo cáo.
8. CHỈ nếu bước 5 không chạm điều kiện dừng VÀ bước 7 đối chiếu hợp lý: hướng dẫn tôi gắn EA lên chart D1 của từng mã đã đạt của tài khoản demo (nói rõ đó là bước tôi bấm tay, hoặc làm giúp nếu có công cụ và tôi đã cho phép). Nếu không đạt thì KHÔNG chạy demo, báo lý do.
9. Tạo `reports/bao-cao-chay-may.md` gồm: những gì đã chạy thật (kèm lệnh và kết quả nguyên văn), những gì chưa, mọi chỗ lệch, rủi ro còn lại, và đề xuất bước tiếp. Không tô hồng.
10. Commit trên nhánh `claude/jolly-cray-ypidla`: code, báo cáo, sổ thử. KHÔNG commit `data/*.csv`, `.env`, hay thông tin tài khoản. Chỉ push khi tôi đồng ý.

### Khi nào dừng và hỏi tôi
- Không chắc tài khoản là demo; cần đăng nhập, mật khẩu hay cài phần mềm; EA không biên dịch được sau 3 lần sửa; backtest chạm điều kiện dừng; có điều gì ngoài danh sách trên.

Bắt đầu từ bước 1 và báo cáo ngắn sau mỗi bước.
