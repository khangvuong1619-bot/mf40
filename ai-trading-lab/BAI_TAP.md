# Vừa làm vừa tập

Quy tắc: **tự làm trước, rồi mới xem đáp án** (cuối file). Mỗi bài có một lệnh để tự kiểm.
Chạy test: `python3 -m pytest -q` (thư mục `ai-trading-lab/`). Chỉ DEMO, không gửi lệnh.

## Chặng 1: Tính lot bằng tay trước, rồi bằng code (bài 3, 13)
**1.1** Vốn demo 10.000 USD, rủi ro 1%. Mua XAUUSD 2.650, SL 2.635. Tính lot bằng tay, sau đó:
`python3 -c "from src.lot import *; print(lot_theo_broker(100, 15, XAUUSD))"`

**1.2** USOIL mua 70,00, SL 68,20. Tính lot với contract 100 và contract 1.000 thùng/lot. Vì sao lot khác nhau 10 lần? Cái nào đúng cho bạn? (Trả lời: tuỳ broker bạn mở demo, phải đọc `trade_contract_size`.)

**1.3** BTCUSD mua 90.000, SL 77.000. Có vào lệnh không? Vì sao?

**1.4** Tự viết một test mới trong `tests/test_lot.py`: với SL bất kỳ trong [1, 40], lỗ thật tại SL (lot × khoảng SL ÷ tick × tick_value) **không bao giờ vượt** rủi ro cho phép. (Gợi ý: có sẵn một test dạng này; hãy làm cho nó chặt hơn, hiện biểu thức hơi rối.)

## Chặng 2: Phanh vốn (bài 16, 18)
**2.1** Vốn đầu ngày 10.000. Đến giờ còn 9.805 / 9.800 / 9.799. Kill switch báo gì ở từng mức?

**2.2** Đường vốn `[10000, 10500, 9800, 11000, 8800]`: max drawdown bao nhiêu %? Có chạm ngưỡng 20% trong `config/nguong.json` không?

**2.3** Biến động năm: Vàng 15%, Dầu 30%, BTC 60% (ví dụ giáo trình). Nếu BTC tăng lên 90%, tỉ trọng BTC đổi thế nào? Tự dự đoán rồi chạy `inverse_vol`.

**2.4** Xác suất cháy: thắng 55%, thắng hay thua đều một khoản cố định. So ba cỡ lệnh: 20% vốn (5 "mạng"), 5% vốn (20 "mạng"), 1% vốn (100 "mạng") bằng `xac_suat_chay`. Bạn rút ra điều gì về chuyện "vào to hay nhỏ"?

## Chặng 3: Phiếu đề xuất và người duyệt (bài 17, 18)
**3.1** Viết tay một phiếu JSON hợp lệ cho lệnh BÁN USOIL (nhớ: bán thì `tp < entry < sl`) rồi kiểm bằng `kiem_phieu`.

**3.2** Tìm 3 cách làm phiếu bị từ chối. Nghĩ thêm 1 điều kiện kiểm mà `kiem_phieu` chưa có (ví dụ: tỉ lệ lợi/rủi ro tối thiểu, `du_lieu_den` quá cũ) và thêm vào cùng test.

## Chặng 4: Bắt lỗi nhìn trước tương lai (bài 21, 25)
**4.1** Chạy:
```
python3 -c "
import sys; sys.path.insert(0,'.')
from tests.test_backtest_mini import gia_ngau_nhien
from src.backtest_mini import *
g=gia_ngau_nhien(seed=3)
print('dung   ', round(von_cuoi(loi_nhuan(g,20,shift=True)),2))
print('an gian', round(von_cuoi(loi_nhuan(g,20,shift=False)),2))
"
```
Dữ liệu là ngẫu nhiên, vậy vì sao bản "ăn gian" lãi đậm? Ghi lại một câu bằng lời của bạn.

**4.2** Thêm phí 15 bp (`phi=0.0015`) vào hai bản. Phí có xoá được lãi ảo của bản "ăn gian" không? Vì sao hai bản mất phí gần như nhau?

**4.3** Thử đổi `n` (10, 20, 50, 100, 200) rồi chọn `n` đẹp nhất. Ghi vào sổ **mọi** lần thử (kể cả xấu). Sau đó đổi seed: `n` đẹp nhất có còn đẹp không? (Đây là overfitting.)

## Chặng 5: Chuẩn bị bước tiếp (khi có MT5 demo trên Windows)
- Điền `specs/XAU-01.md` và `reports/dieu-kien-dung.md` **trước khi** nhìn bất kỳ kết quả backtest nào.
- Mở tài khoản demo, đọc `symbol_info` thật, thay các thông số giả định trong `src/lot.py` bằng số của broker.
- Sau đó mới học tiếp bài 14 (báo cáo sáng), 17 (shadow mode), 18 (luồng duyệt lệnh).

---

## Đáp án (đừng xem sớm)
<details><summary>Mở đáp án</summary>

1.1 Lỗ/lot = 15/0,01×1 = 1.500; 100/1.500 = 0,0667 → **0,06**.
1.2 Contract 100: 180 USD/lot → 0,555 → **0,55**. Contract 1.000: 1.800 → 0,0555 → **0,05**. Cỡ lệnh sai 10 lần nếu không đọc contract_size.
1.3 SL cách 13.000 → lot thô 100/13.000 = 0,0077 < 0,01 → **không vào lệnh** (không làm tròn lên).
2.1 9.805 (lỗ 1,95%) → ok; 9.800 (lỗ đúng 2,00%) → **dừng**; 9.799 → dừng. Chạm đúng ngưỡng cũng dừng.
2.2 Đỉnh 11.000 → đáy 8.800 = **20%**: chạm ngưỡng (≥ 20%). Cú sụt trước đó (10.500 → 9.800) chỉ 6,7%.
2.3 Tỉ trọng nghịch đảo: BTC từ 14,3% xuống đúng 10%; Vàng 60%, Dầu 30% (hai mã này tăng tỉ trọng để bù).
2.4 5 "mạng" (20% vốn/lệnh): ≈ 36,7% cháy; 20 "mạng" (5%): ≈ 1,8%; 100 "mạng" (1%): ≈ 2 phần tỉ (1,9e-9). Cùng một lợi thế (thắng 55%), cỡ lệnh quyết định sống sót.
3.1 Ví dụ: `entry 70.0, sl 71.8, tp 66.5, hanh_dong "ban"`.
4.1 Bản "ăn gian" dùng tín hiệu chốt cuối nến i để ăn luôn lợi suất nến i, tức là biết trước giá đóng cửa. Bản đúng phải chờ sang phiên sau (`shift(1)`).
4.2 Seed 3: bản đúng 0,74 → 0,65; bản ăn gian 1,88 → 1,65. Phí không xoá được lãi ảo. Hai bản dùng cùng chuỗi tín hiệu (87 lần đổi vị thế) nên mất phí gần như nhau; chỉ khác ở chỗ ăn lợi suất của nến nào.
4.3 Seed 3: `n` tốt nhất là 100 (0,87); seed 4: `n` tốt nhất là 10 (1,37), và mọi `n` chỉ chênh nhau trong vùng nhiễu. Chọn `n` "đẹp nhất" trên một mẫu là chọn nhiễu; vì vậy phải ghi sổ mọi lần thử và kiểm trên dữ liệu chưa dùng.
</details>
