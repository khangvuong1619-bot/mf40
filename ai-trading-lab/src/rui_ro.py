"""Phanh vốn bằng code: kill switch, inverse-vol, xác suất cháy tài khoản (bài 16, 9, từ điển)."""
import json
from pathlib import Path


def doc_nguong(duong_dan: str | Path = "config/nguong.json") -> dict:
    return json.loads(Path(duong_dan).read_text(encoding="utf-8"))


def kill_switch(von_dau_ngay: float, von_hien_tai: float, tran_lo_ngay_pct: float,
                file_stop_ton_tai: bool = False) -> tuple[bool, str]:
    """True = DỪNG, khoá mọi lệnh mới. Fail-closed: số liệu lạ cũng dừng."""
    if file_stop_ton_tai:
        return True, "co file STOP"
    if von_dau_ngay <= 0 or von_hien_tai <= 0:
        return True, "von khong hop le"
    lo_pct = (von_dau_ngay - von_hien_tai) / von_dau_ngay * 100
    if lo_pct >= tran_lo_ngay_pct:
        return True, f"lo ngay {lo_pct:.2f}% >= tran {tran_lo_ngay_pct}%"
    return False, "ok"


def sut_tu_dinh_pct(duong_von: list[float]) -> float:
    """Max drawdown (%) của đường vốn."""
    dinh, mdd = float("-inf"), 0.0
    for v in duong_von:
        dinh = max(dinh, v)
        mdd = max(mdd, (dinh - v) / dinh * 100)
    return mdd


def inverse_vol(bien_dong: dict[str, float]) -> dict[str, float]:
    """Tỉ trọng nghịch đảo biến động: tài sản rung càng mạnh, tỉ trọng càng nhỏ."""
    if any(v <= 0 for v in bien_dong.values()):
        raise ValueError("bien dong phai duong")
    nghich = {k: 1 / v for k, v in bien_dong.items()}
    tong = sum(nghich.values())
    return {k: v / tong for k, v in nghich.items()}


def xac_suat_chay(p_thang: float, so_mang: int) -> float:
    """Mô hình đơn giản: thắng/thua cùng một khoản cố định, vốn = so_mang khoản."""
    if not 0.5 < p_thang < 1:
        raise ValueError("can p_thang trong (0,5; 1)")
    return ((1 - p_thang) / p_thang) ** so_mang


def cho_phep_them_lenh(rui_ro_dang_mo_pct: list[float], rui_ro_moi_pct: float,
                       tran_tong_pct: float = 4.0) -> bool:
    """Khóa tổng rủi ro danh mục: tổng rủi ro (tại SL) của mọi lệnh đang mở + lệnh mới
    không được vượt trần (mặc định 4% vốn). Cho phép thêm lệnh khi True."""
    if rui_ro_moi_pct <= 0 or any(x < 0 for x in rui_ro_dang_mo_pct) or tran_tong_pct <= 0:
        raise ValueError("rui ro phai la so duong, tran phai duong")
    return sum(rui_ro_dang_mo_pct) + rui_ro_moi_pct <= tran_tong_pct + 1e-9
