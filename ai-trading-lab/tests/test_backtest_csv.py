import random
import pytest
from src.backtest_csv import chay, danh_gia, doc_csv, thong_ke, mua_giu


def nen(n=800, seed=1, drift=0.0, vol=0.01):
    rnd = random.Random(seed)
    g, out = 100.0, []
    for i in range(n):
        o = g
        g *= 1 + rnd.gauss(drift, vol)
        h, l = max(o, g) * 1.003, min(o, g) * 0.997
        out.append({"time": str(i), "open": o, "high": h, "low": l, "close": g})
    return out


def test_co_xu_huong_that_lai_hon_du_lieu_ngau_nhien():
    """Trung bình 8 seed: có xu hướng (0,08%/ngày) lãi hơn hẳn dữ liệu ngẫu nhiên."""
    tb = lambda drift: sum(danh_gia(nen(seed=s, drift=drift, vol=0.01)).tong_loi_nhuan
                           for s in range(1, 9)) / 8
    assert tb(0.0008) > tb(0.0) + 0.3


def test_du_lieu_dep_vo_ly_bi_co_nghi_bug():
    """Xu hướng gần như không nhiễu -> Sharpe > 2 -> cờ 'nghi nhìn trước' phải bật."""
    k = danh_gia(nen(drift=0.002, vol=0.004), phi_bp=3.0)
    assert k.sharpe > 2 and k.dung_nghien_cuu and "Sharpe > 2" in k.ly_do


def test_du_lieu_ngau_nhien_khong_phai_luc_nao_cung_bi_chan():
    """Cảnh báo bằng test: quy tắc 'nửa sau Sharpe<=0' một mình KHÔNG đủ.
    Đo trên 8 seed ngẫu nhiên: chỉ một phần bị chặn, phần còn lại 'đậu' nhờ may."""
    chan = sum(danh_gia(nen(seed=s, drift=0.0, vol=0.01)).dung_nghien_cuu for s in range(1, 9))
    assert 0 < chan < 8


def test_phi_gap_doi_khong_tot_hon():
    b = nen(seed=5)
    assert sum(chay(b, phi_bp=6.0)) <= sum(chay(b, phi_bp=3.0))


def test_khong_nhin_truoc_cat_du_lieu():
    """Chạy tới ngày d: các phiên đã chốt phải trùng bản đầy đủ (trừ phiên cuối)."""
    b = nen(seed=9)
    day_du = chay(b)
    for d in (300, 500):
        assert chay(b[:d + 1])[:d] == pytest.approx(day_du[:d])


def test_gap_qua_sl_ra_o_gia_mo_khong_ra_o_sl():
    # 250 nến tăng đều -> có vị thế; rồi gap xuống sâu
    b = [{"time": str(i), "open": 100 + i * .1, "high": 100 + i * .1 + .2,
          "low": 100 + i * .1 - .2, "close": 100 + i * .1 + .05} for i in range(250)]
    gia_gap = 50.0
    b.append({"time": "250", "open": gia_gap, "high": 51, "low": 49, "close": 50})
    r = chay(b, sma_n=50, atr_n=14, he_so_atr=3.0, phi_bp=0.0)
    assert r[-1] < -0.4          # lỗ theo giá mở gap (~ -50%), không chỉ ở mức SL


def test_sharpe_hang_so_bang_khong():
    assert thong_ke([0.0] * 10)[1] == 0.0


def test_doc_csv_tab_va_phay(tmp_path):
    p1 = tmp_path / "a.csv"
    p1.write_text("time,open,high,low,close\n2026-01-01,1,2,0.5,1.5\n", encoding="utf-8")
    p2 = tmp_path / "b.csv"
    p2.write_text("<DATE>\t<OPEN>\t<HIGH>\t<LOW>\t<CLOSE>\n2026.01.01\t1\t2\t0.5\t1.5\n", encoding="utf-8")
    assert doc_csv(str(p1))[0]["close"] == 1.5
    assert doc_csv(str(p2))[0]["close"] == 1.5


def test_tin_hieu_het_thoat_o_gia_mo_khong_bi_tinh_nham_la_dinh_sl():
    """Lỗi Codex phát hiện: tín hiệu hết ở nến i-1, phiên i mở cao hơn SL rồi sập chạm SL.
    EA đóng lệnh ngay khi nến mới mở, nên phải thoát ở GIÁ MỞ, không phải ở SL."""
    def bar(o, h, l, c):
        return {"time": "x", "open": o, "high": h, "low": l, "close": c}
    b = [bar(10, 10.2, 9.8, 10), bar(10, 10.2, 9.8, 10), bar(10, 10.2, 9.8, 10), bar(10, 11.2, 9.9, 11),
         bar(11, 12.2, 10.9, 12), bar(12, 13.2, 11.9, 13), bar(13, 14.2, 12.9, 14), bar(14, 15.2, 13.9, 15),
         bar(15, 15.1, 13.4, 13.5), bar(13.6, 13.7, 5.0, 6.0)]
    r = chay(b, sma_n=3, atr_n=2, he_so_atr=0.5, phi_bp=0.0)
    assert r[-1] == pytest.approx(13.6 / 13.5 - 1)      # +0,74%, không phải -21,7%


def test_moc_mua_giu_khop_gia_dau_cuoi():
    b = nen(n=50, seed=3)
    r = mua_giu(b)
    von = 1.0
    for x_ in r:
        von *= 1 + x_
    assert von == pytest.approx(b[-1]["close"] / b[0]["close"])
