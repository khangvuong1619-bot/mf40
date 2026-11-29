import pytest
from src.lot import lot_theo_broker, ThongSoMa, XAUUSD, USOIL_100, USOIL_1000, BTCUSD


def test_xauusd_rui_ro_100_sl_15():
    # 15/0,01*1 = 1.500 USD mỗi lot; 100/1.500 = 0,0667 -> 0,06
    assert lot_theo_broker(100, 15.0, XAUUSD) == 0.06


def test_usoil_contract_100():
    # 1,8/0,01*1 = 180; 100/180 = 0,555 -> 0,55
    assert lot_theo_broker(100, 1.8, USOIL_100) == 0.55


def test_usoil_contract_1000_nhỏ_hơn_10_lan():
    # cùng lệnh nhưng broker 1.000 thùng/lot: 100/1.800 = 0,0555 -> 0,05
    assert lot_theo_broker(100, 1.8, USOIL_1000) == 0.05


def test_btcusd_sl_3500():
    assert lot_theo_broker(100, 3500.0, BTCUSD) == 0.02


def test_btcusd_duoi_volume_min_khong_vao_lenh():
    # 100/12.000 = 0,0083 < 0,01 -> 0 (không làm tròn lên)
    assert lot_theo_broker(100, 12000.0, BTCUSD) == 0.0


def test_khong_bao_gio_lam_tron_len():
    for sl in (1, 2, 3.3, 7.7, 15, 40):
        lot = lot_theo_broker(100, sl, XAUUSD)
        assert lot * sl / 0.01 * 1.0 / 1.0 <= 100 + 1e-6 or lot == 0


def test_gioi_han_volume_max():
    info = ThongSoMa(0.01, 1.0, volume_max=1.0)
    assert lot_theo_broker(100000, 1.0, info) == 1.0


@pytest.mark.parametrize("rr,sl", [(0, 5), (-1, 5), (10, 0), (10, -2)])
def test_dau_vao_sai_bao_loi(rr, sl):
    with pytest.raises(ValueError):
        lot_theo_broker(rr, sl, XAUUSD)


def test_thong_so_thieu_bao_loi():
    with pytest.raises(ValueError):
        lot_theo_broker(10, 5.0, ThongSoMa(0.01, 0.0))
