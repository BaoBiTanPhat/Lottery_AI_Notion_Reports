# -*- coding: utf-8 -*-
"""V11365 — thử nhánh «cổng commit CHẶN ⇒ trả lease cổng vừa lấy» (RM-15), gọi main() THẬT của cong_git_commit.py.

Thay SOI bằng [cổng lease thật, cổng giả] — cổng giả thoát 1 (chặn) hoặc 0 (sạch).
  C1 CHẶN: main() trả 2 · lease KHÔNG còn (đã trả ngay trong cổng)
  C2 SẠCH: main() trả 0 · lease CÒN, cờ tu_tra=True (chờ hook sau-commit trả) → gọi hook ⇒ trống
  C3 CHẶN trên lease giữ có chủ ý: main() trả 2 · lease CÒN, tu_tra=False
"""
import importlib.util
import io
import json
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")
REPO = Path("E:/Lottery_AI_Test")
L = REPO / ".git" / "lottery_writer.lease"
LEASE_SC = REPO / "web" / "backend" / "_v11120_session_lease.py"

if L.exists():
    print("lease đang có người giữ — dừng, không thử")
    raise SystemExit(3)

tmp = Path(tempfile.mkdtemp())
truot = tmp / "cong_gia_truot.py"
truot.write_bytes(b"raise SystemExit(1)\n")
sach = tmp / "cong_gia_sach.py"
sach.write_bytes(b"raise SystemExit(0)\n")


def nap():
    sp = importlib.util.spec_from_file_location("cg_thu", str(REPO / ".claude" / "hooks" / "cong_git_commit.py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def goi(cg, soi):
    cg.SOI = soi
    sys.stdin = io.StringIO(json.dumps({"tool_name": "Bash", "tool_input": {"command": "git commit -m thu"}}))
    try:
        return cg.main()
    finally:
        sys.stdin = sys.__stdin__


def doc():
    return json.loads(L.read_text(encoding="utf-8")) if L.exists() else None


ket = []
cg = nap()

# C1
ma = goi(cg, [("khoá", LEASE_SC), ("giả trượt", truot)])
ket.append(("C1 cổng chặn ⇒ trả lease ngay", ma == 2 and not L.exists(), f"main={ma} còn_lease={L.exists()}"))

# C2
ma = goi(cg, [("khoá", LEASE_SC), ("giả sạch", sach)])
l = doc()
co = bool(l and l.get("tu_tra") is True)
import subprocess
r = subprocess.run([sys.executable, str(REPO / ".claude" / "hooks" / "tra_khoa_sau_commit.py")],
                   input=json.dumps({"tool_input": {"command": "git commit -m thu"}}).encode("utf-8"), capture_output=True)
ket.append(("C2 cổng sạch ⇒ lease còn, cờ tu_tra; hook sau-commit ⇒ trống", ma == 0 and co and r.returncode == 0 and not L.exists(),
            f"main={ma} cờ={co} hook={r.returncode} còn_lease={L.exists()}"))

# C3
subprocess.run([sys.executable, str(LEASE_SC), "--lay", "--viec", "thu V11365 giu co chu y"], capture_output=True)
ma = goi(cg, [("khoá", LEASE_SC), ("giả trượt", truot)])
l = doc()
ket.append(("C3 cổng chặn trên lease giữ có chủ ý ⇒ KHÔNG trả", ma == 2 and l is not None and l.get("tu_tra") is False,
            f"main={ma} lease={'còn' if l else 'mất'} cờ={l.get('tu_tra') if l else None}"))
if L.exists():
    L.unlink()

for ten, ok, ct in ket:
    print(f"  {'✓' if ok else '✗'} {ten} — {ct}")
dat = all(k[1] for k in ket)
print(f"THU_CONG_TRA_KHOA={'DAT' if dat else 'TRUOT'} {sum(k[1] for k in ket)}/{len(ket)}")
raise SystemExit(0 if dat else 1)
