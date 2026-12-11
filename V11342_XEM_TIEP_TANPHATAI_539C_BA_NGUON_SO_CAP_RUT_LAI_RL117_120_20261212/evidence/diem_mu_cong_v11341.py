# -*- coding: utf-8 -*-
"""FU-537 — điểm mù cổng rút lại trên bảng dày chữ: V11341 §9 (bản công khai TRƯỚC khi chèn RL-117/119/120, commit 1a2150e).

Cổng thật (`_v11085`, phương án a) tha một dấu hiệu nếu trong ±6 dòng có bất kỳ từ khoá rút lại nào, kể cả chữ thường trong hàng không liên quan.
Phép này đo: với sổ rút lại HIỆN TẠI, mỗi phương án (a · d · e của fu537/dem_truoc_siet.py) bắt được bao nhiêu chỗ ở V11341 gốc, và từ khoá nào tha.
Chỉ đọc (git show + hàm quét); không đổi cổng, không đổi sổ.
    python docs/phien_20261206/chi_thi_1212/diem_mu_cong_v11341.py
"""
import importlib.util
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PUB = os.path.abspath(os.path.join(REPO, "..", "Lottery_AI_Notion_Reports"))
sys.path.insert(0, os.path.join(REPO, "web", "backend"))
sp = importlib.util.spec_from_file_location("E", os.path.join(REPO, "docs", "phien_20261206", "fu537", "dem_truoc_siet.py"))
E = importlib.util.module_from_spec(sp)
sp.loader.exec_module(E)
import _v11085_cong_rut_lai as C  # noqa: E402

COMMIT = "1a2150e"
TEP = "V11341_TONG_HOP_VIEC_TU_LAM_GON_SACH_21_CAU_CHO_ANH_CHOT_20261212/REPORT_V11341.md"
t = subprocess.run(["git", "-C", PUB, "show", f"{COMMIT}:{TEP}"], capture_output=True, text=True, encoding="utf-8", check=True).stdout
assert "ĐÍNH CHÍNH RL-117" not in t
so = C.doc_so()
ID = ("RL-117", "RL-119", "RL-120")
muc = {m["id"]: m for m in so["muc"] if m["id"] in ID}
assert set(muc) == set(ID), "sổ chưa có RL-117/119/120"
dong = t.splitlines()
L = [f"ĐIỂM MÙ CỔNG RÚT LẠI — V11341 công khai bản {COMMIT} (trước khi chèn ghi chú) · sổ {len(so['muc'])} mục · cửa sổ ±{C.CUA_SO_DONG} dòng", ""]
cho = []
for i, d in enumerate(dong):
    for rl in ID:
        for dh in muc[rl]["dau_hieu"]:
            if dh.lower() in d.lower():
                cho.append((i, rl, dh))
L.append(f"chỗ chứa dấu hiệu RL-117/119/120: {len(cho)}")
for i, rl, dh in cho:
    cuu = {pa: E.tu_khoa_cuu(dong, i, E.PHUONG_AN[pa]["ngoai_ngoac"], E.PHUONG_AN[pa]["dung_hoa"]) for pa in ("a", "d", "e")}
    L.append(f"  dòng {i + 1} {rl} «{dh}»")
    for pa in ("a", "d", "e"):
        L.append(f"     phương án {pa}: {'BẮT' if not cuu[pa] else 'tha bởi ' + ', '.join('«' + x + '»' for x in cuu[pa])}")
for pa in ("a", "d", "e"):
    v = [x for x in E.quet(t, E.PHUONG_AN[pa]) if x["id"] in ID]
    L.append(f"TỔNG phương án {pa}: bắt {len(v)}/{len(cho)} — " + ", ".join(f"{x['id']} dòng {x['dong']}" for x in v))
nguon = sorted({(j + 1, dong[j].split("|")[1].strip() if dong[j].startswith("|") else "") for i, _, _ in cho
                for j in range(max(0, i - C.CUA_SO_DONG), min(len(dong), i + C.CUA_SO_DONG + 1)) if "sai —" in dong[j].lower()})
L.append(f"dòng chứa «sai —» (chữ thường) trong cửa sổ: {nguon} — câu 1 «6 ô DB sai — sửa tại chỗ», không liên quan tới câu 4 · 7")
L.append("ĐỌC: phương án a (cổng thật) và d bắt 0; phương án e bắt đúng 1 (câu 8). Câu 4 · 7 vẫn bị tha bởi «sai —» chữ thường ở hàng câu 1 — "
         "e chỉ đòi chữ HOA cho «KHÔNG PHẢI» · «ĐÍNH CHÍNH», chưa cho «SAI —». Sửa cổng / chọn phương án là việc owner quyết (FU-537).")
txt = "\n".join(L) + "\n"
print(txt)
p = os.path.join(HERE, "diem_mu_cong_v11341_out.txt")
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(txt)
    fh.flush()
    os.fsync(fh.fileno())
os.replace(p + ".tmp", p)
