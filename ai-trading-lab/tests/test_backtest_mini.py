import random
import pytest
from src.backtest_mini import tin_hieu, loi_nhuan, von_cuoi


def gia_ngau_nhien(n=600, seed=7):
    """Đi bộ ngẫu nhiên: KHÔNG có lợi thế thật, nên kết quả đẹp = có bug."""
    rnd = random.Random(seed)
    g, out = 100.0, []
    for _ in range(n):
        g *= 1 + rnd.gauss(0, 0.01)
        out.append(g)
    return out


@pytest.mark.parametrize("seed", range(1, 13))
def test_an_gian_tuong_lai_cho_ket_qua_ao(seed):
    """Dữ liệu ngẫu nhiên không có lợi thế: bản nhìn trước vẫn lãi ảo (đo trên 12 seed:
    ăn gian 1,88x–3,23x, bản đúng 0,62x–1,45x)."""
    g = gia_ngau_nhien(seed=seed)
    sach = von_cuoi(loi_nhuan(g, 20, shift=True))
    gian = von_cuoi(loi_nhuan(g, 20, shift=False))
    assert gian > 1.5 * sach
    assert gian > 1.8
    assert sach < 2.0


def test_phi_lam_giam_ket_qua():
    g = gia_ngau_nhien()
    assert von_cuoi(loi_nhuan(g, 20, phi=0.003)) < von_cuoi(loi_nhuan(g, 20, phi=0.0))


@pytest.mark.parametrize("d", [100, 250, 400])
def test_phep_thu_cat_du_lieu(d):
    """Chạy tới ngày d phải ra đúng dòng d của bản chạy toàn bộ."""
    g = gia_ngau_nhien()
    day_du = loi_nhuan(g, 20, shift=True)
    cat = loi_nhuan(g[:d + 1], 20, shift=True)
    assert cat[-1] == pytest.approx(day_du[d - 1])
    assert tin_hieu(g[:d + 1], 20)[-1] == tin_hieu(g, 20)[d]


def test_phep_thu_cat_du_lieu_bat_loi_nhin_truoc():
    """Cùng phép thử đó với shift=False vẫn đi qua vì lỗi nằm ở chỗ khác:
    shift=False ĂN lợi suất nến i bằng tín hiệu chốt cuối nến i -> chỉ phép so sánh với đáp án
    ngẫu nhiên (test trên) mới lộ ra. Đây là bài học: một phép thử không đủ."""
    g = gia_ngau_nhien()
    assert loi_nhuan(g[:301], 20, shift=False)[-1] == pytest.approx(loi_nhuan(g, 20, shift=False)[299])
