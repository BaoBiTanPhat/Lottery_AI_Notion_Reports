# -*- coding: utf-8 -*-
"""FU-482 N10 — đo lại «spillover» V94 (08/05/2026) đúng định nghĩa: số dự đoán TRƯỢT ở miền xổ trước có ra ở miền xổ sau (cùng ngày / hôm sau) nhiều hơn
nền không. Chạy THẲNG trên DB dịch vụ máy chủ, CHỈ ĐỌC (sqlite mode=ro + PRAGMA query_only).

Thước (chép đúng luật dự án):
  · số dự đoán = bạch thủ OFFICIAL `final_bundles.bach_thu` (V94 «MN(D) BT-LOSE»); chỉ lấy dòng TẠO ≤ hạn §55 của miền nguồn (MN 15:45 · MT 16:58 ·
    MB 17:58 — `final_bundles` naive = giờ VN, cấm cộng 7) — PRJ-SELECTION-WINDOW-001 phép 1 (như pp04: «bản cuối TẠO ≤ hạn»; `updated_at` KHÔNG dùng —
    nó đổi sau giờ xổ khi chấm trạng thái trúng/trượt, lượt đầu lọc theo nó loại 840 dòng đúng); không dòng shadow (bảng official) — phép 2;
  · TRƯỢT ở nguồn = bạch thủ không nằm trong tập đuôi 2 số của mọi giải mọi đài miền nguồn ngày đó;
  · TRÚNG ở đích = bạch thủ nằm trong tập đuôi 2 số miền đích (ngày đó / hôm sau);
  · nền TỪNG NGÀY = |tập đuôi 2 số KHÁC NHAU của mọi giải mọi đài miền đích ngày đó| / 100 (RM-21); z = (trúng − Σnền) / √Σ nền(1−nền);
  · tách TRONG cửa sổ V94 đã nhìn (≤ 2026-05-08) / NGOÀI (≥ 2026-05-09) — PRJ-SELECTION-WINDOW-001 phép 3; mỗi hướng một sự kiện mỗi ngày (độc lập theo ngày).
Đối chứng: cùng phép cho bạch thủ TRÚNG ở nguồn (xem «trượt» có khác «trúng» không).
    python docs/phien_20261205/fu482/n10_spillover.py      # in + ghi n10_spillover_out.txt (+ .json)
"""
import json
import math
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
VPS = "<máy chủ> chủ>"
PY = "venv/bin/python3"
DB = "data/lottery_ai.db"
PROG = (
    "import sqlite3, json, re, datetime\n"
    f"c = sqlite3.connect('file:{DB}?mode=ro', uri=True)\n"
    "c.execute('PRAGMA query_only=1')\n"
    "HAN = {'MN': '15:45:59', 'MT': '16:58:59', 'MB': '17:58:59'}\n"
    "def duoi(pj):\n"
    "    s = set()\n"
    "    try:\n"
    "        d = json.loads(pj)\n"
    "    except Exception:\n"
    "        return s\n"
    "    for v in d.values():\n"
    "        for x in (v if isinstance(v, list) else [v]):\n"
    "            x = re.sub(r'[^0-9]', '', str(x))\n"
    "            if len(x) >= 2:\n"
    "                s.add(x[-2:])\n"
    "    return s\n"
    "kq = {}\n"
    "for d, r, pj in c.execute(\"SELECT date, region, prizes_json FROM lottery_results WHERE region IN ('MN','MT','MB')\"):\n"
    "    kq.setdefault((d[:10], r), set()).update(duoi(pj))\n"
    "bt, bo = {}, {'muon': 0, 'rong': 0}\n"
    "for d, r, b, ca, ua in c.execute(\"SELECT date, region, bach_thu, created_at, updated_at FROM final_bundles WHERE region IN ('MN','MT','MB')\"):\n"
    "    if not b or not str(b).strip().isdigit():\n"
    "        bo['rong'] += 1; continue\n"
    "    han = d[:10] + ' ' + HAN[r]\n"
    "    if (ca or '9') > han:\n"
    "        bo['muon'] += 1; continue\n"
    "    bt[(d[:10], r)] = str(b).strip().zfill(2)[-2:]\n"
    "print('DATA=' + json.dumps({'kq': {k[0] + '|' + k[1]: sorted(v) for k, v in kq.items()}, 'bt': {k[0] + '|' + k[1]: v for k, v in bt.items()},"
    " 'bo': bo, 'do_luc': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).isoformat(timespec='seconds')}))\n"
)
MOC = "2026-05-08"
HUONG = [("MN→MT cùng ngày", "MN", "MT", 0), ("MN→MB cùng ngày", "MN", "MB", 0), ("MT→MB cùng ngày", "MT", "MB", 0), ("MN(D)→MT(D+1) hôm sau", "MN", "MT", 1)]
RA = []


def p_(s=""):
    print(s)
    RA.append(s)


def cong(ngay, k):
    return (__import__("datetime").date.fromisoformat(ngay) + __import__("datetime").timedelta(days=k)).isoformat()


def do(kq, bt, nguon, dich, lech, truot, cua_so):
    n = tr = ky = ps = 0
    for (d, r), b in bt.items():
        if r != nguon:
            continue
        if cua_so == "TRONG" and d > MOC:
            continue
        if cua_so == "NGOAI" and d <= MOC:
            continue
        if (d, nguon) not in kq:
            continue
        thua = b not in kq[(d, nguon)]
        if thua != truot:
            continue
        dd = cong(d, lech)
        if (dd, dich) not in kq or len(kq[(dd, dich)]) < 10:
            continue
        nen = len(kq[(dd, dich)]) / 100.0
        n += 1
        tr += 1 if b in kq[(dd, dich)] else 0
        ky += nen
        ps += nen * (1 - nen)
    z = (tr - ky) / math.sqrt(ps) if ps > 0 else float("nan")
    return {"n": n, "trung": tr, "ky_vong": round(ky, 2), "ti_le": round(100 * tr / n, 1) if n else None, "nen": round(100 * ky / n, 1) if n else None,
            "chenh": round(100 * (tr - ky) / n, 1) if n else None, "z": round(z, 2) if n else None}


def main() -> int:
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
    out = r.stdout.decode("utf-8", "replace")
    dl = [l for l in out.splitlines() if l.startswith("DATA=")]
    if r.returncode != 0 or not dl:
        print("LOI", r.stderr.decode("utf-8", "replace")[-600:])
        return 1
    D = json.loads(dl[0][5:])
    kq = {tuple(k.split("|")): set(v) for k, v in D["kq"].items()}
    bt = {tuple(k.split("|")): v for k, v in D["bt"].items()}
    ngay_bt = sorted({k[0] for k in bt})
    p_(f"FU-482 N10 — spillover V94 đo lại trên DB dịch vụ (chỉ đọc) · đo lúc {D['do_luc']} · bạch thủ official {len(bt)} miền-ngày "
       f"({ngay_bt[0]} → {ngay_bt[-1]}) · bỏ: tạo/sửa sau hạn §55 {D['bo']['muon']} · rỗng {D['bo']['rong']}")
    p_(f"  mốc cửa sổ V94: TRONG ≤ {MOC} (V94 đo 30/60/90 ngày tới 08/05) · NGOÀI ≥ 2026-05-09")
    p_()
    kqj = {}
    for ten, ng, dich, lech in HUONG:
        for truot in (True, False):
            nhan = "TRƯỢT ở nguồn" if truot else "đối chứng: TRÚNG ở nguồn"
            dong = []
            for cs in ("TRONG", "NGOAI", "GOP"):
                x = do(kq, bt, ng, dich, lech, truot, cs)
                kqj[f"{ten}|{nhan}|{cs}"] = x
                dong.append(f"{cs} n {x['n']} · {x['ti_le']}% vs nền {x['nen']}% · chênh {x['chenh']:+} điểm · z {x['z']:+}" if x["n"] else f"{cs} n 0")
            p_(f"  {ten:<24} [{nhan}] " + " | ".join(dong))
        p_()
    chinh = kqj["MN→MT cùng ngày|TRƯỢT ở nguồn|NGOAI"]
    if not chinh["n"]:
        print("KQ_N10=KHONG_CO_SU_KIEN — kiểm bộ lọc")
        return 1
    hom_sau = kqj["MN(D)→MT(D+1) hôm sau|TRƯỢT ở nguồn|NGOAI"]
    p_(f"KQ_N10: NGOÀI cửa sổ V94 — MN→MT cùng ngày (BT trượt) n {chinh['n']} · {chinh['ti_le']}% vs nền {chinh['nen']}% · {chinh['chenh']:+} điểm · "
       f"z {chinh['z']:+} | MN(D)→MT(D+1) n {hom_sau['n']} · {hom_sau['ti_le']}% vs nền {hom_sau['nen']}% · {hom_sau['chenh']:+} điểm · z {hom_sau['z']:+}")
    with open(os.path.join(HERE, "n10_spillover_out.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(RA) + "\n")
    with open(os.path.join(HERE, "n10_spillover.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"do_luc": D["do_luc"], "bo": D["bo"], "ket_qua": kqj}, f, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
