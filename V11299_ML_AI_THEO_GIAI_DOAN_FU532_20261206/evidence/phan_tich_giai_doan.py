# -*- coding: utf-8 -*-
"""Đo ML / AI từng miền THEO THỜI GIAN — giai đoạn nào «mạnh», mạnh thật hay may, và hiện tại ra sao. CHỈ ĐỌC tệp trích
`du_lieu_ml_ai.json` (trích thẳng từ DB máy chủ bằng trich_du_lieu.py, mode=ro — mốc trích ghi trong tệp).

Owner 06/12/2026 ~21:40: «… em thử kiểm thử giai đoạn nào ML của MB mạnh , và so sánh gia đoạn đó với giai đoạn hiện tại có khác gì về
phương pháp không em? đồng thời cũng thử so sánh cho cả MN và MT luôn nha em.»

Thước (giữ đúng `_v11206_mn_dao_sau.py` / `_v11212_tong_ket.py`):
  · BT  = số #1 của model về (đuôi 2 số, mọi đài, mọi giải). Nền ĐÚNG NGÀY (RM-18): m = số đuôi khác nhau ⇒ P = m/100.
  · LÔ2 = ≥1 trong 2 số đầu về. Nền ngày: 1 − C(100−m,2)/C(100,2) (hai số trùng nhau ⇒ m/100).
  · Gộp nhiều model cùng ngày KHÔNG độc lập (hay chọn trùng số): phương sai tính ĐÚNG theo bội số trùng cho BT (tập đuôi = tập m
    số ngẫu nhiên, lấy không hoàn lại) — không mượn hằng số VIF của thước khác (RM-21). LÔ2 gộp: phương sai mô phỏng.
  · «Giai đoạn mạnh nhất» = cửa sổ W ngày có z cao nhất. Chọn cửa sổ SAU khi thấy dữ liệu luôn tìm được một cửa sổ đẹp ⇒ so với phân bố
    «z cao nhất» khi model KHÔNG biết gì (mô phỏng R lần: giữ nguyên số model chọn, kết quả xổ thay bằng tập m đuôi ngẫu nhiên) — đây là
    p TOÀN CHUỖI (PRJ-SELECTION-WINDOW-001 mục 3 · RM-18). Kèm W ngày NGAY SAU cửa sổ (ngoài cửa sổ chọn).
  · Tiền (thước `_v11206`): mỗi số #1 đánh 50 điểm mọi đài · MN/MT 18.000đ · MB 27.000đ mỗi điểm; mỗi nháy trả 50 × 98.000đ. Dải ngẫu
    nhiên: mô phỏng đủ giải (MN/MT 18 giải/đài · MB 27 giải) R lần.

    uv run --no-project --python 3.11 --with matplotlib --with numpy python docs/phien_20261206/ml_giai_doan/phan_tich_giai_doan.py
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter, defaultdict
from datetime import date as Date

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
DL = json.load(open(os.path.join(HERE, "du_lieu_ml_ai.json"), encoding="utf-8"))
ML4 = ("lstm", "xgboost", "random-forest", "meta-learning")
GIA = {"MN": 18_000, "MT": 18_000, "MB": 27_000}
GIAI = {"MN": 18, "MT": 18, "MB": 27}
DIEM, TRA = 50, 98_000
R = 4000
CUA_SO = (30, 60, 90)
rng = np.random.default_rng(20261206)
C2 = math.comb(100, 2)


def nhom(m: str) -> str:
    if m in ML4:
        return "ML"
    if m.startswith(("smart-", "combo-", "ensemble-")):
        return "GOP"
    return "AI"


def var_bt(picks: list[int], m: int) -> float:
    """Phương sai ĐÚNG của Σ trúng khi tập đuôi là m số ngẫu nhiên (không hoàn lại) — tính cả số chọn trùng."""
    p = m / 100
    q = m * (m - 1) / 9900 - p * p
    c = Counter(picks)
    s2 = sum(v * v for v in c.values())
    tot = sum(c.values())
    return s2 * p * (1 - p) + (tot * tot - s2) * q


def b2(a: int, b: int, m: int) -> float:
    return m / 100 if a == b else 1 - math.comb(100 - m, 2) / C2


ket: dict = {"trich_luc": DL["trich_luc"], "R": R, "mien": {}}
for mien in ("MN", "MT", "MB"):
    ngay = []
    thieu = []
    for r in DL["ket"][mien]:
        K = sum(r["nhay"].values())
        if K != GIAI[mien] * r["dai"]:
            thieu.append((r["d"], K, r["dai"]))
            continue
        ngay.append(r)
    nd = len(ngay)
    # ---- chuỗi theo ngày cho từng nhóm
    NH = ("ML", "AI", "GOP_smart-ml", "GOP_combo-super") + tuple("M_" + x for x in ML4)
    obs_bt = {g: np.zeros(nd) for g in NH}
    exp_bt = {g: np.zeros(nd) for g in NH}
    var_bt_ = {g: np.zeros(nd) for g in NH}
    npk = {g: np.zeros(nd) for g in NH}
    obs_l2 = {g: np.zeros(nd) for g in ("ML", "AI")}
    exp_l2 = {g: np.zeros(nd) for g in ("ML", "AI")}
    nl2 = {g: np.zeros(nd) for g in ("ML", "AI")}
    sim_bt = {g: np.zeros((R, nd), dtype=np.float32) for g in ("ML", "AI")}
    sim_l2 = {g: np.zeros((R, nd), dtype=np.float32) for g in ("ML", "AI")}
    tien = {g: np.zeros(nd) for g in ("ML", "AI")}
    tien_sim = {g: np.zeros((R, nd), dtype=np.float32) for g in ("ML", "AI")}
    dong_y = []          # chẩn đoán: 4 ML cùng #1? · #1 lặp lại hôm trước?
    truoc = {}
    for i, r in enumerate(ngay):
        tails = {int(t) for t in r["nhay"]}
        m = len(tails)
        nhay = np.zeros(100)
        for t, c in r["nhay"].items():
            nhay[int(t)] = c
        nhom_pick: dict[str, list[int]] = defaultdict(list)
        nhom_pair: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for mo, v in r["model"].items():
            s = [int(x) for x in v["so"]]
            g = nhom(mo)
            if g in ("ML", "AI"):
                nhom_pick[g].append(s[0])
                if len(s) >= 2:
                    nhom_pair[g].append((s[0], s[1]))
            if mo in ML4:
                nhom_pick["M_" + mo].append(s[0])
            if mo in ("smart-ml", "combo-super"):
                nhom_pick["GOP_" + mo].append(s[0])
        for g in NH:
            pk = nhom_pick.get(g, [])
            if not pk:
                continue
            obs_bt[g][i] = sum(x in tails for x in pk)
            exp_bt[g][i] = len(pk) * m / 100
            var_bt_[g][i] = var_bt(pk, m)
            npk[g][i] = len(pk)
        for g in ("ML", "AI"):
            for a, b in nhom_pair.get(g, []):
                obs_l2[g][i] += (a in tails) or (b in tails)
                exp_l2[g][i] += b2(a, b, m)
                nl2[g][i] += 1
        # mô phỏng có điều kiện m (hit) — tập m đuôi ngẫu nhiên
        idx = np.argpartition(rng.random((R, 100)), m, axis=1)[:, :m]
        mem = np.zeros((R, 100), dtype=bool)
        np.put_along_axis(mem, idx, True, axis=1)
        # mô phỏng đủ giải (tiền)
        K = GIAI[mien] * r["dai"]
        dr = rng.integers(0, 100, size=(R, K))
        cnt = np.bincount((dr + 100 * np.arange(R)[:, None]).ravel(), minlength=100 * R).reshape(R, 100)
        for g in ("ML", "AI"):
            pk = nhom_pick.get(g, [])
            if pk:
                sim_bt[g][:, i] = mem[:, pk].sum(axis=1) - len(pk) * m / 100
                von = len(pk) * DIEM * GIA[mien] * r["dai"]
                tien[g][i] = sum(nhay[x] for x in pk) * DIEM * TRA - von
                tien_sim[g][:, i] = cnt[:, pk].sum(axis=1) * DIEM * TRA - von
            pr = nhom_pair.get(g, [])
            if pr:
                a = np.array([p[0] for p in pr])
                b = np.array([p[1] for p in pr])
                sim_l2[g][:, i] = (mem[:, a] | mem[:, b]).sum(axis=1) - exp_l2[g][i]
        mlp = [r["model"][x]["so"][0] for x in ML4 if x in r["model"]]
        dong_y.append({"d": r["d"], "n_ml": len(mlp), "cung_1": len(set(mlp)) == 1 and len(mlp) == 4,
                       "so_khac": len(set(mlp)), "lap": sum(1 for x in ML4 if x in r["model"] and truoc.get(x) == r["model"][x]["so"][0])})
        truoc = {x: r["model"][x]["so"][0] for x in ML4 if x in r["model"]}

    d_list = [r["d"] for r in ngay]
    thang = [d[:7] for d in d_list]

    def tom(g: str, mask: np.ndarray) -> dict:
        n = float(npk[g][mask].sum())
        if n == 0:
            return {"n": 0}
        o_, e_, v_ = float(obs_bt[g][mask].sum()), float(exp_bt[g][mask].sum()), float(var_bt_[g][mask].sum())
        return {"n": int(n), "ngay": int((npk[g][mask] > 0).sum()), "trung": int(o_), "ty_le": o_ / n, "nen": e_ / n,
                "chenh_diem": 100 * (o_ - e_) / n, "z": (o_ - e_) / math.sqrt(v_) if v_ > 0 else 0.0}

    def tom_l2(g: str, mask: np.ndarray) -> dict:
        n = float(nl2[g][mask].sum())
        if n == 0:
            return {"n": 0}
        o_, e_ = float(obs_l2[g][mask].sum()), float(exp_l2[g][mask].sum())
        v_ = float(sim_l2[g][:, mask].sum(axis=1).var())
        return {"n": int(n), "trung": int(o_), "ty_le": o_ / n, "nen": e_ / n, "chenh_diem": 100 * (o_ - e_) / n,
                "z": (o_ - e_) / math.sqrt(v_) if v_ > 0 else 0.0}

    theo_thang = {}
    for th in sorted(set(thang)):
        mk = np.array([t == th for t in thang])
        theo_thang[th] = {g: tom(g, mk) for g in NH}
        theo_thang[th]["L2_ML"] = tom_l2("ML", mk)
        theo_thang[th]["L2_AI"] = tom_l2("AI", mk)
        theo_thang[th]["tien_ML_tr"] = float(tien["ML"][mk].sum() / 1e6)
        theo_thang[th]["tien_AI_tr"] = float(tien["AI"][mk].sum() / 1e6)

    # ---- cửa sổ mạnh nhất + p toàn chuỗi
    cua_so = {}
    for g in ("ML", "AI"):
        for W in CUA_SO:
            if nd < 2 * W:
                continue
            ex = obs_bt[g] - exp_bt[g]
            cs = np.concatenate([[0], np.cumsum(ex)])
            cv = np.concatenate([[0], np.cumsum(var_bt_[g])])
            cn = np.concatenate([[0], np.cumsum(npk[g])])
            win_ex = cs[W:] - cs[:-W]
            win_v = cv[W:] - cv[:-W]
            co = np.concatenate([[0], np.cumsum(npk[g] > 0)])
            ok = (co[W:] - co[:-W]) >= 0.7 * W          # ≥ 70% số ngày trong cửa sổ có số của nhóm
            z_obs = np.where(ok & (win_v > 0), win_ex / np.sqrt(np.maximum(win_v, 1e-12)), -np.inf)
            j = int(np.argmax(z_obs))
            jmin = int(np.argmin(np.where(np.isfinite(z_obs), z_obs, np.inf)))
            sc = np.concatenate([np.zeros((R, 1), dtype=np.float32), np.cumsum(sim_bt[g], axis=1)], axis=1)
            sw = sc[:, W:] - sc[:, :-W]
            zs = np.where(ok & (win_v > 0), sw / np.sqrt(np.maximum(win_v, 1e-12)), -np.inf)
            mx = zs.max(axis=1)
            mn_ = np.where(np.isfinite(zs), zs, np.inf).min(axis=1)
            sau = slice(j + W, min(nd, j + 2 * W))
            msau = np.zeros(nd, dtype=bool)
            msau[sau] = True
            mtrong = np.zeros(nd, dtype=bool)
            mtrong[j:j + W] = True
            cua_so[f"{g}_W{W}"] = {
                "tu": d_list[j], "den": d_list[j + W - 1], "z": float(z_obs[j]), "trong": tom(g, mtrong),
                "p_toan_chuoi": float((mx >= z_obs[j]).mean()), "z_max_ngau_nhien_95": float(np.quantile(mx, 0.95)),
                "sau_cua_so": {"tu": d_list[sau.start] if sau.start < nd else None,
                               "den": d_list[sau.stop - 1] if sau.stop - 1 < nd and sau.stop > sau.start else None, **tom(g, msau)},
                "ngoai_cua_so": tom(g, ~mtrong),
                "yeu_nhat": {"tu": d_list[jmin], "den": d_list[jmin + W - 1], "z": float(z_obs[jmin]),
                             "p_toan_chuoi": float((mn_ <= z_obs[jmin]).mean())},
            }
    # ---- hiện tại: 30 · 60 ngày cuối
    hien_tai = {}
    for W in (2, 30, 60):
        mk = np.zeros(nd, dtype=bool)
        mk[-W:] = True
        hien_tai[f"cuoi_{W}"] = {"tu": d_list[-W], "den": d_list[-1], **{g: tom(g, mk) for g in NH},
                                  "L2_ML": tom_l2("ML", mk), "L2_AI": tom_l2("AI", mk)}
    # ---- chuỗi cho biểu đồ (lăn 60 ngày)
    W = 60
    chuoi = {}
    for g in ("ML", "AI"):
        ex = obs_bt[g] - exp_bt[g]
        cs = np.concatenate([[0], np.cumsum(ex)])
        cv = np.concatenate([[0], np.cumsum(var_bt_[g])])
        cn = np.concatenate([[0], np.cumsum(npk[g])])
        we, wv, wn = cs[W:] - cs[:-W], cv[W:] - cv[:-W], cn[W:] - cn[:-W]
        chuoi[g] = {"d": d_list[W - 1:], "chenh_diem": [float(100 * a / b) if b else None for a, b in zip(we, wn)],
                    "dai95_diem": [float(100 * 1.96 * math.sqrt(v) / b) if b else None for v, b in zip(wv, wn)]}
        tc = np.cumsum(tien[g]) / 1e6
        ts = np.cumsum(tien_sim[g], axis=1) / 1e6
        chuoi[g]["tien_d"] = d_list
        chuoi[g]["tien_tr"] = tc.tolist()
        chuoi[g]["tien_ky_vong_tr"] = ts.mean(axis=0).tolist()
        chuoi[g]["tien_p025_tr"] = np.quantile(ts, 0.025, axis=0).tolist()
        chuoi[g]["tien_p975_tr"] = np.quantile(ts, 0.975, axis=0).tolist()
    dy_thang = defaultdict(lambda: [0, 0, 0, 0])
    for x in dong_y:
        if x["n_ml"] == 4:
            t = dy_thang[x["d"][:7]]
            t[0] += 1
            t[1] += x["cung_1"]
            t[2] += x["so_khac"]
            t[3] += x["lap"]
    ket["mien"][mien] = {
        "so_ngay": nd, "ngay_bo_thieu_giai": thieu, "theo_thang": theo_thang, "cua_so": cua_so, "hien_tai": hien_tai, "chuoi": chuoi,
        "dong_thuan_ML_theo_thang": {k: {"ngay_du_4": v[0], "ca_4_cung_so1": v[1], "so_khac_tb": v[2] / v[0], "so1_lap_hom_truoc_tb": v[3] / v[0]}
                                     for k, v in sorted(dy_thang.items())},
    }

json.dump(ket, open(os.path.join(HERE, "ket_qua_giai_doan.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)


def f(x: dict) -> str:
    if not x or not x.get("n"):
        return "—"
    return f"n {x['n']:>4} · {x['ty_le']:.1%} vs nền {x['nen']:.1%} · {x['chenh_diem']:+.1f} điểm · z {x['z']:+.2f}"


print(f"Trích từ DB máy chủ lúc {DL['trich_luc']} · mô phỏng R = {R}")
for mien, k in ket["mien"].items():
    print(f"\n==================== {mien} — {k['so_ngay']} ngày đủ giải · bỏ {len(k['ngay_bo_thieu_giai'])} ngày thiếu giải "
          f"{k['ngay_bo_thieu_giai'][:6]}")
    print("THÁNG   | ML 4 model gộp (#1)                                   | AI gộp (#1)                                          | "
          "tiền ML · AI (tr)")
    for th, v in k["theo_thang"].items():
        print(f"{th} | {f(v['ML']):55} | {f(v['AI']):55} | {v['tien_ML_tr']:+7.1f} · {v['tien_AI_tr']:+7.1f}")
    print("  từng ML theo tháng (chênh điểm · z):")
    for th, v in k["theo_thang"].items():
        sm = v["GOP_smart-ml"]
        print("   " + th + "  " + "  ".join(
            f"{x}: {v['M_' + x]['chenh_diem']:+5.1f}/{v['M_' + x]['z']:+.2f}" if v['M_' + x].get('n') else f"{x}: —" for x in ML4)
              + (f"  | smart-ml: {sm['chenh_diem']:+5.1f}/{sm['z']:+.2f}" if sm.get("n") else "  | smart-ml: —"))
    print("  LÔ2 (≥1 trong 2 số) theo tháng — ML · AI:")
    for th, v in k["theo_thang"].items():
        print(f"   {th}  ML {f(v['L2_ML'])}  |  AI {f(v['L2_AI'])}")
    for key, c in k["cua_so"].items():
        print(f"  CỬA SỔ MẠNH NHẤT {key}: {c['tu']} → {c['den']} · {f(c['trong'])} · p toàn chuỗi {c['p_toan_chuoi']:.3f} "
              f"(z cao nhất khi KHÔNG biết gì, mức 95% = {c['z_max_ngau_nhien_95']:.2f})")
        s = c["sau_cua_so"]
        print(f"      ngay sau cửa sổ {s.get('tu')} → {s.get('den')}: {f(s)} · ngoài cửa sổ: {f(c['ngoai_cua_so'])}")
        y = c["yeu_nhat"]
        print(f"      yếu nhất {y['tu']} → {y['den']} · z {y['z']:+.2f} · p toàn chuỗi {y['p_toan_chuoi']:.3f}")
    for key, h in k["hien_tai"].items():
        print(f"  HIỆN TẠI {key} ({h['tu']} → {h['den']}): ML {f(h['ML'])} | AI {f(h['AI'])}")
        print(f"      LÔ2: ML {f(h['L2_ML'])} | AI {f(h['L2_AI'])}")
    print("  đồng thuận 4 ML theo tháng (ngày đủ 4 · cả 4 cùng #1 · số #1 khác nhau TB · #1 lặp hôm trước TB/4):")
    for th, v in k["dong_thuan_ML_theo_thang"].items():
        print(f"   {th}  {v['ngay_du_4']:>3} ngày · cả 4 cùng #1 {v['ca_4_cung_so1']:>3} · số khác {v['so_khac_tb']:.2f} · lặp {v['so1_lap_hom_truoc_tb']:.2f}")
print("\nPHAN_TICH_GIAI_DOAN=XONG")
