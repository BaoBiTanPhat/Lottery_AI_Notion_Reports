# -*- coding: utf-8 -*-
"""LSTM của MB (và MT thời 19/03–01/07) có thực chất chỉ «chép đuôi giải ĐB của miền xổ trước cùng ngày» không? CHỈ ĐỌC.
Cơ chế trong mã: lstm_predict.py:188-203 cộng +0,05 xác suất cho đuôi trong `fresh_cross_tails` ở lượt chạy lại (scheduler.py:6320-6333).
Đo: mỗi ngày, số của model (dòng chính thức muộn nhất trước hạn chốt §55) ∩ tập đuôi giải ĐB (tail_db) của miền xổ trước cùng ngày."""
import json
import sqlite3
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding="utf-8")
VN = timezone(timedelta(hours=7))
CHOT = {"MN": "15:45", "MT": "16:58", "MB": "17:58"}
con = sqlite3.connect("file:data/lottery_ai.db?mode=ro", uri=True)
con.execute("PRAGMA query_only=1")


def db_tails(d, r):
    out = set()
    for (t,) in con.execute("SELECT tail_db FROM lottery_results WHERE date=? AND region=?", (d, r)):
        s = "".join(ch for ch in str(t or "") if ch.isdigit())
        if len(s) >= 2:
            out.add(s[-2:])
    return out


def cuoi(d, r, m):
    best = None
    for mn, src, ca in con.execute("SELECT main_numbers, run_source, created_at FROM predictions WHERE date=? AND target_region=? AND ai_model=? "
                                   "ORDER BY created_at, id", (d, r, m)):
        try:
            t = datetime.fromisoformat(str(ca))
        except Exception:
            continue
        t = t if t.tzinfo else t.replace(tzinfo=VN)
        if t > datetime.fromisoformat(f"{d}T{CHOT[r]}:00+07:00") or "shadow" in str(src or ""):
            continue
        try:
            best = [str(x).zfill(2)[-2:] for x in json.loads(mn)][:2]
        except Exception:
            pass
    return best


for dich, nguon, tu, den in (("MB", "MT", "2026-03-01", "2026-12-06"), ("MT", "MN", "2026-03-01", "2026-12-06")):
    print(f"## {dich}: số của model ∩ đuôi giải ĐB {nguon} cùng ngày — theo tháng (ngày có ≥1 số trùng · ngày CẢ HAI số trùng / số ngày)")
    ngay = [d for (d,) in con.execute("SELECT DISTINCT date FROM lottery_results WHERE region=? AND date BETWEEN ? AND ? ORDER BY date", (dich, tu, den))]
    tk = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))
    for d in ngay:
        db = db_tails(d, nguon)
        if not db:
            continue
        for m in ("lstm", "xgboost", "random-forest", "meta-learning"):
            s = cuoi(d, dich, m)
            if not s:
                continue
            x = tk[d[:7]][m]
            x[0] += 1
            x[1] += any(v in db for v in s)
            x[2] += all(v in db for v in s)
    for th in sorted(tk):
        print("  " + th + "  " + " · ".join(f"{m}: {v[1]}/{v[0]} ≥1, {v[2]}/{v[0]} cả 2" for m, v in tk[th].items()))
print("ghi chú: đuôi ĐB miền nguồn có 2 số (MT, 2 đài) – 4 số (MN, 4 đài); chọn ngẫu nhiên 2 số thì P(≥1 trùng) ≈ 4–8%, P(cả 2) ≈ 0,1–1,2%.")
