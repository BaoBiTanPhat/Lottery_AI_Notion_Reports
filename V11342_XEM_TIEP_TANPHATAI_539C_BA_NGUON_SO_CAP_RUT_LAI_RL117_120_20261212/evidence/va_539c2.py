# -*- coding: utf-8 -*-
"""FU-539c BẢN 2 — ĐỀ XUẤT, CHƯA CÀI (chờ owner): CHỈ NHẬN trang có NGÀY KHỚP ở CẢ BA nguồn cào; không đọc được ngày ⇒ «chưa xác minh» ⇒ bỏ.

Vì sao có bản 2 (12/12/2026, sau nhận xét TanPhatAI + đọc lại mã):
  · Bản 1 (`chi_thi_1012/fu539c/va_539c.py`) soát ngày CHỈ ở xskt, và «không đọc được ngày ⇒ GIỮ». 11/11 ca thử không có ca nào trang mất ngày.
  · Bộ cào chạy SONG SONG ba nguồn và lấy nguồn nào trả về TRƯỚC (`scraper.py:924-1045`, «first-success-wins»):
      minhngoc — soát ô «ngay», nhưng ô không có / không đọc được ngày ⇒ GIỮ bảng đó (`:801-812` · `:873-884`);
      xskt     — không soát gì (bản 1 vá chỗ này);
      xosodaiphat (xsdp) — KHÔNG SOÁT NGÀY GÌ (`:544-757`) — bản 1 bỏ sót; mà xsdp có thắng lượt cào cùng ngày thật
                 (`q2/KET_QUA_DOI_CHIEU_NGUON.md:66-70`: MN 1 · MT 3 · MB 2 ngày trong mẫu).
  ⇒ Bản 1 chỉ vá MỘT trong HAI nguồn hở, và để ngỏ ca «trang mất ngày».

Bản 2 (7 chỗ, chỉ trong `scraper.py`; trang ĐÚNG ngày cho kết quả y hệt bản cũ):
  (1) `_ngay_trang(target_date, chu)` → True khớp · False lệch · None không đọc được ngày (nhận D/M · D/M/YYYY · D-M-YYYY · YYYY-MM-DD)
      + `_bo_nguon_ngay(...)` ghi nhật ký `[NGAY_LECH]` / `[NGAY_CHUA_XAC_MINH]` rồi báo bỏ;
  (2) xskt MN/MT: ô đầu hàng tiêu đề («Thứ X DD/MM») phải KHỚP;   (3) xskt MB: tiêu đề «XSMB ngày DD/MM» trước bảng phải KHỚP;
  (4) minhngoc MN/MT · (5) minhngoc MB: bảng bọc chỉ nhận khi ô «ngay» KHỚP (không ngày ⇒ bỏ bảng — trước: giữ ⇒ trộn bảng 7 ngày);
  (6) xsdp MN/MT · (7) xsdp MB: tiêu đề h1–h4 ngay trước bảng («XSMN … 11/12/2026») phải KHỚP.
  Không nguồn nào khớp ⇒ `scrape_region` trả ([], lỗi) ⇒ vòng thử lại có sẵn của job cào (`scheduler.py:1500-1553`: 30 lượt, 30 giây × 5 rồi
  60 giây ≈ 27,5 phút) ⇒ hết lượt thì `[NO_RESULT_AFTER_RETRY]`, dự đoán vẫn còn, chưa dò kết quả — KHÔNG lấy số chưa xác minh.

    python va_539c2.py --thu      ⇒ thử chặn trên BẢN CHÉP TẠM (không đụng web/backend, không ghi DB, không gọi mạng)
"""
import hashlib
import importlib.util
import os
import re
import shutil
import sys
import tempfile
import time
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BE = os.path.join(REPO, "web", "backend")
TRANG_1012 = os.path.join(REPO, "docs", "phien_20261206", "chi_thi_1012", "fu539c", "trang")
TRANG_1212 = os.path.join(REPO, "docs", "phien_20261206", "chi_thi_1212", "trang")
TRANG_NAY = os.path.join(HERE, "trang")

HAM_MOI = r'''def _ngay_trang(target_date: datetime, chu: str) -> Optional[bool]:
    """FU-539c v2: ngày đầu tiên trong `chu` so với ngày đích ⇒ True khớp · False lệch · None không đọc được ngày.
    Nhận «D/M» · «D/M/YYYY» · «D-M-YYYY» · «YYYY-MM-DD»."""
    chu = chu or ""
    m = re.search(r"(?<!\d)(\d{4})-(\d{1,2})-(\d{1,2})(?!\d)", chu)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (target_date.year, target_date.month, target_date.day)
    m = re.search(r"(?<!\d)(\d{1,2})[/-](\d{1,2})(?:[/-](\d{4}))?(?!\d)", chu)
    if not m:
        return None
    if m.group(3) and int(m.group(3)) != target_date.year:
        return False
    return (int(m.group(1)), int(m.group(2))) == (target_date.day, target_date.month)


def _bo_nguon_ngay(nguon: str, region: str, target_date: datetime, kq: Optional[bool], chu: str) -> bool:
    """FU-539c v2: True ⇒ bỏ nguồn này ở lượt cào này. CHỈ dùng trang có ngày KHỚP; lệch ngày hoặc không xác minh được đều bỏ."""
    if kq is True:
        return False
    nhan = "NGAY_LECH" if kq is False else "NGAY_CHUA_XAC_MINH"
    logger.warning(f"[{nguon}] [{nhan}] {region} ngày đích {target_date:%d/%m/%Y}: {(chu or '')[:60]!r} ⇒ bỏ nguồn này lượt cào này")
    return True


def parse_xskt_mn_mt(target_date: datetime, soup: BeautifulSoup,
'''

KHOI_NGAY_MINHNGOC_CU = '''        # Verify date
        date_cell = wrapper_table.find("td", class_="ngay")
        if date_cell:
            match = re.search(r"(\\d{2}/\\d{2}/\\d{4})", date_cell.get_text(" ", strip=True))
            if match:
                try:
                    actual_date = datetime.strptime(match.group(1), "%d/%m/%Y")
                    if actual_date.date() != target_date.date():
                        continue
                except ValueError:
                    pass
'''


def khoi_ngay_minhngoc_moi(mien_bieu_thuc: str) -> str:
    return (
        "        # Verify date — FU-539c v2: chỉ nhận bảng có ô «ngay» KHỚP ngày đích; không đọc được ngày ⇒ bỏ bảng\n"
        "        # (trước: giữ ⇒ trang mất ô ngày sẽ trộn kết quả cả 7 ngày trên cùng trang).\n"
        "        date_cell = wrapper_table.find(\"td\", class_=\"ngay\")\n"
        "        _chu_ngay = date_cell.get_text(\" \", strip=True) if date_cell else \"\"\n"
        "        _kq_ngay = _ngay_trang(target_date, _chu_ngay)\n"
        "        if _kq_ngay is not True:\n"
        "            if _kq_ngay is None:\n"
        f"                _bo_nguon_ngay(\"minhngoc\", {mien_bieu_thuc}, target_date, None, _chu_ngay)\n"
        "            continue\n"
    )


SUA = [
    # (1) hai hàm mới — chèn ngay trước parse_xskt_mn_mt
    ("def parse_xskt_mn_mt(target_date: datetime, soup: BeautifulSoup,\n", HAM_MOI),
    # (2) xskt MN/MT — ô đầu hàng tiêu đề phải khớp
    ("    header_cells = rows[0].find_all([\"th\", \"td\"])\n    stations: List[str] = []\n",
     "    header_cells = rows[0].find_all([\"th\", \"td\"])\n"
     "    # FU-539c v2: ô đầu hàng tiêu đề ghi «Thứ X DD/MM» — chỉ nhận khi KHỚP ngày đích (trang «21/09/2026» từng chứa bảng 20/07 — V11335).\n"
     "    _chu_ngay = header_cells[0].get_text(\" \", strip=True) if header_cells else \"\"\n"
     "    if _bo_nguon_ngay(\"xskt\", region, target_date, _ngay_trang(target_date, _chu_ngay), _chu_ngay):\n"
     "        return []\n"
     "    stations: List[str] = []\n"),
    # (3) xskt MB — tiêu đề «XSMB ngày DD/MM» trước bảng phải khớp
    ("    rows = table.find_all(\"tr\")\n    weekday_info = MB_WEEKDAY_INFO[target_date.weekday()]\n",
     "    # FU-539c v2: tiêu đề «XSMB ngày DD/MM» gần nhất TRƯỚC bảng MB phải KHỚP ngày đích (trang «8/12/2026» từng chứa bảng «XSMB ngày 01/09» — V11338).\n"
     "    _tieu_de_mb = table.find_previous(string=re.compile(r\"XSMB\\s+ngày\\s+\\d{1,2}/\\d{1,2}\"))\n"
     "    _chu_ngay = str(_tieu_de_mb).split(\"ngày\", 1)[1] if _tieu_de_mb is not None else \"\"\n"
     "    if _bo_nguon_ngay(\"xskt\", \"MB\", target_date, _ngay_trang(target_date, _chu_ngay), str(_tieu_de_mb or \"\")):\n"
     "        return []\n"
     "\n"
     "    rows = table.find_all(\"tr\")\n    weekday_info = MB_WEEKDAY_INFO[target_date.weekday()]\n"),
    # (4) minhngoc MN/MT
    (KHOI_NGAY_MINHNGOC_CU + "\n        # Find all province tables\n",
     khoi_ngay_minhngoc_moi("region") + "\n        # Find all province tables\n"),
    # (5) minhngoc MB
    (KHOI_NGAY_MINHNGOC_CU + "\n        # Parse prizes directly from wrapper_table (new structure)\n",
     khoi_ngay_minhngoc_moi("\"MB\"") + "\n        # Parse prizes directly from wrapper_table (new structure)\n"),
    # (6) xsdp MN/MT — tiêu đề trước bảng phải khớp
    ("    if not table:\n        logger.warning(f\"[xsdp] No table found for {region}\")\n        return []\n",
     "    if not table:\n        logger.warning(f\"[xsdp] No table found for {region}\")\n        return []\n"
     "\n"
     "    # FU-539c v2: xsdp chưa từng soát ngày — tiêu đề h1–h4 ngay trước bảng («XSMN » … » XSMN 11/12/2026») phải KHỚP ngày đích.\n"
     "    _tieu_de = table.find_previous([\"h1\", \"h2\", \"h3\", \"h4\"])\n"
     "    _chu_ngay = _tieu_de.get_text(\" \", strip=True) if _tieu_de else \"\"\n"
     "    if _bo_nguon_ngay(\"xsdp\", region, target_date, _ngay_trang(target_date, _chu_ngay), _chu_ngay):\n"
     "        return []\n"),
    # (7) xsdp MB
    ("    table = soup.find(\"table\", class_=lambda c: c and \"table-xsmb\" in\n"
     "                       (\" \".join(c) if isinstance(c, list) else c))\n"
     "    if not table:\n        return []\n",
     "    table = soup.find(\"table\", class_=lambda c: c and \"table-xsmb\" in\n"
     "                       (\" \".join(c) if isinstance(c, list) else c))\n"
     "    if not table:\n        return []\n"
     "\n"
     "    # FU-539c v2: tiêu đề h1–h4 ngay trước bảng («XSMB » … » XSMB 11/12/2026») phải KHỚP ngày đích.\n"
     "    _tieu_de = table.find_previous([\"h1\", \"h2\", \"h3\", \"h4\"])\n"
     "    _chu_ngay = _tieu_de.get_text(\" \", strip=True) if _tieu_de else \"\"\n"
     "    if _bo_nguon_ngay(\"xsdp\", \"MB\", target_date, _ngay_trang(target_date, _chu_ngay), _chu_ngay):\n"
     "        return []\n"),
]


def ap(goc: str) -> str:
    moi = goc
    for i, (a, b) in enumerate(SUA, 1):
        assert moi.count(a) == 1, f"chỗ sửa ({i}) đếm {moi.count(a)} lần: {a[:70]!r}"
        moi = moi.replace(a, b)
    return moi


def nap(ten: str, p: str):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def doc(p: str) -> str:
    return open(p, encoding="utf-8").read()


# ── trang xsdp giả lập cấu trúc trang CÙNG NGÀY (span id «{MÃ}_prize_{giải}_item_{i}») — trang lưu trữ xsdp không có span id nên bộ phân tích
#    production ra 0 đài (V11335); tiêu đề lấy đúng dạng trang thật «XSMB » XSMB Thứ 6 » XSMB 11/12/2026».
def trang_xsdp_gia(M, mien: str, tieu_de: str) -> str:
    the_tieu_de = f"<h2>{tieu_de}</h2>" if tieu_de is not None else ""
    if mien == "MB":
        o = []
        for k, ten in M.XSDP_PRIZE_MAP_MB.items():
            n, so = M.PRIZE_INFO_MB.get(ten, (1, 5))
            o.append("<tr><td>" + k + "</td><td>" + "".join(
                f'<span id="mb_prize_{k}_item_{i}">{str(12345 + 7 * i + len(k))[-so:].zfill(so)}</span>' for i in range(n)) + "</td></tr>")
        return f'<html><body>{the_tieu_de}<table class="table table-bordered table-striped table-xsmb">{"".join(o)}</table></body></html>'
    dai = [("VL", "Vĩnh Long"), ("BD", "Bình Dương"), ("TV", "Trà Vinh")] if mien == "MN" else [("GL", "Gia Lai"), ("NT", "Ninh Thuận")]
    lop = "table-xsmn livetn4" if mien == "MN" else "table-xsmn livetn3"
    dau = "<tr><th>Giải</th>" + "".join(f"<th><a>{t}</a></th>" for _m, t in dai) + "</tr>"
    o = []
    for k, ten in M.XSDP_PRIZE_MAP_MN_MT.items():
        n, so = M.PRIZE_INFO_MN_MT.get(ten, (1, 5))
        o.append("<tr><td>" + k + "</td>" + "".join(
            "<td>" + "".join(f'<span id="{ma}_prize_{k}_item_{i}">{str(54321 + 11 * i + j)[-so:].zfill(so)}</span>' for i in range(n)) + "</td>"
            for j, (ma, _t) in enumerate(dai)) + "</tr>")
    return f'<html><body>{the_tieu_de}<table class="table {lop}">{dau}{"".join(o)}</table></body></html>'


def thu() -> int:
    from bs4 import BeautifulSoup
    p_goc = os.path.join(BE, "scraper.py")
    goc = open(p_goc, encoding="utf-8", newline="").read()
    sha = hashlib.sha256(goc.encode("utf-8")).hexdigest()
    tam = tempfile.mkdtemp(prefix="va539c2_")
    cwd = os.getcwd()
    os.chdir(tam)  # scraper.py mở FileHandler('scraper.log') theo thư mục đang đứng — giữ nó trong thư mục tạm
    sys.path.insert(0, BE)
    try:
        for ten, nd in (("scraper_cu_539c2.py", goc), ("scraper_moi_539c2.py", ap(goc))):
            with open(os.path.join(tam, ten), "w", encoding="utf-8", newline="") as fh:
                fh.write(nd)
        CU = nap("scraper_cu_539c2", os.path.join(tam, "scraper_cu_539c2.py"))
        MOI = nap("scraper_moi_539c2", os.path.join(tam, "scraper_moi_539c2.py"))
        ghi_loi = []
        for M in (CU, MOI):  # không ghi data/scrape_failures.log của kho
            M._log_scrape_fail = lambda d, r, e, _g=ghi_loi: _g.append((d.strftime("%Y-%m-%d"), r, e))

        def chay(M, ngay, mien, h, nguon):
            t = datetime.strptime(ngay, "%Y-%m-%d")
            s = BeautifulSoup(h, "html.parser")
            if nguon == "xskt":
                return M.parse_xskt_mn_mt(t, s, mien) if mien != "MB" else M.parse_xskt_mb(t, s)
            if nguon == "minhngoc":
                return M.parse_mn_mt_results(t, s, mien) if mien != "MB" else M.parse_mb_results(t, s)
            return M.parse_xsdp_mn_mt(t, s, mien) if mien != "MB" else M.parse_xsdp_mb(t, s)

        ca, L = [], []

        def tom(kq):
            return f"{len(kq)} đài" + (f" ({', '.join(sorted(x['station'] for x in kq))})" if kq else "")

        def ca_thu(ma, mo_ta, ngay, mien, nguon, h, mong_moi, mong_cu=None):
            cu, moi = chay(CU, ngay, mien, h, nguon), chay(MOI, ngay, mien, h, nguon)
            if mong_moi == "BO":
                dat = moi == []
            elif mong_moi == "GIU_NHU_CU":
                dat = moi == cu and len(cu) > 0
            else:
                raise ValueError(mong_moi)
            if mong_cu == "CU_MU":  # bản cũ nhận nhầm — chứng minh ca này là lỗ hổng thật của bản cũ
                dat = dat and len(cu) > 0
            ca.append((ma, dat))
            L.append(f"  {ma} {'ĐẠT' if dat else 'TRƯỢT'} · {mo_ta} · bản cũ {tom(cu)} · bản 2 {tom(moi)} · mong bản 2 {mong_moi}"
                     + (" · bản cũ phải nhận nhầm" if mong_cu == "CU_MU" else ""))
            return cu, moi

        def sua(h, a, b, toan_bo=False):
            assert h.count(a) >= 1, a
            return h.replace(a, b) if toan_bo else h.replace(a, b, 1)

        L.append(f"FU-539c BẢN 2 — THỬ CHẶN trên bản chép tạm `scraper.py` (sha {sha[:16]}) + 7 chỗ sửa · CHƯA CÀI · không gọi mạng, không ghi DB")
        L.append("")
        L.append("A. xskt — các ca của bản 1 (trang thật) + ca TRANG MẤT NGÀY bản 1 bỏ ngỏ")
        x21 = {m: doc(os.path.join(TRANG_1012, f"xskt_2026-09-21_{m}.html")) for m in ("MN", "MT", "MB")}
        x09 = {m: doc(os.path.join(TRANG_1012, f"xskt_2026-12-09_{m}.html")) for m in ("MN", "MT", "MB")}
        x08mb = doc(os.path.join(TRANG_1212, "xskt_2026-12-08_MB.html"))
        ca_thu("A1", "trang xskt «21/09» MN (nội dung 20/07)", "2026-09-21", "MN", "xskt", x21["MN"], "BO", "CU_MU")
        ca_thu("A2", "trang xskt «21/09» MT (nội dung 20/07)", "2026-09-21", "MT", "xskt", x21["MT"], "BO", "CU_MU")
        ca_thu("A3", "trang xskt «21/09» MB (tiêu đề đúng 21/09)", "2026-09-21", "MB", "xskt", x21["MB"], "GIU_NHU_CU")
        ca_thu("A4", "trang xskt 09/12 MN (đúng ngày)", "2026-12-09", "MN", "xskt", x09["MN"], "GIU_NHU_CU")
        ca_thu("A5", "trang xskt 09/12 MT (đúng ngày)", "2026-12-09", "MT", "xskt", x09["MT"], "GIU_NHU_CU")
        ca_thu("A6", "trang xskt 09/12 MB (đúng ngày)", "2026-12-09", "MB", "xskt", x09["MB"], "GIU_NHU_CU")
        ca_thu("A7", "trang xskt «8/12» MB chứa bảng «XSMB ngày 01/09» (ca thật thứ hai — V11338)", "2026-12-08", "MB", "xskt", x08mb, "BO", "CU_MU")
        ca_thu("A8", "trang 21/09 MN, ngày đích 20/07 (đúng nội dung) ⇒ nhận", "2026-07-20", "MN", "xskt", x21["MN"], "GIU_NHU_CU")
        ca_thu("A9", "giả lập: ô tiêu đề MN 09/12 MẤT NGÀY («Thứ 4<br>09/12» → «Thứ 4<br>»)", "2026-12-09", "MN", "xskt",
               sua(x09["MN"], "Thứ 4</a><br>09/12", "Thứ 4</a><br>"), "BO", "CU_MU")
        ca_thu("A10", "giả lập: trang MB 09/12 MẤT tiêu đề «XSMB ngày 09/12»", "2026-12-09", "MB", "xskt",
               sua(x09["MB"], "XSMB ngày 09/12", "XSMB hôm nay", toan_bo=True), "BO", "CU_MU")

        L.append("")
        L.append("B. minhngoc — trang thật 11/12 (7 bảng bọc 05 → 11/12 trên cùng trang) + ca mất ô ngày")
        mg = {m: doc(os.path.join(TRANG_NAY, f"minhngoc_2026-12-11_{m}.html")) for m in ("MN", "MT", "MB")}
        for i, m in enumerate(("MN", "MT", "MB"), 1):
            ca_thu(f"B{i}", f"trang minhngoc 11/12 {m} (đúng ngày)", "2026-12-11", m, "minhngoc", mg[m], "GIU_NHU_CU")
        # xoá chuỗi ngày trong MỌI ô «ngay» (thẻ <a> giữ, chữ ngày bỏ) ⇒ bản cũ không đọc được ngày ⇒ nhận MỌI bảng bọc trên trang
        def mat_ngay_minhngoc(h):
            s = BeautifulSoup(h, "html.parser")
            for td in s.find_all("td", class_="ngay"):
                for a in td.find_all("a"):
                    a.string = "Xem kết quả"
                    a["title"] = ""
                for sp in td.find_all("span", class_="tngay"):
                    for ch in list(sp.children):
                        if isinstance(ch, str):
                            ch.replace_with("")
            return str(s)
        ca_thu("B4", "giả lập: trang minhngoc 11/12 MN MẤT chữ ngày ở 7 ô «ngay» ⇒ bản cũ trộn 7 ngày", "2026-12-11", "MN", "minhngoc",
               mat_ngay_minhngoc(mg["MN"]), "BO", "CU_MU")
        ca_thu("B5", "giả lập: trang minhngoc 11/12 MB MẤT chữ ngày ⇒ bản cũ lấy bảng bọc đầu tiên", "2026-12-11", "MB", "minhngoc",
               mat_ngay_minhngoc(mg["MB"]), "BO", "CU_MU")
        cu_b4 = chay(CU, "2026-12-11", "MN", mat_ngay_minhngoc(mg["MN"]), "minhngoc")
        L.append(f"     (B4 bản cũ nhận {len(cu_b4)} đài từ 7 ngày khác nhau dưới nhãn 11/12 — ĐB đầu: {[r['prizes'].get('Giải Đặc Biệt') for r in cu_b4[:6]]})")
        ca_thu("B6", "trang minhngoc 11/12 MT, ngày đích 12/12 (trang chưa có ngày đó) ⇒ bỏ ở cả hai bản", "2026-12-12", "MT", "minhngoc",
               mg["MT"], "BO")

        L.append("")
        L.append("C. xosodaiphat — trang lưu trữ thật (đọc ngày ở tiêu đề) + trang giả lập cấu trúc cùng ngày (span id)")
        xd = {m: doc(os.path.join(TRANG_NAY, f"xsdp_2026-12-11_{m}.html")) for m in ("MN", "MT", "MB")}
        for m in ("MN", "MT", "MB"):
            s = BeautifulSoup(xd[m], "html.parser")
            bang = s.find("table", class_=lambda c: c and (f"table-xs{'mb' if m == 'MB' else 'mn'}") in (" ".join(c) if isinstance(c, list) else c))
            td = bang.find_previous(["h1", "h2", "h3", "h4"]).get_text(" ", strip=True)
            kq = [MOI._ngay_trang(datetime(2026, 12, 11), td) is True, MOI._ngay_trang(datetime(2026, 12, 10), td) is False]
            ca.append((f"C0{m}", all(kq)))
            L.append(f"  C0{m} {'ĐẠT' if all(kq) else 'TRƯỢT'} · tiêu đề thật trước bảng {m}: {td!r} ⇒ đích 11/12 khớp · đích 10/12 lệch: {kq}")
        for m in ("MN", "MT", "MB"):
            vt = {"MN": "XSMN", "MT": "XSMT", "MB": "XSMB"}[m]
            ca_thu(f"C1{m}", f"giả lập xsdp {m} tiêu đề «{vt} » … » {vt} 11/12/2026», đích 11/12", "2026-12-11", m, "xsdp",
                   trang_xsdp_gia(MOI, m, f"{vt} » {vt} Thứ 6 » {vt} 11/12/2026"), "GIU_NHU_CU")
            ca_thu(f"C2{m}", f"giả lập xsdp {m} tiêu đề NGÀY KHÁC 10/12/2026, đích 11/12", "2026-12-11", m, "xsdp",
                   trang_xsdp_gia(MOI, m, f"{vt} » {vt} Thứ 5 » {vt} 10/12/2026"), "BO", "CU_MU")
            ca_thu(f"C3{m}", f"giả lập xsdp {m} KHÔNG có tiêu đề, đích 11/12", "2026-12-11", m, "xsdp", trang_xsdp_gia(MOI, m, None), "BO", "CU_MU")

        L.append("")
        L.append("D. hàm `_ngay_trang` — ca biên")
        t = datetime(2026, 1, 1)
        bien = [("Thứ 5 01/01", True), ("Thứ 4 31/12", False), ("Thứ 5", None), ("01/01/2025", False), ("1/1/2026", True),
                ("01-01-2026", True), ("2026-01-01", True), ("2025-12-31", False), ("Ngày: 01/01/2026 10MN-1MN-9MN", True),
                ("10MN-1MN-9MN", None), ("", None), (None, None)]
        sai = [(c, k, MOI._ngay_trang(t, c)) for c, k in bien if MOI._ngay_trang(t, c) is not k]
        ca.append(("D1", not sai))
        L.append(f"  D1 {'ĐẠT' if not sai else 'TRƯỢT'} · {len(bien)} ca (khớp · qua năm · không ngày ⇒ None · khác năm · không số 0 đầu · gạch ngang · ISO · "
                 f"mã vé MB không bị đọc thành ngày){'' if not sai else ' · SAI: ' + repr(sai)}")

        L.append("")
        L.append("E. `scrape_region` đầu-cuối (song song 3 nguồn, nguồn trả về TRƯỚC thắng) — thay hàm TẢI TRANG bằng trang đã lưu, có độ trễ cố định")

        def dat_nguon(M, mg_h, xk_h, xd_h, tre=(0.6, 0.05, 0.3)):
            def f_mg(_t, _r):
                time.sleep(tre[0])
                return mg_h

            def f_xk(_t, _r):
                time.sleep(tre[1])
                return xk_h

            def f_xd(_t, _r):
                time.sleep(tre[2])
                return xd_h
            M.fetch_page_html, M.fetch_xskt_html, M.fetch_xsdp_html = f_mg, f_xk, f_xd

        def e2e(ma, mo_ta, ngay, mien, nguon_h, mong):
            out = {}
            for nhan, M in (("cu", CU), ("moi", MOI)):
                dat_nguon(M, *nguon_h)
                ghi_loi.clear()
                kq, loi = M.scrape_region(datetime.strptime(ngay, "%Y-%m-%d"), mien)
                out[nhan] = (kq, loi, list(ghi_loi))
            (kc, _lc, _gc), (km, lm, gm) = out["cu"], out["moi"]
            db = lambda kq: sorted((r["station"], r["prizes"].get("Giải Đặc Biệt")) for r in kq)  # noqa: E731
            if mong[0] == "LAY":
                dat = db(km) == mong[1]
            else:
                dat = km == [] and lm is not None and len(gm) == 1
            ca.append((ma, dat))
            L.append(f"  {ma} {'ĐẠT' if dat else 'TRƯỢT'} · {mo_ta}")
            L.append(f"       bản cũ ⇒ {db(kc)}")
            L.append(f"       bản 2  ⇒ {db(km) if km else 'KHÔNG LẤY SỐ · lỗi: ' + repr(lm)[:110] + ' · ghi sổ cào hỏng ' + str(len(gm)) + ' lần'}")

        mg_mb_db = sorted((r["station"], r["prizes"].get("Giải Đặc Biệt")) for r in chay(CU, "2026-12-11", "MB", mg["MB"], "minhngoc"))
        x08_trang = x08mb  # trang xskt có bảng MB 01/09 — đem làm «xskt trả nhầm ngày» cho đích 11/12
        e2e("E1", "MB 11/12: minhngoc đúng ngày (chậm 0,6 giây) · xskt trả trang bảng ngày khác (nhanh 0,05 giây) · xsdp tiêu đề ngày khác (0,3 giây)",
            "2026-12-11", "MB", (mg["MB"], x08_trang, trang_xsdp_gia(MOI, "MB", "XSMB » XSMB Thứ 5 » XSMB 10/12/2026")), ("LAY", mg_mb_db))
        e2e("E2", "MB 11/12: minhngoc MẤT ô ngày · xskt MẤT tiêu đề · xsdp KHÔNG tiêu đề ⇒ không nguồn nào xác minh được",
            "2026-12-11", "MB", (mat_ngay_minhngoc(mg["MB"]), sua(x09["MB"], "XSMB ngày 09/12", "XSMB hôm nay", toan_bo=True),
                                 trang_xsdp_gia(MOI, "MB", None)), ("KHONG_LAY",))
        mg_mn_db = sorted((r["station"], r["prizes"].get("Giải Đặc Biệt")) for r in chay(CU, "2026-12-11", "MN", mg["MN"], "minhngoc"))
        e2e("E3", "MN 11/12: minhngoc đúng ngày (chậm) · xskt trang «21/09» bảng 20/07 (nhanh) · xsdp không tiêu đề",
            "2026-12-11", "MN", (mg["MN"], x21["MN"], trang_xsdp_gia(MOI, "MN", None)), ("LAY", mg_mn_db))

        L.append("")
        L.append("F. không nguồn nào xác minh được ⇒ hệ làm gì (đọc mã, không chạy job): `scheduler.py:1507-1553` gọi lại `scrape_region` tối đa 30 lượt "
                 "(30 giây × 5 rồi 60 giây ≈ 27,5 phút); hết lượt ⇒ nhật ký `[NO_RESULT_AFTER_RETRY]` + `_record_draw_availability(notes='no_result_after_retry')`, "
                 "KHÔNG ghi `lottery_results`, dự đoán vẫn còn, chưa dò. Đường cào lại tay (`main.py:6963` · `scheduler.py:1280`) cũng qua `scrape_region` ⇒ cùng cổng ngày.")
        dat = sum(1 for _m, d in ca if d)
        L.append("")
        L.append(f"THU_539C2={'DAT' if dat == len(ca) else 'TRUOT'} · {dat}/{len(ca)} ca · scraper.py sha {sha[:16]}")
    finally:
        os.chdir(cwd)
        shutil.rmtree(tam, ignore_errors=True)
    txt = "\n".join(L) + "\n"
    print(txt)
    p = os.path.join(HERE, "va_539c2_thu_out.txt")
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)
    return 0 if dat == len(ca) else 1


if __name__ == "__main__":
    if "--thu" in sys.argv:
        sys.exit(thu())
    print(__doc__)
    sys.exit(2)
