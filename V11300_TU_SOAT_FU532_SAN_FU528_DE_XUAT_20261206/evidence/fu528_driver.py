# -*- coding: utf-8 -*-
"""CHỈ CHẠY TRONG BẢN SAO TẠM (do_fu528.py chép web/backend/*.py + DB rồi chép tệp này vào <tạm>/web/backend/).
FU-528: với mỗi ngày D, gọi ĐÚNG hàm route /api/admin/money-board gọi (`_v10759_money_board.compute_board(60, 30)`) với đồng hồ giả D 21:00 (sau cả ba
lượt xổ) — đó là nhãn trang /choi hiện cho người mở trang buổi tối — rồi so với nhãn ĐÃ KHOÁ trước giờ xổ (`money_board_verdict_lock`, ghi lúc còn
trước CUTOFF). Ghi vào BẢN CHÉP là chấp nhận được (compute_board có ghi khoá tuần/ngày/dòng hiển thị).
Dùng:  python fu528_driver.py <tệp_ra.json> <đường_kho_thật> <từ YYYY-MM-DD> <tới YYYY-MM-DD>
"""
import datetime as dt
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
if sys.path[0] != HERE:
    sys.path.insert(0, HERE)
RA, KHO, TU, DEN = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3], sys.argv[4]
GOC_TAM = os.path.abspath(os.path.join(HERE, "..", ".."))
if os.path.normcase(GOC_TAM).startswith(os.path.normcase(KHO)) or os.path.normcase(HERE).startswith(os.path.normcase(KHO)):
    raise SystemExit("TỪ CHỐI: tệp lái đang nằm trong kho thật")

import database  # noqa: E402
import _v10759_money_board as mb  # noqa: E402

for _ten, _mod, _p in (("database", database, database.DB_PATH), ("money_board", mb, mb.DB_PATH)):
    _f = os.path.abspath(_mod.__file__)
    if not os.path.normcase(_f).startswith(os.path.normcase(GOC_TAM)):
        raise SystemExit(f"TỪ CHỐI: {_ten} nạp từ {_f} — không phải bản sao")
    _p = os.path.abspath(str(_p))
    if not os.path.normcase(_p).startswith(os.path.normcase(GOC_TAM)):
        raise SystemExit(f"TỪ CHỐI: {_ten}.DB_PATH = {_p} không nằm trong bản sao")
VN = dt.timezone(dt.timedelta(hours=7))


def dat_gio(ngay, gio, phut):
    t = dt.datetime.fromisoformat(f"{ngay}T{gio:02d}:{phut:02d}:00").replace(tzinfo=VN)
    mb._today = lambda: ngay
    mb._nowh = lambda: gio + phut / 60.0
    mb._now = lambda: t.isoformat(timespec="seconds")


ket = []
d = dt.date.fromisoformat(TU)
while d <= dt.date.fromisoformat(DEN):
    ngay = d.isoformat()
    con = database.get_connection()
    khoa = {r["region"]: dict(r) for r in con.execute("SELECT region, verdict, stake, method, verdict_at FROM money_board_verdict_lock WHERE date=?",
                                                       (ngay,))}
    con.close()
    dat_gio(ngay, 21, 0)
    try:
        b = mb.compute_board(days_long=60, days_short=30)
    except Exception as e:  # noqa: BLE001
        ket.append({"ngay": ngay, "loi": str(e)[:200]})
        d += dt.timedelta(days=1)
        continue
    for mien in ("MN", "MT", "MB"):
        r = (b.get("regions") or {}).get(mien) or {}
        k = khoa.get(mien) or {}
        ket.append({"ngay": ngay, "mien": mien, "nhan_21h": r.get("verdict"), "von_21h": r.get("stake"), "pp_21h": r.get("method"),
                    "nhan_khoa": k.get("verdict"), "von_khoa": k.get("stake"), "pp_khoa": k.get("method"), "khoa_luc": k.get("verdict_at")})
    d += dt.timedelta(days=1)
with open(RA + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(json.dumps(ket, ensure_ascii=False, indent=1))
    fh.flush()
    os.fsync(fh.fileno())
os.replace(RA + ".tmp", RA)
print(f"FU528_DRIVER=XONG · {len(ket)} dòng")
