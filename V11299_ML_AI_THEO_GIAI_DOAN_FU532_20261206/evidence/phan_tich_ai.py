# -*- coding: utf-8 -*-
"""Đo TỪNG MODEL AI (chính thức + chạy bóng) so với nền đúng ngày · model «mạnh hơn» có trúng hơn không (so CẶP cùng ngày) ·
claude-opus-4-6 theo tháng · độ tin của chính model (strength cao có trúng hơn không) · lỗi hợp đồng đầu ra. CHỈ ĐỌC hai tệp trích
DB máy chủ: du_lieu_ai_day_du.json (dự đoán AI) + du_lieu_ml_ai.json (kết quả xổ).

    uv run --no-project --python 3.11 --with numpy python docs/phien_20261206/ml_giai_doan/phan_tich_ai.py
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter, defaultdict

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
AI = json.load(open(os.path.join(HERE, "du_lieu_ai_day_du.json"), encoding="utf-8"))
KQ = json.load(open(os.path.join(HERE, "du_lieu_ml_ai.json"), encoding="utf-8"))
GIAI = {"MN": 18, "MT": 18, "MB": 27}
C2 = math.comb(100, 2)
DOI_HIEN_TAI = ("claude-opus-4-6", "gemini-2.5-flash", "gpt-oss-120b")
# Cặp so «model đang dùng» ↔ «model đời mới hơn / mạnh hơn cùng hãng» đã TỪNG chạy trong hệ thống (cùng ngày, cùng miền)
CAP = [("claude-opus-4-6", "claude-opus-5-fast"), ("claude-opus-4-6", "claude-sonnet-4-6"), ("claude-opus-4-6", "claude-opus-4-20250514"),
       ("gpt-oss-120b", "gpt-5.6-sol-pro"), ("gpt-oss-120b", "gpt-5.5"), ("gpt-oss-120b", "gpt-5.4"),
       ("gemini-2.5-flash", "gemini-3.6-flash"), ("gemini-2.5-flash", "gemini-3.5-flash"), ("gemini-2.5-flash", "gemini-3.1-pro"),
       ("gemini-2.5-flash", "gemini-2.5-pro")]

ket_ngay = {}
for mien in ("MN", "MT", "MB"):
    for r in KQ["ket"][mien]:
        if sum(r["nhay"].values()) == GIAI[mien] * r["dai"]:
            ket_ngay[(mien, r["d"])] = {int(t) for t in r["nhay"]}

# mỗi (miền, ngày, model): ưu tiên dòng chính thức, không có thì dòng bóng
obs = defaultdict(dict)        # model -> {(miền, ngày): bản ghi}
for mien, days in AI["ai"].items():
    for d, ms in days.items():
        if (mien, d) not in ket_ngay:
            continue
        theo_model = defaultdict(dict)
        for k, v in ms.items():
            m, loai = k.split("|")
            theo_model[m][loai] = v
        for m, vv in theo_model.items():
            v = vv.get("chinh_thuc") or vv.get("bong")
            obs[m][(mien, d)] = {**v, "loai": "chinh_thuc" if "chinh_thuc" in vv else "bong"}


def diem(m: str, keys=None) -> dict:
    rows = obs[m]
    ks = [k for k in rows if keys is None or k in keys]
    if not ks:
        return {"n": 0}
    h1 = e1 = v1 = 0.0
    h2 = e2 = v2 = 0.0
    n2 = 0
    for k in ks:
        tails = ket_ngay[k]
        mm = len(tails)
        s = [int(x) for x in rows[k]["so"]]
        p = mm / 100
        h1 += s[0] in tails
        e1 += p
        v1 += p * (1 - p)
        if len(s) >= 2 and s[0] != s[1]:
            q = 1 - math.comb(100 - mm, 2) / C2
            h2 += (s[0] in tails) or (s[1] in tails)
            e2 += q
            v2 += q * (1 - q)
            n2 += 1
    n = len(ks)
    return {"n": n, "bt": h1 / n, "nen": e1 / n, "chenh": 100 * (h1 - e1) / n, "z": (h1 - e1) / math.sqrt(v1) if v1 else 0.0,
            "se_diem": 100 * math.sqrt(v1) / n,
            "n2": n2, "l2": h2 / n2 if n2 else None, "nen2": e2 / n2 if n2 else None, "chenh2": 100 * (h2 - e2) / n2 if n2 else None,
            "z2": (h2 - e2) / math.sqrt(v2) if v2 else None,
            "bong": sum(1 for k in ks if rows[k]["loai"] == "bong"), "tu": min(k[1] for k in ks), "den": max(k[1] for k in ks)}


bang = {m: diem(m) for m in obs}
du = {m: x for m, x in bang.items() if x["n"] >= 60}
# kỳ vọng số model có |z| > 1,96 khi KHÔNG model nào hơn ngẫu nhiên: ~5% (gần đúng — các model cùng ngày tương quan)
vuot = [m for m, x in du.items() if abs(x["z"]) > 1.96]

# so CẶP cùng ngày
cap_kq = []
for a, b in CAP:
    chung = sorted(set(obs[a]) & set(obs[b]))
    if len(chung) < 30:
        cap_kq.append({"a": a, "b": b, "n": len(chung)})
        continue
    da = np.array([int(obs[a][k]["so"][0]) in ket_ngay[k] for k in chung], dtype=float)
    db = np.array([int(obs[b][k]["so"][0]) in ket_ngay[k] for k in chung], dtype=float)
    dif = db - da
    se = dif.std(ddof=1) / math.sqrt(len(dif)) if len(dif) > 1 else float("nan")
    cap_kq.append({"a": a, "b": b, "n": len(chung), "tu": chung[0][1], "den": chung[-1][1], "bt_a": float(da.mean()), "bt_b": float(db.mean()),
                   "nen": float(np.mean([len(ket_ngay[k]) / 100 for k in chung])), "b_tru_a_diem": 100 * float(dif.mean()),
                   "z": float(dif.mean() / se) if se and se > 0 else 0.0})

# claude-opus-4-6 theo tháng + từng miền
thang_c46 = {}
for th in sorted({k[1][:7] for k in obs["claude-opus-4-6"]}):
    thang_c46[th] = diem("claude-opus-4-6", {k for k in obs["claude-opus-4-6"] if k[1][:7] == th})
mien_doi = {m: {mi: diem(m, {k for k in obs[m] if k[0] == mi}) for mi in ("MN", "MT", "MB")} for m in DOI_HIEN_TAI}

# độ tin của chính model: strength cao (≥ trung vị của model đó) có trúng hơn strength thấp không
tin = {}
for m, x in du.items():
    rows = [(float(v["strength"]), int(v["so"][0]) in ket_ngay[k], len(ket_ngay[k]) / 100) for k, v in obs[m].items()
            if v.get("strength") not in (None, "", "None")]
    if len(rows) < 60:
        continue
    med = float(np.median([r[0] for r in rows]))
    cao = [r for r in rows if r[0] > med]
    thap = [r for r in rows if r[0] <= med]
    if len(cao) < 20 or len(thap) < 20:
        continue
    ec = sum(r[1] - r[2] for r in cao) / len(cao)
    et = sum(r[1] - r[2] for r in thap) / len(thap)
    vc = sum(r[2] * (1 - r[2]) for r in cao) / len(cao) ** 2
    vt = sum(r[2] * (1 - r[2]) for r in thap) / len(thap) ** 2
    tin[m] = {"trung_vi_strength": med, "n_cao": len(cao), "n_thap": len(thap), "cao_tru_thap_diem": 100 * (ec - et), "z": (ec - et) / math.sqrt(vc + vt)}

# lỗi hợp đồng đầu ra (phase-first gate) theo model
hd = {}
for m in du:
    vs = [v for v in obs[m].values() if v.get("gate") is not None or v.get("loi_hd") is not None]
    if vs:
        hd[m] = {"n": len(vs), "co_loi_hd": sum(1 for v in vs if (v.get("loi_hd") or 0) > 0),
                 "gate": dict(Counter(str(v.get("gate")) for v in vs).most_common(4))}

# AI gộp theo tháng: chính thức vs bóng
gop = defaultdict(lambda: {"chinh_thuc": [0, 0.0, 0.0, 0], "bong": [0, 0.0, 0.0, 0]})
for m, rows in obs.items():
    for k, v in rows.items():
        tails = ket_ngay[k]
        p = len(tails) / 100
        g = gop[k[1][:7]][v["loai"]]
        g[0] += int(v["so"][0]) in tails
        g[1] += p
        g[2] += p * (1 - p)
        g[3] += 1

ket = {"trich": AI["trich_luc"], "bang": bang, "vuot_196": vuot, "so_model_du_60": len(du), "cap": cap_kq, "claude_opus_4_6_thang": thang_c46,
       "doi_hien_tai_theo_mien": mien_doi, "do_tin_strength": tin, "hop_dong": hd,
       "gop_thang": {th: {l: {"n": v[3], "bt": v[0] / v[3] if v[3] else None, "nen": v[1] / v[3] if v[3] else None,
                              "z": (v[0] - v[1]) / math.sqrt(v[2]) if v[2] else None} for l, v in x.items()} for th, x in sorted(gop.items())}}
json.dump(ket, open(os.path.join(HERE, "ket_qua_ai.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

print(f"Trích DB máy chủ {AI['trich_luc']} · {len(obs)} model AI · {len(du)} model có ≥ 60 miền-ngày")
print("\nTỪNG MODEL (≥ 60 miền-ngày) — #1 trúng vs nền đúng ngày · LÔ2 ≥1/2 · (bóng = số miền-ngày chỉ có dòng chạy bóng)")
for m, x in sorted(du.items(), key=lambda kv: -kv[1]["z"]):
    l2 = f"{x['chenh2']:+5.1f} điểm z {x['z2']:+.2f}" if x["n2"] else "—"
    tag = " ◀ đang dùng" if m in DOI_HIEN_TAI else ""
    print(f"  {m:28} n {x['n']:4} (bóng {x['bong']:4}) {x['tu']}→{x['den']} · #1 {x['bt']:.1%} vs {x['nen']:.1%} {x['chenh']:+5.1f} điểm "
          f"(±{1.96 * x['se_diem']:.1f}) z {x['z']:+.2f} · LÔ2 {l2}{tag}")
print(f"  ⇒ {len(vuot)} / {len(du)} model có |z| > 1,96: {vuot} (nếu không model nào hơn ngẫu nhiên, kỳ vọng ~{0.05 * len(du):.1f})")
print("\nSO CẶP CÙNG NGÀY — model đời mới / mạnh hơn (B) trừ model đang dùng (A), #1 trúng")
for c in cap_kq:
    if "bt_a" not in c:
        print(f"  {c['a']} ↔ {c['b']}: chỉ {c['n']} ngày chung — không so")
        continue
    print(f"  {c['b']:24} − {c['a']:18} · {c['n']:3} miền-ngày {c['tu']}→{c['den']} · B {c['bt_b']:.1%} · A {c['bt_a']:.1%} · nền {c['nen']:.1%} · "
          f"B−A {c['b_tru_a_diem']:+.1f} điểm · z {c['z']:+.2f}")
print("\nclaude-opus-4-6 THEO THÁNG (#1):")
for th, x in thang_c46.items():
    print(f"  {th} n {x['n']:3} · {x['bt']:.1%} vs nền {x['nen']:.1%} · {x['chenh']:+.1f} điểm · z {x['z']:+.2f}")
print("\nĐỘI AI HIỆN TẠI THEO MIỀN (cả đời model):")
for m, xx in mien_doi.items():
    print("  " + m + " · " + " · ".join(f"{mi} n {x['n']} {x['chenh']:+.1f} điểm z {x['z']:+.2f}" for mi, x in xx.items() if x["n"]))
print("\nĐỘ TIN CỦA CHÍNH MODEL — ngày model tự chấm strength CAO có trúng hơn ngày THẤP không (#1, trừ nền):")
for m, x in sorted(tin.items(), key=lambda kv: -kv[1]["z"]):
    print(f"  {m:28} trung vị {x['trung_vi_strength']:.1f} · cao {x['n_cao']} / thấp {x['n_thap']} · cao−thấp {x['cao_tru_thap_diem']:+.1f} điểm · z {x['z']:+.2f}")
print("\nHỢP ĐỒNG ĐẦU RA (phase-first gate) — số lượt có lỗi hợp đồng > 0:")
for m, x in sorted(hd.items(), key=lambda kv: -kv[1]["co_loi_hd"] / kv[1]["n"]):
    print(f"  {m:28} {x['co_loi_hd']:4}/{x['n']:4} = {x['co_loi_hd'] / x['n']:.0%} · gate {x['gate']}")
print("\nAI GỘP THEO THÁNG — chính thức · bóng (#1):")
for th, x in ket["gop_thang"].items():
    s = " · ".join(f"{l} n {v['n']} {100 * (v['bt'] - v['nen']):+.1f} điểm z {v['z']:+.2f}" for l, v in x.items() if v["n"])
    print(f"  {th} {s}")
print("PHAN_TICH_AI=XONG")
