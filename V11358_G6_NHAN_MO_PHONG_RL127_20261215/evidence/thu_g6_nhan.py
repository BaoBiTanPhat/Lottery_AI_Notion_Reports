# -*- coding: utf-8 -*-
"""G6 — đổi nhãn tiền «THẬT» ⇒ «mô phỏng» + sửa chú giải soát bundle [8] (QD-102 (f), owner chuyển chỉ thị 15/12/2026 02:10:51).
THỬ + THỬ CHẶN (RM-15) trên MÁY DEV, không đụng máy chủ. Bản CŨ ghim commit `c1f47db` (trước khi sửa) — chạy lại sau commit vẫn so đúng.

Dữ liệu: DB MINI dựng từ DB local (dùng lại `fu501/thu_chan_g6.py`: dung_mini · chay · muc) — chỉ để so CƠ CHẾ; DB local cũ không đổi kết luận
vì phép này so cũ↔mới trên CÙNG một DB. Bản cũ chạy với thư mục `web/backend` trong đường tìm mô-đun (sau thư mục bản cũ) — để mục [9] nạp được
`_v10945_edge_gate` như trên máy chủ.

  N1  den = ngày mới nhất: mọi mục của đầu ra MỚI = đầu ra CŨ sau khi thay ĐÚNG bảng nhãn NHAN (+ chèn 1 dòng ghi chú tiền ở [3]) — từng dòng;
      mã thoát cũ = mới = 0. ⇒ số không đổi, chỉ chữ đổi.
  N2  den = 01/12 (số đã công bố lượt 01/12): như N1.
  N3  đầu ra MỚI: không còn «THẬT» · «: thật » · «thật:» · «thật ±» ở cột/ dòng tiền; có dòng ghi chú «KHÔNG phải tiền chơi thật, KHÔNG dùng làm
      cổng» + «/pnl-tracker … không phải thước đo»; chú giải [8] không còn câu vượt phạm vi, có «CHỈ hai trường».
  N4  THỬ CHẶN: phép N3 chạy trên đầu ra CŨ ⇒ phải TRƯỢT (chứng minh N3 bắt được nhãn cũ).
  N5  bản tin đầu phiên [7] (mã mới, bản chép 01/12 thật) = khối [7] mã cũ đã in lúc 02:47 15/12 (chụp nguyên vào `khoi7_ban_tin_cu_20261215_0247.txt`) sau khi thay
      «· THẬT » ⇒ «· mô phỏng » — đúng 3 dòng đổi, phần còn lại trùng từng chữ.
  N6  THỬ CHẶN: khối [7] cũ (chưa thay) so với mã mới ⇒ phải KHÁC (chứng minh N5 không trùng vô điều kiện).

    python docs/phien_20261206/chi_thi_1512/g6_nhan/thu_g6_nhan.py      → THU_G6_NHAN=DAT k/n
"""
from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BE = os.path.join(REPO, "web", "backend")
GHIM = "c1f47db"
OUT = os.path.join(HERE, "thu_g6_nhan_out.txt")
_sp = importlib.util.spec_from_file_location("thu_chan_g6", os.path.join(REPO, "docs", "phien_20261206", "chi_thi_1412", "fu501", "thu_chan_g6.py"))
T = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(T)

# bảng nhãn cũ ⇒ mới (thứ tự quan trọng: cụm dài trước)
NHAN = [
    ("[6] /choi: số HIỂN THỊ (trong cửa sổ chọn) vs THẬT (ngoài cửa sổ)", "[6] /choi: số HIỂN THỊ (trong cửa sổ chọn) vs MÔ PHỎNG theo kết quả đã ghi (ngoài cửa sổ)"),
    ("| thật: lời/lỗ trung bình mỗi ngày | thật ±1 SE |", "| mô phỏng: lời/lỗ trung bình mỗi ngày | mô phỏng ±1 SE |"),
    ("luôn đẹp; «thật» là ngày kế tiếp.", "luôn đẹp; «mô phỏng» là ngày kế tiếp."),
    ("đặt cạnh lời/lỗ thật chỉ để đối chiếu", "đặt cạnh lời/lỗ mô phỏng chỉ để đối chiếu"),
    ("| vòng quay | THẬT | ngẫu nhiên kỳ vọng |", "| vòng quay | mô phỏng | ngẫu nhiên kỳ vọng |"),
    ("miền-ngày THẬT ", "miền-ngày mô phỏng "),
    ("KHOP = cùng bạch thủ + cùng phiên bản ⇒ sau lúc chốt không có lần ghi nào · LECH",
     "KHOP = cùng bạch thủ + cùng phiên bản với ảnh chụp lúc chốt (CHỈ hai trường này — không chứng minh các trường khác của bundle chưa từng đổi; "
     "`updated_at` đổi sau giờ xổ là bình thường) · LECH"),
]
RE_TONG2 = re.compile(r"^(    \S+\s+\S+(?: miền)?: )thật ")          # [2] «    BT   MN: thật …»
DONG_SP = "  sản phẩm: BT = bạch thủ /du-doan · LO2 = lô 2 số /du-doan · CHOI = số khoá /choi (MN 1 số, MT/MB 1–2 số)"
DONG_GHI_CHU = ("  tiền «mô phỏng» = tính theo thước giả định trên kết quả đã ghi — KHÔNG phải tiền chơi thật, KHÔNG dùng làm cổng; "
                "/pnl-tracker là sổ owner tự nhập, không phải thước đo")
CAU_CU_8 = "sau lúc chốt không có lần ghi nào"


def doi_nhan(dong: list[str]) -> list[str]:
    ra = []
    for ln in dong:
        for cu, moi in NHAN:
            ln = ln.replace(cu, moi)
        ln = RE_TONG2.sub(lambda m: m.group(1) + "mô phỏng ", ln)
        ra.append(ln)
        if ln == DONG_SP:
            ra.append(DONG_GHI_CHU)
    return ra


def kiem_nhan(out: str) -> list[str]:
    """N3: trả danh sách lỗi (rỗng = sạch)."""
    loi = []
    for ln in out.splitlines():
        if "| THẬT |" in ln or "miền-ngày THẬT" in ln or re.search(r": thật [+−-]", ln) or "| thật:" in ln or "thật ±1" in ln \
                or "vs THẬT" in ln or "«thật» là" in ln or "lời/lỗ thật chỉ" in ln:
            loi.append(f"nhãn cũ: {ln.strip()[:110]}")
        if CAU_CU_8 in ln:
            loi.append("chú giải [8] còn câu vượt phạm vi")
    if DONG_GHI_CHU not in out:
        loi.append("thiếu dòng ghi chú tiền mô phỏng / không dùng làm cổng / /pnl-tracker")
    if "\n[8] " in out and "CHỈ hai trường này" not in out:
        loi.append("chú giải [8] thiếu «CHỈ hai trường này»")
    return loi


def ban_ghim(rel: str, dich: str) -> str:
    r = subprocess.run(["git", "-C", REPO, "show", f"{GHIM}:{rel}"], capture_output=True)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
    with open(dich + ".tmp", "wb") as fh:
        fh.write(r.stdout)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(dich + ".tmp", dich)
    return dich


def khoi7(o: str) -> str:
    m = re.search(r"\n\[7\].*?(?=\n\[8\])", o.replace("\r", ""), re.S)
    return m.group(0).strip() if m else ""


def main() -> int:
    ket, L = [], []

    def ca(ten, dat, ghi):
        ket.append((ten, bool(dat)))
        L.append(f"  {'ĐẠT ' if dat else 'TRƯỢT'} {ten}: {ghi}")
        print(L[-1])

    tmp = tempfile.mkdtemp(prefix="g6_nhan_")
    try:
        mini = os.path.join(tmp, "mini.db")
        moi_nhat = T.dung_mini(mini)
        L.append(f"DB mini (từ DB local, chỉ so cơ chế) · kết quả mới nhất {moi_nhat} · bản cũ ghim {GHIM}")
        print(L[-1])
        cu_dir = os.path.join(tmp, "cu")
        os.makedirs(cu_dir)
        tk_cu = ban_ghim("web/backend/_v11212_tong_ket.py", os.path.join(cu_dir, "_v11212_tong_ket.py"))
        ban_ghim("web/backend/_v11033_cong_nguon_rong.py", os.path.join(cu_dir, "_v11033_cong_nguon_rong.py"))
        tk_moi = os.path.join(BE, "_v11212_tong_ket.py")
        o_moi_n1 = o_cu_n1 = ""
        for ten, den in (("N1", moi_nhat), ("N2", "2026-12-01")):
            rc_c, o_c = T.chay(tk_cu, mini, ["--den", den], cu_dir, them_path=BE)
            rc_m, o_m = T.chay(tk_moi, mini, ["--den", den], BE)
            mc, mm = T.muc(o_c), T.muc(o_m)
            khac = [k for k in sorted(set(mc) | set(mm)) if doi_nhan(mc.get(k, [])) != mm.get(k, [])]
            so_doi = sum(1 for k in mc for x in mc[k] if doi_nhan([x])[0] != x)       # đếm từng dòng — không lệch vì dòng ghi chú chèn thêm
            theo_muc = {k: n for k in mc if (n := sum(1 for x in mc[k] if doi_nhan([x])[0] != x))}
            ca(ten, rc_c == 0 and rc_m == 0 and not khac and so_doi > 0,
               f"--den {den} · thoát cũ {rc_c} / mới {rc_m} · mục khác sau khi thay nhãn: {khac or 'không'} · {so_doi} dòng đổi chữ {theo_muc} + 1 dòng ghi chú")
            if ten == "N1":
                o_moi_n1, o_cu_n1 = o_m, o_c
        loi_moi = kiem_nhan(o_moi_n1)
        ca("N3", not loi_moi, "đầu ra mới sạch nhãn cũ, có ghi chú, chú giải [8] đúng phạm vi" if not loi_moi else "; ".join(loi_moi[:4]))
        loi_cu = kiem_nhan(o_cu_n1)
        ca("N4", bool(loi_cu), f"thử chặn: phép N3 trên đầu ra CŨ bắt {len(loi_cu)} lỗi (phải > 0) — vd «{loi_cu[0][:70] if loi_cu else ''}»")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # ── bản tin đầu phiên [7] ──
    r = subprocess.run([sys.executable, "-B", os.path.join(BE, "_v10920_session_start.py")], capture_output=True, cwd=REPO,
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"), timeout=600)
    k_moi = khoi7(r.stdout.decode("utf-8", "replace"))
    with open(os.path.join(HERE, "khoi7_ban_tin_cu_20261215_0247.txt"), encoding="utf-8") as fh:
        k_cu = "\n".join(x for x in fh.read().splitlines() if not x.startswith("# ")).strip()
    k_cu_doi = k_cu.replace(" · THẬT ", " · mô phỏng ")
    n_doi = sum(1 for a, b in zip(k_cu.splitlines(), k_cu_doi.splitlines()) if a != b)
    ca("N5", bool(k_moi) and k_moi == k_cu_doi and n_doi == 3, f"khối [7] mã mới = bản tin cũ sau khi thay nhãn · {n_doi} dòng đổi (phải 3)"
       if k_moi == k_cu_doi else f"khác — mới: {k_moi[:160]!r}")
    ca("N6", bool(k_cu) and k_moi != k_cu, "thử chặn: khối [7] cũ chưa thay nhãn ≠ mã mới")
    dat = sum(d for _, d in ket)
    L.append(f"THU_G6_NHAN={'DAT' if dat == len(ket) else 'TRUOT'} {dat}/{len(ket)}")
    print(L[-1])
    T.ghi_an_toan(OUT, "\n".join(L) + "\n")
    return 0 if dat == len(ket) else 1


if __name__ == "__main__":
    sys.exit(main())
