import random
import pytest
from src.phuong_phap import (tin_hieu_sma, tin_hieu_donchian, tin_hieu_tsmom, tin_hieu_rsi2,
                             chay_tin_hieu, so_lan_vao, PHUONG_PHAP)
from src.bao_cao_json import danh_gia_tat_ca, du_lieu_tong_hop, nhan
from tests.test_backtest_csv import nen

TIN_HIEU = [tin_hieu_sma, tin_hieu_donchian, tin_hieu_tsmom, tin_hieu_rsi2]


@pytest.mark.parametrize("ham", TIN_HIEU)
def test_tin_hieu_khong_nhin_truoc(ham):
    """Tín hiệu tại nến i giống hệt khi chỉ có dữ liệu tới nến i."""
    b = nen(n=700, seed=4)
    day_du = ham(b)
    for k in (300, 450, 650):
        assert ham(b[:k + 1])[k] == day_du[k]


def test_engine_vao_o_gia_mo_phien_sau():
    b = [{"time": str(i), "open": 10 + i, "high": 12 + i, "low": 9 + i, "close": 11 + i} for i in range(5)]
    r = chay_tin_hieu(b, [False, True, True, False, False], phi_bp=0.0)
    assert r[1] == 0.0                                  # tín hiệu hình thành ở nến 1, chưa giữ
    assert r[2] == pytest.approx(b[2]["close"] / b[2]["open"] - 1)   # vào ở mở nến 2
    assert r[3] == pytest.approx(b[3]["close"] / b[2]["close"] - 1)  # giữ
    assert r[4] == pytest.approx(b[4]["open"] / b[3]["close"] - 1)   # tín hiệu hết -> ra ở giá mở


def test_so_lan_vao():
    assert so_lan_vao([0, 0.01, -0.02, 0, 0, 0.01, 0.0, 0.03]) == 3


def test_moi_phuong_phap_chay_duoc_va_phi_lam_giam():
    b = nen(n=900, seed=6, drift=0.0005)
    for ten, ham in PHUONG_PHAP.items():
        assert sum(ham(b, 6.0)) <= sum(ham(b, 0.0)) + 1e-12, ten


def test_nhan_trung_thuc_khong_co_nhan_tot():
    mg = {"sharpe": 0.3, "mdd": 25.0}
    tt = {"sharpe": 0.8, "mdd": 10.0, "nua_sau": 0.5, "so_lan_vao": 40}
    assert nhan(tt, tt, mg)[0] == "CHUA BI LOAI"
    assert nhan({**tt, "sharpe": 3.0}, tt, mg)[0] == "NGHI BUG"
    assert nhan({**tt, "so_lan_vao": 5}, tt, mg)[0] == "CHUA DU MAU"
    assert nhan(tt, {**tt, "nua_sau": -0.1}, mg)[0] == "LOAI"
    assert nhan(tt, tt, mg, may_rui=0.95)[0] == "TRONG VUNG MAY RUI"   # 0,8 <= 0,95 -> chưa tách khỏi may rủi


def test_bao_cao_tong_hop():
    kq = danh_gia_tat_ca(du_lieu_tong_hop(n=600), 3.0, tong_hop=True)
    assert kq["du_lieu_tong_hop"] is True
    assert kq["so_lan_thu"] == 3 * len(PHUONG_PHAP)
    for ma in kq["ma"].values():
        assert len(ma["phuong_phap"]) == len(PHUONG_PHAP) and ma["nguong_may_rui_sharpe"] > 0
