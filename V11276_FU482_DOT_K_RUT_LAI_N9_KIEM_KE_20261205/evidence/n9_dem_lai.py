# -*- coding: utf-8 -*-
"""FU-482 N9 — đếm lại TÁI LẬP ĐƯỢC cho ba số của sổ kiểm kê 21/08 («424 job khác nhau» · «16 bảng ngừng ghi >90 ngày còn người đọc» · «21 bảng /
6,5 MB không ai đọc») và bộ số thay thế ghi 26/11 («27 bảng (131,1 MB) · 13 bảng bị sót · 8,17 MB»).
CHỈ ĐỌC hai tệp kết quả đã commit của đúc kết 29/11 (`docs/tong_ket_20261129/ma_nguon/`):
  · c_journal.json   ← c_journal.py trên journal_jobs_raw.txt (journalctl -u lottery 23/11 20:10 → 29/11 19:40): lượt chạy / số job mỗi ngày đủ 24 giờ;
  · d_tong_hop.json  ← d_tong_hop.py (260 bảng 29/11: lần ghi cuối «den» · số điểm đọc trong mã sống «doc» · dung lượng «mb» kể cả chỉ mục).
Ngưỡng «ngừng ghi >90 ngày» tính tại 29/11 = lần ghi cuối TRƯỚC 31/08/2026 — cùng định nghĩa sổ 21/08, khác NGÀY đo (không thay thẳng số 21/08).
Không có kết quả đã commit nào cho trạng thái 21/08 (nền `nen_2108.json` của bản 29/11 nằm ở scratchpad, chưa commit) — ghi thẳng.
    python docs/phien_20261205/fu482/n9_dem_lai.py      # in + ghi n9_dem_lai_out.txt
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
MN = os.path.join(REPO, "docs", "tong_ket_20261129", "ma_nguon")
RA = []


def p_(s=""):
    print(s)
    RA.append(s)


def main() -> int:
    c = json.load(open(os.path.join(MN, "c_journal.json"), encoding="utf-8"))
    d = json.load(open(os.path.join(MN, "d_tong_hop.json"), encoding="utf-8"))
    assert os.path.exists(os.path.join(MN, "c_journal.py")) and os.path.exists(os.path.join(MN, "d_tong_hop.py"))
    p_("FU-482 N9 — đếm lại từ kết quả đã commit (đúc kết 29/11) · chỉ đọc")
    p_()
    p_(f"[1] Nhật ký dịch vụ {c['tu']} → {c['den']} — ngày đủ 24 giờ:")
    for ng in c["ngay_day_du"]:
        p_(f"    {ng}: {c['luot_moi_ngay_day_du'][ng]} lượt chạy · {c['so_job_chay_moi_ngay'][ng]} job khác nhau")
    luot = list(c["luot_moi_ngay_day_du"].values())
    job = list(c["so_job_chay_moi_ngay"].values())
    p_(f"    ⇒ «424» khớp SỐ LƯỢT mỗi ngày ({min(luot)}–{max(luot)}), không phải số job ({min(job)}–{max(job)})")
    p_()
    rows = d["bang"]
    p_(f"[2] Bảng DB 29/11: {len(rows)} bảng · có ngày ghi cuối {sum(1 for r in rows if r.get('den'))} · không có {sum(1 for r in rows if not r.get('den'))}")
    from collections import Counter
    cnt = Counter(r["hoat_dong"].split(" ")[0] for r in rows)
    mbk = Counter()
    for r in rows:
        mbk[r["hoat_dong"].split(" ")[0]] += r["mb"]
    p_("    thước 7 ngày (chính bản 29/11): " + " · ".join(f"{k} {cnt[k]} ({mbk[k]:.1f} MB)" for k in sorted(cnt)))
    a = [r for r in rows if r.get("dong") and r.get("den") and r["den"] < "2026-08-31" and not r["hoat_dong"].startswith(("KHOA", "RONG"))]
    con = [r for r in a if r["doc"] > 0]
    kh = [r for r in a if r["doc"] == 0]
    p_(f"    thước >90 ngày (lần ghi cuối trước 31/08 — định nghĩa sổ 21/08, đo tại 29/11): {len(a)} bảng · mã sống còn đọc {len(con)} "
       f"({sum(r['mb'] for r in con):.1f} MB) · không mã sống nào đọc {len(kh)} ({sum(r['mb'] for r in kh):.2f} MB)")
    p_()
    p_("[3] Trạng thái 21/08: KHÔNG có kết quả đã commit (bản 29/11 so với nền nen_2108.json ở scratchpad — chưa commit) ⇒ ba số 21/08 và bộ số "
       "thay thế 26/11 («27 bảng (131,1 MB) · 13 bảng bị sót · 8,17 MB» — chỉ có câu khẳng định ở KE_HOACH_DON_DEP_20261126.md) KHÔNG tái lập được.")
    kq = (f"KQ_N9: 424 = lượt/ngày ({min(luot)}–{max(luot)} lượt · {min(job)}–{max(job)} job) | 29/11 >90 ngày: {len(a)} bảng · còn đọc {len(con)} "
          f"({sum(r['mb'] for r in con):.1f} MB) · không ai đọc {len(kh)} ({sum(r['mb'] for r in kh):.1f} MB) | 29/11 7 ngày: còn đọc "
          f"{cnt['NGUNG_GHI_CON_DOC']} ({mbk['NGUNG_GHI_CON_DOC']:.1f} MB) · không ai đọc {cnt['NGUNG_GHI_KHONG_AI_DOC']} "
          f"({mbk['NGUNG_GHI_KHONG_AI_DOC']:.1f} MB) | 21/08 + 26/11 = KHÔNG TÁI LẬP")
    p_(kq)
    assert 424 in luot and max(job) < 50
    with open(os.path.join(HERE, "n9_dem_lai_out.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(RA) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
