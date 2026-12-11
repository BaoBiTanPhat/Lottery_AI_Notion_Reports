# -*- coding: utf-8 -*-
"""FU-539c v2 — tải trang mẫu của BA nguồn (minhngoc · xskt · xosodaiphat) bằng ĐÚNG hàm tải của `scraper.py`, lưu vào `trang/` để thử chặn.

Chỉ đọc web công khai (GET), ≥ 1 giây/trang; không đụng DB, không đụng máy chủ.
    python tai_trang.py 2026-12-11 [2026-12-10 ...]
In thêm: mỗi trang các chuỗi ngày «DD/MM[/YYYY]» xuất hiện ở đâu (để biết soát ngày nguồn nào được ở chỗ nào) + số đài bộ phân tích production đọc ra.
"""
import os
import re
import sys
import time
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "web", "backend"))
import scraper  # noqa: E402
from bs4 import BeautifulSoup  # noqa: E402


def ghi(p, txt):
    with open(p + ".tmp", "w", encoding="utf-8", newline="") as fh:
        fh.write(txt)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def main(ngay_ds):
    os.makedirs(os.path.join(HERE, "trang"), exist_ok=True)
    for ngay in ngay_ds:
        t = datetime.strptime(ngay, "%Y-%m-%d")
        for mien in ("MN", "MT", "MB"):
            for nguon, tai in (("minhngoc", scraper.fetch_page_html), ("xsdp", scraper.fetch_xsdp_html)):
                h = tai(t, mien)
                time.sleep(1.2)
                if not h:
                    print(f"{nguon} {mien} {ngay}: KHÔNG TẢI ĐƯỢC")
                    continue
                p = os.path.join(HERE, "trang", f"{nguon}_{ngay}_{mien}.html")
                ghi(p, h)
                s = BeautifulSoup(h, "html.parser")
                if nguon == "minhngoc":
                    kq = scraper.parse_mn_mt_results(t, s, mien) if mien != "MB" else scraper.parse_mb_results(t, s)
                else:
                    kq = scraper.parse_xsdp_mn_mt(t, s, mien) if mien != "MB" else scraper.parse_xsdp_mb(t, s)
                ngay_thay = sorted(set(re.findall(r"\b\d{1,2}[/-]\d{1,2}(?:[/-]\d{4})?\b", s.get_text(" ", strip=True))))[:12]
                print(f"{nguon} {mien} {ngay}: {len(h)} byte · bộ phân tích đọc {len(kq)} đài {[r['station'] for r in kq]} · chuỗi ngày trong trang: {ngay_thay}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["2026-12-11"])
