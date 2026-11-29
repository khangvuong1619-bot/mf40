from src.de_xuat import kiem_phieu


def phieu(**kw):
    p = {"thoi_diem_utc": "2026-11-27T20:00:00Z", "ma": "XAUUSD", "khung": "D1",
         "hanh_dong": "mua", "entry": 2650.0, "sl": 2635.0, "tp": 2680.0,
         "ly_do_ngan": "dong cua tren TB200", "du_lieu_den": "2026-11-26",
         "phien_ban_prompt": "v1"}
    p.update(kw)
    return p


def test_phieu_hop_le():
    assert kiem_phieu(phieu()) == []


def test_phieu_co_lot_bi_tu_choi():
    assert any("lot" in x for x in kiem_phieu(phieu(lot=0.5)))


def test_thieu_truong():
    p = phieu()
    del p["sl"]
    assert any("thieu truong" in x for x in kiem_phieu(p))


def test_khong_sl_bi_tu_choi():
    assert kiem_phieu(phieu(sl=None)) != []
    assert kiem_phieu(phieu(sl=0)) != []


def test_mua_sl_sai_phia():
    assert any("sl < entry < tp" in x for x in kiem_phieu(phieu(sl=2700.0)))


def test_ban_hop_le_va_sai_phia():
    assert kiem_phieu(phieu(hanh_dong="ban", sl=2665.0, tp=2620.0)) == []
    assert kiem_phieu(phieu(hanh_dong="ban")) != []


def test_ma_la():
    assert kiem_phieu(phieu(ma="EURUSD")) != []


def test_bo_qua_khong_can_gia():
    assert kiem_phieu(phieu(hanh_dong="bo_qua", entry=None, sl=None, tp=None)) == []
