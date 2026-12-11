# -*- coding: utf-8 -*-
"""FU-539c v2 — chụp trang CÙNG NGÀY của ba nguồn lúc đang xổ (trang lưu trữ xosodaiphat khác cấu trúc: không có span id ⇒ bộ phân tích production
ra 0 đài — V11335), rồi chạy bộ phân tích CŨ và BẢN 2 trên chính trang đó.

Chỉ đọc web công khai (GET bằng đúng hàm tải của `scraper.py`), mỗi nguồn ≤ 1 lần / 3 phút; không đụng DB, không đụng máy chủ.
    python chup_trang_cung_ngay.py 2026-12-12      (chạy nền; tự đợi tới khung MN 16:40–17:10 · MT 17:40–18:05 · MB 18:40–19:05)
"""
import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import time
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BE = os.path.join(REPO, "web", "backend")
sys.path.insert(0, HERE)
sys.path.insert(0, BE)
import va_539c2  # noqa: E402

KHUNG = {"MN": ("16:40", "17:10"), "MT": ("17:40", "18:05"), "MB": ("18:40", "19:05")}


def ghi(p, txt):
    with open(p + ".tmp", "w", encoding="utf-8", newline="") as fh:
        fh.write(txt)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def nap(ten, p):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def main(ngay):
    from bs4 import BeautifulSoup
    goc = open(os.path.join(BE, "scraper.py"), encoding="utf-8", newline="").read()
    tam = tempfile.mkdtemp(prefix="chup539c2_")
    os.chdir(tam)
    for ten, nd in (("s_cu.py", goc), ("s_moi.py", va_539c2.ap(goc))):
        with open(os.path.join(tam, ten), "w", encoding="utf-8", newline="") as fh:
            fh.write(nd)
    CU, MOI = nap("s_cu", os.path.join(tam, "s_cu.py")), nap("s_moi", os.path.join(tam, "s_moi.py"))
    t = datetime.strptime(ngay, "%Y-%m-%d")
    os.makedirs(os.path.join(HERE, "trang"), exist_ok=True)
    ket = {"ngay": ngay, "sha_scraper": hashlib.sha256(goc.encode("utf-8")).hexdigest()[:16], "mien": {}}
    p_out = os.path.join(HERE, f"chup_trang_cung_ngay_{ngay}_out.json")
    for mien in ("MN", "MT", "MB"):
        bd, kt = KHUNG[mien]
        while datetime.now().strftime("%H:%M") < bd:
            time.sleep(30)
        ket["mien"][mien] = {}
        con = {"minhngoc", "xskt", "xsdp"}
        while con and datetime.now().strftime("%H:%M") <= kt:
            for nguon in sorted(con):
                tai = {"minhngoc": MOI.fetch_page_html, "xskt": MOI.fetch_xskt_html, "xsdp": MOI.fetch_xsdp_html}[nguon]
                h = tai(t, mien)
                time.sleep(1.5)
                if not h:
                    continue
                s1, s2 = BeautifulSoup(h, "html.parser"), BeautifulSoup(h, "html.parser")
                if nguon == "minhngoc":
                    f = lambda M, s: M.parse_mn_mt_results(t, s, mien) if mien != "MB" else M.parse_mb_results(t, s)  # noqa: E731
                elif nguon == "xskt":
                    f = lambda M, s: M.parse_xskt_mn_mt(t, s, mien) if mien != "MB" else M.parse_xskt_mb(t, s)  # noqa: E731
                else:
                    f = lambda M, s: M.parse_xsdp_mn_mt(t, s, mien) if mien != "MB" else M.parse_xsdp_mb(t, s)  # noqa: E731
                cu, moi = f(CU, s1), f(MOI, s2)
                if not cu:
                    continue  # chưa có kết quả trên trang — chụp lại lượt sau
                ghi(os.path.join(HERE, "trang", f"{nguon}_cungngay_{ngay}_{mien}.html"), h)
                db = lambda kq: sorted((r["station"], r["prizes"].get("Giải Đặc Biệt")) for r in kq)  # noqa: E731
                tieu_de = None
                if nguon == "xsdp":
                    s3 = BeautifulSoup(h, "html.parser")
                    bang = s3.find("table", class_=lambda c: c and (f"table-xs{'mb' if mien == 'MB' else 'mn'}") in (" ".join(c) if isinstance(c, list) else c))
                    hh = bang.find_previous(["h1", "h2", "h3", "h4"]) if bang else None
                    tieu_de = hh.get_text(" ", strip=True) if hh else None
                ket["mien"][mien][nguon] = {"gio": datetime.now().strftime("%H:%M:%S"), "cu": db(cu), "ban2": db(moi),
                                            "ban2_giu_nhu_cu": db(cu) == db(moi), "tieu_de_xsdp": tieu_de}
                con.discard(nguon)
                ghi(p_out, json.dumps(ket, ensure_ascii=False, indent=1))
            if con:
                time.sleep(180)
        for nguon in sorted(con):
            ket["mien"][mien][nguon] = {"khong_chup_duoc": "trang chưa có kết quả trong khung " + f"{bd}–{kt}"}
        ghi(p_out, json.dumps(ket, ensure_ascii=False, indent=1))
    L = [f"FU-539c v2 — trang CÙNG NGÀY {ngay} (scraper.py sha {ket['sha_scraper']}) · bộ phân tích cũ vs bản 2 trên chính trang đó"]
    dat = True
    for mien, d in ket["mien"].items():
        for nguon, v in d.items():
            if "khong_chup_duoc" in v:
                L.append(f"  {mien} {nguon}: {v['khong_chup_duoc']}")
                continue
            dat = dat and v["ban2_giu_nhu_cu"]
            L.append(f"  {mien} {nguon} {v['gio']}: cũ {v['cu']} · bản 2 {v['ban2']} · {'GIỮ NHƯ CŨ' if v['ban2_giu_nhu_cu'] else 'KHÁC'}"
                     + (f" · tiêu đề xsdp {v['tieu_de_xsdp']!r}" if nguon == "xsdp" else ""))
    L.append(f"CHUP_CUNG_NGAY={'DAT' if dat else 'XEM_LAI'}")
    txt = "\n".join(L) + "\n"
    print(txt)
    ghi(os.path.join(HERE, f"chup_trang_cung_ngay_{ngay}_out.txt"), txt)
    os.chdir(HERE)
    shutil.rmtree(tam, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else datetime.now().strftime("%Y-%m-%d"))
