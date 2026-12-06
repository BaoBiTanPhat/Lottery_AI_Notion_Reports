# -*- coding: utf-8 -*-
"""AI CHÍNH THỨC theo từng ĐỜI PROMPT (mốc đời lấy từ dòng thời gian prompt dựng ở phiên này — docs/phien_20261206/ml_giai_doan/
DONG_THOI_GIAN_PROMPT.md, đối chiếu docs/tong_ket_20261129/prompt/prompt.md + trace) — số #1 trúng so với nền đúng ngày; gộp mọi model AI chính
thức trong ngày (phương sai đúng theo bội số trùng). CHỈ ĐỌC du_lieu_ai_day_du.json + du_lieu_ml_ai.json (trích DB máy chủ, mode=ro).
Đời prompt trùng với đổi đội model ⇒ chênh giữa các đời KHÔNG tách được prompt với model (ghi rõ ở báo cáo).

    uv run --no-project --python 3.11 --with matplotlib --with numpy python docs/phien_20261206/ml_giai_doan/do_ai_theo_doi_prompt.py
"""
import json
import math
import os
import sys
from collections import Counter, defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
AI = json.load(open(os.path.join(HERE, "du_lieu_ai_day_du.json"), encoding="utf-8"))
KQ = json.load(open(os.path.join(HERE, "du_lieu_ml_ai.json"), encoding="utf-8"))
GIAI = {"MN": 18, "MT": 18, "MB": 27}
DOI = [  # (mã, tên ngắn, từ ngày đích, tới ngày đích)
    ("P0", "E0–E1 · thống kê Python, gợi ý số, 2–3 số", "2026-01-29", "2026-03-15"),
    ("P1", "E2 · V6.x 3 số, HOT/COLD, Deep Focus, few-shot", "2026-03-16", "2026-03-22"),
    ("P2", "E3–E4 · gói ngữ cảnh + bảng xếp hạng model", "2026-03-23", "2026-03-30"),
    ("P3", "E5 · PB-16.4 «BT North Star», khối SHADOW", "2026-03-31", "2026-04-15"),
    ("P4", "E6 · PB-17.0 ép 3 lớp 12W/16W/4W", "2026-04-16", "2026-04-20"),
    ("P5", "E7 · PB-18.0 chống bẫy + hợp đồng số chính", "2026-04-21", "2026-05-08"),
    ("P6", "E8 · SP-4.1 + PB-18.0 (tối đa 2 số)", "2026-05-09", "2026-07-17"),
    ("P7", "E9 · PB-18.1 RULES-FIRST (ép chọn từ luật)", "2026-07-18", "2026-08-06"),
    ("P8", "E10–E13 · bỏ gan/nóng/lạnh, luật thành «bằng chứng»", "2026-08-07", "2026-08-23"),
    ("P9", "E14 · PB-20.1 / CTX-18.6 (~48–57 nghìn ký tự)", "2026-08-24", "2026-12-01"),
    ("P10", "E15 · PB-20.2 (V11222 gỡ Knowledge Base)", "2026-12-02", "2026-12-03"),
    ("P11", "E16 · PB-22.0 thuần ngữ cảnh (~15 nghìn ký tự)", "2026-12-04", "2026-12-31"),
]

ket_ngay = {}
for mien in ("MN", "MT", "MB"):
    for r in KQ["ket"][mien]:
        if sum(r["nhay"].values()) == GIAI[mien] * r["dai"]:
            ket_ngay[(mien, r["d"])] = {int(t) for t in r["nhay"]}


def var_bt(picks, m):
    p = m / 100
    q = m * (m - 1) / 9900 - p * p
    c = Counter(picks)
    s2 = sum(v * v for v in c.values())
    tot = sum(c.values())
    return s2 * p * (1 - p) + (tot * tot - s2) * q


def ky(d):
    for ma, ten, tu, den in DOI:
        if tu <= d <= den:
            return ma
    return None


agg = defaultdict(lambda: [0.0, 0.0, 0.0, 0, set(), set()])     # (đời, miền|ALL) -> trúng, kỳ vọng, phương sai, n, model, ngày
for mien, days in AI["ai"].items():
    for d, ms in days.items():
        if (mien, d) not in ket_ngay:
            continue
        k = ky(d)
        if not k:
            continue
        tails = ket_ngay[(mien, d)]
        m = len(tails)
        picks, names = [], []
        for key, v in ms.items():
            name, loai = key.split("|")
            if loai != "chinh_thuc":
                continue
            picks.append(int(v["so"][0]))
            names.append(name)
        if not picks:
            continue
        for g in (mien, "ALL"):
            a = agg[(k, g)]
            a[0] += sum(x in tails for x in picks)
            a[1] += len(picks) * m / 100
            a[2] += var_bt(picks, m)
            a[3] += len(picks)
            a[4].update(names)
            a[5].add((mien, d))

ket = []
print(f"Trích DB máy chủ {AI['trich_luc']} · AI CHÍNH THỨC · số #1 trúng so với nền đúng ngày (gộp mọi model AI chính thức trong ngày)")
for ma, ten, tu, den in DOI:
    row = {"doi": ma, "ten": ten, "tu": tu, "den": den}
    for g in ("ALL", "MN", "MT", "MB"):
        a = agg.get((ma, g))
        if not a or not a[3]:
            continue
        row[g] = {"n": a[3], "mien_ngay": len(a[5]), "so_model": len(a[4]), "ty_le": a[0] / a[3], "nen": a[1] / a[3],
                  "chenh_diem": 100 * (a[0] - a[1]) / a[3], "z": (a[0] - a[1]) / math.sqrt(a[2]) if a[2] else 0.0,
                  "ci95_diem": 100 * 1.96 * math.sqrt(a[2]) / a[3], "model": sorted(a[4])}
    ket.append(row)
    x = row.get("ALL")
    if x:
        mien_txt = " · ".join(f"{g} {row[g]['chenh_diem']:+.1f}" for g in ("MN", "MT", "MB") if g in row)
        print(f"  {ma:3} {ten:52} {tu[5:]}→{den[5:] if den < '2026-12-07' else 'nay'} · {x['mien_ngay']:3} miền-ngày · {x['so_model']:2} model · "
              f"n {x['n']:5} · {x['ty_le']:.1%} vs {x['nen']:.1%} · {x['chenh_diem']:+5.1f} (±{x['ci95_diem']:.1f}) · z {x['z']:+.2f} · {mien_txt}")
zs = [r["ALL"]["z"] for r in ket if "ALL" in r]
from statistics import NormalDist  # noqa: E402
nguong = NormalDist().inv_cdf(1 - 0.05 / (2 * len(zs)))
print(f"  ⇒ |z| lớn nhất {max(abs(z) for z in zs):.2f} trên {len(zs)} đời (ngưỡng Bonferroni 5% hai phía cho {len(zs)} phép = {nguong:.2f})")
json.dump(ket, open(os.path.join(HERE, "ket_qua_ai_theo_doi_prompt.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

# ---- Hình 4
C_AI, TXT, TXT2, GRID = "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": GRID, "xtick.color": TXT2, "ytick.color": TXT2})
rows = [r for r in ket if "ALL" in r]
fig, ax = plt.subplots(figsize=(12.5, 6.8), dpi=150, facecolor="white")
for i, r in enumerate(rows[::-1]):
    x = r["ALL"]
    ax.plot([x["chenh_diem"] - x["ci95_diem"], x["chenh_diem"] + x["ci95_diem"]], [i, i], color=C_AI, lw=1.8, solid_capstyle="round")
    ax.plot([x["chenh_diem"]], [i], "o", ms=7, color=C_AI, mec="white", mew=1.3, zorder=3)
    ax.text(1.01, i, f"{x['chenh_diem']:+.1f} · {x['mien_ngay']} miền-ngày · {x['so_model']} model".replace(".", ","), va="center", ha="left",
            fontsize=8.8, color=TXT2, transform=ax.get_yaxis_transform(), clip_on=False)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([f"{r['tu'][8:]}/{r['tu'][5:7]}  {r['ten']}" for r in rows[::-1]], fontsize=9.2)
ax.axvline(0, color="#b5b5b5", lw=1.0)
ax.set_xlim(-45, 30)
ax.grid(axis="x", color=GRID, lw=0.6)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.set_xlabel("điểm % số #1 của AI chính thức trúng HƠN nền ngẫu nhiên đúng ngày (thanh = khoảng 95%)")
fig.suptitle("AI chính thức theo từng đời PROMPT (02 → 12/2026): không đời nào trúng khác chọn số ngẫu nhiên\n"
             "đời mới nhất (thuần ngữ cảnh, từ 04/12) mới có 9 miền-ngày — chưa được phép kết luận", x=0.01, ha="left", fontsize=12,
             fontweight="bold", color=TXT)
fig.tight_layout(rect=(0, 0, 0.80, 0.93))
fig.savefig(os.path.join(HERE, "h4_ai_theo_doi_prompt.png"), facecolor="white")
print("DO_AI_THEO_DOI_PROMPT=XONG")
