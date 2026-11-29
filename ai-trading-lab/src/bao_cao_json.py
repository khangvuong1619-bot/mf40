"""Chạy mọi phương pháp trên các CSV nến D1 và ghi reports/ket-qua.json cho dashboard.
    python -m src.bao_cao_json data/XAUUSD_D1.csv data/BTCUSD_D1.csv --phi 3 --out reports/ket-qua.json
    python -m src.bao_cao_json --mau          # dữ liệu TỔNG HỢP để xem thử dashboard (không phải thị trường)
Mọi kết quả xếp nhãn trung thực: không có nhãn "tốt"; tốt nhất là "CHƯA BỊ LOẠI".
"""
import argparse
import datetime as dt
import json
import math
import random
from pathlib import Path

from src.backtest_csv import doc_csv, thong_ke, mua_giu
from src.phuong_phap import PHUONG_PHAP, so_lan_vao


def _duong_von(rets, diem=150):
    v, out = 1.0, []
    for r in rets:
        v *= 1 + r
        out.append(v)
    if len(out) <= diem:
        return [round(x, 4) for x in out]
    buoc = (len(out) - 1) / (diem - 1)
    return [round(out[round(k * buoc)], 4) for k in range(diem)]


def _thong_ke_day_du(rets):
    tong, sh, dd = thong_ke(rets)
    nua = len(rets) // 2
    return {"tong": tong, "sharpe": sh, "mdd": dd, "nua_sau": thong_ke(rets[nua:])[1],
            "so_lan_vao": so_lan_vao(rets)}


def nhan(tt, tt_gap_doi, mg, toi_thieu_lenh=30, may_rui=0.0):
    """Nhãn theo reports/dieu-kien-dung.md. Trả (nhãn, [lý do])."""
    ly_do = []
    if tt_gap_doi["nua_sau"] <= 0:
        ly_do.append("Sharpe nua sau (phi gap doi) <= 0")
    if tt_gap_doi["sharpe"] < mg["sharpe"] and tt_gap_doi["mdd"] >= mg["mdd"]:
        ly_do.append("khong hon mua-giu ve Sharpe va khong giam duoc MaxDD")
    if ly_do:
        return "LOAI", ly_do
    if tt["sharpe"] > 2:
        return "NGHI BUG", ["Sharpe > 2 tren nen ngay"]
    if tt["so_lan_vao"] < toi_thieu_lenh:
        return "CHUA DU MAU", [f"so lan vao lenh {tt['so_lan_vao']} < {toi_thieu_lenh}"]
    if tt["sharpe"] <= may_rui:
        return "TRONG VUNG MAY RUI", [f"Sharpe {tt['sharpe']:.2f} <= nguong may rui {may_rui:.2f} (chon tot nhat trong nhieu lan thu)"]
    return "CHUA BI LOAI", ["Chua phai bang chung co loi the"]


def danh_gia_tat_ca(du_lieu: dict, phi_bp: float = 3.0, tong_hop: bool = False) -> dict:
    so_thu = len(du_lieu) * len(PHUONG_PHAP)
    kq = {"tao_luc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
          "du_lieu_tong_hop": tong_hop, "phi_bp": phi_bp, "so_lan_thu": so_thu,
          "gioi_han": {"rui_ro_moi_lenh_pct": 1.0, "tran_lo_ngay_pct": 2.0,
                       "tran_lo_thang_pct": 10.0, "tran_tong_rui_ro_pct": 4.0},
          "ma": {}}
    for ma, bars in du_lieu.items():
        nam = len(bars) / 252
        may_rui = math.sqrt(2 * math.log(max(so_thu, 2))) / math.sqrt(max(nam, 0.1))
        mg_rets = mua_giu(bars)
        mg = _thong_ke_day_du(mg_rets)
        ds = []
        for ten, ham in PHUONG_PHAP.items():
            r1, r2 = ham(bars, phi_bp), ham(bars, 2 * phi_bp)
            tt, tt2 = _thong_ke_day_du(r1), _thong_ke_day_du(r2)
            lb, ld = nhan(tt, tt2, mg, may_rui=may_rui)
            ds.append({"ten": ten, **tt, "sharpe_gap_doi": tt2["sharpe"], "nua_sau_gap_doi": tt2["nua_sau"],
                       "nhan": lb, "ly_do": ld, "duong_von": _duong_von(r1)})
        kq["ma"][ma] = {"so_nen": len(bars), "nam": round(nam, 2), "nguong_may_rui_sharpe": round(may_rui, 2),
                        "tu": bars[0]["time"], "den": bars[-1]["time"],
                        "mua_giu": {**mg, "duong_von": _duong_von(mg_rets)}, "phuong_phap": ds}
    return kq


def du_lieu_tong_hop(seed=11, n=1500):
    """Chuỗi giá giả: một có xu hướng, một đi bộ ngẫu nhiên, một dao động. KHÔNG phải thị trường thật."""
    out = {}
    for ten, drift, vol in (("MAU_XU_HUONG", 0.0005, 0.01), ("MAU_NGAU_NHIEN", 0.0, 0.012), ("MAU_BIEN_DONG", 0.0001, 0.02)):
        rnd = random.Random(seed + len(ten))
        g, bars = 100.0, []
        for i in range(n):
            o = g
            g *= 1 + rnd.gauss(drift, vol)
            bars.append({"time": f"n{i}", "open": o, "high": max(o, g) * 1.004, "low": min(o, g) * 0.996, "close": g})
        out[ten] = bars
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="*")
    ap.add_argument("--phi", type=float, default=3.0)
    ap.add_argument("--out", default="reports/ket-qua.json")
    ap.add_argument("--mau", action="store_true")
    a = ap.parse_args()
    if a.mau:
        kq = danh_gia_tat_ca(du_lieu_tong_hop(), a.phi, tong_hop=True)
        out = Path("dashboard/mau-tong-hop.json")
    else:
        if not a.csv:
            ap.error("can it nhat 1 file CSV hoac --mau")
        du = {Path(p).stem.split("_")[0].upper(): doc_csv(p) for p in a.csv}
        kq = danh_gia_tat_ca(du, a.phi)
        out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(kq, ensure_ascii=False), encoding="utf-8")
    print("Da ghi", out, "| so lan thu:", kq["so_lan_thu"])


if __name__ == "__main__":
    main()
