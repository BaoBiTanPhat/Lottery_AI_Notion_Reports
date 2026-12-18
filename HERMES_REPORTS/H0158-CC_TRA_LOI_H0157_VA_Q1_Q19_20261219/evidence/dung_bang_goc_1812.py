"""Dựng BẢNG GỐC + BẢNG NGỌN + BẢNG KẾT QUẢ ngày 18/12/2026 theo lược đồ H0157-HERMES mục 2.

KHÔNG kết nối máy chủ — chỉ đọc hai tệp JSON đã chụp:
  ../phien_20261206/chi_thi_1712/truy_total_1712/du_lieu_may_chu_20261218.json
  ./lech_db_1718_out.json

Ra (cạnh script): bang_goc_20261218.csv · bang_ngon_20261218.csv · bang_ketqua_20261218.csv
Chuỗi 2–3 chữ số giữ nguyên số 0 (cột CSV ghi dạng văn bản, không dùng số).
Không chứa người dùng / hạ tầng / đăng nhập / mã kênh.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SRC18 = HERE.parents[0] / "phien_20261206" / "chi_thi_1712" / "truy_total_1712" / "du_lieu_may_chu_20261218.json"

NGAY = "2026-12-18"
HAN = {"MN": "15:45", "MT": "16:58", "MB": "17:58"}          # §55 · mốc FINAL giờ VN
NHOM = {
    "claude-opus-4-6": "AI", "gemini-2.5-flash": "AI", "gpt-oss-120b": "AI",
    "lstm": "ML", "xgboost": "ML", "random-forest": "ML", "meta-learning": "ML",
    "smart-ml": "GHEP", "smart-ensemble": "GHEP", "combo-no-token": "GHEP", "combo-super": "GHEP",
}
# Đội ra số (output_eligible) — 10 model; combo-no-token có phiếu nhưng KHÔNG thuộc đội
DOI_RA_SO = {"claude-opus-4-6", "gemini-2.5-flash", "gpt-oss-120b", "lstm", "xgboost",
             "random-forest", "meta-learning", "smart-ml", "smart-ensemble", "combo-super"}
# Phiên bản tầng sinh số (mã đang phục vụ, HEAD 75a392c; không có commit nào đụng gpt_analyzer.py từ 08/12)
PHIEN_BAN = {"AI": "PB-22.0/SP-5.0/RR-18.0/CTX-20.0", "ML": "model 2026-12-13 02:00-02:03", "GHEP": "ghep-tu-phieu"}


def ma_phieu(ngay: str, mien: str, model: str) -> str:
    return "P" + hashlib.sha256(f"{ngay}|{mien}|{model}".encode()).hexdigest()[:10]


def ds(x):
    try:
        v = json.loads(x) if isinstance(x, str) else x
    except Exception:
        return []
    return v if isinstance(v, list) else ([] if v is None else [v])


def gio(s):
    return (s or "")[11:19]


def main() -> int:
    d18 = json.load(io.open(SRC18, encoding="utf-8"))
    dl = json.load(io.open(HERE / "lech_db_1718_out.json", encoding="utf-8"))

    # giờ nguồn mới nhất từng miền = created_at muộn nhất của các đài NGUỒN có mặt lúc sinh phiếu
    kq = [r for r in dl["lottery_results_1618"] if r["date"] == NGAY]
    gio_nguon = {}
    for R in ("MN", "MT", "MB"):
        ts = sorted(r["created_at"] for r in kq if r["region"] == R)
        gio_nguon[R] = ts[-1] if ts else ""

    # ───────── BẢNG GỐC ─────────
    hang_goc = []
    for R in ("MN", "MT", "MB"):
        for p in d18[R]["predictions"]:
            m = p["ai_model"]
            nhom = NHOM.get(m, "?")
            chinh_phu = ds(p["main_numbers"])
            tao = p["created_at"]
            han_dt = datetime.fromisoformat(f"{NGAY}T{HAN[R]}:00+07:00")
            try:
                muon = "CO" if datetime.fromisoformat(tao) > han_dt else "KHONG"
            except Exception:
                muon = "?"
            # nguồn mới nhất CÓ THỂ dùng lúc sinh phiếu = đài miền trước đã vào DB trước giờ tạo
            nguon_truoc = [r["created_at"] for r in kq if r["created_at"] < tao]
            hang_goc.append({
                "ngay": NGAY, "mien": R, "ma_phieu_khong_dinh_danh": ma_phieu(NGAY, R, m),
                "nhom": nhom, "mo_hinh": m, "phien_ban": PHIEN_BAN.get(nhom, ""),
                "luot": p["run_source"] or "", "gio_tao": gio(tao),
                "gio_nguon_moi_nhat": gio(sorted(nguon_truoc)[-1]) if nguon_truoc else "",
                "gio_chot": HAN[R], "muon": muon,
                "thuc_dung": "CO" if m in DOI_RA_SO else "KHONG(ngoai doi ra so)",
                "chinh": chinh_phu[0] if len(chinh_phu) > 0 else "",
                "phu": chinh_phu[1] if len(chinh_phu) > 1 else "",       # THIEU = de trong, khong bia
                "xien2": "KHONG_CO_O_TANG_MODEL", "xien3": "KHONG_CO_O_TANG_MODEL",
                "ba_cang": "KHONG_CO_O_TANG_MODEL",
                "nhan": p["verdict"] or "", "muc_tu_tin": p["strength"],
                "chi_phi": "KHONG_LUU_TRONG_DB", "loi": "",
                "trang_thai_cham": p["status"] or "",
            })

    # ───────── BẢNG KẾT QUẢ + CHẤM ─────────
    hang_kq, duoi_mien = [], {}
    for r in kq:
        pz = json.loads(r["prizes_json"] or "{}")
        duoi = sorted({str(v)[-2:] for _k, vals in pz.items()
                       for v in (vals if isinstance(vals, list) else [vals]) if v and len(str(v)) >= 2})
        duoi_mien.setdefault(r["region"], set()).update(duoi)
        hang_kq.append({
            "ngay": r["date"], "mien": r["region"], "dai": r["station"],
            "DB": pz.get("Giải Đặc Biệt", ""), "G8": pz.get("Giải tám", ""),
            "so_duoi_2so": len(duoi), "duoi_2so": " ".join(duoi),
            "gio_co_du_lieu": r["created_at"], "sua_sau_chot": "KHONG (created_at = lan ghi dau)",
        })

    # ───────── BẢNG NGỌN ─────────
    hang_ngon = []
    for R in ("MN", "MT", "MB"):
        b = d18[R]["final_bundles"][0] if d18[R]["final_bundles"] else {}
        bt = (b.get("bach_thu") or "")
        lo2 = ds(b.get("lo2"))
        x2, x3 = ds(b.get("xien2")), ds(b.get("xien3"))
        phieu = {}
        for p in d18[R]["predictions"]:
            if p["ai_model"] not in DOI_RA_SO:
                continue
            for i, n in enumerate(ds(p["main_numbers"])):
                phieu.setdefault(str(n), []).append(f"{p['ai_model']}#{i + 1}")
        for n, ai in sorted(phieu.items(), key=lambda kv: -len(kv[1])):
            vai = []
            if n == bt:
                vai.append("BACH_THU")
            if n in lo2:
                vai.append("LO2")
            if n in x2:
                vai.append("XIEN2")
            if n in x3:
                vai.append("XIEN3")
            hang_ngon.append({
                "ngay": NGAY, "mien": R, "so": n, "so_phieu": len(ai),
                "model_goc_dua_so": " ".join(ai),
                "vai_tro_cuoi": "+".join(vai) if vai else "KHONG_VAO_THE_NAO",
                "trung_lo": "CO" if n in duoi_mien.get(R, set()) else "KHONG",
                "pp_chon": b.get("generation_method", ""), "dong_thuan": b.get("consensus_level", ""),
                "diem_cao_nhat_bang": b.get("top_score", ""),
                "ghi_de": "KHONG (V10767/V10789/V10790 tat tu V10917; V10640 chi MN)",
            })

    def ghi(ten, rows):
        p = HERE / ten
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        print(f"  {ten}: {len(rows)} dong")

    print(f"=== DUNG BANG {NGAY} ===")
    ghi("bang_goc_20261218.csv", hang_goc)
    ghi("bang_ngon_20261218.csv", hang_ngon)
    ghi("bang_ketqua_20261218.csv", hang_kq)

    print("\n=== DOI CHIEU TRUC TIEP 18/12 (bach thu, thuoc do = trung LO) ===")
    hermes = {"MN": "57", "MT": "87", "MB": "04"}
    for R in ("MN", "MT", "MB"):
        b = d18[R]["final_bundles"][0]
        w = b["bach_thu"]
        hw = w in duoi_mien.get(R, set())
        hh = hermes[R] in duoi_mien.get(R, set())
        print(f"  {R}: WebApp {w} {'TRUNG' if hw else 'truot'} | Hermes {hermes[R]} {'TRUNG' if hh else 'truot'} "
              f"| {len(duoi_mien.get(R, set()))} duoi")
    print("\n=== ORACLE 18/12 (co >=1 model trung nhung TOTAL truot?) ===")
    for R in ("MN", "MT", "MB"):
        b = d18[R]["final_bundles"][0]
        so = {str(n) for p in d18[R]["predictions"] if p["ai_model"] in DOI_RA_SO for n in ds(p["main_numbers"])}
        trung = sorted(s for s in so if s in duoi_mien.get(R, set()))
        print(f"  {R}: k={len(so)} so khac nhau · model trung={trung or '-'} · TOTAL {b['bach_thu']} "
              f"{'TRUNG' if b['bach_thu'] in duoi_mien.get(R, set()) else 'TRUOT'} "
              f"=> {'KHOANG TRONG' if trung and b['bach_thu'] not in duoi_mien.get(R, set()) else 'khong'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
