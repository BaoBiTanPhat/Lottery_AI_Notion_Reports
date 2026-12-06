# -*- coding: utf-8 -*-
"""Đo ML/AI theo KỲ PHƯƠNG PHÁP (mốc đổi phương pháp lấy từ dữ liệu + mã, KHÔNG từ kết quả) · p gộp ba miền × ba cửa sổ (minP) ·
«đuổi theo ML đang mạnh» chạy như thật · giải phẫu tiền. CHỈ ĐỌC `du_lieu_ml_ai.json` (trích DB máy chủ, mode=ro).

Mốc kỳ (đọc từ dữ liệu `predictions` — giờ tạo + run_source — và `training_history`; xem PHAN_TICH_ML_GIAI_DOAN.md §3):
  · K0 29/01–28/02  thời kỳ thử: mỗi model 10/5/2 số, chạy bù nhiều ngày sau (đã lọc theo hạn chốt) — chỉ ghi, không kết luận.
  · Học lại: trước 02/08 = bộ học cũ hằng tuần (17/05–12/07 hỏng 7/9 tuần); từ 02/08 = `_retrain_all` (cây 2.400 mẫu) + lstm `guard`.
  · Giờ chạy ML: MT 22/02–01/07 lúc ~16:40 (SAU kết quả MN) → từ 02/07 lúc 04–05h; MB từ 20/02 luôn ~17:30 (SAU kết quả MT);
    MN 04–05h (tháng 3 lẫn vài ngày 10–15h).
  · 02/12 V11222: combo-super thôi chạy lại ML; lstm học lại riêng 02/12.

    uv run --no-project --python 3.11 --with numpy python docs/phien_20261206/ml_giai_doan/do_theo_ky_phuong_phap.py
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
DL = json.load(open(os.path.join(HERE, "du_lieu_ml_ai.json"), encoding="utf-8"))
ML4 = ("lstm", "xgboost", "random-forest", "meta-learning")
UNG_VIEN = ML4 + ("smart-ml",)
GIA = {"MN": 18_000, "MT": 18_000, "MB": 27_000}
GIAI = {"MN": 18, "MT": 18, "MB": 27}
DIEM, TRA = 50, 98_000
R = 4000
rng = np.random.default_rng(61206)

KY = {
    "MN": [("K0 thử", "2026-01-29", "2026-02-28"), ("K1 học cũ", "2026-03-01", "2026-08-01"), ("K2 _retrain_all", "2026-08-02", "2026-12-01"),
           ("K3 V11222", "2026-12-02", "2026-12-31")],
    "MT": [("K0 thử", "2026-01-29", "2026-02-28"), ("K1 sau-MN · học cũ", "2026-03-01", "2026-07-01"), ("K2 sáng · học cũ", "2026-07-02", "2026-08-01"),
           ("K3 sáng · _retrain_all", "2026-08-02", "2026-12-01"), ("K4 V11222", "2026-12-02", "2026-12-31")],
    "MB": [("K0 thử", "2026-01-29", "2026-02-28"), ("K1 sau-MT · học cũ", "2026-03-01", "2026-08-01"), ("K2 sau-MT · _retrain_all", "2026-08-02", "2026-12-01"),
           ("K3 V11222", "2026-12-02", "2026-12-31")],
}


def nhom(m: str) -> str:
    if m in ML4:
        return "ML"
    if m.startswith(("smart-", "combo-", "ensemble-")):
        return "GOP"
    return "AI"


def var_bt(picks, m):
    p = m / 100
    q = m * (m - 1) / 9900 - p * p
    c = Counter(picks)
    s2 = sum(v * v for v in c.values())
    tot = sum(c.values())
    return s2 * p * (1 - p) + (tot * tot - s2) * q


ket = {}
mx_all = {}                 # (miền, W) -> mảng R giá trị z lớn nhất khi không biết gì  (minP)
z_obs_max = {}
for mien in ("MN", "MT", "MB"):
    ngay = [r for r in DL["ket"][mien] if sum(r["nhay"].values()) == GIAI[mien] * r["dai"]]
    nd = len(ngay)
    obs = np.zeros(nd)
    exp_ = np.zeros(nd)
    var_ = np.zeros(nd)
    npk = np.zeros(nd)
    sim = np.zeros((R, nd), dtype=np.float32)
    obs_ai = np.zeros(nd)
    exp_ai = np.zeros(nd)
    var_ai = np.zeros(nd)
    npk_ai = np.zeros(nd)
    tien_ml = np.zeros(nd)
    von_ml = np.zeros(nd)
    tien_tung = defaultdict(lambda: np.full(nd, np.nan))    # model -> tiền ngày nếu đánh #1 của nó
    trung_tung = defaultdict(lambda: np.full(nd, np.nan))   # model -> trúng−nền ngày
    nen = np.zeros(nd)
    for i, r in enumerate(ngay):
        tails = {int(t) for t in r["nhay"]}
        m = len(tails)
        nen[i] = m / 100
        nhay = defaultdict(int, {int(t): c for t, c in r["nhay"].items()})
        pk = [int(r["model"][x]["so"][0]) for x in ML4 if x in r["model"]]
        if pk:
            obs[i] = sum(x in tails for x in pk)
            exp_[i] = len(pk) * m / 100
            var_[i] = var_bt(pk, m)
            npk[i] = len(pk)
            idx = np.argpartition(rng.random((R, 100)), m, axis=1)[:, :m]
            mem = np.zeros((R, 100), dtype=bool)
            np.put_along_axis(mem, idx, True, axis=1)
            sim[:, i] = mem[:, pk].sum(axis=1) - len(pk) * m / 100
            von_ml[i] = len(pk) * DIEM * GIA[mien] * r["dai"]
            tien_ml[i] = sum(nhay[x] for x in pk) * DIEM * TRA - von_ml[i]
        pa = [int(v["so"][0]) for k, v in r["model"].items() if nhom(k) == "AI"]
        if pa:
            obs_ai[i] = sum(x in tails for x in pa)
            exp_ai[i] = len(pa) * m / 100
            var_ai[i] = var_bt(pa, m)
            npk_ai[i] = len(pa)
        for x in UNG_VIEN:
            if x in r["model"]:
                s1 = int(r["model"][x]["so"][0])
                tien_tung[x][i] = nhay[s1] * DIEM * TRA - DIEM * GIA[mien] * r["dai"]
                trung_tung[x][i] = (s1 in tails) - m / 100
    d_list = [r["d"] for r in ngay]

    def tom(mask, o=obs, e=exp_, v=var_, n=npk):
        nn = float(n[mask].sum())
        if not nn:
            return None
        oo, ee, vv = float(o[mask].sum()), float(e[mask].sum()), float(v[mask].sum())
        return {"n": int(nn), "ngay": int((n[mask] > 0).sum()), "ty_le": oo / nn, "nen": ee / nn, "chenh_diem": 100 * (oo - ee) / nn,
                "z": (oo - ee) / math.sqrt(vv) if vv else 0.0}

    ky_kq = []
    for ten, tu, den in KY[mien]:
        mk = np.array([tu <= d <= den for d in d_list])
        if not mk.any():
            continue
        ky_kq.append({"ky": ten, "tu": max(tu, d_list[int(np.argmax(mk))]), "den": min(den, d_list[len(mk) - 1 - int(np.argmax(mk[::-1]))]),
                      "ML": tom(mk), "AI": tom(mk, obs_ai, exp_ai, var_ai, npk_ai),
                      "tien_ML_tr": float(tien_ml[mk].sum() / 1e6), "von_ML_tr": float(von_ml[mk].sum() / 1e6)})
    # hiệu hai kỳ liền nhau (ML): z của hiệu
    hieu = []
    for a, b in zip(ky_kq, ky_kq[1:]):
        if a["ML"] and b["ML"] and not a["ky"].startswith("K0"):
            da, db = a["ML"], b["ML"]
            ma = np.array([a["tu"] <= d <= a["den"] for d in d_list])
            mb_ = np.array([b["tu"] <= d <= b["den"] for d in d_list])
            sa = math.sqrt(var_[ma].sum()) / npk[ma].sum()
            sb = math.sqrt(var_[mb_].sum()) / npk[mb_].sum()
            hieu.append({"tu_ky": a["ky"], "sang_ky": b["ky"], "hieu_diem": db["chenh_diem"] - da["chenh_diem"],
                         "z_hieu": (db["chenh_diem"] - da["chenh_diem"]) / 100 / math.sqrt(sa * sa + sb * sb)})
    # minP: z lớn nhất của cửa sổ W khi không biết gì (cùng thước phan_tich_giai_doan.py)
    co = np.concatenate([[0], np.cumsum(npk > 0)])
    for W in (30, 60, 90):
        ok = (co[W:] - co[:-W]) >= 0.7 * W
        cs = np.concatenate([[0], np.cumsum(obs - exp_)])
        cv = np.concatenate([[0], np.cumsum(var_)])
        wv = cv[W:] - cv[:-W]
        zo = np.where(ok & (wv > 0), (cs[W:] - cs[:-W]) / np.sqrt(np.maximum(wv, 1e-12)), -np.inf)
        sc = np.concatenate([np.zeros((R, 1), dtype=np.float32), np.cumsum(sim, axis=1)], axis=1)
        zs = np.where(ok & (wv > 0), (sc[:, W:] - sc[:, :-W]) / np.sqrt(np.maximum(wv, 1e-12)), -np.inf)
        mx_all[(mien, W)] = zs.max(axis=1)
        z_obs_max[(mien, W)] = float(zo.max())
    # chạy như thật: mỗi thứ Hai chọn model ML (4 gốc + smart-ml) có trúng−nền cao nhất 30 ngày TRƯỚC, đánh #1 của nó 7 ngày tới
    import datetime as _dt
    dd = [_dt.date.fromisoformat(d) for d in d_list]
    chon_log = []
    tien_chon = np.zeros(nd)
    dang_chon = None
    for i, d in enumerate(dd):
        if d.weekday() == 0 or dang_chon is None:
            truoc = [j for j in range(i) if (d - dd[j]).days <= 30]
            if len(truoc) >= 21:
                diem = {x: np.nanmean(trung_tung[x][truoc]) for x in UNG_VIEN if np.sum(~np.isnan(trung_tung[x][truoc])) >= 21}
                if diem:
                    dang_chon = max(diem, key=lambda x: (diem[x], x))
                    chon_log.append((d_list[i], dang_chon, round(100 * diem[dang_chon], 1)))
        if dang_chon and not np.isnan(tien_tung[dang_chon][i]):
            tien_chon[i] = tien_tung[dang_chon][i]
    # dải ngẫu nhiên của chiến thuật một-số-mỗi-ngày (đánh 1 số ngẫu nhiên mọi ngày có chọn)
    co_chon = tien_chon != 0
    sim_tien = np.zeros(R)
    for i, r in enumerate(ngay):
        if not co_chon[i]:
            continue
        K = GIAI[mien] * r["dai"]
        dr = rng.integers(0, 100, size=(R, K))
        sim_tien += (dr == 0).sum(axis=1) * DIEM * TRA - DIEM * GIA[mien] * r["dai"]   # số cố định 00 ≡ số ngẫu nhiên (đều)
    # giải phẫu tiền «chạy như thật» theo kỳ phương pháp
    for x in ky_kq:
        mk = np.array([x["tu"] <= d <= x["den"] for d in d_list])
        x["chay_nhu_that_tr"] = float(tien_chon[mk].sum() / 1e6)
    # giải phẫu tiền ML gộp: theo kỳ · bỏ N ngày lời đậm nhất
    loi_sap = np.sort(tien_ml)[::-1]
    ket[mien] = {
        "ky": ky_kq, "hieu_ky": hieu,
        "chay_nhu_that": {"so_tuan_chon": len(chon_log), "chon_dau": chon_log[:3], "chon_cuoi": chon_log[-3:],
                          "dem_chon": dict(Counter(x[1] for x in chon_log)), "tien_tr": float(tien_chon.sum() / 1e6),
                          "so_ngay_danh": int(co_chon.sum()),
                          "ngau_nhien_tr": {"tb": float(sim_tien.mean() / 1e6), "p025": float(np.quantile(sim_tien, 0.025) / 1e6),
                                            "p975": float(np.quantile(sim_tien, 0.975) / 1e6)},
                          "p_ngau_nhien_bang_hoac_hon": float((sim_tien >= tien_chon.sum()).mean())},
        "giai_phau_tien_ML": {"tong_tr": float(tien_ml.sum() / 1e6), "von_tr": float(von_ml.sum() / 1e6),
                              "bo_5_ngay_loi_nhat_tr": float((tien_ml.sum() - loi_sap[:5].sum()) / 1e6),
                              "bo_10_ngay_loi_nhat_tr": float((tien_ml.sum() - loi_sap[:10].sum()) / 1e6),
                              "ky_vong_ngau_nhien_tr": float(-0.02 * von_ml.sum() / 1e6)},
    }

# minP gộp ba miền × ba cửa sổ
pmat = {}
for k, arr in mx_all.items():
    pmat[k] = float((arr >= z_obs_max[k]).mean())
p_null = []
for r_ in range(R):
    ps = [float((mx_all[k] >= mx_all[k][r_]).mean()) for k in mx_all]
    p_null.append(min(ps))
p_null = np.array(p_null)
minp_obs = min(pmat.values())
ket["minP"] = {"p_tung_o": {f"{k[0]}_W{k[1]}": v for k, v in pmat.items()}, "p_nho_nhat": minp_obs,
               "p_gop_9_o": float((p_null <= minp_obs).mean())}
json.dump(ket, open(os.path.join(HERE, "ket_qua_ky_phuong_phap.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)


def f(x):
    if not x:
        return "—"
    return f"n {x['n']:>4} ({x['ngay']} ngày) · {x['ty_le']:.1%} vs nền {x['nen']:.1%} · {x['chenh_diem']:+.1f} điểm · z {x['z']:+.2f}"


print(f"Trích DB máy chủ {DL['trich_luc']} · R = {R}")
for mien in ("MN", "MT", "MB"):
    k = ket[mien]
    print(f"\n======== {mien}")
    for x in k["ky"]:
        print(f"  {x['ky']:24} {x['tu']} → {x['den']}  ML {f(x['ML'])}  · tiền ML {x['tien_ML_tr']:+.1f} tr / vốn {x['von_ML_tr']:.0f} tr"
              f" · chạy như thật {x['chay_nhu_that_tr']:+.1f} tr")
        print(f"  {'':24} {'':23}  AI {f(x['AI'])}")
    for h in k["hieu_ky"]:
        print(f"  đổi kỳ {h['tu_ky']} → {h['sang_ky']}: ML đổi {h['hieu_diem']:+.1f} điểm · z hiệu {h['z_hieu']:+.2f}")
    c = k["chay_nhu_that"]
    print(f"  CHẠY NHƯ THẬT «mỗi thứ Hai theo ML mạnh nhất 30 ngày trước»: {c['so_tuan_chon']} tuần · {c['so_ngay_danh']} ngày đánh · "
          f"tiền {c['tien_tr']:+.1f} tr · ngẫu nhiên TB {c['ngau_nhien_tr']['tb']:+.1f} [{c['ngau_nhien_tr']['p025']:+.1f}; {c['ngau_nhien_tr']['p975']:+.1f}] · "
          f"P(ngẫu nhiên ≥) {c['p_ngau_nhien_bang_hoac_hon']:.2f} · chọn {c['dem_chon']}")
    g = k["giai_phau_tien_ML"]
    print(f"  TIỀN ML 4 model (#1 mỗi model) cả chuỗi: {g['tong_tr']:+.1f} tr / vốn {g['von_tr']:.0f} tr (kỳ vọng ngẫu nhiên {g['ky_vong_ngau_nhien_tr']:+.1f}) · "
          f"bỏ 5 ngày lời nhất {g['bo_5_ngay_loi_nhat_tr']:+.1f} · bỏ 10 ngày {g['bo_10_ngay_loi_nhat_tr']:+.1f}")
print(f"\nminP ba miền × cửa sổ 30/60/90 (ML gộp): p từng ô {ket['minP']['p_tung_o']}")
print(f"  ô nhỏ nhất p = {ket['minP']['p_nho_nhat']:.3f} ⇒ p gộp 9 ô = {ket['minP']['p_gop_9_o']:.3f}")
print("DO_THEO_KY=XONG")
