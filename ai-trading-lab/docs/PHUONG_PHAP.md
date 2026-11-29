# Danh mục phương pháp giao dịch (đã bỏ vĩ mô, loại Grid/Martingale)

Cột **Bằng chứng** là mức tin cậy chung trong tài liệu nghề và học thuật theo hiểu biết của tôi, **chưa kiểm lại nguồn trong phiên này**. Cột **Kỳ vọng** là ước lượng chung sau phí, không phải dự báo. **Không phương pháp nào cho 1%/ngày ổn định.**

Ký hiệu **Trạng thái**: ✅ đã có trong dự án và chạy được · 🔶 nên thêm để kiểm chứng · ⛔ không nên với vốn nhỏ · 📚 chỉ nghiên cứu.

## 1. Theo xu hướng (Trend following)
| Phương pháp | Ý tưởng | Bằng chứng | Rủi ro chính | Kỳ vọng | Trạng thái |
|---|---|---|---|---|---|
| Giá > SMA/EMA dài (SMA200) | Xu hướng dai dẳng | Trung bình–khá (dài hạn, nhiều tài sản) | Đi ngang bị cắt liên tục; sụt giảm dài | Sharpe ~0,2–0,6 | ✅ |
| Donchian 55/20 (Turtle) | Phá đỉnh/đáy | Khá (lịch sử dài) | Phá vỡ giả, whipsaw | Sharpe ~0,2–0,6 | ✅ |
| Động lượng chuỗi thời gian (TSMOM) | Lợi suất 6–12 tháng dương thì giữ | Khá (nhiều tài sản) | Đảo chiều đột ngột | Sharpe ~0,2–0,6 | ✅ |
| MACD, Supertrend, kênh ATR, Ichimoku | Biến thể tín hiệu xu hướng | Yếu–trung bình, hầu hết là biến thể của nhau | Dò tham số, overfit | Tương tự trên | 🔶 |
| Đa tài sản kiểu quỹ "managed futures" | Nhiều mã, cân biến động | Khá (đa dạng hóa là phần giá trị thật) | Nhiều năm sụt giảm | Sharpe ~0,3–0,7 | 🔶 |

## 2. Hồi quy về trung bình (Mean reversion)
| Phương pháp | Ý tưởng | Bằng chứng | Rủi ro chính | Kỳ vọng | Trạng thái |
|---|---|---|---|---|---|
| RSI(2) có lọc xu hướng | Mua khi giảm sâu ngắn hạn trong xu hướng tăng | Trung bình (mạnh nhất ở cổ phiếu; yếu hơn ở FX/hàng hóa) | Đuôi dày: thua lớn hiếm | Không rõ | ✅ |
| Bollinger/Keltner đảo chiều | Giá chạm biên thì quay lại | Yếu–trung bình | Thị trường vào xu hướng mạnh | Không rõ | 🔶 |
| Giao dịch cặp (vàng/bạc, WTI/Brent, BTC/ETH) | Chênh lệch quay về trung bình | Trung bình (cần kiểm đồng tích hợp) | Mối quan hệ đổ vỡ | Sharpe ~0,3–0,8 nếu đúng | 🔶 |
| Rổ chênh lệch thống kê | Nhiều cặp cùng lúc | Trung bình, bị cạnh tranh nặng | Cần vốn và hạ tầng | Khó với vốn nhỏ | 📚 |
| Scalping biên độ M5–M15 | Nhiều lệnh nhỏ | **Yếu cho cá nhân** (phí/trượt giá ăn hết) | Cháy tài khoản nếu thiếu SL | Thường âm sau phí | ⛔ |

## 3. Phá vỡ và theo phiên
| Phương pháp | Ý tưởng | Bằng chứng | Rủi ro chính | Trạng thái |
|---|---|---|---|---|
| Phá hộp phiên London/New York | Biên độ phiên Á bị phá khi mở phiên Âu/Mỹ | Yếu–trung bình, phụ thuộc mã và giờ | Phá vỡ giả khi có tin | 🔶 (giáo trình có XAU-06) |
| Opening Range Breakout | Phá biên độ 30–60 phút đầu | Trung bình ở chỉ số Mỹ | Phí và trượt giá | 🔶 |
| Quét thanh khoản/SMC/ICT, Wyckoff, Elliott | Đọc cấu trúc giá | **Yếu, nhiều yếu tố chủ quan**, khó kiểm chứng | Tự lừa mình | 📚 |
| Price action (pin bar, engulfing) | Mẫu nến | Yếu | Khó kiểm chứng bằng số | 📚 |

## 4. Biến động và quản trị vốn (lớp phủ, không phải nguồn lợi nhuận)
| Phương pháp | Ý tưởng | Ghi chú | Trạng thái |
|---|---|---|---|
| Mục tiêu biến động (vol targeting) | Co/giãn cỡ lệnh theo biến động | Giảm sụt giảm, không tạo lợi thế | 🔶 |
| Tỉ trọng nghịch đảo biến động / risk parity | Chia tỉ trọng theo rủi ro | Đã có hàm `inverse_vol` | ✅ |
| Cỡ lệnh cố định theo % vốn, trần tổng rủi ro | Khống chế rủi ro | Đã có | ✅ |
| Kelly rút gọn | Cỡ lệnh tối ưu lý thuyết | Chỉ dùng ≤ nửa Kelly | 📚 |
| Bán biến động (bán quyền chọn, short vol) | Thu phí bảo hiểm | **Lãi nhỏ đều, thua cực lớn hiếm gặp** | ⛔ |

## 5. Carry và chênh lệch giá
| Phương pháp | Ý tưởng | Bằng chứng | Rủi ro chính | Kỳ vọng | Trạng thái |
|---|---|---|---|---|---|
| Arbitrage funding rate (spot dài + perp ngắn) | Thu funding | Có thật nhưng bị thu hẹp khi đông người | Thanh lý chân short, rủi ro sàn, funding đổi chiều, pháp lý | ~10–30%/năm (bảng bạn gửi), không "rất an toàn" | 📚 |
| Basis / cash-and-carry | Chênh lệch giá kỳ hạn | Có thật | Vốn lớn, rủi ro đối tác | Thấp | 📚 |
| Carry ngoại hối | Giữ tiền lãi cao | Có thật, đuôi dày khi khủng hoảng | Sụp đổ đột ngột | Khó với vốn nhỏ | 📚 |
| Arbitrage tam giác, độ trễ | Khai thác chênh lệch tức thời | Chỉ tổ chức làm được | Hạ tầng | Không cho cá nhân | ⛔ |

## 6. Xếp hạng đa tài sản và lịch
| Phương pháp | Ý tưởng | Bằng chứng | Trạng thái |
|---|---|---|---|
| Động lượng xếp hạng (cross-sectional) | Mua nhóm mạnh nhất | Khá (chủ yếu cổ phiếu) | 📚 |
| Biến động thấp, giá trị | Phần bù rủi ro dài hạn | Khá (cổ phiếu) | 📚 |
| Hiệu ứng lịch (đầu/cuối tháng, mùa vụ vàng) | Mẫu theo thời gian | Yếu–trung bình, dễ là ngẫu nhiên | 🔶 (cần kiểm nghiêm) |

## 7. Học máy
| Phương pháp | Ghi chú | Trạng thái |
|---|---|---|
| kNN, cây quyết định, gradient boosting | Dễ overfit trên chuỗi giá; cần walk-forward có purge (bài 38–43 của giáo trình) | 📚 |
| LSTM, transformer, học tăng cường | Rủi ro nhìn trước và overfit rất lớn; ít bằng chứng cho cá nhân | ⛔ |

## 8. Khác
| Phương pháp | Ghi chú | Trạng thái |
|---|---|---|
| Market making, HFT | Hạ tầng và vốn lớn | ⛔ |
| Copy trading, nhóm tín hiệu, bán EA | Thường có xung đột lợi ích; kiểm sao kê thật nhiều năm | ⛔ |
| Tin tức/vĩ mô/tâm lý | **Đã bỏ theo yêu cầu** | — |
| Grid / Martingale / nhồi lệnh khi lỗ / "gồng" | **Loại**: rủi ro cháy tài khoản | ⛔ |
| DCA | Cách tích lũy dài hạn, không tạo thu nhập hàng tháng | Mốc so sánh |
| Mua-giữ | **Mốc so sánh bắt buộc** | ✅ |

## Kết luận thực tế
- **Không phương pháp nào ở đây cho kỳ vọng 1%/ngày.** Phần có bằng chứng tốt nhất (xu hướng đa tài sản) cho Sharpe khiêm tốn, có nhiều năm sụt giảm.
- Giá trị nằm ở **đa dạng hóa nhiều mã ít tương quan, khống chế rủi ro, và kiểm chứng trung thực**.
- Thử càng nhiều phương pháp, càng dễ chọn trúng cái "đẹp nhờ may". Dashboard in sẵn **ngưỡng may rủi** theo số lần thử để chống điều đó.
- Thứ tự tôi đề xuất kiểm chứng: (1) mua-giữ làm mốc, (2) nhóm xu hướng đã có (✅), (3) thêm giao dịch cặp và phá hộp phiên (🔶) khi có dữ liệu, (4) funding arbitrage chỉ như nghiên cứu riêng.
