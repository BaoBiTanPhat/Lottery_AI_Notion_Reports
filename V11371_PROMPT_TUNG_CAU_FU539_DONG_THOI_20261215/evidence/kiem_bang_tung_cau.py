# -*- coding: utf-8 -*-
"""Kiểm tệp bảng: (1) mọi đoạn mã trong cột TRƯỚC có trong dump; (2) dòng ghi kèm (MNxxx/MTxxx/MByyy/Sxx) chứa đúng đoạn đó; (3) đếm dòng theo bảng;
(4) chạy script phụ lục. Chỉ đọc."""
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(__file__).resolve().parent
F = {m: (D / f"prompt_day_du_{m}_20261214.txt").read_text(encoding="utf-8").split("\n") for m in ("MN", "MT", "MB")}
md = (D / "BANG_TUNG_CAU_TRUOC_SAU_20261215.md").read_text(encoding="utf-8")

SPAN = re.compile(r"``(.+?)``|`([^`]+)`")
bang = None
dem = {}
thieu = []
lech_dong = []
for ln in md.split("\n"):
    if ln.startswith("## 1A."):
        bang = "A-1"
    elif ln.startswith("## 1B."):
        bang = "A-2"
    elif ln.startswith("## 1C."):
        bang = "B"
    elif ln.startswith("## 1D."):
        bang = "C"
    elif ln.startswith("## 2."):
        bang = None
    if not bang or not ln.startswith("| ") or ln.startswith("| #") or ln.startswith("|---"):
        continue
    cot = [c.strip() for c in ln.strip().strip("|").split(" | ")]
    if len(cot) != 7:
        print("SAI_SO_COT", bang, len(cot), ln[:80])
        continue
    dem[bang] = dem.get(bang, 0) + 1
    truoc = cot[2]
    spans = [a or b for a, b in SPAN.findall(truoc)]
    # dòng ghi kèm
    s_dong = [int(x) for x in re.findall(r"(?<![A-Za-z])S(\d+)", truoc)]
    m_dong = {m: [int(x) for x in re.findall(m + r"(\d+)", truoc)] for m in ("MN", "MT", "MB")}
    for sp in spans:
        sp_c = sp.strip()
        if len(sp_c) < 6:
            continue
        o = [m for m in F if any(sp_c in x for x in F[m])]
        if not o:
            thieu.append((bang, cot[0][:30], sp_c[:90]))
            continue
        # tìm dòng thật
        for m in F:
            for i, x in enumerate(F[m], 1):
                if sp_c in x:
                    ghi = m_dong[m] + s_dong
                    if ghi and i not in ghi and not any(abs(i - g) <= 3 for g in ghi):
                        lech_dong.append((bang, cot[0][:30], m, i, ghi, sp_c[:60]))
print("SỐ DÒNG:", dem)
print("ĐOẠN KHÔNG CÓ TRONG DUMP (xem tay — có thể là tên mã, không phải câu prompt):")
for t in thieu:
    print("   ", t)
print("ĐOẠN CÓ TRONG DUMP NHƯNG Ở DÒNG KHÁC DÒNG GHI (±3):")
for t in lech_dong:
    print("   ", t)

# script phụ lục
m = re.search(r"```python\n(.*?)```", md, re.S)
import tempfile
tam = tempfile.mkdtemp(prefix="phu_luc_")
p = Path(tam) / "phu_luc_chay.py"
p.write_bytes(m.group(1).encode("utf-8"))
r = subprocess.run([sys.executable, str(p)], capture_output=True)
out = r.stdout.decode("utf-8", "replace")
print("PHỤ LỤC exit", r.returncode)
print("\n".join(x for x in out.splitlines() if not x.startswith("[GUARD]")))
print(r.stderr.decode("utf-8", "replace")[-800:])
