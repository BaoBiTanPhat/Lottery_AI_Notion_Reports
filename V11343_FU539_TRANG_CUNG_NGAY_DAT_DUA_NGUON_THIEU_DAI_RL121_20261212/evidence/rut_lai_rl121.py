# -*- coding: utf-8 -*-
"""RL-121 (PRJ-RETRACTION-001) — «xosodaiphat là nguồn GHI DB đầu tiên ở 5/21 miền-ngày 05 → 11/12» SAI SỐ.

  Phép `fu539c2/soat_nguon_cao_may_chu.py` (V11342) coi dòng [SCRAPE_OK] ĐẦU TIÊN của mỗi (ngày, miền) là lượt ghi DB. Job cào chỉ ghi khi đủ đài
  (cổng D1 `scheduler.py:1508-1525`): lượt đầu thiếu đài bị chặn rồi cào lại. Đúng (`fu539c2/dem_luot_ghi_db_out.txt`): lượt GHI DB = lượt đủ đài
  đầu tiên ⇒ xskt 15 · xosodaiphat 3 (05/12 MN · 05/12 MB · 09/12 MB) · minhngoc 3; 05/12 MT và 11/12 MT lượt đầu xosodaiphat thiếu đài, xskt ghi.
  Kết luận chính GIỮ: xosodaiphat không soát ngày mà vẫn ghi DB thật (3/21) ⇒ 539c v2 vẫn phải phủ nó.

  Phát hiện 12/12 tối khi đọc nhật ký lượt cào lúc xổ (`fu539c2/soat_cao_1212_out.txt`: MN xosodaiphat thắng 6 lượt liền với 1/4 · 3/4 đài, đều bị
  chặn; xskt ghi 4/4 lúc 16:41:49).

  --ghi-so · --thu-chan · (khô) · --ghi     python docs/phien_20261206/chi_thi_1212/rut_lai_rl121.py [--ghi-so | --thu-chan | --ghi]
"""
from __future__ import annotations

import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rut_lai_rl117_119 as R  # noqa: E402
from _v11217_rut_lai import _doc, _ghi, chen_tep  # noqa: E402

V, NGAY, REPO, PUB, BC = "V11343", "2026-12-12", R.REPO, R.PUB, R.BC
R342 = "V11342_XEM_TIEP_TANPHATAI_539C_BA_NGUON_SO_CAP_RUT_LAI_RL117_120_20261212"
R.THU_MUC["V11342"] = R342

# ── tiền đề: số đúng đọc lại từ tệp kết quả (RM-11) ──
_D = _doc(os.path.join(HERE, "fu539c2", "dem_luot_ghi_db_out.txt"))
for x in ("nguồn thắng LƯỢT ĐẦU : {'xsdp': 5, 'xskt': 13, 'minhngoc': 3}", "nguồn GHI DB (đủ đài): {'xsdp': 3, 'xskt': 15, 'minhngoc': 3}",
          "xosodaiphat GHI DB thật (3): ['05/12/2026 MN', '05/12/2026 MB', '09/12/2026 MB']", "DEM_LUOT_GHI_DB=DAT"):
    assert x in _D, f"dem_luot_ghi_db_out.txt đổi: thiếu «{x}» — đọc lại trước khi rút"

DAU_HIEU = ["ghi DB đầu tiên 5/21 miền-ngày", "ghi DB đầu tiên ở 5/21 miền-ngày", "ghi DB đầu tiên ở **5/21 miền-ngày**",
            "thắng lượt ghi DB 5/21 miền-ngày", "thắng lượt ghi DB: **xskt 13 · xosodaiphat 5", "xskt 13 · xosodaiphat 5 · minhngoc 3 (21 miền-ngày)"]

DUNG = ("lượt GHI DB thật (lượt đủ đài đầu tiên — job cào chỉ ghi khi đủ đài) 05 → 11/12: xskt 15 · xosodaiphat **3** (05/12 MN · 05/12 MB · 09/12 MB) · "
        "minhngoc 3; hai lượt đầu còn lại của xosodaiphat (05/12 MT 2/3 đài · 11/12 MT 1/2 đài) bị cổng đếm đài chặn, xskt ghi")


def notes(rieng: bool) -> dict:
    so = "`docs/SO_RUT_LAI.json` RL-121" if rieng else "sổ rút lại (kho riêng) RL-121"
    tp = "`chi_thi_1212/fu539c2/dem_luot_ghi_db_out.txt`" if rieng else f"`dem_luot_ghi_db_out.txt` (evidence {V})"
    duoi = f"Kết luận xosodaiphat không soát ngày mà vẫn ghi DB thật giữ nguyên ⇒ 539c v2 vẫn phải phủ nguồn này. {tp} · {so}."
    return {
        "121T": f"> ⚠ **ĐÍNH CHÍNH RL-121 (tiêu đề) — «ghi DB đầu tiên 5/21 miền-ngày» sai số ({V}, 12/12/2026):** 5/21 là lượt ĐẦU, không phải lượt ghi; {DUNG}. {duoi}",
        "121S": f"> ⚠ **ĐÍNH CHÍNH RL-121 (tóm tắt) — «là nguồn ghi DB đầu tiên ở 5/21 miền-ngày» sai số ({V}, 12/12/2026):** {DUNG}. {duoi}",
        "121N": f"> ⚠ **ĐÍNH CHÍNH RL-121 (mục 3.1) — «nguồn thắng lượt ghi DB: xskt 13 · xosodaiphat 5 · minhngoc 3» và «năm lượt xosodaiphat thắng» là lượt "
                f"ĐẦU, không phải lượt ghi ({V}, 12/12/2026):** {DUNG}. {duoi}",
        "121C": f"> ⚠ **ĐÍNH CHÍNH RL-121 — «thắng lượt ghi DB 5/21 miền-ngày» ở bước 1 sai số ({V}, 12/12/2026):** {DUNG}. {duoi}",
        "121A": f"> ⚠ **ĐÍNH CHÍNH RL-121 — con số «5/21 miền-ngày» trong ghi chú RL-117 trên sai số ({V}, 12/12/2026):** {DUNG}. Phần còn lại của ghi chú "
                f"RL-117 giữ nguyên. {tp} · {so}.",
        "121B": f"> ⚠ **ĐÍNH CHÍNH RL-121 — con số «ghi DB đầu tiên 5/21 miền-ngày» trong ghi chú RL-117 trên sai số ({V}, 12/12/2026):** {DUNG}. Phần còn lại "
                f"của ghi chú RL-117 giữ nguyên. {tp} · {so}.",
    }


K, KC = notes(True), notes(False)
R.HANG["121H"] = (f"| 4″ | ⚠ **ĐÍNH CHÍNH RL-121** ({V}) | «ghi DB đầu tiên 5/21 miền-ngày» ở hàng 4′ sai số: lượt GHI DB thật xosodaiphat 3/21 "
                  "(05/12 MN · 05/12 MB · 09/12 MB), xskt 15, minhngoc 3 — lượt đầu thiếu đài bị cổng đếm đài chặn | không đổi đề xuất (539c v2 vẫn phải "
                  "phủ xosodaiphat) | — |")
R.HANG["121V"] = (f"| ⚠ **ĐÍNH CHÍNH RL-121** — hàng trên | «xskt 13 · xosodaiphat 5 · minhngoc 3» là nguồn thắng lượt ĐẦU, không phải lượt ghi DB | "
                  f"lượt GHI DB (đủ đài): xskt 15 · xosodaiphat 3 · minhngoc 3 | {V} | `fu539c2/dem_luot_ghi_db.py` ⇒ `DEM_LUOT_GHI_DB=DAT` |")
R.HANG["121L"] = (f"| ⚠ **ĐÍNH CHÍNH RL-121** ({V}) | «thắng lượt ghi DB 5/21 miền-ngày» ở hàng `CODE_DID` sai số — lượt GHI DB thật xosodaiphat 3/21 (lượt đầu 5/21 "
                  "gồm 2 lượt thiếu đài bị cổng đếm đài chặn) | `fu539c2/dem_luot_ghi_db_out.txt` · RL-121 |")

NEO_342 = [("", "# V11342 — Rạng sáng 12/12: owner «Xem tiếp dùm anh»", "dong", "121T"),
           ("", "và là nguồn ghi DB đầu tiên ở **5/21 miền-ngày** từ 05 → 11/12", "dong", "121S"),
           ("", "- **Nhật ký máy chủ 05 → 11/12** (chỉ đọc): 21 miền-ngày có lượt cào thành công", "dong", "121N")]
NEO_HANG_342 = [("| nguồn thắng lượt cào trên máy chủ | chưa đo |", "121V"), ("| `DOC_SAID` | V11336 · V11341 «chặn sai ở gốc»", "121L")]
NEO_CTX = [("", "1. Đọc mã bộ cào `scraper.py` cả ba nguồn + vòng thử lại `scheduler.py`", "dong", "121C")]
NEO_336 = [("", "ĐÍNH CHÍNH RL-117 — câu «chặn giá trị sai ngay ở gốc bằng 539c (+ 539b)» ở mục này nói quá", "dong", "121A"),
           ("", "ĐÍNH CHÍNH RL-117 — «Chặn ở gốc (539c soát ngày trang xskt · 539b đối soát D-1)» ở mục này nói quá", "dong", "121B")]
NEO_HANG_341 = [("| 4′ | ⚠ **ĐÍNH CHÍNH RL-117**", "121H")]
CTX = "CONVERSATION_CONTEXT_V11342_20261212.md"


def them_rl(ghi: bool) -> int:
    p = os.path.join(REPO, "docs", "SO_RUT_LAI.json")
    goc = _doc(p)
    d = json.loads(goc)
    assert json.dumps(d, ensure_ascii=False, indent=1) == goc.rstrip("\n")
    if any(x["id"] == "RL-121" for x in d["muc"]):
        print("  · SO_RUT_LAI đã có RL-121 — bỏ qua")
        return 0
    assert d["muc"][-1]["id"] == "RL-120", "mục cuối sổ không phải RL-120"
    tk = [t.lower() for t in d["_tu_khoa_rut_lai"]]
    assert not [x for x in DAU_HIEU if any(t in x.lower() for t in tk)], "dấu hiệu tự chứa từ khoá rút lại (tự tha)"
    d["muc"].append({
        "id": "RL-121", "ngay_rut": NGAY,
        "cho_goc": f"REPORT_V11342.md tiêu đề · §1 · §3.1 · §5 bảng · bảng ba lớp §62 + CONVERSATION_CONTEXT_V11342_20261212.md bước 1 — V11342, 12/12/2026; "
                   f"ghi chú RL-117 trong REPORT_V11336.md (2 chỗ) và hàng 4′ REPORT_V11341.md §9 (chèn 12/12/2026, V11342); mục RL-117 của sổ này "
                   f"(dieu_dung · phep_do_tai_lap); khối CHANGELOG V11342 và khối FU-539 V11342 của FOLLOW_UP_TRACKER (sửa ở khối {V} — hai sổ chỉ thêm) "
                   f"(kho riêng `docs/phien_20261206/bao_cao/` + công khai `{R342}/` · `{R.R336}/` · `{R.R341}/`).",
        "nguyen_van_cau_sai": "V11342 §1: «**xosodaiphat không soát ngày ở đâu cả**, và là nguồn ghi DB đầu tiên ở **5/21 miền-ngày** từ 05 → 11/12 (nhật ký máy "
                              "chủ, chỉ đọc).» · V11342 §3.1: «nguồn thắng lượt ghi DB: **xskt 13 · xosodaiphat 5 · minhngoc 3**. Năm lượt xosodaiphat thắng: "
                              "05/12 MN · MT · MB, 09/12 MB, 11/12 MT.» · ghi chú RL-117: «xosodaiphat (không soát ngày, ghi DB đầu tiên 5/21 miền-ngày 05 → 11/12)»",
        "dieu_dung": "Job cào (`scheduler.py:1508-1525`) chỉ ghi `lottery_results` khi số đài ≥ EXPECTED_STATION_COUNT[(miền, thứ)] (D1) và đủ ô giải (D2); "
                     "lượt thiếu đài bị chặn, chờ 30–60 giây rồi đua lại. Lượt ghi DB = lượt [SCRAPE_OK] đủ đài đầu tiên: 05 → 11/12 xskt 15 · xosodaiphat 3 "
                     "(05/12 MN · 05/12 MB · 09/12 MB) · minhngoc 3. Lượt ĐẦU: xsdp 5 · xskt 13 · minhngoc 3 — 05/12 MT (xsdp 2/3 đài) và 11/12 MT (1/2) bị "
                     "chặn, xskt ghi. Kết luận «xosodaiphat không soát ngày mà vẫn ghi DB thật» giữ nguyên (3/21).",
        "phep_do_tai_lap": "docs/phien_20261206/chi_thi_1212/fu539c2/dem_luot_ghi_db.py ⇒ dem_luot_ghi_db_out.txt (đọc soat_nguon_cao_may_chu_out.json đã "
                           "commit — nhật ký máy chủ nay đã xoay vòng, mất ngày 05/12; số đài kỳ vọng đọc AST từ scheduler.py) · nhật ký lượt cào 12/12: "
                           "fu539c2/soat_cao_1212.py ⇒ soat_cao_1212_out.txt.",
        "quyet_dinh_da_dua_tren_so_sai": "Không có quyết định của owner. Đề xuất «539c v2 phải phủ đủ ba nguồn» (V11342 mục 9 câu 1) viện dẫn con số này — giữ "
                                         "nguyên vì xosodaiphat vẫn ghi DB thật 3/21 không qua soát ngày; chỉ con số được sửa.",
        "dau_hieu": DAU_HIEU,
        "bao_cao": f"REPORT {V}"})
    d["_ban"] = f"{NGAY} · RL-117..120 · RL-121 (lượt ghi DB ≠ lượt đầu: xosodaiphat ghi DB 3/21, không phải 5/21)"
    if ghi:
        _ghi(p, json.dumps(d, ensure_ascii=False, indent=1) + ("\n" if goc.endswith("\n") else ""))
    print(f"  {'đã thêm' if ghi else '(khô) sẽ thêm'} RL-121 · sổ {len(d['muc'])} mục")
    return 1


def thu_chan() -> int:
    import _v11085_cong_rut_lai as C
    so = C.doc_so()
    mm = next((x for x in so["muc"] if x["id"] == "RL-121"), None)
    assert mm and mm["dau_hieu"] == DAU_HIEU, "chưa có RL-121 — chạy --ghi-so trước"
    L, loi, n = ["# RM-15 — thử chặn RL-121 (cổng `_v11085` như nay)"], [], 0
    for dh in DAU_HIEU:
        n += 1
        cau = f"# thử\n\nKết luận phiên: xosodaiphat {dh}, dùng làm căn cứ.\n"
        chan = [v for v in C.quet_van_ban(cau, so) if v["id"] == "RL-121"]
        qua = not [v for v in C.quet_van_ban(cau + "\n" + K["121S"] + "\n", so) if v["id"] == "RL-121"]
        ok = bool(chan) and qua
        L.append(f"  {'✓' if ok else '✗'} «{dh}»: không nhãn ⇒ {'CHẶN' if chan else 'LỌT'} · kèm ghi chú ⇒ {'QUA' if qua else 'CHẶN'}")
        if not ok:
            loi.append(dh)
    for v, tep in (("V11342", R.cong_khai("V11342")), ("V11342 CONTEXT", f"{R342}/{CTX}"), ("V11336", R.cong_khai("V11336")),
                   ("V11341", R.cong_khai("V11341"))):
        goc = _doc(os.path.join(PUB, tep))
        da = "ĐÍNH CHÍNH RL-121" in goc
        bat = [x for x in C.quet_van_ban(goc, so) if x["id"] == "RL-121"]
        if da:
            n += 1
            ok = not bat
            L.append(f"  {'✓' if ok else '✗'} {v} công khai đã chèn ⇒ cổng bắt {len(bat)} chỗ (phải 0)")
            if not ok:
                loi.append(v)
        else:
            L.append(f"  · {v} công khai chưa chèn ⇒ cổng bắt {len(bat)} chỗ" + ("" if bat else " — tha sẵn bởi từ khoá rút lại lân cận (điểm mù FU-537)"))
    L.append(f"THU_CHAN_RL121={'DAT' if not loi else 'HONG ' + str(loi)} · {n - len(loi)}/{n}")
    txt = "\n".join(L) + "\n"
    print(txt)
    ten = "thu_chan_rl121_out.txt" if any("ĐÍNH CHÍNH RL-121" in _doc(os.path.join(PUB, R.cong_khai("V11342"))) for _ in [0]) \
        else "thu_chan_rl121_truoc_chen_out.txt"
    R._ghi_tep(os.path.join(HERE, ten), txt)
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
    n += chen_tep(R.rieng("V11342"), NEO_342, K, g, goc_dir=REPO)
    n += R.chen_hang(R.rieng("V11342"), NEO_HANG_342, g, REPO)
    n += chen_tep(f"{BC}/{CTX}", NEO_CTX, K, g, goc_dir=REPO)
    n += chen_tep(R.rieng("V11336"), NEO_336, K, g, goc_dir=REPO)
    n += R.chen_hang(R.rieng("V11341"), NEO_HANG_341, g, REPO)
    print("── KHO CÔNG KHAI ──")
    n += chen_tep(R.cong_khai("V11342"), NEO_342, KC, g, goc_dir=PUB, thu_cong=True)
    n += R.chen_hang(R.cong_khai("V11342"), NEO_HANG_342, g, PUB, thu_cong=True)
    n += chen_tep(f"{R342}/{CTX}", NEO_CTX, KC, g, goc_dir=PUB, thu_cong=True)
    n += chen_tep(R.cong_khai("V11336"), NEO_336, KC, g, goc_dir=PUB, thu_cong=True)
    n += R.chen_hang(R.cong_khai("V11341"), NEO_HANG_341, g, PUB, thu_cong=True)
    print(f"{'GHI' if g else 'CHAY_KHO'} — {n} chỗ" + ("" if g else " · thêm --ghi để ghi"))
    if g:
        print("RUT_LAI_RL121=XONG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
