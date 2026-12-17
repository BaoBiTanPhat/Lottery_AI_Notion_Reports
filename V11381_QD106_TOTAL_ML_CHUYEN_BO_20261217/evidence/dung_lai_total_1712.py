"""Dựng lại TOTAL ba miền 17/12/2026 từ phiếu thô — KHÔNG mở máy chủ, chỉ đọc du_lieu_may_chu_20261217.json.

Công thức chép đúng main.py generate_final_bundle (Step 2–4, dòng ~9922–10352 bản kho hiện tại):
  điểm phiếu = effective_weight × (strength/10) × verdict_weight × lane_weight × position_weight
  effective_weight = bt_weight nếu model có ≥5 mẫu BT 30 ngày, không thì weight theo WR
  verdict: CHOT/CHOT_HA 1,5 · SKIP/BO_QUA 0,7 (bt_rate≥25 hoặc WR≥38) / 0,4 · còn lại 1,0
  lane: MT rerun_post_mn 1,15 · MT ai_chain 0,95 · còn lại 1,0
  vị trí: số 1 = 1,0 · số 2 = 0,82 (MB/MT) hoặc 0,75 (MN), +0,05 nếu bt_rate≥25 hoặc WR≥40, trần 0,9
  PP-1 (MN/MB 0,85 khi ≥3 phiếu có dấu herding; MT tắt) · PP-5 tắt · lớp ghi đè MT/MB tắt (V10917) · V10640 chỉ MN
Trọng số WR/BT lấy NGUYÊN từ bản đã lưu trong final_bundles.source_predictions_json (đúng số lúc dựng).
Ra: dung_lai_total_1712_out.json + in tóm tắt. Thoát 0 nếu dựng lại khớp cả ba miền.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
NGAY = sys.argv[1] if len(sys.argv) > 1 else "2026-12-17"
VAO = HERE / f"du_lieu_may_chu_{NGAY.replace('-', '')}.json"
RA = HERE / f"dung_lai_total_{NGAY.replace('-', '')[4:]}_out.json"

DOI = {'claude-opus-4-6', 'gemini-2.5-flash', 'gpt-oss-120b', 'meta-learning', 'lstm', 'xgboost', 'random-forest',
       'smart-ensemble', 'smart-ml', 'combo-super'}  # main.py _CANONICAL_OUTPUT_MODELS = roster QD-080/QD-087
HO_ML = {'meta-learning', 'lstm', 'xgboost', 'random-forest', 'smart-ensemble', 'smart-ml'}
HO_AI = {'claude-opus-4-6', 'gemini-2.5-flash', 'gpt-oss-120b'}
DAU_HERD = re.compile(r"\[CONV-DOWNGRADE\]|\[DIVERSITY-V10\.5(?:-SWAP)?\]", re.I)


def ghi_an_toan(p: Path, s: str) -> None:
    tmp = p.with_suffix(p.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(s)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def duoi_tat_ca(kq_rows):
    """Đuôi 2 số mọi giải mọi đài (lô) + đuôi ĐB từng đài."""
    lo, db = [], []
    for r in kq_rows:
        pz = json.loads(r["prizes_json"])
        for k, v in pz.items():
            for x in (v if isinstance(v, list) else [v]):
                s = re.sub(r"\D", "", str(x))
                if len(s) >= 2:
                    lo.append(s[-2:])
        if r.get("tail_db"):
            db.append(str(r["tail_db"]).zfill(2))
    return lo, db


def so_cua(p):
    v = p.get("main_numbers")
    try:
        xs = json.loads(v) if isinstance(v, str) else (v or [])
    except Exception:
        xs = [n.strip() for n in str(v).split(",") if n.strip()]
    out = []
    for n in xs:
        s = str(n).strip()
        if s.isdigit() and len(s) <= 2:
            out.append(s.zfill(2))
    return out


def dung_lai(R, preds, sp):
    bt, wr = sp["model_bt"], sp["model_wr"]
    rows = [p for p in preds if (p.get("run_source") or "") != "shadow_auto_eval" and not p.get("late") and p.get("ai_model") in DOI]
    diem, phieu = {}, {}
    for p in rows:
        m = p["ai_model"]
        nums = so_cua(p)
        if not nums:
            continue
        bi, wi = bt.get(m, {}), wr.get(m, {})
        eff = bi.get("bt_weight", 0) if bi.get("total", 0) >= 5 else wi.get("weight", 0.5)
        stv = float(p.get("strength") or 5) if p.get("strength") else 5.0
        sw = stv / 10.0
        v = (p.get("verdict") or "").upper()
        wrp = wi.get("win_rate", 50)
        if v in ("CHOT", "CHOT_HA"):
            vw = 1.5
        elif v in ("SKIP", "BO_QUA"):
            vw = 0.7 if (bi.get("bt_rate", 0) >= 25 or wrp >= 38) else 0.4
        else:
            vw = 1.0
        rs = p.get("run_source") or "unknown"
        lw = 1.15 if (R == "MT" and rs == "rerun_post_mn") else (0.95 if (R == "MT" and rs == "ai_chain") else 1.0)
        mw = eff * sw * vw * lw
        for i, n in enumerate(nums[:2]):
            if i == 0:
                pw = 1.0
            else:
                pw = 0.82 if R in ("MB", "MT") else 0.75
                if bi.get("bt_rate", 0) >= 25 or wrp >= 40:
                    pw += 0.05
                pw = min(pw, 0.9)
            sc = mw * pw
            diem[n] = diem.get(n, 0.0) + sc
            phieu.setdefault(n, []).append({"model": m, "vi_tri": i + 1, "run_source": rs, "tao_luc": p["created_at"][11:19],
                                            "eff": round(eff, 4), "strength": round(stv, 2), "verdict": v, "vw": vw, "lw": lw,
                                            "pw": round(pw, 3), "diem": round(sc, 4)})
    # PP-1
    he = 1.0 if R == "MT" else 0.85
    dem = {}
    for p in rows:
        if DAU_HERD.search(str(p.get("verdict_reason") or "")):
            for n in so_cua(p)[:2]:
                dem[n] = dem.get(n, 0) + 1
    pp1 = []
    for n, c in dem.items():
        if c >= 3 and n in diem:
            diem[n] *= he
            pp1.append((n, c, he))
    xep = sorted(diem.items(), key=lambda x: -x[1])
    return rows, xep, phieu, pp1


def main() -> int:
    d = json.loads(VAO.read_text(encoding="utf-8"))
    ket = {"ngay": NGAY, "nguon": VAO.name, "mien": {}}
    khop_ca = True
    for R in ("MN", "MT", "MB"):
        fb = d[R]["final_bundles"][0]
        sp = json.loads(fb["source_predictions_json"])
        rows, xep, phieu, pp1 = dung_lai(R, d[R]["predictions"], sp)
        luu = [(x["number"], x["score"]) for x in sp["ranked_numbers"]]
        dung = [(n, round(s, 4)) for n, s in xep[:len(luu)]]
        khop = dung == luu
        khop_ca &= khop
        lo, db = duoi_tat_ca(d[R]["lottery_results"])
        nhay = {n: lo.count(n) for n in diem_set(xep)}
        bang = []
        for h, (n, s) in enumerate(xep, 1):
            fam = sorted({("AI" if x["model"] in HO_AI else ("ML" if x["model"] in HO_ML else "COMBO")) for x in phieu[n]})
            bang.append({"hang": h, "so": n, "diem": round(s, 4), "so_phieu": len(phieu[n]), "ho": fam,
                         "nhay_lo": nhay.get(n, 0), "trung_db": n in db, "phieu": phieu[n]})
        chon = fb["bach_thu"]
        s_chon = dict(xep).get(chon, 0)
        trung = [b for b in bang if b["nhay_lo"] > 0]
        ket["mien"][R] = {
            "total_luu": {"bach_thu": chon, "lo2": json.loads(fb["lo2"]), "tao": fb["created_at"], "sua": fb["updated_at"],
                          "model_count": fb["model_count"], "top_score": fb["top_score"], "top1_reason": sp.get("top1_reason")},
            "so_dong_phieu_tinh": len(rows), "pp1": pp1,
            "dung_lai_khop_ban_luu": khop, "ban_luu": luu, "dung_lai": dung,
            "duoi_db": db, "so_duoi_lo": len(lo),
            "bang": bang,
            "so_trung_lo": [{"so": b["so"], "hang": b["hang"], "diem": b["diem"], "nhay": b["nhay_lo"],
                             "thieu_so_voi_bt": round(s_chon - b["diem"], 4),
                             "can_tang_lan": (round(s_chon / b["diem"], 2) if b["diem"] else None)} for b in trung],
        }
        print(f"== {R}: total {chon} lo2 {json.loads(fb['lo2'])} · dựng lại {'KHỚP' if khop else 'LỆCH'} bản lưu ({len(luu)} số) · "
              f"đuôi ĐB {db} · {len(rows)} phiếu tính")
        for b in bang[:6]:
            print(f"   hạng {b['hang']}: {b['so']} điểm {b['diem']:.4f} · {b['so_phieu']} phiếu {b['ho']} · nháy lô {b['nhay_lo']}"
                  f"{' · ĐB' if b['trung_db'] else ''}")
        for t in ket["mien"][R]["so_trung_lo"]:
            print(f"   số trúng {t['so']} ({t['nhay']} nháy) hạng {t['hang']} điểm {t['diem']} — kém bạch thủ {t['thieu_so_voi_bt']} (cần ×{t['can_tang_lan']})")
    ket["KET_QUA"] = "DUNG_LAI_KHOP" if khop_ca else "DUNG_LAI_LECH"
    ghi_an_toan(RA, json.dumps(ket, ensure_ascii=False, indent=1))
    print("DUNG_LAI_TOTAL=" + ket["KET_QUA"], "→", RA.name)
    return 0 if khop_ca else 1


def diem_set(xep):
    return [n for n, _ in xep]


if __name__ == "__main__":
    sys.exit(main())
