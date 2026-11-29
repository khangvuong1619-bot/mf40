from types import SimpleNamespace as NS
import pytest
from src.xuat_mt5 import xuat, kiem_demo, LoiAnToan, ghi_csv


def mt5_gia(demo=True, co_ma=("XAUUSD", "XTIUSD", "BTCUSD"), rates=None):
    rates = rates if rates is not None else [
        {"time": 1700000000 + i * 86400, "open": 100.0 + i, "high": 101.0 + i, "low": 99.0 + i, "close": 100.5 + i}
        for i in range(5)]
    goi = {}

    def copy(ma, tf, pos, n):
        goi["pos"] = pos
        return rates
    return NS(
        ACCOUNT_TRADE_MODE_DEMO=0, TIMEFRAME_D1=16408,
        account_info=lambda: NS(trade_mode=0 if demo else 2),
        symbol_select=lambda m, on: m in co_ma,
        symbol_info=lambda m: NS() if m in co_ma else None,
        symbol_info_tick=lambda m: NS(ask=100.02, bid=100.00),
        copy_rates_from_pos=copy, goi=goi)


def test_tai_khoan_that_bi_chan():
    with pytest.raises(LoiAnToan):
        kiem_demo(mt5_gia(demo=False))


def test_khong_dang_nhap_bi_chan():
    m = mt5_gia()
    m.account_info = lambda: None
    with pytest.raises(LoiAnToan):
        kiem_demo(m)


def test_xuat_ghi_csv_va_chi_phi(tmp_path):
    m = mt5_gia()
    kq = xuat(m, ["XAUUSD", "USOIL"], tmp_path)
    assert kq["USOIL"]["ma_broker"] == "XTIUSD"          # tên thay thế
    assert m.goi["pos"] == 1                              # bỏ nến đang hình thành
    dong = (tmp_path / "XAUUSD_D1.csv").read_text(encoding="utf-8").splitlines()
    assert dong[0] == "time,open,high,low,close" and len(dong) == 6
    assert dong[1].startswith("2023-11-14,")
    assert float((tmp_path / "XAUUSD_chi_phi.txt").read_text()) == pytest.approx(2.0, abs=0.01)


def test_ma_khong_co_bi_dung(tmp_path):
    with pytest.raises(LoiAnToan):
        xuat(mt5_gia(co_ma=("XAUUSD",)), ["BTCUSD"], tmp_path)


def test_khong_co_du_lieu_bi_dung(tmp_path):
    with pytest.raises(LoiAnToan):
        xuat(mt5_gia(rates=[]), ["XAUUSD"], tmp_path)


def test_khong_co_ham_dat_lenh():
    import src.xuat_mt5 as mod
    nguon = open(mod.__file__, encoding="utf-8").read()
    assert "order_send" not in nguon and "order_check" not in nguon
