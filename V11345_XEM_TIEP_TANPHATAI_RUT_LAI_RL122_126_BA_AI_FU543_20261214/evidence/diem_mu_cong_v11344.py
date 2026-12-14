# -*- coding: utf-8 -*-
"""V11345 — ca thật thứ ba cho FU-537 (điểm mù cổng rút lại): V11344 bản GỐC (commit 5e98614, trước khi chèn RL-122 → RL-126) có 7 chỗ trùng
dấu hiệu RL-122 → RL-126, cổng thật `_v11085` tha CẢ 7 vì từ khoá lân cận ±6 dòng. Đo các phương án đã dựng ở `fu537/dem_truoc_siet.py`
(a = cổng như nay · b1 · b2 · b · c · d · e) bắt được bao nhiêu trong 7 chỗ đó. CHỈ ĐO — không sửa cổng, không sửa sổ (FU-537: owner quyết).

    python docs/phien_20261206/chi_thi_1412/diem_mu_cong_v11344.py   ⇒ diem_mu_cong_v11344_out.txt
"""
import importlib.util
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
MOI = ("RL-122", "RL-123", "RL-124", "RL-125", "RL-126")


def ghi_an_toan(p, t):
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def main() -> int:
    goc = subprocess.run(["git", "-C", REPO, "show", "5e98614:docs/phien_20261206/bao_cao/REPORT_V11344.md"], capture_output=True).stdout.decode("utf-8")
    assert "FINAL không đổi 15/15" in goc and "ĐÍNH CHÍNH RL-122" not in goc, "không phải bản gốc V11344"
    sp = importlib.util.spec_from_file_location("dts", os.path.join(REPO, "docs", "phien_20261206", "fu537", "dem_truoc_siet.py"))
    E = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(E)
    so = json.load(open(os.path.join(REPO, "docs", "SO_RUT_LAI.json"), encoding="utf-8"))
    tk = [t.lower() for t in so["_tu_khoa_rut_lai"]]
    dong = goc.split("\n")
    cho = []
    for m in so["muc"]:
        if m["id"] not in MOI:
            continue
        for dh in m["dau_hieu"]:
            for i, l in enumerate(dong):
                if dh.lower() in l.lower():
                    w = "\n".join(dong[max(0, i - 6):i + 7]).lower()
                    cho.append((m["id"], dh, i + 1, [t for t in tk if t in w]))
    L = ["FU-537 — V11344 bản gốc (5e98614): chỗ trùng dấu hiệu RL-122 → RL-126 và phương án nào bắt được", ""]
    L.append(f"chỗ trùng dấu hiệu: {len(cho)}")
    for rl, dh, d, t in cho:
        L.append(f"  {rl} dòng {d:>3} «{dh[:46]}» ⇒ cổng như nay tha bởi từ khoá lân cận: {t}")
    L.append("")
    for ten in ("a", "b1", "b2", "b", "c", "d", "e"):
        bat = {(v["id"], v["dong"]) for v in E.quet(goc, E.PHUONG_AN[ten]) if v["id"] in MOI}
        n = sum(1 for rl, dh, d, t in cho if (rl, d) in bat)
        L.append(f"  phương án {ten:<3}: bắt {n}/{len(cho)} · " + ", ".join(f"{rl}@{d}" for rl, d in sorted(bat)))
    L.append("")
    L.append("ĐỌC: cổng như nay (a) tha 7/7. Bốn chỗ tha vì «không phải» chữ thường trong câu bình thường («…, không phải để tăng trúng»); ba chỗ")
    L.append("tha vì hàng bảng bên cạnh nói về việc rút lại ở V11342 («rút lại 4 nhóm câu»). Không sửa cổng — FU-537 owner quyết.")
    L.append("DIEM_MU_V11344=XONG")
    txt = "\n".join(L) + "\n"
    print(txt)
    ghi_an_toan(os.path.join(HERE, "diem_mu_cong_v11344_out.txt"), txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
