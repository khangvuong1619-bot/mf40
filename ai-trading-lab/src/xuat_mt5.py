"""Xuất nến D1 ĐÃ ĐÓNG từ MT5 ra CSV. CHỈ ĐỌC; fail-closed nếu không chắc là tài khoản DEMO.

Chạy (Windows, MT5 đang mở và đã đăng nhập tài khoản DEMO):
    python -m src.xuat_mt5 XAUUSD USOIL BTCUSD
Ghi data/<MA>_D1.csv và data/<MA>_chi_phi.txt (spread tức thời, chỉ là ước lượng thô).
Không có hàm đặt lệnh nào trong file này.
"""
import datetime as dt
import sys
from pathlib import Path

# Tên mã khác nhau giữa các broker: thử lần lượt các tên thay thế.
BI_DANH = {
    "XAUUSD": ["XAUUSD", "GOLD", "XAUUSDm", "XAUUSD."],
    "USOIL": ["USOIL", "XTIUSD", "WTI", "USOUSD", "CL-OIL", "USOILm"],
    "BTCUSD": ["BTCUSD", "BTCUSDm", "BTCUSD."],
}


class LoiAnToan(Exception):
    """Không chắc an toàn thì dừng (fail-closed)."""


def kiem_demo(mt5) -> None:
    ai = mt5.account_info()
    if ai is None:
        raise LoiAnToan("khong doc duoc account_info: MT5 chua mo/chua dang nhap")
    if ai.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        raise LoiAnToan("KHONG phai tai khoan DEMO -> dung ngay")


def tim_ma(mt5, ten: str) -> str:
    for ung_vien in BI_DANH.get(ten.upper(), [ten]):
        if mt5.symbol_select(ung_vien, True) and mt5.symbol_info(ung_vien) is not None:
            return ung_vien
    raise LoiAnToan(f"khong tim thay ma {ten} tren broker (thu: {BI_DANH.get(ten.upper(), [ten])})")


def ghi_csv(rates, path: Path) -> int:
    """time = ngày theo giờ máy chủ MT5 (không đổi múi giờ ở đây)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("time,open,high,low,close\n")
        for r in rates:
            ngay = dt.datetime.fromtimestamp(int(r["time"]), dt.timezone.utc).strftime("%Y-%m-%d")
            f.write(f"{ngay},{float(r['open'])},{float(r['high'])},{float(r['low'])},{float(r['close'])}\n")
            n += 1
    return n


def spread_bp(mt5, ma: str) -> float | None:
    t = mt5.symbol_info_tick(ma)
    if t is None or t.ask <= 0 or t.bid <= 0:
        return None
    return (t.ask - t.bid) / ((t.ask + t.bid) / 2) * 10000


def xuat(mt5, ten_ma: list[str], thu_muc: Path, so_nen: int = 5000) -> dict:
    kiem_demo(mt5)
    kq = {}
    for ten in ten_ma:
        ma = tim_ma(mt5, ten)
        # vị trí bắt đầu = 1: bỏ nến D1 đang hình thành, chỉ lấy nến ĐÃ ĐÓNG
        rates = mt5.copy_rates_from_pos(ma, mt5.TIMEFRAME_D1, 1, so_nen)
        if rates is None or len(rates) == 0:
            raise LoiAnToan(f"{ma}: khong co du lieu D1 (mo chart D1 va cuon lich su truoc)")
        n = ghi_csv(rates, thu_muc / f"{ten.upper()}_D1.csv")
        sp = spread_bp(mt5, ma)
        (thu_muc / f"{ten.upper()}_chi_phi.txt").write_text(
            f"{sp:.2f}" if sp is not None else "", encoding="utf-8")
        kq[ten.upper()] = {"ma_broker": ma, "so_nen": n, "spread_bp": sp}
    return kq


def main(argv: list[str]) -> int:
    try:
        import MetaTrader5 as mt5
    except ImportError:
        print("Thieu thu vien MetaTrader5 (chi chay tren Windows): pip install MetaTrader5")
        return 2
    if not mt5.initialize():
        print("Khong khoi dong duoc MT5 (hay mo MT5 va dang nhap tai khoan DEMO):", mt5.last_error())
        return 2
    try:
        ten = argv or ["XAUUSD", "USOIL", "BTCUSD"]
        kq = xuat(mt5, ten, Path("data"))
        for k, v in kq.items():
            print(k, v)
        return 0
    except LoiAnToan as e:
        print("DUNG:", e)
        return 3
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
