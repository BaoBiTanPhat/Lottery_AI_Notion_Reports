# -*- coding: utf-8 -*-
"""Ba biểu đồ cho bài đo ML/AI theo giai đoạn (đọc các tệp ket_qua_*.json cùng thư mục).

    uv run --no-project --python 3.11 --with matplotlib --with numpy python docs/phien_20261206/ml_giai_doan/bieu_do.py
"""
import json
import os
from datetime import date

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(HERE, "ket_qua_giai_doan.json"), encoding="utf-8"))
A = json.load(open(os.path.join(HERE, "ket_qua_ai.json"), encoding="utf-8"))
C_ML, C_AI = "#257de0", "#f47230"          # categorical slot 1 · 2 (đã qua validator ở th10_bieu_do.py; cam < 3:1 ⇒ nhãn trực tiếp)
TXT, TXT2, GRID, BAND, EXP = "#191919", "#666666", "#e6e6e6", "#ececec", "#8a8a8a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": GRID, "axes.labelcolor": TXT2,
                     "xtick.color": TXT2, "ytick.color": TXT2, "text.color": TXT})
TEN = {"MN": "Miền Nam", "MT": "Miền Trung", "MB": "Miền Bắc"}
MOC = [("2026-07-02", "MT đổi giờ chạy ML \n(16:40 → 5:00) ", ("MT",), "right"),
       ("2026-08-02", " đổi bộ học lại ML\n (_retrain_all)", ("MN", "MT", "MB"), "left"),
       ("2026-12-02", "V11222 ", ("MN", "MT", "MB"), "right")]


def vn(x, k=1):
    return f"{x:+.{k}f}".replace(".", ",")


def d(s):
    return date.fromisoformat(s)


# ---------- Hình 1: chênh tỉ lệ trúng #1 so với nền, lăn 60 ngày
fig, axs = plt.subplots(3, 1, figsize=(13.5, 10.5), dpi=150, sharex=True, facecolor="white")
for ax, mien in zip(axs, ("MN", "MT", "MB")):
    c = G["mien"][mien]["chuoi"]
    x = [d(s) for s in c["ML"]["d"]]
    band = c["ML"]["dai95_diem"]
    ax.fill_between(x, [-b for b in band], band, color=BAND, lw=0, zorder=1)
    ax.axhline(0, color="#b5b5b5", lw=0.8, zorder=1)
    xa = [d(s) for s in c["AI"]["d"]]
    ax.plot(xa, c["AI"]["chenh_diem"], color=C_AI, lw=1.6, zorder=3, solid_capstyle="round")
    ax.plot(x, c["ML"]["chenh_diem"], color=C_ML, lw=2.0, zorder=4, solid_capstyle="round")
    w = G["mien"][mien]["cua_so"]["ML_W60"]
    ax.axvspan(d(w["tu"]), d(w["den"]), color=C_ML, alpha=0.07, lw=0, zorder=0)
    ax.text(0.005, 0.985, f"vùng xanh nhạt = 60 ngày ML mạnh nhất {w['tu'][8:]}/{w['tu'][5:7]}–{w['den'][8:]}/{w['den'][5:7]}: "
            f"{vn(w['trong']['chenh_diem'])} điểm · chọn số ngẫu nhiên vẫn gặp cửa sổ đẹp bằng/hơn {w['p_toan_chuoi']:.0%} số lần",
            transform=ax.transAxes, fontsize=9.2, color=TXT2, va="top")
    for s, nhan, ms, can in MOC:
        if mien in ms:
            ax.axvline(d(s), color="#9a9a9a", lw=0.9, ls=(0, (3, 3)), zorder=2)
            ax.text(d(s), -15.5, nhan, fontsize=8.4, color=TXT2, va="bottom", ha=can)
    ax.set_ylim(-16, 16)
    ax.set_yticks([-15, -10, -5, 0, 5, 10, 15])
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:+.0f}" if v else "0"))
    ax.grid(axis="y", color=GRID, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title(TEN[mien], loc="left", fontsize=12, fontweight="bold", color=TXT)
    ax.annotate("ML (4 model)", (x[-1], c["ML"]["chenh_diem"][-1]), xytext=(6, 0), textcoords="offset points", color=C_ML,
                fontsize=9.5, fontweight="bold", va="center", annotation_clip=False)
    ax.annotate("AI", (xa[-1], c["AI"]["chenh_diem"][-1]), xytext=(6, 0), textcoords="offset points", color="#b4501c",
                fontsize=9.5, fontweight="bold", va="center", annotation_clip=False)
axs[1].set_ylabel("điểm % trúng HƠN nền ngẫu nhiên (lăn 60 ngày)")
axs[2].xaxis.set_major_formatter(mdates.DateFormatter("%m/%Y"))
fig.suptitle("Số #1 của model trúng HƠN hay KÉM chọn số ngẫu nhiên — lăn 60 ngày, nền đúng từng ngày\n"
             "vùng xám = dao động 95% của ML khi model không biết gì · trên 0 = hơn ngẫu nhiên",
             x=0.01, ha="left", fontsize=12.5, fontweight="bold", color=TXT)
fig.tight_layout(rect=(0, 0, 0.95, 0.955))
fig.savefig(os.path.join(HERE, "h1_ml_ai_lan_60_ngay.png"), facecolor="white")
plt.close(fig)

# ---------- Hình 2: tiền cộng dồn nếu đánh #1 của 4 ML
fig, axs = plt.subplots(1, 3, figsize=(15, 5.2), dpi=150, facecolor="white")
for ax, mien in zip(axs, ("MN", "MT", "MB")):
    c = G["mien"][mien]["chuoi"]["ML"]
    x = [d(s) for s in c["tien_d"]]
    ax.fill_between(x, c["tien_p025_tr"], c["tien_p975_tr"], color=BAND, lw=0, zorder=1)
    ax.plot(x, c["tien_ky_vong_tr"], color=EXP, lw=1.0, ls=(0, (4, 3)), zorder=2)
    ax.plot(x, c["tien_tr"], color=C_ML, lw=2.0, zorder=3)
    ax.axhline(0, color="#b5b5b5", lw=0.8, zorder=1)
    ax.plot([x[-1]], [c["tien_tr"][-1]], "o", ms=5, color=C_ML, mec="white", mew=1.5, zorder=4)
    ax.annotate(f"thật {c['tien_tr'][-1]:+.0f} tr", (x[-1], c["tien_tr"][-1]), xytext=(-8, -16), textcoords="offset points", ha="right",
                color=TXT, fontsize=10, fontweight="bold", bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9), zorder=6)
    ax.annotate(f"kỳ vọng ngẫu nhiên {c['tien_ky_vong_tr'][-1]:+.0f} tr", (x[-1], c["tien_ky_vong_tr"][-1]), xytext=(-6, 8),
                textcoords="offset points", ha="right", color=TXT2, fontsize=8.8,
                bbox=dict(boxstyle="round,pad=0.15", fc=BAND, ec="none", alpha=0.9), zorder=5)
    ax.set_title(TEN[mien], loc="left", fontsize=12, fontweight="bold")
    ax.grid(axis="y", color=GRID, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(3, 5, 7, 9, 11)))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%y"))
axs[0].set_ylabel("triệu đồng (cộng dồn)")
fig.suptitle("Tiền nếu mỗi ngày đánh số #1 của cả 4 model ML (50 điểm/số, mọi đài) — vùng xám: 95% kết quả của chọn số ngẫu nhiên",
             x=0.01, ha="left", fontsize=12.5, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(os.path.join(HERE, "h2_tien_ml_cong_don.png"), facecolor="white")
plt.close(fig)

# ---------- Hình 3: từng model AI — chênh so với nền và khoảng 95%
DOI = {"claude-opus-4-6", "gemini-2.5-flash", "gpt-oss-120b"}
MOI = {"claude-opus-5-fast", "gpt-5.6-sol-pro", "gemini-3.6-flash", "gemini-3.5-flash", "gemini-3.1-pro", "gpt-5.5", "qwen3.7-max", "grok-4.3",
       "glm-5.2", "deepseek-v4-pro-real"}
rows = sorted([(m, x) for m, x in A["bang"].items() if x["n"] >= 60], key=lambda kv: kv[1]["chenh"])
fig, ax = plt.subplots(figsize=(12.5, 9.6), dpi=150, facecolor="white")
nhan_y = []
for i, (m, x) in enumerate(rows):
    col = C_AI if m in DOI else (C_ML if m in MOI else "#9a9a9a")
    ci = 1.96 * x["se_diem"]
    ax.plot([x["chenh"] - ci, x["chenh"] + ci], [i, i], color=col, lw=1.6, solid_capstyle="round", zorder=2)
    ax.plot([x["chenh"]], [i], "o", ms=6.5, color=col, mec="white", mew=1.3, zorder=3)
    nhan_y.append(m + ("  ◀ đang dùng" if m in DOI else ("  (đời mới, chạy bóng)" if m in MOI else "")))
    ax.text(19.6, i, f"{vn(x['chenh'])} · n {x['n']}", va="center", ha="right", fontsize=8.8, color=TXT2)
ax.axvline(0, color="#b5b5b5", lw=1.0, zorder=1)
ax.set_xlim(-18, 20)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels(nhan_y, fontsize=9.3)
for lb, (m, _) in zip(ax.get_yticklabels(), rows):
    lb.set_color(TXT if m in DOI or m in MOI else TXT2)
    if m in DOI:
        lb.set_fontweight("bold")
ax.tick_params(axis="y", length=0)
ax.set_xlabel("điểm % số #1 trúng HƠN nền ngẫu nhiên đúng ngày (thanh = khoảng 95%)")
ax.grid(axis="x", color=GRID, lw=0.6)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.set_title("30 model AI từng chạy (≥ 60 miền-ngày, 02 → 12/2026): đời mới/mạnh hơn KHÔNG trúng hơn\n"
             "29/30 thanh cắt số 0 · 1 thanh lệch phía KÉM — đúng cỡ may rủi (kỳ vọng ~1,5 thanh)",
             loc="left", fontsize=12, fontweight="bold")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "h3_tung_model_ai.png"), facecolor="white")
plt.close(fig)
print("BIEU_DO=XONG")
