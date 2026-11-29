"""Nhiều phương pháp tín hiệu ngày (long-only) chạy trên CÙNG một bộ máy và cùng mô hình chi phí.
Mọi tín hiệu tại nến i chỉ dùng dữ liệu tới hết nến i; khớp ở giá MỞ nến i+1 (không nhìn trước).
Đây là bộ so sánh để SÀNG LỌC, không phải bằng chứng có lợi thế.
"""
from src.backtest_csv import sma, chay as chay_sma_atr


def tin_hieu_sma(bars, n=200):
    c = [b["close"] for b in bars]
    out = []
    for i in range(len(bars)):
        m = sma(c, i, n)
        out.append(m is not None and c[i] > m)
    return out


def tin_hieu_donchian(bars, n_vao=55, n_ra=20):
    """Phá đỉnh n_vao phiên để vào, thủng đáy n_ra phiên để ra (Turtle)."""
    out, giu = [], False
    for i in range(len(bars)):
        if i >= n_vao and not giu and bars[i]["close"] > max(b["high"] for b in bars[i - n_vao:i]):
            giu = True
        elif giu and i >= n_ra and bars[i]["close"] < min(b["low"] for b in bars[i - n_ra:i]):
            giu = False
        out.append(giu)
    return out


def tin_hieu_tsmom(bars, n=252):
    """Động lượng chuỗi thời gian: giữ khi lợi suất n phiên gần nhất > 0."""
    c = [b["close"] for b in bars]
    return [i >= n and c[i] / c[i - n] - 1 > 0 for i in range(len(bars))]


def _rsi2(c, i):
    if i < 2:
        return None
    d1, d2 = c[i] - c[i - 1], c[i - 1] - c[i - 2]
    ag = (max(d1, 0) + max(d2, 0)) / 2
    al = (max(-d1, 0) + max(-d2, 0)) / 2
    if al == 0:
        return 100.0 if ag > 0 else 50.0
    return 100 - 100 / (1 + ag / al)


def tin_hieu_rsi2(bars, vao=10, ra=70, n_loc=200):
    """Hồi quy ngắn hạn: mua khi RSI(2) < vao trong xu hướng tăng (trên SMA n_loc), thoát khi RSI(2) > ra."""
    c = [b["close"] for b in bars]
    out, giu = [], False
    for i in range(len(bars)):
        r, m = _rsi2(c, i), sma(c, i, n_loc)
        if not giu and r is not None and m is not None and r < vao and c[i] > m:
            giu = True
        elif giu and r is not None and r > ra:
            giu = False
        out.append(giu)
    return out


def chay_tin_hieu(bars, tin_hieu: list[bool], phi_bp: float = 3.0) -> list[float]:
    """Lợi suất mỗi ngày (đánh giá theo giá đóng cửa). Tín hiệu nến i-1 -> khớp ở giá mở nến i."""
    phi = phi_bp / 10000
    rets = [0.0] * len(bars)
    giu = False
    for i in range(1, len(bars)):
        muon, b, ref = tin_hieu[i - 1], bars[i], bars[i - 1]["close"]
        if giu and muon:
            rets[i] = b["close"] / ref - 1
        elif giu and not muon:
            rets[i] = b["open"] / ref - 1 - phi
            giu = False
        elif (not giu) and muon:
            rets[i] = b["close"] / b["open"] - 1 - phi
            giu = True
    return rets


def so_lan_vao(rets: list[float]) -> int:
    """Ước lượng số lần vào lệnh = số đoạn ngày liên tiếp có lợi suất khác 0 (ngày đứng ngoài đúng bằng 0)."""
    n, truoc = 0, 0.0
    for r in rets:
        if r != 0.0 and truoc == 0.0:
            n += 1
        truoc = r
    return n


PHUONG_PHAP = {
    "SMA200 + SL 3xATR (hien tai)": lambda bars, phi: chay_sma_atr(bars, phi_bp=phi),
    "SMA200 (khong SL)": lambda bars, phi: chay_tin_hieu(bars, tin_hieu_sma(bars), phi),
    "Donchian 55/20 (Turtle)": lambda bars, phi: chay_tin_hieu(bars, tin_hieu_donchian(bars), phi),
    "TSMOM 252 phien": lambda bars, phi: chay_tin_hieu(bars, tin_hieu_tsmom(bars), phi),
    "RSI(2) hoi quy co loc xu huong": lambda bars, phi: chay_tin_hieu(bars, tin_hieu_rsi2(bars), phi),
}
