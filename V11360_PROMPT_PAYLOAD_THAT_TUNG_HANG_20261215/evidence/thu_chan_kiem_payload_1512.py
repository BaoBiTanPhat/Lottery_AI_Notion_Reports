# -*- coding: utf-8 -*-
"""Thử chặn (RM-15) cho kiem_payload_1512.py: chép payload 11/12 sang thư mục tạm, cố ý làm hỏng TỪNG chỗ một ⇒ script kiểm phải báo
KHONG_DAT và nêu đúng mã phép; bản chép SẠCH ⇒ DAT. Không đụng bản dump thật, không kết nối gì; thư mục tạm xoá khi xong.
    python docs/phien_20261206/chi_thi_1512/prompt/thu_chan_kiem_payload_1512.py      → THU_CHAN_KIEM_PAYLOAD=DAT n/n
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
GOC = os.path.join(REPO, "docs", "phien_20261206", "fu525", "dump", "2026-12-11")
KIEM = os.path.join(HERE, "kiem_payload_1512.py")
OUT = os.path.join(HERE, "thu_chan_kiem_payload_1512_out.txt")
MODELS = ("claude-opus-4-6", "gemini-2.5-flash", "gpt-oss-120b")


def doc(p: str) -> str:
    with open(p, encoding="utf-8", newline="") as fh:
        return fh.read()


def ghi(p: str, s: str) -> None:
    with open(p + ".tmp", "w", encoding="utf-8", newline="") as fh:
        fh.write(s)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def sua_user(thu_muc: str, mien: str, cu: str, moi: str) -> None:
    """Sửa CẢ BA model cùng miền (để K1 vẫn một chuỗi — chỉ phép đích bắt)."""
    for m in MODELS:
        p = os.path.join(thu_muc, "2026-12-11", f"{mien}_{m}_user.txt")
        s = doc(p)
        assert s.count(cu) >= 1, (mien, cu)
        ghi(p, s.replace(cu, moi, 1))


CA = [
    ("KN", "một con số nguồn sai (MN · An Giang G1 99334 → 99335)", "MN", "- G1: 99334 → đuôi 34", "- G1: 99335 → đuôi 35"),
    ("K3", "đài hôm nay sai (MN · Vĩnh Long → Long An)", "MN", "## ĐÀI XỔ HÔM NAY (MN): Bình Dương, Trà Vinh, Vĩnh Long",
     "## ĐÀI XỔ HÔM NAY (MN): Bình Dương, Trà Vinh, Long An"),
    ("K4", "nền b sai (41,9 → 42,9)", "MN", "Nền b của ô này ≈ 41,9%", "Nền b của ô này ≈ 42,9%"),
    ("K5", "nguồn MN lẫn một nguồn cùng ngày (D)", "MN", "NGUỒN 3 MN(D-1) 2026-12-10 (3 đài)", "NGUỒN 3 MN(D) 2026-12-10 (3 đài)"),
    ("K6", "hạn chốt sai (15:45 → 15:55)", "MN", "hạn chốt dự đoán 15:45", "hạn chốt dự đoán 15:55"),
    ("K7", "lịch sử đài trùng ngày đích", "MN", "    2026-12-04: ĐB 560743", "    2026-12-11: ĐB 560743"),
    ("K8", "kết quả ngày trước sai ĐB (An Giang 78 → 77)", "MN", "  An Giang: ĐB=78, G8=97", "  An Giang: ĐB=77, G8=97"),
    ("K10", "rò ngày sau ngày đích vào dữ liệu", "MT", "📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-10):", "(2026-12-12)\n📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-10):"),
    ("K12", "chèn lại dấu khối đã bỏ «win_rate»", "MB", "## YÊU CẦU:", "win_rate 4w\n## YÊU CẦU:"),
    ("K14", "bỏ khối «KẾT QUẢ NGÀY TRƯỚC» (điều kiện có căn cứ)", "MB", "📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-10):", "KQ (2026-12-10):"),
]


def chay(thu_muc: str, ten_out: str) -> tuple[int, str]:
    env = dict(os.environ, KIEM_PAYLOAD_DUMP=thu_muc, KIEM_PAYLOAD_OUT=os.path.join(thu_muc, ten_out))
    r = subprocess.run([sys.executable, KIEM], capture_output=True, env=env, timeout=600)
    return r.returncode, r.stdout.decode("utf-8", "replace")


def main() -> int:
    L, dat = [], 0
    goc_tam = tempfile.mkdtemp(prefix="thu_chan_payload_")
    try:
        sach = os.path.join(goc_tam, "sach")
        shutil.copytree(GOC, os.path.join(sach, "2026-12-11"))
        rc, out = chay(sach, "out.txt")
        ok = rc == 0 and out.rstrip().endswith("KIEM_PAYLOAD_1512=DAT")
        dat += ok
        L.append(f"{'ĐẠT' if ok else 'TRƯỢT'} · bản chép SẠCH 11/12 (9 payload) ⇒ {out.rstrip().splitlines()[-1]} (thoát {rc})")
        for i, (ma, mo_ta, mien, cu, moi) in enumerate(CA):
            tm = os.path.join(goc_tam, f"ca{i}")
            shutil.copytree(GOC, os.path.join(tm, "2026-12-11"))
            sua_user(tm, mien, cu, moi)
            rc, out = chay(tm, "out.txt")
            loi = [d.strip() for d in out.splitlines() if d.strip().startswith(f"{ma}:")]
            ok = rc != 0 and out.rstrip().endswith("KIEM_PAYLOAD_1512=KHONG_DAT") and bool(loi)
            dat += ok
            L.append(f"{'ĐẠT' if ok else 'TRƯỢT'} · {mo_ta} ⇒ thoát {rc} · bắt bằng {ma}: {loi[0][:110] if loi else 'KHÔNG BẮT'}")
    finally:
        shutil.rmtree(goc_tam, ignore_errors=True)
    tong = len(CA) + 1
    L.append(f"THU_CHAN_KIEM_PAYLOAD={'DAT' if dat == tong else 'KHONG_DAT'} {dat}/{tong}")
    ghi(OUT, "\n".join(L) + "\n")
    print("\n".join(L))
    return 0 if dat == tong else 1


if __name__ == "__main__":
    sys.exit(main())
