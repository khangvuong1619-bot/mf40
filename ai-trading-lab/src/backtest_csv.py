"""Backtest XAU-01 trên CSV nến D1 xuất từ MT5. Chạy: python3 -m src.backtest_csv data/XAUUSD_D1.csv

Luật (khớp EA mql5/XAU01_Demo.mq5):
- Tín hiệu chốt ở nến ĐÃ ĐÓNG: close > SMA(n) -> muốn giữ mua; ngược lại đứng ngoài.
- Vào/ra ở GIÁ MỞ nến kế tiếp (shift(1)).
- SL = he_so_atr * ATR(atr_n) tính tại nến tín hiệu; chạm SL trong phiên (low <= SL) thì ra ở SL
  (nếu mở cửa gap thấp hơn SL thì ra ở giá mở: không lạc quan hơn thực tế).
- Chi phí: phi_bp mỗi chiều (spread + trượt giá).
CSV: cột time,open,high,low,close (dấu , hoặc tab; time theo giờ máy chủ MT5, không đổi múi giờ ở đây).
"""
import csv
import math
import sys
from dataclasses import dataclass


@dataclass
class KetQua:
    so_lenh: int
    tong_loi_nhuan: float
    sharpe: float
    max_dd_pct: float
    nua_sau_sharpe: float
    dung_nghien_cuu: bool
    ly_do: str


def doc_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        mau = f.read(2048)
        f.seek(0)
        delim = "\t" if mau.count("\t") > mau.count(",") else ","
        rows = []
        for r in csv.DictReader(f, delimiter=delim):
            r = {k.strip().lower().strip("<>"): v for k, v in r.items()}
            rows.append({"time": r["time"] if "time" in r else r["date"],
                         "open": float(r["open"]), "high": float(r["high"]),
                         "low": float(r["low"]), "close": float(r["close"])})
    return rows


def sma(x: list[float], i: int, n: int) -> float | None:
    return None if i + 1 < n else sum(x[i + 1 - n:i + 1]) / n


def atr(bars: list[dict], i: int, n: int) -> float | None:
    if i < n:
        return None
    tr = []
    for k in range(i + 1 - n, i + 1):
        b, pc = bars[k], bars[k - 1]["close"]
        tr.append(max(b["high"] - b["low"], abs(b["high"] - pc), abs(b["low"] - pc)))
    return sum(tr) / n


def chay(bars: list[dict], sma_n=200, atr_n=20, he_so_atr=3.0, phi_bp=3.0) -> list[float]:
    """Lợi suất MỖI NGÀY (mark-to-market theo giá đóng cửa), vị thế = 100% vốn khi giữ.
    Ngày i chỉ dùng dữ liệu tới hết nến i (tín hiệu từ nến i-1 đã đóng)."""
    phi = phi_bp / 10000
    close = [b["close"] for b in bars]
    rets = [0.0] * len(bars)
    giu, sl = False, 0.0
    for i in range(1, len(bars)):
        b = bars[i]
        m, a = sma(close, i - 1, sma_n), atr(bars, i - 1, atr_n)
        muon_giu = m is not None and a is not None and close[i - 1] > m
        vua_ra = False
        if giu:
            ref = close[i - 1]                      # mốc tính lãi lỗ của hôm qua
            if not muon_giu:                        # tín hiệu hết: thoát ở giá mở TRƯỚC (khớp EA: đóng khi nến mới mở)
                rets[i] = b["open"] / ref - 1 - phi
                giu = False
            elif b["open"] <= sl:                   # gap qua SL: ra ở giá mở (không đẹp hơn thực tế)
                rets[i] = b["open"] / ref - 1 - phi
                giu, vua_ra = False, True
            elif b["low"] <= sl:
                rets[i] = sl / ref - 1 - phi
                giu, vua_ra = False, True
            else:                                   # giữ tiếp
                rets[i] = close[i] / ref - 1
        elif muon_giu:
            vao = b["open"]
            sl = vao - he_so_atr * a
            if b["low"] <= sl:                      # chạm SL ngay phiên vào lệnh
                rets[i] = sl / vao - 1 - 2 * phi
            else:
                rets[i] = close[i] / vao - 1 - phi
                giu = True
    return rets


def mua_giu(bars: list[dict]) -> list[float]:
    """Mốc so sánh: mua rồi giữ (lợi suất đóng cửa-đóng cửa, không phí)."""
    return [0.0] + [bars[i]["close"] / bars[i - 1]["close"] - 1 for i in range(1, len(bars))]


def thong_ke(rets: list[float]) -> tuple[float, float, float]:
    n = len(rets)
    mu = sum(rets) / n
    var = sum((r - mu) ** 2 for r in rets) / (n - 1) if n > 1 else 0.0
    sd = math.sqrt(var)
    sharpe = mu / sd * math.sqrt(252) if sd > 0 else 0.0
    von, dinh, mdd = 1.0, 1.0, 0.0
    for r in rets:
        von *= 1 + r
        dinh = max(dinh, von)
        mdd = max(mdd, (dinh - von) / dinh * 100)
    return von - 1, sharpe, mdd


def danh_gia(bars: list[dict], **kw) -> KetQua:
    rets = chay(bars, **kw)
    tong, sh, dd = thong_ke(rets)
    nua = len(rets) // 2
    _, sh2, _ = thong_ke(rets[nua:])
    so_lenh = sum(1 for r in rets if r != 0.0)
    ly_do, dung = "ok", False
    if sh2 <= 0:
        ly_do, dung = "nua sau co Sharpe sau phi <= 0: DUNG nghien cuu (dieu kien viet truoc)", True
    elif sh > 2:
        ly_do, dung = "Sharpe > 2 tren nen ngay: nghi bug nhin truoc, kiem lai", True
    return KetQua(so_lenh, tong, sh, dd, sh2, dung, ly_do)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("dung: python3 -m src.backtest_csv <file.csv> [phi_bp]")
    bars = doc_csv(sys.argv[1])
    phi = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
    for p in (phi, 2 * phi):   # luat: chay them ban phi gap doi
        k = danh_gia(bars, phi_bp=p)
        print(f"phi {p:g} bp | nen {len(bars)} | ngay co giao dich {k.so_lenh} | "
              f"lai {k.tong_loi_nhuan:+.1%} | Sharpe {k.sharpe:.2f} | "
              f"MaxDD {k.max_dd_pct:.1f}% | Sharpe nua sau {k.nua_sau_sharpe:.2f}")
        print("   ->", k.ly_do)
    t, sh, dd = thong_ke(mua_giu(bars))
    print(f"MOC mua-giu | lai {t:+.1%} | Sharpe {sh:.2f} | MaxDD {dd:.1f}%  "
          "(chien luoc phai hon hoac it nhat re hon ve rui ro so voi moc nay)")
