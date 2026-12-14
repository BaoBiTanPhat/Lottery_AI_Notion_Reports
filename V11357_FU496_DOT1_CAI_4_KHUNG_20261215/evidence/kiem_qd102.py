# -*- coding: utf-8 -*-
"""QD-102 (owner 15/12/2026 02:10:51 «xem và xử lý tiếp nha em» kèm chỉ thị TanPhatAI) — PHÉP MÁY cho phần kiểm được bằng mã:
  K1 (a · FU-496 đợt 1): 11 tệp trong kho mang ĐỦ chuỗi mới của 4 khung một phương án (a3b · v2-11 · G3 chữ · v2-3) + chuỗi phiên bản ?v= — lấy từ
     chính bộ ghép `fu496_dot1/va_fu496_dot1.SUA` (không chép tay). Kho = máy chủ: bộ cài so sha máy chủ trước khi chép và ghi kho sau khi kiểm đạt.
     Chỉ dò chuỗi MỚI (không đòi sha cả tệp) ⇒ sửa hợp lệ chỗ khác của main.py sau này không làm phép trượt giả.
  K2 (b · QD-038): mục QD-038 có `ra_soat_20261215` (giữ nhịp học lại hằng tuần) và `ngay_ra_soat` mới SAU 15/12 — bản tin đầu phiên thôi báo tới hạn.
    python docs/phien_20261206/chi_thi_1512/kiem_qd102.py              ⇒ KIEM_QD102=DAT
    python docs/phien_20261206/chi_thi_1512/kiem_qd102.py --thu-chan   ⇒ RM-15: bỏ một chuỗi mới ⇒ K1 trượt · bỏ dòng rà soát ⇒ K2 trượt · bản sạch đạt
"""
import copy
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SO_QD = os.path.join(REPO, "docs", "OWNER_DECISION_LEDGER.json")
_sp = importlib.util.spec_from_file_location("va_fu496_dot1", os.path.join(HERE, "fu496_dot1", "va_fu496_dot1.py"))
VA = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(VA)


def doc_kho() -> dict:
    return {rel: VA.lf(VA.doc_tho(rel)) for rel in VA.SUA}


def doc_so() -> dict:
    with open(SO_QD, encoding="utf-8") as fh:
        return json.load(fh)


def kiem(tep: dict, so: dict):
    loi, L = [], []
    thieu = [(rel, moi[:60]) for rel, ds in VA.SUA.items() for _cu, moi in ds if moi not in tep[rel]]
    L.append(f"  K1 FU-496 đợt 1: {sum(len(ds) for ds in VA.SUA.values())} chuỗi mới trong {len(VA.SUA)} tệp · thiếu {len(thieu)}"
             + (f" — {thieu[:3]}" if thieu else " ✓"))
    if thieu:
        loi.append("K1")
    q38 = next((x for x in so["quyet_dinh"] if x.get("id") == "QD-038"), {})
    k2 = bool(q38.get("ra_soat_20261215")) and str(q38.get("ngay_ra_soat", "")) > "2026-12-15"
    L.append(f"  K2 QD-038: rà soát 15/12 {'có' if q38.get('ra_soat_20261215') else 'CHƯA ghi'} · ngày rà mới {q38.get('ngay_ra_soat')} "
             f"{'✓' if k2 else '✗'}")
    if not k2:
        loi.append("K2")
    return loi, L


def thu_chan() -> int:
    tep, so = doc_kho(), doc_so()
    ket = [("T0 bản sạch ⇒ ĐẠT", not kiem(tep, so)[0])]
    t1 = dict(tep)
    rel, (_c, moi) = VA.SET_H, VA.SUA[VA.SET_H][0]
    t1[rel] = t1[rel].replace(moi, "")
    ket.append(("T1 bỏ một chuỗi mới a3b ⇒ K1 TRƯỢT", kiem(t1, so)[0] == ["K1"]))
    t2 = dict(tep)
    t2[VA.MAIN] = t2[VA.MAIN].replace("def _trang_thai_doctrine(", "def _trang_thai_doctrine_cu(")
    ket.append(("T2 đổi tên hàm v2-3 ⇒ K1 TRƯỢT", kiem(t2, so)[0] == ["K1"]))
    s3 = copy.deepcopy(so)
    for x in s3["quyet_dinh"]:
        if x.get("id") == "QD-038":
            x.pop("ra_soat_20261215", None)
    ket.append(("T3 bỏ dòng rà soát QD-038 ⇒ K2 TRƯỢT", kiem(tep, s3)[0] == ["K2"]))
    s4 = copy.deepcopy(so)
    for x in s4["quyet_dinh"]:
        if x.get("id") == "QD-038":
            x["ngay_ra_soat"] = "2026-12-15"
    ket.append(("T4 ngày rà vẫn 15/12 ⇒ K2 TRƯỢT", kiem(tep, s4)[0] == ["K2"]))
    for ten, ok in ket:
        print(f"  {'✓' if ok else '✗'} {ten}")
    dat = all(ok for _t, ok in ket)
    print(f"[thu_chan] {sum(ok for _t, ok in ket)}/{len(ket)} · THU_CHAN_QD102=" + ("DAT" if dat else "TRUOT"))
    return 0 if dat else 1


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if "--thu-chan" in sys.argv:
        return thu_chan()
    loi, L = kiem(doc_kho(), doc_so())
    print("# QD-102 — kiểm ràng buộc máy (FU-496 đợt 1 · QD-038 rà soát 15/12)")
    print("\n".join(L))
    print("KIEM_QD102=" + ("DAT" if not loi else "TRUOT " + ",".join(loi)))
    return 0 if not loi else 1


if __name__ == "__main__":
    sys.exit(main())
