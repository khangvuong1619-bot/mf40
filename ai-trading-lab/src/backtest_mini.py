"""Backtest tối giản để TẬP lỗi nhìn trước tương lai (bài 21 + từ điển).
Chiến lược: nếu đóng cửa > trung bình n phiên thì giữ (1), ngược lại đứng ngoài (0).
"""


def tin_hieu(dong_cua: list[float], n: int) -> list[int]:
    """Tín hiệu chốt tại lúc đóng nến i (dùng dữ liệu tới hết nến i)."""
    sig = []
    for i in range(len(dong_cua)):
        if i + 1 < n:
            sig.append(0)
        else:
            tb = sum(dong_cua[i + 1 - n:i + 1]) / n
            sig.append(1 if dong_cua[i] > tb else 0)
    return sig


def loi_nhuan(dong_cua: list[float], n: int, shift: bool = True, phi: float = 0.0) -> list[float]:
    """Lợi suất mỗi phiên.
    shift=True  : tín hiệu chốt ở nến i chỉ nắm giữ từ phiên i+1  (đúng).
    shift=False : dùng tín hiệu nến i để ăn luôn lợi suất nến i    (ĂN GIAN TƯƠNG LAI).
    phi: chi phí mỗi lần đổi vị thế (tỉ lệ, 0.0015 = 15 bp).
    """
    sig = tin_hieu(dong_cua, n)
    kq, truoc = [], 0
    for i in range(1, len(dong_cua)):
        vi_the = sig[i - 1] if shift else sig[i]
        r = dong_cua[i] / dong_cua[i - 1] - 1
        kq.append(vi_the * r - (phi if vi_the != truoc else 0.0))
        truoc = vi_the
    return kq


def von_cuoi(rets: list[float], von: float = 1.0) -> float:
    for r in rets:
        von *= 1 + r
    return von
