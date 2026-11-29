"""Phiếu đề xuất JSON 10 trường (bài 17/18). KHÔNG có lot: lot do code tính; không có hàm gửi lệnh."""
TRUONG = ["thoi_diem_utc", "ma", "khung", "hanh_dong", "entry", "sl", "tp",
          "ly_do_ngan", "du_lieu_den", "phien_ban_prompt"]
MA_HOP_LE = {"XAUUSD", "USOIL", "BTCUSD"}
HANH_DONG = {"mua", "ban", "bo_qua"}


def kiem_phieu(p: dict) -> list[str]:
    """Trả danh sách lỗi; rỗng = phiếu hợp lệ. Một lỗi là không đi tiếp."""
    loi = []
    if "lot" in p:
        loi.append("phieu khong duoc co lot")
    thieu = [t for t in TRUONG if t not in p]
    if thieu:
        return loi + [f"thieu truong: {', '.join(thieu)}"]
    thua = [k for k in p if k not in TRUONG and k != "lot"]
    if thua:
        loi.append(f"truong la: {', '.join(thua)}")
    if p["ma"] not in MA_HOP_LE:
        loi.append("ma khong hop le")
    if p["hanh_dong"] not in HANH_DONG:
        loi.append("hanh_dong khong hop le")
    if p["hanh_dong"] == "bo_qua":
        return loi
    e, sl, tp = p["entry"], p["sl"], p["tp"]
    if not all(isinstance(x, (int, float)) and x > 0 for x in (e, sl, tp)):
        return loi + ["entry/sl/tp phai la so duong (lenh phai co SL)"]
    if p["hanh_dong"] == "mua" and not (sl < e < tp):
        loi.append("lenh mua can sl < entry < tp")
    if p["hanh_dong"] == "ban" and not (tp < e < sl):
        loi.append("lenh ban can tp < entry < sl")
    return loi
