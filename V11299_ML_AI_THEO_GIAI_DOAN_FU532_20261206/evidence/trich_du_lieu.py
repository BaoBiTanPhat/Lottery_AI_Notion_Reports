# -*- coding: utf-8 -*-
"""Trích dữ liệu đo ML/AI theo thời gian — CHỈ ĐỌC (mode=ro + query_only). Chạy TRÊN MÁY CHỦ qua chay_vps.py; in MỘT khối JSON ra stdout.

Owner 06/12/2026 ~21:40: «… em thử kiểm thử giai đoạn nào ML của MB mạnh , và so sánh gia đoạn đó với giai đoạn hiện tại có khác gì về
phương pháp không em? đồng thời cũng thử so sánh cho cả MN và MT luôn nha em.»

Mỗi miền × mỗi ngày có kết quả: tập đuôi 2 số về (mọi đài, mọi giải) + số nháy từng đuôi + số đài; mỗi model: lượt MUỘN NHẤT hợp lệ.
Hợp lệ (PRJ-SELECTION-WINDOW-001): (1) tạo TRƯỚC hạn chốt §55 cùng ngày (MN 15:45 · MT 16:58 · MB 17:58) — bỏ mọi dòng tạo sau;
(2) bỏ dòng shadow (`run_source` chứa «shadow») và dòng `late` = 1. Đếm lại số dòng bị bỏ theo từng lý do để soát.
Giờ `predictions.created_at`: ISO có offset ⇒ đọc thẳng; dòng KHÔNG offset được đếm riêng (in ra để soát, §55: bảng chưa rõ thì đọc giá trị thật).
"""
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding="utf-8")
VN = timezone(timedelta(hours=7))
CHOT = {"MN": "15:45", "MT": "16:58", "MB": "17:58"}
con = sqlite3.connect("file:data/lottery_ai.db?mode=ro", uri=True)
con.execute("PRAGMA query_only=1")


def duoi(prizes_json):
    out = []
    try:
        o = json.loads(prizes_json)
    except Exception:
        return out
    vals = []
    if isinstance(o, dict):
        for v in o.values():
            vals.extend(v if isinstance(v, list) else [v])
    elif isinstance(o, list):
        vals = o
    for v in vals:
        d = re.sub(r"\D", "", str(v))
        if len(d) >= 2:
            out.append(d[-2:])
    return out


def so(mn):
    try:
        a = json.loads(mn) if isinstance(mn, str) else (mn or [])
    except Exception:
        return []
    return [str(x).zfill(2)[-2:] for x in a if str(x).strip().isdigit()]


bo = Counter()
khong_offset = Counter()
gio_ml = defaultdict(Counter)
ket = {}
for mien in ("MN", "MT", "MB"):
    ngay = {}
    for d, st, pj in con.execute("SELECT date, station, prizes_json FROM lottery_results WHERE region=? AND date>='2026-01-29' ORDER BY date",
                                 (mien,)):
        x = ngay.setdefault(d, {"nhay": Counter(), "dai": set()})
        t = duoi(pj)
        if t:
            x["nhay"].update(t)
            x["dai"].add(st)
    pred = defaultdict(dict)
    for d, m, mn, src, lt, ca in con.execute("SELECT date, ai_model, main_numbers, run_source, late, created_at FROM predictions "
                                             "WHERE target_region=? ORDER BY created_at, id", (mien,)):
        s_ca = str(ca or "")
        try:
            t = datetime.fromisoformat(s_ca)
        except Exception:
            bo["ca_hong"] += 1
            continue
        if t.tzinfo is None:
            khong_offset[(mien, d[:7])] += 1
            t = t.replace(tzinfo=VN)
        moc = datetime.fromisoformat(f"{d}T{CHOT[mien]}:00+07:00")
        if t > moc:
            bo[(mien, "sau_han")] += 1
            continue
        if "shadow" in str(src or ""):
            bo[(mien, "shadow")] += 1
            continue
        if lt:
            bo[(mien, "late")] += 1
            continue
        s = so(mn)
        if not s:
            bo[(mien, "rong")] += 1
            continue
        if m in ("lstm", "xgboost", "random-forest", "meta-learning"):
            gio_ml[(mien, d[:7])][t.astimezone(VN).strftime("%H")] += 1
        pred[d][m] = {"so": s, "src": src, "ca": t.astimezone(VN).strftime("%Y-%m-%d %H:%M")}   # lượt muộn nhất hợp lệ đè lượt trước
    ket[mien] = [{"d": d, "nhay": dict(x["nhay"]), "dai": len(x["dai"]), "model": pred.get(d, {})}
                 for d, x in sorted(ngay.items()) if x["nhay"]]

print(json.dumps({
    "trich_luc": datetime.now(VN).strftime("%Y-%m-%d %H:%M:%S"),
    "bo": {f"{k[0]}|{k[1]}" if isinstance(k, tuple) else k: v for k, v in bo.items()},
    "khong_offset": {f"{k[0]}|{k[1]}": v for k, v in khong_offset.items()},
    "gio_ml": {f"{k[0]}|{k[1]}": dict(v) for k, v in gio_ml.items()},
    "ket": ket,
}, ensure_ascii=False))
