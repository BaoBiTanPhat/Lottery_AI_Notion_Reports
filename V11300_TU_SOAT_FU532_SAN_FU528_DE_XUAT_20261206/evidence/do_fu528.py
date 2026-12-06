# -*- coding: utf-8 -*-
"""FU-528 — đo: sau giờ xổ, trang /choi hiện nhãn khuyến nghị TÍNH LẠI (compute_board với chuỗi đã gồm kết quả hôm nay) khác nhãn ĐÃ KHOÁ trước giờ
xổ bao nhiêu lần? CHỈ ĐỌC bản đồng bộ local (RM-01: tuổi ≤ 6 giờ) — chép vào thư mục tạm, chạy hàm thật với đồng hồ giả 21:00 từng ngày.
Kiểm chuẩn phép phát lại: ca đã biết MT 05/12 (khoá CÂN NHẮC 16:56, trang 21:00 hiện NGHỈ — V11289) phải tái hiện.
    python docs/phien_20261206/fu528/do_fu528.py [từ YYYY-MM-DD] [tới YYYY-MM-DD]
"""
import datetime as dt
import glob
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
BE = os.path.join(REPO, "web", "backend")
VN = dt.timezone(dt.timedelta(hours=7))
BAN_SUA = "--ban-sua" in sys.argv
_TS = [x for x in sys.argv[1:] if not x.startswith("--")]
TU = _TS[0] if len(_TS) > 0 else "2026-11-07"
DEN = _TS[1] if len(_TS) > 1 else "2026-12-06"


def ghi_an_toan(p, t):
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def main() -> int:
    man = json.load(open(os.path.join(REPO, "artifacts", "live_sync", "latest_manifest.json"), encoding="utf-8"))
    moc = dt.datetime.fromisoformat(man["sync_started_at"]).astimezone(VN)
    tuoi = (dt.datetime.now(VN) - moc).total_seconds() / 3600
    if tuoi > 6:
        print(f"DỪNG — RM-01: bản đồng bộ cũ {tuoi:.1f} giờ (> 6)")
        return 1
    tam = tempfile.mkdtemp(prefix="fu528_")
    try:
        be = os.path.join(tam, "web", "backend")
        os.makedirs(be)
        os.makedirs(os.path.join(tam, "data"))
        for p in glob.glob(os.path.join(BE, "*.py")):
            shutil.copy2(p, be)
        shutil.copy2(os.path.join(HERE, "fu528_driver.py"), os.path.join(be, "_fu528_driver.py"))
        if BAN_SUA:
            shutil.copy2(os.path.join(HERE, "staging", "_v10759_money_board.py"), os.path.join(be, "_v10759_money_board.py"))
            print("phát lại bằng BẢN SỬA staging/_v10759_money_board.py")
        t0 = time.time()
        master = os.path.join(tam, "data", "master.db")
        src = sqlite3.connect("file:" + os.path.join(REPO, "data", "lottery_ai.db").replace("\\", "/") + "?mode=ro", uri=True)
        dst = sqlite3.connect(master)
        with dst:
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
        src.close()
        dst.close()
        print(f"bản chép DB đồng bộ {moc:%d/%m %H:%M} (tuổi {tuoi:.1f} giờ) · chép {time.time() - t0:.0f} giây")
        # bảng có cột ngày ⇒ cắt mọi dòng SAU ngày D (dựng lại trạng thái «như lúc 21:00 ngày D»)
        con = sqlite3.connect(master)
        cot_ngay = []
        for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type='table'"):
            cols = {r[1] for r in con.execute(f"PRAGMA table_info('{t}')")}
            for c in ("date", "run_date", "eval_date", "target_date", "week_start"):
                if c in cols:
                    cot_ngay.append((t, c))
        con.close()
        print(f"bảng × cột ngày sẽ cắt theo D: {len(cot_ngay)}")
        rows = []
        env = dict(os.environ, SESSION_SECRET="fu528-ban-chep-khong-dung-that")
        d = dt.date.fromisoformat(TU)
        while d <= dt.date.fromisoformat(DEN):
            ngay = d.isoformat()
            lam = os.path.join(tam, "data", "lottery_ai.db")
            shutil.copyfile(master, lam)
            con = sqlite3.connect(lam)
            for t, c in cot_ngay:
                try:
                    con.execute(f"DELETE FROM '{t}' WHERE {c} > ?", (ngay,))
                except sqlite3.Error:
                    pass
            con.commit()
            con.close()
            out = os.path.join(tam, f"fu528_{ngay}.json")
            r = subprocess.run([sys.executable, os.path.join(be, "_fu528_driver.py"), out, REPO, ngay, ngay], cwd=be, capture_output=True,
                               timeout=900, env=env)
            if r.returncode or not os.path.exists(out):
                print(f"  {ngay}: driver lỗi:", r.stderr.decode("utf-8", "replace")[-600:])
                rows.append({"ngay": ngay, "loi": "driver"})
            else:
                rows += json.load(open(out, encoding="utf-8"))
            d += dt.timedelta(days=1)
    finally:
        shutil.rmtree(tam, ignore_errors=True)
    loi = [x for x in rows if x.get("loi")]
    co = [x for x in rows if not x.get("loi")]
    co_khoa = [x for x in co if x["nhan_khoa"]]
    khac = [x for x in co_khoa if x["nhan_21h"] != x["nhan_khoa"]]
    von_khac = [x for x in co_khoa if x["von_21h"] != x["von_khoa"]]
    kiem_chuan = next((x for x in co if x["ngay"] == "2026-12-05" and x["mien"] == "MT"), None)
    chuan = bool(kiem_chuan and kiem_chuan["nhan_khoa"] == "CÂN NHẮC" and kiem_chuan["nhan_21h"] == ("CÂN NHẮC" if BAN_SUA else "NGHỈ"))
    if BAN_SUA:
        chuan = chuan and not khac
    theo_mien = Counter(x["mien"] for x in khac)
    kieu = Counter(f"{x['nhan_khoa']} → {x['nhan_21h']}" for x in khac)
    print(f"FU-528 · {TU} → {DEN} · {len(co)} miền-ngày phát lại ({len(loi)} lỗi) · có nhãn khoá {len(co_khoa)}")
    print(f"  nhãn trang lúc 21:00 KHÁC nhãn đã khoá: {len(khac)}/{len(co_khoa)} = {len(khac) / max(1, len(co_khoa)):.0%} · theo miền {dict(theo_mien)}")
    print(f"  kiểu đổi: {dict(kieu.most_common())}")
    print(f"  mức vốn khác: {len(von_khac)}/{len(co_khoa)}")
    print(f"  kiểm chuẩn MT 05/12 (khoá CÂN NHẮC · trang NGHỈ): {'TÁI HIỆN' if chuan else 'KHÔNG TÁI HIỆN'} — {kiem_chuan}")
    for x in khac[:12]:
        print(f"    {x['ngay']} {x['mien']}: khoá {x['nhan_khoa']} ({x['khoa_luc']}) · 21:00 {x['nhan_21h']} · vốn {x['von_khoa']} → {x['von_21h']}")
    ghi_an_toan(os.path.join(HERE, "do_fu528_ban_sua_out.json" if BAN_SUA else "do_fu528_out.json"), json.dumps({"tu": TU, "den": DEN, "dong_bo": man["sync_started_at"], "rows": rows},
                                                                     ensure_ascii=False, indent=1))
    print(f"DO_FU528={'DAT' if chuan and not loi else 'CAN_XEM'}")
    return 0 if chuan else 1


if __name__ == "__main__":
    sys.exit(main())
