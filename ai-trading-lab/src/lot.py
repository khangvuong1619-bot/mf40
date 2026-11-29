"""Tính lot theo thông số broker (bài 13). Làm tròn XUỐNG; dưới volume_min = không vào lệnh."""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class ThongSoMa:
    """Giống các trường của mt5.symbol_info(). Số thật lấy từ broker demo của bạn."""
    trade_tick_size: float
    trade_tick_value_loss: float  # tiền lỗ (USD) của 1 lot khi giá đi ngược 1 tick
    volume_min: float = 0.01
    volume_step: float = 0.01
    volume_max: float = 100.0


# Thông số GIẢ ĐỊNH để tập. Khi có MT5 demo, thay bằng số đọc từ symbol_info.
XAUUSD = ThongSoMa(0.01, 1.0)        # 1 lot = 100 oz  -> 1 tick (0,01) = 1 USD
USOIL_100 = ThongSoMa(0.01, 1.0)     # contract_size = 100 thùng/lot
USOIL_1000 = ThongSoMa(0.01, 10.0)   # contract_size = 1.000 thùng/lot (cùng mã, khác broker!)
BTCUSD = ThongSoMa(0.01, 0.01)       # 1 lot = 1 BTC


def lot_theo_broker(rui_ro_usd: float, khoang_sl_gia: float, info: ThongSoMa) -> float:
    """Lot làm tròn XUỐNG theo volume_step. Trả 0.0 khi dưới volume_min (không vào lệnh)."""
    if rui_ro_usd <= 0 or khoang_sl_gia <= 0:
        raise ValueError("rui ro va khoang SL phai duong")
    if info.trade_tick_size <= 0 or info.trade_tick_value_loss <= 0 or info.volume_step <= 0:
        raise ValueError("thong so ma chua co hoac sai")
    lo_moi_lot = khoang_sl_gia / info.trade_tick_size * info.trade_tick_value_loss
    tho = rui_ro_usd / lo_moi_lot
    so_buoc = math.floor(tho / info.volume_step + 1e-9)  # +1e-9: dung sai so thuc
    lot = round(so_buoc * info.volume_step, 8)
    if lot < info.volume_min:
        return 0.0
    return min(lot, info.volume_max)
