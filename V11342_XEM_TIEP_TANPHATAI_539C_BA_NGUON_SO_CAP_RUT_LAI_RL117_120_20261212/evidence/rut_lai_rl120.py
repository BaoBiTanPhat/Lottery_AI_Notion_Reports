# -*- coding: utf-8 -*-
"""RL-120 (PRJ-RETRACTION-001) — cùng họ RL-118 (RM-07): ba câu nói «133 ngày cho thấy không cách cân / nghe nào hơn».

  V11339 §1 «Nhưng nghe AI có tốt hơn không? — Không, trên 133 ngày» · V11339 §4 «Dữ liệu 133 ngày cho thấy không cách cân nào … trúng hơn được về lâu
  dài» · V11341 §9 câu 8 «đo 133 ngày không cách cân nào hơn ngẫu nhiên».
  Đúng: tỉ lệ 133 ngày là tỉ lệ từng nhóm, không ghép cặp (MT nhóm AI 37,1% > FINAL 34,6%); so cặp cùng tập ngày ⇒ CHƯA PHÂN BIỆT ĐƯỢC. Kỳ vọng «không
  cách nào trúng hơn về lâu dài» có căn cứ — nhưng căn cứ là kiểm nguồn xổ 7 năm (QD-085 G1, 90 phép, V11212), không phải phép đo 133 ngày.

  --ghi-so · --thu-chan · (khô) · --ghi     python docs/phien_20261206/chi_thi_1212/rut_lai_rl120.py [--ghi-so | --thu-chan | --ghi]
"""
from __future__ import annotations

import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rut_lai_rl117_119 as R  # noqa: E402  (tiền đề số đọc lại trong module đó — đổi thì dừng)
from _v11217_rut_lai import _doc, _ghi, chen_tep  # noqa: E402

V, NGAY, REPO, PUB = R.V, R.NGAY, R.REPO, R.PUB
_A = _doc(os.path.join(HERE, "ai_ml_final_1212_out.txt"))
for x in ("45,9", "39,6", "34,6", "37,1", "28,6", "25,1"):
    assert x in _A or x.replace(",", ".") in _A, f"tỉ lệ {x} không còn trong ai_ml_final_1212_out.txt — đọc lại"
_P = R._P
for m in (r"\[MN\][\s\S]*?R2 đa số AI .*\(\+3 nháy / 106 ngày.*z cặp \+0\.29", r"\[MT\][\s\S]*?R2 đa số AI .*\(\+7 nháy / 117 ngày.*z cặp \+0\.79",
          r"\[MB\][\s\S]*?R2 đa số AI .*\(-4 nháy / 118 ngày.*z cặp -0\.60"):
    assert re.search(m, _P), f"so cặp đổi: {m}"

DAU_HIEU = ["nghe AI có tốt hơn không? — Không", "Dữ liệu 133 ngày cho thấy không cách cân nào", "đo 133 ngày không cách cân nào hơn ngẫu nhiên"]


def notes(rieng: bool) -> dict:
    so = "`docs/SO_RUT_LAI.json` RL-120" if rieng else "sổ rút lại (kho riêng) RL-120"
    sc = "`chi_thi_1212/so_cap_cach_total_1212_out.txt`" if rieng else "`so_cap_cach_total_1212_out.txt`"
    return {
        "120A": (f"> ⚠ **ĐÍNH CHÍNH RL-120 — câu «Nhưng nghe AI có tốt hơn không? — Không, trên 133 ngày» nói quá ({V}, 12/12/2026):** ba tỉ lệ dưới "
                 "là tỉ lệ từng nhóm, không ghép cặp theo ngày; ở MT nhóm AI còn cao hơn FINAL (37,1% · 34,6%). So cặp với FINAL trên CÙNG tập ngày, "
                 "cách «đa số AI»: MN +3 nháy / 106 ngày (z +0,29) · MT +7 / 117 (z +0,79) · MB −4 / 118 (z −0,60) ⇒ CHƯA PHÂN BIỆT ĐƯỢC, không phải "
                 "«Không». Lý do kỳ vọng không có cách nghe nào trúng hơn về lâu dài là kiểm nguồn xổ 7 năm (QD-085 G1, 90 phép), không phải phép đo "
                 f"133 ngày. Chi tiết: {sc} · {so}."),
        "120B": (f"> ⚠ **ĐÍNH CHÍNH RL-120 ({V}, 12/12/2026):** «Dữ liệu 133 ngày cho thấy không cách cân nào … trúng hơn được» gán nhầm căn cứ — so cặp "
                 "133 ngày chỉ cho «chưa phân biệt được» (đa số AI · đa số ML · 10 phiếu ngang nhau; chỉ MT 10 phiếu ngang nhau z +2,09, không qua "
                 "ngưỡng Bonferroni); căn cứ cho «không trúng hơn được về lâu dài» là kiểm nguồn 7 năm QD-085 G1. Đề xuất «không đổi gì khi chưa có "
                 f"anh quyết» giữ nguyên. {so}."),
    }


K, KC = notes(True), notes(False)
R.HANG["120T"] = (f"| 8′ | ⚠ **ĐÍNH CHÍNH RL-120** ({V}) | «đo 133 ngày không cách cân nào hơn ngẫu nhiên» gán nhầm căn cứ: so cặp cùng tập ngày chỉ cho «chưa "
                  "phân biệt được» (MT 10 phiếu ngang nhau z +2,09, không qua Bonferroni); căn cứ kỳ vọng là kiểm nguồn 7 năm QD-085 G1 | vẫn **giữ như "
                  "QD-087** (không đổi số khi chưa có bằng chứng + QD) | — |")
NEO = [("", "- **Nhưng nghe AI có tốt hơn không? — Không, trên 133 ngày:**", "khoi", "120A"),
       ("", "Dữ liệu 133 ngày cho thấy không cách cân nào «nghe AI nhiều hơn» hay «nghe ML nhiều hơn» trúng hơn được về lâu dài", "khoi", "120B")]
NEO_HANG = [("| 8 | V11339 | cân lại phiếu AI / ML trong FINAL", "120T")]


def them_rl(ghi: bool) -> int:
    p = os.path.join(REPO, "docs", "SO_RUT_LAI.json")
    goc = _doc(p)
    d = json.loads(goc)
    assert json.dumps(d, ensure_ascii=False, indent=1) == goc.rstrip("\n")
    if any(x["id"] == "RL-120" for x in d["muc"]):
        print("  · SO_RUT_LAI đã có RL-120 — bỏ qua")
        return 0
    assert d["muc"][-1]["id"] == "RL-119", "mục cuối sổ không phải RL-119"
    tk = [t.lower() for t in d["_tu_khoa_rut_lai"]]
    assert not [x for x in DAU_HIEU if any(t in x.lower() for t in tk)], "dấu hiệu tự chứa từ khoá rút lại (tự tha)"
    d["muc"].append({
        "id": "RL-120", "ngay_rut": NGAY,
        "cho_goc": f"REPORT_V11339.md §1 («Nhưng nghe AI có tốt hơn không?…») + §4 (dòng «Không đổi gì khi chưa có anh quyết») — V11339, 12/12/2026; "
                   f"REPORT_V11341.md §9 bảng câu 8 — V11341, 12/12/2026 (kho riêng `docs/phien_20261206/bao_cao/` + công khai `{R.R339}/` · `{R.R341}/`).",
        "nguyen_van_cau_sai": "V11339 §1: «**Nhưng nghe AI có tốt hơn không? — Không, trên 133 ngày:**» · V11339 §4: «Dữ liệu 133 ngày cho thấy không cách cân nào "
                              "«nghe AI nhiều hơn» hay «nghe ML nhiều hơn» trúng hơn được về lâu dài (QD-085 G1: nguồn xổ không có quy luật).» · V11341 câu 8: "
                              "«**giữ như QD-087** — đo 133 ngày không cách cân nào hơn ngẫu nhiên»",
        "dieu_dung": "Tỉ lệ 133 ngày (01/08 → 11/12) là tỉ lệ từng nhóm, không ghép cặp: MN FINAL 45,9% · AI 39,6%; MT 34,6% · 37,1% (AI cao hơn); MB 28,6% · "
                     "25,1%. So cặp với FINAL trên cùng tập ngày (so_cap_cach_total_1212): đa số AI MN +3 nháy/106 ngày z +0,29 · MT +7/117 z +0,79 · MB "
                     "−4/118 z −0,60; đa số ML MN −4 z −0,55 · MT −2 z −0,32 · MB −8 z −1,18; 10 phiếu ngang nhau MT +12 z +2,09 (1/21 vượt 1,96, 0/21 "
                     "qua Bonferroni 3,04) ⇒ chưa phân biệt được. Kỳ vọng «không cách nào trúng hơn về lâu dài» có căn cứ ở kiểm nguồn xổ 7 năm (QD-085 G1, "
                     "90 phép đăng ký trước, V11212) — câu gốc gán căn cứ đó cho phép đo 133 ngày.",
        "phep_do_tai_lap": "docs/phien_20261206/chi_thi_1212/ai_ml_final_1212.py ⇒ ai_ml_final_1212_out.txt · chi_thi_1212/so_cap_cach_total_1212.py ⇒ "
                           "so_cap_cach_total_1212_out.txt · web/backend/_v11212_kiem_nguon_xo.py (QD-085 G1).",
        "quyet_dinh_da_dua_tren_so_sai": "Không có quyết định của owner. Đề xuất «giữ như QD-087» (V11341 câu 8) và «không đổi gì khi chưa có anh quyết» (V11339 §4) "
                                         "viện dẫn câu này — cả hai giữ nguyên vì không đổi số; chỉ căn cứ được viết lại.",
        "dau_hieu": DAU_HIEU,
        "bao_cao": f"REPORT {V}"})
    d["_ban"] = f"{NGAY} · RL-117..119 · RL-120 (133 ngày chỉ «chưa phân biệt được»; căn cứ kỳ vọng là QD-085 G1)"
    if ghi:
        _ghi(p, json.dumps(d, ensure_ascii=False, indent=1) + ("\n" if goc.endswith("\n") else ""))
    print(f"  {'đã thêm' if ghi else '(khô) sẽ thêm'} RL-120 · sổ {len(d['muc'])} mục")
    return 1


def thu_chan() -> int:
    import _v11085_cong_rut_lai as C
    so = C.doc_so()
    mm = next((x for x in so["muc"] if x["id"] == "RL-120"), None)
    assert mm and mm["dau_hieu"] == DAU_HIEU, "chưa có RL-120 — chạy --ghi-so trước"
    L, loi, n = ["# RM-15 — thử chặn RL-120 (cổng `_v11085` như nay)"], [], 0
    for dh in DAU_HIEU:
        n += 1
        cau = f"# thử\n\nKết luận phiên: {dh}, dùng làm căn cứ.\n"
        chan = [v for v in C.quet_van_ban(cau, so) if v["id"] == "RL-120"]
        qua = not [v for v in C.quet_van_ban(cau + "\n" + K["120B"] + "\n", so) if v["id"] == "RL-120"]
        ok = bool(chan) and qua
        L.append(f"  {'✓' if ok else '✗'} «{dh}»: không nhãn ⇒ {'CHẶN' if chan else 'LỌT'} · kèm ghi chú ⇒ {'QUA' if qua else 'CHẶN'}")
        if not ok:
            loi.append(dh)
    for v in ("V11339", "V11341"):
        goc = _doc(os.path.join(PUB, R.cong_khai(v)))
        da = "ĐÍNH CHÍNH RL-120" in goc
        bat = [x for x in C.quet_van_ban(goc, so) if x["id"] == "RL-120"]
        if da:
            n += 1
            ok = not bat
            L.append(f"  {'✓' if ok else '✗'} {v} công khai đã chèn ⇒ cổng bắt {len(bat)} chỗ (phải 0)")
            if not ok:
                loi.append(v)
        else:
            L.append(f"  · {v} công khai chưa chèn ⇒ cổng bắt {len(bat)} chỗ" + ("" if bat else " — tha sẵn bởi ghi chú RL-117/119 đã chèn cạnh đó "
                                                                                    "(cùng điểm mù từ khoá lân cận, FU-537)"))
    L.append(f"THU_CHAN_RL120={'DAT' if not loi else 'HONG ' + str(loi)} · {n - len(loi)}/{n}")
    txt = "\n".join(L) + "\n"
    print(txt)
    R._ghi_tep(os.path.join(HERE, "thu_chan_rl120_out.txt"), txt)
    return 0 if not loi else 1


def main() -> int:
    if "--thu-chan" in sys.argv:
        return thu_chan()
    if "--ghi-so" in sys.argv:
        from _v11044_cong_so_hieu import so_trong_tiep
        assert so_trong_tiep("V") == V, f"số hiệu kế tiếp không còn là {V}"
        them_rl(True)
        return 0
    g = "--ghi" in sys.argv
    n = 0
    print("── KHO RIÊNG ──")
    n += chen_tep(R.rieng("V11339"), NEO, K, g, goc_dir=REPO)
    n += R.chen_hang(R.rieng("V11341"), NEO_HANG, g, REPO)
    print("── KHO CÔNG KHAI ──")
    n += chen_tep(R.cong_khai("V11339"), NEO, KC, g, goc_dir=PUB, thu_cong=True)
    n += R.chen_hang(R.cong_khai("V11341"), NEO_HANG, g, PUB, thu_cong=True)
    print(f"{'GHI' if g else 'CHAY_KHO'} — {n} chỗ" + ("" if g else " · thêm --ghi để ghi"))
    if g:
        print("RUT_LAI_RL120=XONG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
