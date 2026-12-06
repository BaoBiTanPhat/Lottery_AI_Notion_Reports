# -*- coding: utf-8 -*-
"""Trích dự đoán của MỌI model AI (chính thức + chạy bóng) theo ngày — CHỈ ĐỌC (mode=ro + query_only). Chạy TRÊN MÁY CHỦ qua chay_vps.py.

Owner 06/12/2026 (giữa lượt): «model Ai cũng thế , trước giai đoạn nào dùng prompt gì kết quả dự đoán ra sao, giai đoạn hiện tại sử dụng
prompt gì kết quả ra sao so sánh thử xem, model Ai nên đổi thì hay hơn … xem sức mạnh tư duy ngữ cảnh tổng hợp số liệu tính toán có khá
hơn không em?»

Đo MODEL (không đo cách chọn của /du-doan) ⇒ giữ cả dòng chạy bóng (`shadow_auto_eval`) — đó là dự đoán thật tạo TRƯỚC giờ xổ của model
không bỏ phiếu. Lọc: tạo TRƯỚC hạn chốt §55 cùng ngày (MN 15:45 · MT 16:58 · MB 17:58); bỏ `late` = 1; mỗi (ngày, miền, model, loại)
giữ lượt MUỘN NHẤT hợp lệ. Loại = «chinh_thuc» (run_source không chứa shadow) / «bong». Kèm vài trường chất lượng đầu ra: verdict ·
strength · phase_first_gate_status · phase_first_contract_invalid_count · reasoning_tokens · số con số.
"""
import json
import sqlite3
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding="utf-8")
VN = timezone(timedelta(hours=7))
CHOT = {"MN": "15:45", "MT": "16:58", "MB": "17:58"}
KHONG_AI = ("lstm", "xgboost", "random-forest", "meta-learning")
con = sqlite3.connect("file:data/lottery_ai.db?mode=ro", uri=True)
con.execute("PRAGMA query_only=1")


def so(mn):
    try:
        a = json.loads(mn) if isinstance(mn, str) else (mn or [])
    except Exception:
        return []
    return [str(x).zfill(2)[-2:] for x in a if str(x).strip().isdigit()]


bo = Counter()
out = {"MN": {}, "MT": {}, "MB": {}}
for d, r, m, mn, src, lt, ca, vd, stg, rj, rt in con.execute(
        "SELECT date, target_region, ai_model, main_numbers, run_source, late, created_at, verdict, strength, reasoning_json, reasoning_tokens "
        "FROM predictions ORDER BY created_at, id"):
    if m in KHONG_AI or m.startswith(("smart-", "combo-", "ensemble-")) or r not in out:
        continue
    try:
        t = datetime.fromisoformat(str(ca))
    except Exception:
        bo["ca_hong"] += 1
        continue
    if t.tzinfo is None:
        t = t.replace(tzinfo=VN)
    if t > datetime.fromisoformat(f"{d}T{CHOT[r]}:00+07:00"):
        bo["sau_han"] += 1
        continue
    if lt:
        bo["late"] += 1
        continue
    s = so(mn)
    if not s:
        bo["rong"] += 1
        continue
    loai = "bong" if "shadow" in str(src or "") else "chinh_thuc"
    g = {}
    try:
        o = json.loads(rj) if rj else {}
        if isinstance(o, dict):
            g = {"gate": o.get("phase_first_gate_status"), "loi_hd": o.get("phase_first_contract_invalid_count")}
    except Exception:
        pass
    out[r].setdefault(d, {})[f"{m}|{loai}"] = {"so": s, "src": src, "ca": t.astimezone(VN).strftime("%H:%M"), "verdict": vd,
                                               "strength": stg, "tok": rt, **g}
print(json.dumps({"trich_luc": datetime.now(VN).strftime("%Y-%m-%d %H:%M:%S"), "bo": dict(bo), "ai": out}, ensure_ascii=False))
