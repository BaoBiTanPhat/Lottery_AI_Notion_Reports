# -*- coding: utf-8 -*-
"""FU-539 — ĐỀ XUẤT, CHƯA CÀI (chờ owner, đi CÙNG lần cài 539c v2): cuộc đua ba nguồn lấy kết quả NHIỀU ĐÀI NHẤT thay vì kết quả về TRƯỚC.

Vì sao (đo 12/12/2026, `soat_cao_1212_out.txt` · `soat_dua_nguon_thieu_dai_out.txt`):
  · `scrape_region` (`scraper.py:980-1004`) trả NGAY kết quả không rỗng đầu tiên. Lúc đang xổ, xosodaiphat về nhanh nhất nhưng mới có MỘT PHẦN
    số đài ⇒ cổng đếm đài của job cào (`scheduler.py:1508-1513`, D1) chặn, chờ 30–60 giây rồi đua lại — và xsdp lại thắng với kết quả thiếu.
  · 12/12 MN: xsdp thắng 6 lượt liền (1/4 · 3/4 ×5); trang xskt chụp 16:40:08 đã đủ 4 đài; DB ghi 16:41:49 (khung 16:30–16:42).
    06 → 12/12: 3/21 miền-ngày có lượt thiếu đài, 10/10 lượt thiếu do xsdp thắng, 0 lần ghi DB ngoài khung; kẹt lâu nhất ≤ 426 giây (cận trên).
  · Số KHÔNG sai (cổng D1 chặn đúng) — chỉ CHẬM. Rủi ro: ngày ba nguồn cùng chậm, lượt ghi trượt khỏi khung.

Sửa (1 chỗ, khối trả kết quả trong cuộc đua): có kết quả không rỗng đầu tiên ⇒ chờ các nguồn còn lại (tối đa 12 giây, như `future.result(timeout=12)`),
gom mọi kết quả không rỗng, chọn NHIỀU ĐÀI NHẤT; bằng nhau ⇒ giữ nguồn về TRƯỚC (y như nay).
  · Không tốn thêm thời gian thực: khối `with ThreadPoolExecutor(...)` khi `return` vẫn gọi `shutdown(wait=True)` ⇒ hàm vốn đã chờ cả ba yêu cầu
    xong mới trả (nhật ký 12/12: [SCRAPE_OK] 16:34:39,447 → bộ lập lịch nhận 16:34:43). Phép T5 dưới đây đo điều này trên bản chép.
  · Dòng nhật ký giữ nguyên đầu «[SCRAPE_OK] {miền} {ngày}: source=… stations=…», thêm «candidates=[(nguồn, số đài), …]» ở cuối.
  · Áp được trên bản đang chạy VÀ trên bản 539c v2 (không đụng chỗ v2 sửa).

    python va_dua_du_dai.py --thu   ⇒ thử trên BẢN CHÉP TẠM (không đụng web/backend, không ghi DB, không gọi mạng) ⇒ va_dua_du_dai_thu_out.txt
"""
import hashlib
import importlib.util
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
SHA_DUNG = "dd6b3c448b420d32"   # scraper.py đang phục vụ (soát máy chủ 12/12)

CU = (
    "                    if results:\n"
    "                        _elapsed = _scrape_time.time() - _scrape_start\n"
    "                        logger.info(\n"
    "                            f\"[SCRAPE_OK] {region} {target_date:%d/%m/%Y}: \"\n"
    "                            f\"source={source_tag} stations={len(results)} \"\n"
    "                            f\"elapsed={_elapsed:.1f}s (concurrent first-success)\"\n"
    "                        )\n"
    "                        # Cancel remaining futures\n"
    "                        for f in futures:\n"
    "                            f.cancel()\n"
    "                        return results, None\n"
)
MOI = (
    "                    if results:\n"
    "                        # FU-539 (đủ đài): nguồn về TRƯỚC có thể mới có MỘT PHẦN số đài lúc đang xổ — chờ các nguồn còn lại (tối đa 12 giây;\n"
    "                        # khối `with` vốn đã chờ chúng khi return), chọn kết quả NHIỀU ĐÀI NHẤT; bằng nhau ⇒ giữ nguồn về trước.\n"
    "                        _ung = [(source_tag, results)]\n"
    "                        try:  # gom theo THỨ TỰ VỀ (as_completed) ⇒ bằng đài thì nguồn về trước thắng\n"
    "                            for f in as_completed([f for f in futures if f is not future], timeout=12):\n"
    "                                try:\n"
    "                                    _t2, _r2, _e2 = f.result(timeout=0)\n"
    "                                except Exception:\n"
    "                                    continue\n"
    "                                if _r2:\n"
    "                                    _ung.append((_t2, _r2))\n"
    "                        except Exception:  # hết 12 giây: chọn trong số đã về\n"
    "                            pass\n"
    "                        source_tag, results = max(_ung, key=lambda x: len(x[1]))\n"
    "                        _elapsed = _scrape_time.time() - _scrape_start\n"
    "                        logger.info(\n"
    "                            f\"[SCRAPE_OK] {region} {target_date:%d/%m/%Y}: \"\n"
    "                            f\"source={source_tag} stations={len(results)} \"\n"
    "                            f\"elapsed={_elapsed:.1f}s (concurrent most-stations) \"\n"
    "                            f\"candidates={[(t, len(r)) for t, r in _ung]}\"\n"
    "                        )\n"
    "                        for f in futures:\n"
    "                            f.cancel()\n"
    "                        return results, None\n"
)


def ap(goc: str) -> str:
    assert goc.count(CU) == 1, f"khối trả kết quả đua đếm {goc.count(CU)} lần"
    return goc.replace(CU, MOI)


def nap(ten: str, p: str):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def ghi(p, txt):
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def thu() -> int:
    goc = open(os.path.join(BE, "scraper.py"), encoding="utf-8", newline="").read()
    sha = hashlib.sha256(goc.encode("utf-8")).hexdigest()
    V2 = nap("va_539c2_dua", os.path.join(HERE, "va_539c2.py"))
    v2 = V2.ap(goc)
    ban = {"cu": goc, "v2": v2, "v2_du_dai": ap(v2), "du_dai": ap(goc)}
    tam = tempfile.mkdtemp(prefix="va_dua_du_dai_")
    cwd = os.getcwd()
    os.chdir(tam)   # scraper.py mở FileHandler('scraper.log') theo thư mục đang đứng — giữ trong thư mục tạm
    sys.path.insert(0, BE)
    L = [f"FU-539 đủ đài — thử trên bản chép (scraper.py sha {sha[:16]} · {'KHỚP máy chủ' if sha.startswith(SHA_DUNG) else 'KHÁC máy chủ'})"]
    ca = []
    try:
        M = {}
        for k, nd in ban.items():
            p = os.path.join(tam, f"scraper_{k}.py")
            with open(p, "w", encoding="utf-8", newline="") as fh:
                fh.write(nd)
            M[k] = nap(f"scraper_{k}_dua", p)
            M[k]._log_scrape_fail = lambda *a, **kw: None   # không ghi data/scrape_failures.log của kho
        # v2 + đủ đài giữ nguyên mọi chỗ v2 sửa (chỉ khác đúng khối đua)
        ca.append(("K1", ban["v2_du_dai"].replace(MOI, CU) == v2))
        L.append(f"  K1 {'ĐẠT' if ca[-1][1] else 'TRƯỢT'} · bản v2+đủ đài trừ khối đua = đúng bản v2")
        ca.append(("K2", ban["du_dai"].replace(MOI, CU) == goc))
        L.append(f"  K2 {'ĐẠT' if ca[-1][1] else 'TRƯỢT'} · bản đủ đài trừ khối đua = đúng bản đang chạy")

        def dai(n, nguon):
            return [{"station": f"Đài {i + 1}", "nguon": nguon, "prizes": {}, "tail_db": "00", "tail_g8": "00"} for i in range(n)]

        def gia(mod, kb):
            """kb: {nguồn: (trễ giây, số đài | 'LOI')} — thay ba hàm gọi mạng bằng nguồn giả."""
            def _cho(nguon):
                tre, n = kb[nguon]
                time.sleep(tre)
                if n == "LOI":
                    raise RuntimeError(f"{nguon} lỗi giả")
                return n
            mod.fetch_page_html = lambda d, r: "<html></html>" if _cho("minhngoc") else None
            mod.parse_mn_mt_results = lambda d, s, r: dai(kb["minhngoc"][1], "minhngoc")
            mod.parse_mb_results = lambda d, s: dai(kb["minhngoc"][1], "minhngoc")
            mod.scrape_xskt = lambda d, r: ((dai(_cho("xskt"), "xskt"), None) if kb["xskt"][1] else (_cho("xskt") or [], "rỗng"))
            mod.scrape_xsdp = lambda d, r: ((dai(_cho("xsdp"), "xsdp"), None) if kb["xsdp"][1] else (_cho("xsdp") or [], "rỗng"))

        def chay(k, kb):
            mod = M[k]
            gia(mod, kb)
            t0 = time.time()
            kq, loi = mod.scrape_region(datetime(2026, 12, 12), "MN")
            return kq, loi, time.time() - t0

        def tom(kq):
            return f"{len(kq)} đài từ {kq[0]['nguon']}" if kq else "rỗng"

        CA = [
            ("T1", "xsdp về trước 3 đài · xskt 4 đài · minhngoc 4 đài (ca 12/12)",
             {"xsdp": (0.05, 3), "xskt": (0.30, 4), "minhngoc": (0.60, 4)}, ("xsdp", 3), ("xskt", 4)),
            ("T2", "cả ba đủ 4 đài ⇒ giữ nguồn về trước (y như nay)",
             {"xsdp": (0.05, 4), "xskt": (0.30, 4), "minhngoc": (0.60, 4)}, ("xsdp", 4), ("xsdp", 4)),
            ("T3", "chỉ xsdp có dữ liệu (3 đài) ⇒ vẫn trả 3 đài (cổng D1 của job cào xử như nay)",
             {"xsdp": (0.05, 3), "xskt": (0.30, 0), "minhngoc": (0.60, 0)}, ("xsdp", 3), ("xsdp", 3)),
            ("T4", "một nguồn lỗi (ngoại lệ) ⇒ bỏ qua, chọn trong nguồn còn lại",
             {"xsdp": (0.05, 3), "xskt": (0.30, "LOI"), "minhngoc": (0.60, 4)}, ("xsdp", 3), ("minhngoc", 4)),
            ("T5", "minhngoc chậm 2 giây có 4 đài ⇒ đo thời gian thực bản cũ vs bản mới",
             {"xsdp": (0.05, 3), "xskt": (0.10, 0), "minhngoc": (2.00, 4)}, ("xsdp", 3), ("minhngoc", 4)),
        ]
        for ma, mo_ta, kb, mong_cu, mong_moi in CA:
            r = {k: chay(k, kb) for k in ("cu", "v2", "v2_du_dai", "du_dai")}

            def khop(x, mong):
                return bool(x[0]) and x[0][0]["nguon"] == mong[0] and len(x[0]) == mong[1]
            dat = khop(r["cu"], mong_cu) and khop(r["v2"], mong_cu) and khop(r["v2_du_dai"], mong_moi) and khop(r["du_dai"], mong_moi)
            them = ""
            if ma == "T5":
                lech = r["v2_du_dai"][2] - r["cu"][2]
                them = f" · thời gian thực cũ {r['cu'][2]:.2f}s · mới {r['v2_du_dai'][2]:.2f}s · chênh {lech:+.2f}s"
                dat = dat and r["cu"][2] >= 1.9 and abs(lech) < 0.3   # bản cũ cũng phải chờ nguồn chậm (shutdown(wait=True))
            ca.append((ma, dat))
            L.append(f"  {ma} {'ĐẠT' if dat else 'TRƯỢT'} · {mo_ta} · cũ {tom(r['cu'][0])} · v2 {tom(r['v2'][0])} · "
                     f"v2+đủ đài {tom(r['v2_du_dai'][0])} · đủ đài {tom(r['du_dai'][0])}{them}")
        # T6: cả ba rỗng ⇒ ([], lỗi «cả 3 nguồn đều thất bại») ở mọi bản — đường thử lại / NO_RESULT giữ nguyên
        kb = {"xsdp": (0.05, 0), "xskt": (0.10, 0), "minhngoc": (0.15, 0)}
        r = {k: chay(k, kb) for k in ("cu", "v2_du_dai")}
        dat = all(x[0] == [] and "cả 3 nguồn" in (x[1] or "") for x in r.values())
        ca.append(("T6", dat))
        L.append(f"  T6 {'ĐẠT' if dat else 'TRƯỢT'} · cả ba rỗng ⇒ ([], «cả 3 nguồn đều thất bại») ở bản cũ và bản mới")
    finally:
        os.chdir(cwd)
        shutil.rmtree(tam, ignore_errors=True)
    so = sum(d for _, d in ca)
    L.append(f"THU_DUA_DU_DAI={'DAT' if so == len(ca) else 'TRUOT'} · {so}/{len(ca)} ca")
    txt = "\n".join(L) + "\n"
    print(txt)
    ghi(os.path.join(HERE, "va_dua_du_dai_thu_out.txt"), txt)
    return 0 if so == len(ca) else 1


if __name__ == "__main__":
    if "--thu" in sys.argv:
        sys.exit(thu())
    print(__doc__)
