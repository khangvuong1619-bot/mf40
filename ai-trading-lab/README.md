# AI Trading Lab (cá nhân, chỉ DEMO)

Dự án thực hành theo giáo trình AI Trading của Trade Lab (Trade Coin Underground), để tự học. Nội dung giáo trình thuộc bản quyền của họ; repo này chỉ chứa mã và bài tập do tôi viết lại để luyện.

> Chỉ để học. Không phải lời khuyên đầu tư. Vàng, dầu và BTC với đòn bẩy rủi ro cao. Mã Python không gửi lệnh; chỉ EA `mql5/XAU01_Demo.mq5` có thể đặt lệnh và tự từ chối chạy nếu không phải tài khoản DEMO.

## Chạy
```
cd ai-trading-lab
python3 -m pytest -q      # 53 test
```
Làm theo `BAI_TAP.md`.

## Cấu trúc
| Đường dẫn | Việc |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | Luật cho AI agent (CLAUDE.md chỉ import AGENTS.md) |
| `config/nguong.json` | Ngưỡng rủi ro (chỉ bạn sửa) |
| `src/lot.py` | Tính lot theo thông số broker, làm tròn XUỐNG |
| `src/rui_ro.py` | Kill switch, max drawdown, inverse-vol, xác suất cháy |
| `src/de_xuat.py` | Kiểm phiếu đề xuất JSON (không có lot) |
| `src/backtest_mini.py` | Backtest nhỏ để tập bắt lỗi nhìn trước tương lai |
| `src/backtest_csv.py` | Backtest XAU-01 trên CSV nến D1 xuất từ MT5 (phí gấp đôi, cờ dừng) |
| `mql5/XAU01_Demo.mq5` | EA chỉ-demo, cùng luật với backtest (chưa biên dịch/chạy thử) |
| `HUONG_DAN_MT5.md` | Các bước từ CSV → backtest → Strategy Tester → demo |
| `specs/`, `reports/` | Mẫu đặc tả và điều kiện dừng (tự điền) |

## Giới hạn hiện tại
- Thông số broker trong `src/lot.py` là **giả định**; thay bằng `symbol_info` thật khi có MT5 demo (Windows).
- Backtest dùng dữ liệu ngẫu nhiên chỉ để tập bắt lỗi, không chứng minh chiến lược nào có lợi thế.
