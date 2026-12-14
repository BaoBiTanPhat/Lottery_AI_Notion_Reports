# -*- coding: utf-8 -*-
"""RL-127 (PRJ-RETRACTION-001) — «cùng bạch thủ + cùng phiên bản với ảnh chụp ⇒ sau lúc chốt không có lần ghi nào» (V11356 §3.3 · chú giải [8] của
`_v11212_tong_ket.py`) NÓI QUÁ. TanPhatAI nêu trong bài owner chuyển 15/12/2026 02:10:51 («xem và xử lý tiếp nha em») — QD-102 (f).

  Phép [8] chỉ so HAI trường (bach_thu · bundle_version) của dòng final_bundles G6 dùng với ảnh chụp `t10_chot`. Sau giờ xổ, bước chấm
  `database.py:4942` vẫn UPDATE 5 cột trạng thái + verified_at + updated_at (không đụng bundle_version) ⇒ «không có lần ghi nào» sai; các trường số
  khác chưa so; 16 lượt không có ảnh chụp. Con số KHOP 485 · LECH 0 · KHONG_LOG 16 GIỮ NGUYÊN — chỉ diễn giải bị thu hẹp.

  Kèm (không phải RL — số không sai): GHI CHÚ NHÃN ở bảng /choi tách 02/12 của V11356 — cột «THẬT» là tiền MÔ PHỎNG theo kết quả đã ghi (thước giả
  định), không phải tiền chơi thật, không dùng làm cổng (QD-102 (f)); script G6 đổi nhãn và cài lại 15/12 03:07.

  --ghi-so · --thu-chan · (khô) · --ghi     python docs/phien_20261206/chi_thi_1512/rut_lai_rl127.py [--ghi-so | --thu-chan | --ghi]
"""
from __future__ import annotations

import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "docs", "phien_20261206", "chi_thi_1212"))
import rut_lai_rl117_119 as R  # noqa: E402
from _v11217_rut_lai import _doc, _ghi, chen_tep  # noqa: E402

V, NGAY, PUB, BC = "V11358", "2026-12-15", R.PUB, R.BC
R356 = "V11356_FU501_G6_CONG_NGUON_TACH_0212_20261215"
R.THU_MUC["V11356"] = R356

# ── tiền đề: đọc lại bằng chứng, đổi thì dừng (RM-11) ──
_C = _doc(os.path.join(HERE, "g6_nhan", "cai_g6_nhan_cai_out.txt"))
assert "◆ soát bundle (FU-478): KHOP 485 · LECH 0 · KHONG_LOG 16 · 2026-07-01 → 2026-12-14" in _C and "CAI_G6_NHAN=DAT" in _C, "kết quả cài G6 đổi"
_D = _doc(os.path.join(REPO, "web", "backend", "database.py"))
_i = _D.find("        UPDATE final_bundles SET\n            bach_thu_status = ?,")
assert _i > 0 and "updated_at = ?" in _D[_i:_i + 400] and "bundle_version" not in _D[_i:_i + 400], "database.py: lệnh chấm sau xổ đổi"
assert _D[:_i].count("\n") + 1 == 4942, f"database.py: lệnh chấm không còn ở dòng 4942 ({_D[:_i].count(chr(10)) + 1})"
_G = _doc(os.path.join(REPO, "web", "backend", "_v11212_tong_ket.py"))
assert "SELECT bach_thu, bundle_version FROM final_bundles WHERE region=? AND date=? AND created_at <= ?" in _G, "phép [8] đổi"

DAU_HIEU = ["sau lúc chốt không có lần ghi nào"]
DUNG = ("phép [8] chỉ so **hai trường** (bạch thủ · `bundle_version`) của dòng `final_bundles` G6 dùng với ảnh chụp `t10_chot` ⇒ KHỚP 485 · LỆCH 0 "
        "nghĩa là hai trường này lúc G6 đọc trùng lúc chốt; sau giờ xổ bước chấm (`database.py:4942`) vẫn ghi 5 cột trạng thái + `verified_at` + "
        "`updated_at` mà không tăng phiên bản, các trường số khác (lô 2 số, xiên …) chưa so, 16 lượt không có ảnh chụp (07–08/2026) không soát được ⇒ "
        "không nói được «bundle chưa từng đổi»")


def notes(rieng: bool) -> dict:
    so = "`docs/SO_RUT_LAI.json` RL-127" if rieng else "sổ rút lại (kho riêng) RL-127"
    tp = "`chi_thi_1512/g6_nhan/cai_g6_nhan_cai_out.txt`" if rieng else f"kết quả cài G6 đổi nhãn 15/12 03:07 (báo cáo {V})"
    return {
        "127": f"> ⚠ **ĐÍNH CHÍNH RL-127 — «sau lúc chốt không có lần ghi nào» nói quá ({V}, 15/12/2026):** {DUNG}. Con số KHỚP 485 · LỆCH 0 · không "
               f"ảnh chụp 16 giữ nguyên; chú giải [8] trong `_v11212_tong_ket.py` đã sửa và cài lại 15/12 03:07. Không quyết định nào của anh dựa trên "
               f"câu này. {tp} · {so}.",
        "127N": f"> ⚠ **GHI CHÚ NHÃN ({V}, 15/12/2026 · QD-102 (f)):** cột «THẬT» trong bảng trên (và ở mục 1) là tiền **mô phỏng** theo kết quả đã "
                "ghi, tính bằng thước giả định 50 điểm/số/đài — không phải tiền chơi thật, không dùng làm cổng; `/pnl-tracker` là sổ anh tự nhập, "
                "không phải thước đo. Số không đổi; script G6 nay in nhãn «mô phỏng» (cài lại 15/12 03:07).",
    }


K, KC = notes(True), notes(False)
NEO_356 = [("", "- Cùng bạch thủ + cùng phiên bản với ảnh chụp ⇒ sau lúc chốt không có lần ghi nào.", "dong", "127"),
           ("", "| miền | đoạn | ngày | vòng quay | THẬT | ngẫu nhiên kỳ vọng | ±1 độ lệch chuẩn | z |", "khoi", "127N")]

MUC = {
    "RL-127": {
        "cho_goc": f"REPORT_V11356.md §3.3 «Cách đo» gạch đầu dòng 3 — V11356, 15/12/2026 (kho riêng `{BC}/` + công khai `{R356}/`); cùng câu trong "
                   "chú giải mục [8] và docstring của web/backend/_v11212_tong_ket.py (bản cài 15/12 01:39) — sửa và cài lại 15/12 03:07.",
        "nguyen_van_cau_sai": "«- Cùng bạch thủ + cùng phiên bản với ảnh chụp ⇒ sau lúc chốt không có lần ghi nào.» · chú giải [8]: «KHOP = cùng bạch "
                              "thủ + cùng phiên bản ⇒ sau lúc chốt không có lần ghi nào · LECH = khác ⇒ cần xem»",
        "dieu_dung": DUNG.replace("**", "").replace("`", "") + ". Con số KHOP 485 · LECH 0 · KHONG_LOG 16 (01/07 → 14/12/2026) giữ nguyên.",
        "phep_do_tai_lap": "web/backend/_v11212_tong_ket.py phan_8_soat_bundle (SELECT bach_thu, bundle_version … created_at <= hạn §55) — chạy trên máy "
                           "chủ 15/12 03:07 (docs/phien_20261206/chi_thi_1512/g6_nhan/cai_g6_nhan_cai_out.txt) · web/backend/database.py:4942 (UPDATE "
                           "final_bundles SET bach_thu_status … xien3_status, verified_at, updated_at — không có bundle_version).",
        "quyet_dinh_da_dua_tren_so_sai": "Không có quyết định của owner. FU-478 gộp vào FU-501 (QD-101) với kết quả «KHỚP 485 · LỆCH 0» — con số giữ "
                                         "nguyên, chỉ diễn giải bị thu hẹp; tiêu chí đọc lượt G6 01/01/2027 (FU-501) không dựa vào câu này.",
    },
}


def them_rl(ghi: bool) -> int:
    p = os.path.join(REPO, "docs", "SO_RUT_LAI.json")
    goc = _doc(p)
    d = json.loads(goc)
    assert json.dumps(d, ensure_ascii=False, indent=1) == goc.rstrip("\n")
    if "RL-127" in {x["id"] for x in d["muc"]}:
        print("  · SO_RUT_LAI đã có RL-127 — bỏ qua")
        return 0
    assert d["muc"][-1]["id"] == "RL-126", "mục cuối sổ không phải RL-126"
    tk = [t.lower() for t in d["_tu_khoa_rut_lai"]]
    assert not [x for x in DAU_HIEU if any(t in x.lower() for t in tk)], "dấu hiệu tự chứa từ khoá rút lại (tự tha)"
    d["muc"].append({"id": "RL-127", "ngay_rut": NGAY, **MUC["RL-127"], "dau_hieu": DAU_HIEU, "bao_cao": f"REPORT {V}"})
    d["_ban"] = f"{NGAY} · RL-117..126 · RL-127 (V11356 soát bundle: «không có lần ghi nào» ⇒ chỉ hai trường bạch thủ + phiên bản)"
    if ghi:
        _ghi(p, json.dumps(d, ensure_ascii=False, indent=1) + ("\n" if goc.endswith("\n") else ""))
    print(f"  {'đã thêm' if ghi else '(khô) sẽ thêm'} RL-127 · sổ {len(d['muc'])} mục")
    return 1


def thu_chan() -> int:
    import _v11085_cong_rut_lai as C
    so = C.doc_so()
    mm = next((x for x in so["muc"] if x["id"] == "RL-127"), None)
    assert mm and mm["dau_hieu"] == DAU_HIEU, "chưa có RL-127 — chạy --ghi-so trước"
    L, loi, n = ["# RM-15 — thử chặn RL-127 (cổng `_v11085` như nay)"], [], 0
    for dh in DAU_HIEU:
        n += 1
        cau = f"# thử\n\nSoát bundle: cùng bạch thủ + cùng phiên bản ⇒ {dh}, dùng làm căn cứ.\n"
        chan = [v for v in C.quet_van_ban(cau, so) if v["id"] == "RL-127"]
        qua = not [v for v in C.quet_van_ban(cau + "\n" + K["127"] + "\n", so) if v["id"] == "RL-127"]
        ok = bool(chan) and qua
        L.append(f"  {'✓' if ok else '✗'} «{dh}»: không nhãn ⇒ {'CHẶN' if chan else 'LỌT'} · kèm ghi chú ⇒ {'QUA' if qua else 'CHẶN'}")
        if not ok:
            loi.append(dh)
    for nhan, goc_dir, tep in (("V11356 riêng", REPO, R.rieng("V11356")), ("V11356 công khai", PUB, R.cong_khai("V11356"))):
        van = _doc(os.path.join(goc_dir, tep))
        da = "ĐÍNH CHÍNH RL-127" in van
        bat = [x for x in C.quet_van_ban(van, so) if x["id"] == "RL-127"]
        n += 1
        if da:
            ok = not bat and "GHI CHÚ NHÃN" in van
            L.append(f"  {'✓' if ok else '✗'} {nhan} đã chèn ⇒ cổng bắt {len(bat)} chỗ (phải 0) · ghi chú nhãn {'có' if 'GHI CHÚ NHÃN' in van else 'THIẾU'}")
        else:
            ok = bool(bat)
            L.append(f"  {'✓' if ok else '✗'} {nhan} chưa chèn ⇒ cổng bắt {len(bat)} chỗ (phải > 0 — chứng minh cổng thấy câu sai)")
        if not ok:
            loi.append(nhan)
    L.append(f"THU_CHAN_RL127={'DAT' if not loi else 'HONG ' + str(loi)} · {n - len(loi)}/{n}")
    txt = "\n".join(L) + "\n"
    print(txt)
    da_chen = "ĐÍNH CHÍNH RL-127" in _doc(os.path.join(PUB, R.cong_khai("V11356")))
    R._ghi_tep(os.path.join(HERE, "thu_chan_rl127_out.txt" if da_chen else "thu_chan_rl127_truoc_chen_out.txt"), txt)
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
    n += chen_tep(R.rieng("V11356"), NEO_356, K, g, goc_dir=REPO)
    print("── KHO CÔNG KHAI ──")
    n += chen_tep(R.cong_khai("V11356"), NEO_356, KC, g, goc_dir=PUB, thu_cong=True)
    print(f"{'GHI' if g else 'CHAY_KHO'} — {n} chỗ" + ("" if g else " · thêm --ghi để ghi"))
    if g:
        print("RUT_LAI_RL127=XONG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
