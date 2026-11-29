import pytest
from src.rui_ro import kill_switch, sut_tu_dinh_pct, inverse_vol, xac_suat_chay, doc_nguong


def test_kill_switch_chua_cham_tran():
    assert kill_switch(10000, 9850, 2.0) == (False, "ok")


def test_kill_switch_cham_tran_2pct():
    dung, ly_do = kill_switch(10000, 9800, 2.0)
    assert dung and "2.00%" in ly_do


def test_kill_switch_file_stop():
    assert kill_switch(10000, 10000, 2.0, file_stop_ton_tai=True)[0] is True


def test_kill_switch_fail_closed_khi_so_la():
    assert kill_switch(0, 9000, 2.0)[0] is True
    assert kill_switch(10000, -5, 2.0)[0] is True


def test_max_drawdown_vi_du_giao_trinh():
    # 10.000 -> đỉnh 12.000 -> 9.600 = -20%
    assert sut_tu_dinh_pct([10000, 12000, 9600]) == pytest.approx(20.0)


def test_inverse_vol_vi_du_giao_trinh():
    w = inverse_vol({"XAUUSD": 15, "USOIL": 30, "BTCUSD": 60})
    assert w["XAUUSD"] == pytest.approx(0.5714, abs=1e-3)
    assert w["USOIL"] == pytest.approx(0.2857, abs=1e-3)
    assert w["BTCUSD"] == pytest.approx(0.1429, abs=1e-3)
    assert sum(w.values()) == pytest.approx(1.0)


def test_xac_suat_chay_vi_du_giao_trinh():
    assert xac_suat_chay(0.55, 5) == pytest.approx(0.37, abs=0.01)
    assert xac_suat_chay(0.55, 100) < 1e-8


def test_nguong_cau_hinh_hop_ly():
    n = doc_nguong("config/nguong.json")
    assert 0 < n["rui_ro_moi_lenh_pct"] <= 1.0   # luật: tối đa 1%/lệnh
    assert n["tran_lo_ngay_pct"] == 2.0


from src.rui_ro import cho_phep_them_lenh


def test_khoa_tong_rui_ro_4pct():
    assert cho_phep_them_lenh([1.0, 1.0, 1.0], 1.0) is True      # đúng 4%
    assert cho_phep_them_lenh([1.0, 1.0, 1.0, 1.0], 1.0) is False  # 5% > 4%
    assert cho_phep_them_lenh([], 1.0) is True


def test_khoa_tong_rui_ro_du_lieu_sai():
    with pytest.raises(ValueError):
        cho_phep_them_lenh([1.0], 0)
    with pytest.raises(ValueError):
        cho_phep_them_lenh([-1.0], 1.0)
