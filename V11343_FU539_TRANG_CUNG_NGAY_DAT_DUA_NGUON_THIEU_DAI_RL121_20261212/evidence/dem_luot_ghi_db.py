# -*- coding: utf-8 -*-
"""RL-121 — đếm lại «nguồn GHI DB» 05 → 11/12 từ tệp đã commit `soat_nguon_cao_may_chu_out.json` (nhật ký máy chủ nay đã xoay vòng, mất ngày 05/12
⇒ không đọc lại được từ máy chủ; tệp json là bản chép nguyên các dòng [SCRAPE_OK] của mỗi (ngày, miền)).

Sai ở V11342: `soat_nguon_cao_may_chu.py` coi dòng [SCRAPE_OK] ĐẦU TIÊN của mỗi (ngày, miền) là «lượt ghi DB». Không đúng: job cào
(`scheduler.py:1508-1525`) chỉ ghi khi số đài ≥ `EXPECTED_STATION_COUNT[(miền, thứ)]` (D1) và đủ ô giải (D2); lượt đầu thiếu đài bị chặn rồi cào lại.
Đúng: lượt ghi DB = lượt [SCRAPE_OK] ĐỦ ĐÀI đầu tiên (D2 không ghi số đài vào dòng [SCRAPE_OK] — 12/12 nhật ký đủ dòng không có ca D2 chặn).

Chỉ đọc tệp trong kho, không gọi mạng, không gọi máy chủ.
    python dem_luot_ghi_db.py   ⇒ dem_luot_ghi_db_out.txt
"""
import ast
import collections
import json
import os
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))


def bang_so_dai():
    """EXPECTED_STATION_COUNT đọc bằng AST từ scheduler.py (không import — import sẽ khởi động bộ lập lịch)."""
    cay = ast.parse(open(os.path.join(REPO, "web", "backend", "scheduler.py"), encoding="utf-8").read())
    for nut in cay.body:
        if isinstance(nut, ast.Assign) and any(getattr(t, "id", "") == "EXPECTED_STATION_COUNT" for t in nut.targets):
            return ast.literal_eval(nut.value)
    raise SystemExit("không thấy EXPECTED_STATION_COUNT trong scheduler.py")


def ghi(p, txt):
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def main():
    E = bang_so_dai()
    d = json.load(open(os.path.join(HERE, "soat_nguon_cao_may_chu_out.json"), encoding="utf-8"))
    dau, ghi_db = collections.Counter(), collections.Counter()
    L = ["RL-121 — nguồn GHI DB 05 → 11/12 (lượt [SCRAPE_OK] ĐỦ ĐÀI đầu tiên) so với nguồn thắng LƯỢT ĐẦU",
         f"nguồn: soat_nguon_cao_may_chu_out.json (nhật ký giữ từ {d['dau_nhat_ky'][:25]}) · số đài kỳ vọng: scheduler.EXPECTED_STATION_COUNT (đọc AST)",
         ""]
    khac = []
    for k, v in d["thang"].items():
        ng, mi = k.split()
        can = E[(mi, datetime.strptime(ng, "%d/%m/%Y").weekday())]
        w = next((x for x in v if x[1] >= can), None)
        dau[v[0][0]] += 1
        ghi_db[w[0] if w else "KHONG_DU_DAI"] += 1
        if v[0][0] != (w[0] if w else None) or v[0][1] < can:
            khac.append(f"  {ng} {mi} (cần {can} đài): lượt đầu {v[0][0]} {v[0][1]} đài {v[0][2][11:]} · lượt ghi DB "
                        + (f"{w[0]} {w[1]} đài {w[2][11:]}" if w else "KHÔNG CÓ lượt đủ đài"))
    xsdp_ghi = [f"{k}" for k, v in d["thang"].items()
                if (lambda w: w and w[0] == "xsdp")(next((x for x in v if x[1] >= E[(k.split()[1], datetime.strptime(k.split()[0], "%d/%m/%Y").weekday())]), None))]
    L += [f"(ngày, miền): {len(d['thang'])}",
          f"nguồn thắng LƯỢT ĐẦU : {dict(dau)}",
          f"nguồn GHI DB (đủ đài): {dict(ghi_db)}",
          f"xosodaiphat GHI DB thật ({len(xsdp_ghi)}): {xsdp_ghi}",
          "(ngày, miền) mà lượt đầu thiếu đài / khác nguồn ghi DB:"] + khac
    ok = ghi_db.get("xsdp") == 3 and ghi_db.get("xskt") == 15 and ghi_db.get("minhngoc") == 3 and dau.get("xsdp") == 5
    L.append(f"DEM_LUOT_GHI_DB={'DAT' if ok else 'XEM_LAI'} · xsdp ghi DB {ghi_db.get('xsdp')}/21 (lượt đầu {dau.get('xsdp')}/21)")
    txt = "\n".join(L) + "\n"
    print(txt)
    ghi(os.path.join(HERE, "dem_luot_ghi_db_out.txt"), txt)


if __name__ == "__main__":
    main()
