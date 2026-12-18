#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi prediction_trace.jsonl: dải ngày · có băm prompt theo ngày không · phủ 30 ngày xấu nhất H0056.

CHỈ ĐỌC. Không ghi gì vào DB, không gọi API, không đụng máy chủ.
Phục vụ trả lời Q10/Q11/Q12/Q19 của Hermes (prompt từng ngày).
"""
import io
import json
import os
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")

TRACE = r"E:\Lottery_AI_Test\web\backend\prediction_trace.jsonl"

# 30 ngày xấu nhất Hermes nêu ở H0056/H0147 (Q10)
NGAY_XAU = {
    "MN": ["05-08", "05-09", "02-24", "11-27", "05-10", "03-15", "04-01", "02-23", "03-25", "02-16"],
    "MT": ["06-16", "06-24", "04-11", "03-20", "02-25", "03-24", "10-06", "10-14", "11-27", "11-13"],
    "MB": ["05-24", "06-02", "07-03", "05-19", "06-29", "07-20", "07-27", "07-28", "08-22", "04-20"],
}

def main() -> None:
    if not os.path.exists(TRACE):
        print(f"KHONG_CO_TEP: {TRACE}")
        return
    print(f"tep={TRACE}  kich_thuoc={os.path.getsize(TRACE):,} B")

    tong = 0
    loi = 0
    co_sha = 0
    co_ver = 0
    ngay_min, ngay_max = None, None
    theo_ngay_mien = defaultdict(lambda: {"dong": 0, "sha": set(), "pb": set(), "model": set()})
    khoa_mau = None

    with io.open(TRACE, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            tong += 1
            try:
                t = json.loads(line)
            except Exception:
                loi += 1
                continue
            if khoa_mau is None:
                khoa_mau = sorted(t.keys())
            d = t.get("date") or t.get("target_date") or ""
            r = t.get("region") or ""
            sha = t.get("runtime_prompt_sha256")
            lop = t.get("prompt_layers") or {}
            pb = (lop or {}).get("prompt_bundle") or t.get("prompt_version")
            if sha:
                co_sha += 1
            if pb:
                co_ver += 1
            if d:
                ngay_min = d if ngay_min is None or d < ngay_min else ngay_min
                ngay_max = d if ngay_max is None or d > ngay_max else ngay_max
                o = theo_ngay_mien[(d, r)]
                o["dong"] += 1
                if sha:
                    o["sha"].add(str(sha)[:12])
                if pb:
                    o["pb"].add(str(pb))
                m = t.get("model") or t.get("ai_model")
                if m:
                    o["model"].add(str(m))

    print(f"dong={tong:,}  loi_json={loi}  co_runtime_prompt_sha256={co_sha:,}  co_prompt_bundle={co_ver:,}")
    print(f"dai_ngay={ngay_min} .. {ngay_max}")
    print(f"khoa_mau_dong_dau={khoa_mau}")

    print("\n--- PHU 30 NGAY XAU NHAT (H0056) ---")
    thieu, du = [], []
    for mien, dss in NGAY_XAU.items():
        for dd in dss:
            ngay = f"2026-{dd}"
            o = theo_ngay_mien.get((ngay, mien))
            if not o or o["dong"] == 0:
                thieu.append(f"{mien}:{ngay}")
            else:
                du.append(f"{mien}:{ngay} dong={o['dong']} pb={sorted(o['pb']) or '-'} sha={sorted(o['sha']) or '-'}")
    print(f"CO_TRACE: {len(du)}/30")
    for x in du:
        print("  " + x)
    print(f"KHONG_CO_TRACE: {len(thieu)}/30 -> {thieu}")

    # Mốc Hermes hỏi thêm: Q12 (01/05, 15/05, 01/06, 01/07) · Q19 (T3 MT, T10 MB)
    print("\n--- Q12: cac ngay dai dien ---")
    for ngay in ["2026-05-01", "2026-05-15", "2026-06-01", "2026-07-01"]:
        for mien in ("MN", "MT", "MB"):
            o = theo_ngay_mien.get((ngay, mien))
            print(f"  {mien} {ngay}: {'dong=' + str(o['dong']) + ' pb=' + str(sorted(o['pb'])) if o else 'KHONG_CO'}")

    print("\n--- Phien ban prompt theo thang (tu trace) ---")
    theo_thang = defaultdict(set)
    for (d, _r), o in theo_ngay_mien.items():
        if d and len(d) >= 7:
            theo_thang[d[:7]] |= o["pb"]
    for th in sorted(theo_thang):
        print(f"  {th}: {sorted(theo_thang[th])}")


if __name__ == "__main__":
    main()
