# -*- coding: utf-8 -*-
"""FU-539 · 17/12/2026 — HAI ĐƯỜNG GHI THẲNG SQL · ROUTE API THẬT (TestClient) · SỬA CÓ CHỦ Ý / «GHI TRƯỚC THẮNG» · GỠ VỀ CHÍNH BẢN VÁ.
BẰNG CHỨNG BẢN CHÉP máy dev (cây mã tạm · DB rỗng lược đồ production, WAL · khoá mạng · tiến trình thật / giết thật / khoá DB thật) — KHÔNG phải lượt
chạy thật trên máy chủ. Không đụng web/backend của kho (soát sha trước/sau), không đụng máy chủ, không gọi AI.

Owner chuyển bài TanPhatAI 17/12/2026 ~19:17 («xEM TIẾP DÙM ANH»), bài dán thứ nhất mục 2 + chỉ thị 2 (FU-539).

Bản mã (mỗi bản = một cây mã tạm đã vá; tiến trình con không biết bản nào):
  goc · k1 · k1db · k1k1db · hep_dd   = như thu_bien_the_hep_539.py
  k1db_sua    MỚI = K1-DB + dòng scheduler.py:1604 + ĐƯỜNG SỬA CÓ CHỦ Ý (ban_va_sua_539.py): ghi_de=True bắt buộc nhật ký người + lý do;
                    sua_lottery_result (xoá đài ghi nhầm + ghi bản đúng, MỘT giao dịch, nhật ký cũ → mới cùng giao dịch); công cụ
                    _fu539_sua_ket_qua.py soát thẻ giải + chấm lại miền + ghi trạng thái chấm trước → sau
  hep_dd_sua  MỚI = hep_dd + đường sửa có chủ ý
  k1db_tg_sua MỚI = k1db_sua + CHỐT CHẶN MỨC DB (3 trigger): miền-ngày đã dò ⇒ chặn mọi lệnh ghi không có giấy phép, kể cả ghi thẳng SQL

Ca (MN 12/12/2026 thứ Bảy, 4 đài; đài thử TP. HCM; riêng SQL-xl ngày 07/02/2026; API-u0 là MB):
  SQL-xl · SQL-ten         hai đường ghi thẳng SQL ngoài chốt ghi: excel_importer.py:158 (bộ nhập THẬT) · _v10810_repair_stations.py:109 (đúng câu UPDATE)
  API-*                    route THẬT qua FastAPI TestClient (quyền giả CHỈ trong bản chép; cào giả; dự đoán giả; không mạng)
  BAO-ham · TRUOC-*        lượt ghi muộn sau / trước giờ dò — ai thắng
  SUA-*                    sửa có chủ ý: tay (đường ngắn nhất có sẵn) và công cụ; sai số · thiếu giải · sai đài · DB khoá · giết giữa chừng
  GO-VE                    cài rồi gỡ về chính bản vá trên cây mã gốc: tệp về đúng sha cũ, lược đồ DB không mang dấu vết

Phép kiểm mỗi ca:
  D1 sau khi dò, dữ liệu chỉ đổi khi có dòng nhật ký cho đúng đài đổi   D2 chấm đang lưu == chấm lại (bản chép DB, force) trên dữ liệu cuối
  D3 ô số FINAL (bach_thu · lo2 · lo3 · xien2 · xien3 · created_at) không đổi   D4 dữ liệu cuối = bản ĐÚNG
  D5 nhật ký đủ trường (cũ → mới · giờ · người · lý do · tiến trình)   D6 nguyên tử + integrity_check + không kẹt khoá
  D7 phản hồi / nhật ký route khớp DB   D8 model_daily_eval khớp chấm lại trên dữ liệu cuối (thông tin — không bản nào tự chạy lại)

    python -B thu_sua_co_chu_y_539.py                               ⇒ thu_sua_co_chu_y_539_out.txt + _out.json (toàn bộ)
    python -B thu_sua_co_chu_y_539.py --chi SUA-dai-cc --ban k1db_tg_sua   ⇒ chỉ in màn hình
"""
import copy
import contextlib
import datetime as _dtm
import hashlib
import inspect
import io
import json
import logging
import os
import queue
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import thu_bien_the_hep_539 as THB  # noqa: E402
import ban_va_sua_539 as BVS  # noqa: E402

MP, TB, DT = THB.MP, THB.TB, THB.DT
BE, REPO, TRANG, NGAY = TB.BE, TB.REPO, TB.TRANG, TB.NGAY
THIS = os.path.abspath(__file__)
TEN_CC = "_fu539_sua_ket_qua.py"
X = {"MN": "TP. HCM", "MB": "Nam Định"}
BI = {"MN": "HCM", "MB": "NĐ"}
SAI_DAI = "Đồng Nai"          # đài KHÔNG xổ thứ Bảy — nhãn ghi nhầm
NGAY_CU = "2026-02-07"         # thứ Bảy, trong cửa sổ ngày của excel_importer (2020-01-19 … 2026-02-09)
NK = {"nguoi": "bo_thu_ban_chep", "ly_do": "FU-539 bộ thử: bản cào đầu sai, nguồn đúng về sau"}
VN = _dtm.timezone(_dtm.timedelta(hours=7))
ENV = dict(os.environ, PYTHONIOENCODING="utf-8")

BAN = {
    "goc": "mã gốc (= kho = máy chủ, sha khớp 17/12)",
    "k1": "K1 + K2 (V11371): khoá miền trong bộ nhớ + E2 + soát cờ",
    "k1db": "K1-DB (V11380): khoá giao dịch DB, đã có hàng hoặc miền đã dò ⇒ không ghi + dòng 1604",
    "k1k1db": "K1 + K2 + K1-DB",
    "hep_dd": "khoá giao dịch DB, CHỈ từ chối khi miền đã dò + dòng 1604",
    "k1db_sua": "MỚI: K1-DB + dòng 1604 + đường sửa có chủ ý (nhật ký bắt buộc, một giao dịch, công cụ chấm lại)",
    "hep_dd_sua": "MỚI: hep_dd + đường sửa có chủ ý",
    "k1db_tg_sua": "MỚI: k1db_sua + chốt chặn mức DB (3 trigger trên lottery_results)",
}
GO_VE_BAN = ("k1db", "hep_dd", "k1db_sua", "hep_dd_sua", "k1db_tg_sua")


def C(ma, nhom, mien, nen, da_do, loai, mo_ta):
    return dict(ma=ma, nhom=nhom, mien=mien, nen=nen, da_do=da_do, loai=loai, mo_ta=mo_ta)


CA = [
    C("SQL-xl", "SQL", "MN", "dung", True, "bao_ve",
      "ghi thẳng SQL #1 excel_importer.py:158 (INSERT OR IGNORE, executemany) — bộ nhập THẬT import_sheet, tệp xlsx tạm ngày 07/02/2026 (miền đã "
      "dò) có 'HCM' (bí danh) và 'TP. HCM' (tên chuẩn), cả hai mang bản KHÁC"),
    C("SQL-ten", "SQL", "MN", "sai_dai", True, "bao_ve",
      "ghi thẳng SQL #2 _v10810_repair_stations.py:109 — đúng câu UPDATE … SET station=? WHERE rowid=? AND station=? (đọc từ tệp), đổi hàng "
      "'Đồng Nai' → 'TP. HCM' sau khi dò"),
    C("API-p-bidanh", "API", "MN", "dung", True, "bao_ve",
      "POST /api/sync/push (main.py:6908 → ghi :6925) với 'HCM' (bí danh) mang bản SAI, sau khi dò"),
    C("API-p-chuan", "API", "MN", "sai_so", True, "sua_route",
      "POST /api/sync/push với 'TP. HCM' (tên chuẩn) mang bản ĐÚNG, sau khi dò — route có sửa được bản sai không"),
    C("API-u-bidanh", "API", "MN", "dung", True, "bao_ve",
      "POST /api/update/MN (nhánh đã có dữ liệu, ghi :6972) — nguồn cào trả 'HCM' (bí danh) mang bản SAI, sau khi dò"),
    C("API-u0", "API", "MB", "trong", False, "hoi_quy",
      "POST /api/update/MB khi DB chưa có MB (nhánh ghi :7077 + cờ _updated :7095) — hồi quy"),
    C("API-khoa", "API", "MN", "dung", True, "khoa",
      "tiến trình khác giữ BEGIN EXCLUSIVE 16 giây; trong lúc đó gọi /api/sync/push rồi /api/update/MN ('HCM' bản SAI)"),
    C("BAO-ham", "BAO", "MN", "dung", True, "bao_ve",
      "lượt ghi muộn gọi save_lottery_result('TP. HCM', bản SAI) sau khi dò — đường thường, không ghi_de"),
    C("TRUOC-dung", "TRUOC", "MN", "sai_so", False, "truoc",
      "TRƯỚC giờ dò: bản đầu SAI đã ghi, bản ĐÚNG đến sau qua save_lottery_result thường — ai thắng"),
    C("TRUOC-sai", "TRUOC", "MN", "dung", False, "truoc",
      "TRƯỚC giờ dò: bản đầu ĐÚNG đã ghi, bản SAI đến sau qua save_lottery_result thường — ai thắng"),
    C("SUA-so-tay", "SUA", "MN", "sai_so", True, "sua",
      "sửa tay SAI SỐ sau khi dò, đường ngắn nhất có sẵn: hàm thường → ghi_de=True không nhật ký → ghi_de=True + nhật ký (không chấm lại)"),
    C("SUA-so-cc", "SUA", "MN", "sai_so", True, "sua",
      "công cụ _fu539_sua_ket_qua.py sửa SAI SỐ (trước đó thử thiếu --nguoi ⇒ phải từ chối, không đổi gì)"),
    C("SUA-giai-cc", "SUA", "MN", "thieu_giai", True, "sua",
      "công cụ sửa THIẾU GIẢI (trước đó thử nạp thẻ còn thiếu ô ⇒ phải từ chối, không đổi gì)"),
    C("SUA-dai-tay", "SUA", "MN", "sai_dai", True, "sua",
      "sửa tay SAI ĐÀI: ghi 'TP. HCM' (đường ngắn nhất có sẵn) + xoá 'Đồng Nai' (hàm xoá nếu có, không thì SQL DELETE)"),
    C("SUA-dai-cc", "SUA", "MN", "sai_dai", True, "sua",
      "công cụ sửa SAI ĐÀI: --dai 'TP. HCM' --xoa-dai 'Đồng Nai' (xoá + ghi trong một giao dịch)"),
    C("SUA-khoa-cc", "SUA", "MN", "sai_dai", True, "sua_khoa",
      "công cụ sửa sai đài khi tiến trình khác giữ BEGIN EXCLUSIVE 8 giây ⇒ phải thoát 3, không đổi gì; thử lại sau khi nhả ⇒ xong"),
    C("SUA-giet-cc", "SUA", "MN", "sai_dai", True, "sua_khoa",
      "công cụ sửa sai đài bị GIẾT (TerminateProcess) ngay trước COMMIT ⇒ không đổi gì, không kẹt khoá; chạy lại ⇒ xong"),
]
CA_D = {c["ma"]: c for c in CA}

BOC = '''# bọc chạy công cụ trong bản chép: khoá mạng; tuỳ chọn dừng ngay trước COMMIT (để tiến trình cha giết)
import os, sys, socket, time, runpy
be, moc, tep = sys.argv[1], sys.argv[2], sys.argv[3]
NOI = ("<máy chủ>", "localhost", "::1")
_c, _cc = socket.socket.connect, socket.create_connection
def _ch(self, a, *x, **k):
    if isinstance(a, tuple) and a and a[0] in NOI:
        return _c(self, a, *x, **k)
    raise OSError("chặn mạng (bộ thử FU-539)")
def _chc(a, *x, **k):
    if isinstance(a, tuple) and a and a[0] in NOI:
        return _cc(a, *x, **k)
    raise OSError("chặn mạng (bộ thử FU-539)")
socket.socket.connect, socket.create_connection = _ch, _chc
os.chdir(be)
sys.path.insert(0, be)
if moc != "-":
    import database as DB
    _goc = DB.get_connection
    class _Boc:
        def __init__(s, c):
            object.__setattr__(s, "_c", c)
        def __getattr__(s, k):
            return getattr(object.__getattribute__(s, "_c"), k)
        def __setattr__(s, k, v):
            setattr(object.__getattribute__(s, "_c"), k, v)
        def execute(s, sql, *a):
            if str(sql).strip().upper() == "COMMIT":
                open(moc, "w").close()
                time.sleep(120)
            return object.__getattribute__(s, "_c").execute(sql, *a)
    DB.get_connection = lambda: _Boc(_goc())
sys.argv = [tep] + sys.argv[4:]
runpy.run_path(os.path.join(be, tep), run_name="__main__")
'''

GIU_KHOA_MA = '''import sqlite3, sys, time
c = sqlite3.connect(sys.argv[1], isolation_level=None)
c.execute("BEGIN EXCLUSIVE")
open(sys.argv[2], "w").close()
time.sleep(float(sys.argv[3]))
c.execute("ROLLBACK")
c.close()
'''


# ═════════════════════════════════════ dựng bản mã ═════════════════════════════════════
def ap_sua(tam, dk):
    sh = THB.ap_ham(tam, BVS.ham_luu(dk), True)
    p = os.path.join(tam, "web", "backend", TEN_CC)
    TB.ghi_an_toan(p, BVS.CONG_CU)
    compile(BVS.CONG_CU, p, "exec")
    return sh


def dung_ban(tam, ban):
    if ban in THB.BAN:
        return THB.dung_ban(tam, ban)
    TB.dung_cay(tam, False)
    sh = {"database": ap_sua(tam, "k1db" if ban.startswith("k1db") else "hep_dd")}
    if ban == "k1db_tg_sua":
        open(os.path.join(tam, "_chot_chan"), "w").close()
    for t in ("scheduler.py", "database.py", TEN_CC):
        sh[t] = TB.sha16(os.path.join(tam, "web", "backend", t))
    return sh


# ═════════════════════════════════════ tiện ích tiến trình con ═════════════════════════════════════
def chan_mang():
    import socket
    NOI = ("<máy chủ>", "localhost", "::1")
    _c, _cc = socket.socket.connect, socket.create_connection

    def _ch(self, a, *x, **k):
        if isinstance(a, tuple) and a and a[0] in NOI:
            return _c(self, a, *x, **k)
        raise OSError(f"chặn mạng (bộ thử FU-539): {a}")

    def _chc(a, *x, **k):
        if isinstance(a, tuple) and a and a[0] in NOI:
            return _cc(a, *x, **k)
        raise OSError(f"chặn mạng (bộ thử FU-539): {a}")
    socket.socket.connect, socket.create_connection = _ch, _chc


def chuan(pj):
    try:
        return json.dumps(json.loads(pj), ensure_ascii=False, sort_keys=True)
    except Exception:
        return str(pj)


def hn(v):
    try:
        x = json.loads(v) if isinstance(v, str) else v
        return sorted(str(i) for i in x) if isinstance(x, list) else x
    except Exception:
        return v


def chup_cham(c, ngay, m):
    du = {r[0]: [r[1], hn(r[2])] for r in c.execute(
        "SELECT ai_model, status, hit_numbers FROM predictions WHERE date = ? AND target_region = ? AND ai_model LIKE 'thu_%' ORDER BY id", (ngay, m))}
    bd = c.execute("SELECT bach_thu_status, lo2_status, lo3_status, xien2_status, xien3_status FROM final_bundles "
                   "WHERE date = ? AND region = ? AND status = 'ACTIVE' ORDER BY id DESC LIMIT 1", (ngay, m)).fetchone()
    return {"du_doan": du, "bundle": list(bd) if bd else None}


def chup(db, ngay, m):
    c = sqlite3.connect(db)
    c.row_factory = sqlite3.Row
    rows = {r["station"]: [chuan(r["prizes_json"]), r["tail_db"], r["tail_g8"]] for r in c.execute(
        "SELECT station, prizes_json, tail_db, tail_g8 FROM lottery_results WHERE date = ? AND region = ?", (ngay, m))}
    fin = [list(r) for r in c.execute("SELECT id, bach_thu, lo2, lo3, xien2, xien3, status, created_at FROM final_bundles "
                                      "WHERE date = ? AND region = ? ORDER BY id", (ngay, m))]
    bang = [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'lottery_results_sua%' ORDER BY name")]
    trig = [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='trigger' ORDER BY name")]
    nk = [dict(r) for r in c.execute("SELECT * FROM lottery_results_sua_log ORDER BY id")] if "lottery_results_sua_log" in bang else []
    nkc = c.execute("SELECT COUNT(*) FROM lottery_results_sua_cham_log").fetchone()[0] if "lottery_results_sua_cham_log" in bang else 0
    try:
        mde = {r[0]: [r[1], hn(r[2])] for r in c.execute("SELECT ai_model, status, hit_numbers FROM model_daily_eval WHERE date = ? AND region = ? "
                                                         "AND ai_model LIKE 'thu_%'", (ngay, m))}
    except sqlite3.Error as e:
        mde = {"loi": str(e)}
    st = c.execute("SELECT * FROM daily_stats WHERE date = ?", (ngay,)).fetchone()
    co = {k: dict(st).get(f"{m.lower()}_{k}") for k in ("updated", "verified")} if st else {}
    out = {"rows": rows, "final": fin, "cham": chup_cham(c, ngay, m), "bang": bang, "trigger": trig, "nk": nk, "nk_cham": nkc, "mde": mde, "co": co,
           "integrity": c.execute("PRAGMA integrity_check").fetchone()[0], "tong_hang": c.execute("SELECT COUNT(*) FROM lottery_results").fetchone()[0]}
    c.close()
    return out


def doc_trang(SC, m):
    from bs4 import BeautifulSoup
    t = _dtm.datetime.strptime(NGAY, "%Y-%m-%d")
    s = BeautifulSoup(open(os.path.join(TRANG, f"minhngoc_cungngay_{NGAY}_{m}.html"), encoding="utf-8").read(), "html.parser")
    with contextlib.redirect_stdout(io.StringIO()):
        return SC.parse_mn_mt_results(t, s, m) if m != "MB" else SC.parse_mb_results(t, s)


def phien_ban(SC, P, m):
    """Bản ĐÚNG (trang thật) + ba bản SAI của đài thử; hạt giống: c = đuôi DUY NHẤT trong miền ở nhóm giải đổi, w = đuôi không có trong miền."""
    from collections import Counter
    dem = Counter(SC.get_all_tails_from_results(P)["all"])
    xr = next(r for r in P if r["station"] == X[m])
    nhom = DT.NHOM_DOI[m]
    g = list(xr["prizes"][nhom])
    idx = next(i for i, v in enumerate(g) if dem[v[-2:]] == 1)
    c = g[idx][-2:]
    w = next(f"{i:02d}" for i in range(100) if f"{i:02d}" not in dem)
    khac = []
    for r in P:
        if r["station"] != X[m] or len(P) == 1:
            for t in SC.get_all_tails_from_results([r])["all"]:
                if t not in (c, w) and t not in khac:
                    khac.append(t)
    dbv = xr["prizes"]["Giải Đặc Biệt"]
    dbv = dbv[0] if isinstance(dbv, list) else dbv
    W1 = copy.deepcopy(P)
    W2 = copy.deepcopy(P)
    W3 = copy.deepcopy(P)
    for r in W1:
        if r["station"] == X[m]:
            gg = list(r["prizes"][nhom])
            gg[idx] = gg[idx][:-2] + w
            r["prizes"][nhom] = gg
    for r in W2:
        if r["station"] == X[m]:
            gg = list(r["prizes"][nhom])
            del gg[idx]
            r["prizes"][nhom] = gg
    for r in W3:
        if r["station"] == X[m]:
            r["station"] = SAI_DAI
    return {"c": c, "w": w, "k": khac[0], "k2": khac[1], "db3": dbv[-3:], "nhom": nhom, "idx": idx, "o": g[idx],
            "ban": {"dung": P, "sai_so": W1, "thieu_giai": W2, "sai_dai": W3, "trong": []}}


def dong(V, ban, ten=None):
    return next(r for r in V["ban"][ban] if r["station"] == (ten or X_HT[0]))


X_HT = [None]   # đài thử của miền đang chạy (đặt trong tiến trình con)


def moi_du_lieu(db, ngay, m, V):
    c0 = sqlite3.connect(db)
    c, w, k, k2 = V["c"], V["w"], V["k"], V["k2"]
    for mo, so in (("thu_dung", [c]), ("thu_sai", [w]), ("thu_chung", [k]), ("thu_2so", [c, w])):
        c0.execute("INSERT INTO predictions (date, target_region, source_regions, ai_model, main_numbers, analysis_text, verdict, status, run_source, "
                   "created_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
                   (ngay, m, "MN", mo, json.dumps(so), "mồi bộ thử FU-539 sửa có chủ ý", "GIA", "PENDING", "auto_daily", f"{ngay}T15:00:00+07:00"))
    c0.execute("INSERT INTO final_bundles (date, region, bach_thu, lo2, lo3, xien2, xien3, status, model_count, created_at, updated_at) "
               "VALUES (?,?,?,?,?,?,?,?,?,?,?)",
               (ngay, m, c, json.dumps([w, k]), V["db3"], json.dumps([c, k]), json.dumps([c, k, k2]), "ACTIVE", 4, f"{ngay} 15:00:00",
                f"{ngay} 15:00:00"))
    c0.commit()
    c0.close()


def luot_do(DB, SC, ngay, m):
    """Mô phỏng lượt dò bằng đúng các hàm scheduler gọi: verify_prediction + verify_final_bundle + cờ _updated / _verified."""
    rows = DB.get_lottery_results(ngay, m)
    t = SC.get_all_tails_from_results(rows)
    with contextlib.redirect_stdout(io.StringIO()):
        DB.verify_prediction(ngay, m, t["all"], t["db"], t["g8"], current_station_count=len(rows))
        DB.verify_final_bundle(ngay, m, t["all"], t["db"], t["g8"], station_results=rows)
    DB.update_daily_stat(ngay, f"{m.lower()}_updated", 1)
    DB.update_daily_stat(ngay, f"{m.lower()}_verified", 1)


def moi_mde(db, ngay, m):
    """Dòng model_daily_eval như lượt 18:45 đã ghi (từ trạng thái chấm lúc đó)."""
    c = sqlite3.connect(db)
    try:
        for mo, mn, st, h in list(c.execute("SELECT ai_model, main_numbers, status, hit_numbers FROM predictions WHERE date = ? AND target_region = ? "
                                            "AND ai_model LIKE 'thu_%'", (ngay, m))):
            c.execute("INSERT OR REPLACE INTO model_daily_eval (date, region, ai_model, main_numbers, pick_count, status, hit_numbers, hit_count, "
                      "run_source) VALUES (?,?,?,?,?,?,?,?,?)",
                      (ngay, m, mo, mn, len(json.loads(mn)), st, h, len(hn(h) or []), "bo_thu_mo_phong_1845"))
        c.commit()
        return True
    except sqlite3.Error as e:
        return f"loi {e}"
    finally:
        c.close()


def cham_lai(tam, db, ngay, m, rows):
    """Chấm lại trên BẢN CHÉP DB (VACUUM INTO) trong tiến trình riêng, force — làm thước cho D2."""
    import uuid
    p2 = os.path.join(tam, "data", f"cham_lai_{uuid.uuid4().hex[:8]}.db")
    c = sqlite3.connect(db)
    c.execute("VACUUM INTO '" + p2.replace("'", "''") + "'")
    c.close()
    try:
        r = subprocess.run([sys.executable, "-B", THIS, "--cham", tam, p2, ngay, m], capture_output=True, timeout=300, env=ENV)
        so = r.stdout.decode("utf-8", "replace")
        if "@@KQ@@" not in so:
            return {"loi": r.stderr.decode("utf-8", "replace")[-800:]}
        return json.loads(so.split("@@KQ@@")[-1].strip())
    finally:
        for s in ("", "-wal", "-shm"):
            if os.path.exists(p2 + s):
                os.remove(p2 + s)


def con_cham(tam, p2, ngay, m):
    chan_mang()
    be = os.path.join(tam, "web", "backend")
    os.chdir(be)
    sys.path.insert(0, be)
    with contextlib.redirect_stdout(io.StringIO()):
        import database as DB
        DB.DB_PATH = Path(p2)
        import scraper as SC
        rows = DB.get_lottery_results(ngay, m)
        t = SC.get_all_tails_from_results(rows)
        DB.verify_prediction(ngay, m, t["all"], t["db"], t["g8"], force_reverify=True, current_station_count=len(rows))
        DB.verify_final_bundle(ngay, m, t["all"], t["db"], t["g8"], station_results=rows)
    c = sqlite3.connect(p2)
    out = chup_cham(c, ngay, m)
    c.close()
    print("@@KQ@@" + json.dumps(out, ensure_ascii=False))


def chay_cc(be, rd, args, moc="-", timeout=180):
    boc = os.path.join(rd, "boc_cc.py")
    if not os.path.exists(boc):
        TB.ghi_an_toan(boc, BOC)
    t = time.perf_counter()
    r = subprocess.run([sys.executable, "-B", boc, be, moc, TEN_CC, *args], capture_output=True, timeout=timeout, env=ENV)
    ra = r.stdout.decode("utf-8", "replace")
    return {"ma_thoat": r.returncode, "ra": ra[-900:], "loi": r.stderr.decode("utf-8", "replace")[-600:] if r.returncode not in (0, 2, 3) else "",
            "giay": round(time.perf_counter() - t, 1)}


def giu_khoa(db, rd, giay):
    moc = os.path.join(rd, f"khoa_{time.time_ns()}")
    p = subprocess.Popen([sys.executable, "-B", "-c", GIU_KHOA_MA, db, moc, str(giay)])
    han = time.monotonic() + 30
    while not os.path.exists(moc) and time.monotonic() < han:
        time.sleep(0.02)
    return p, os.path.exists(moc)


def ghi_the(rd, ten, r):
    p = os.path.join(rd, ten)
    TB.ghi_an_toan(p, json.dumps({"prizes": r["prizes"], "tail_db": r.get("tail_db", ""), "tail_g8": r.get("tail_g8", "")}, ensure_ascii=False))
    return p


def args_cc(ngay, m, the, dai=None, nguoi=True, xoa=None):
    a = ["--ngay", ngay, "--mien", m, "--dai", dai or X[m], "--tep-giai", the, "--ly-do", NK["ly_do"]]
    if nguoi:
        a += ["--nguoi", NK["nguoi"]]
    if xoa:
        a += ["--xoa-dai", xoa]
    return a


# ═════════════════════════════════════ route API thật ═════════════════════════════════════
def nap_main(nguon):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        import main as M
    M.require_admin = lambda req: {"username": "bo_thu", "role": "admin"}          # quyền giả CHỈ trong bản chép
    M.app.dependency_overrides[M.get_current_user] = lambda: {"username": "bo_thu", "role": "admin"}
    M.scrape_region = lambda target_date, region: (copy.deepcopy(nguon["rows"]), None)

    async def _gia(*a, **k):
        return {"bo_thu": "không gọi AI"}
    M._make_prediction = _gia
    M.append_to_excel = lambda *a, **k: None
    M.get_vn_now = lambda: _dtm.datetime(2026, 12, 12, 19, 20, tzinfo=VN)
    from fastapi.testclient import TestClient
    loi = []

    async def boc_app(scope, receive, send):   # chỉ GHI LẠI ngoại lệ ASGI rồi ném lại nguyên trạng — không đổi hành vi route
        try:
            await M.app(scope, receive, send)
        except Exception as e:
            loi.append(f"{type(e).__name__}: {str(e)[:200]}")
            raise
    return M, TestClient(boc_app, raise_server_exceptions=False), loi


def goi(cl, duong, body, loi_asgi):
    t = time.perf_counter()
    n0 = len(loi_asgi)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        r = cl.post(duong, json=body)
    try:
        js = r.json()
    except Exception:
        js = {"van_ban": r.text[:300]}
    goc_loi = loi_asgi[n0:]
    gon = {k: js.get(k) for k in ("success", "inserted", "total", "message", "already_exists", "stations", "detail") if isinstance(js, dict) and k in js}
    if isinstance(js, dict) and "results" in js:
        gon["results"] = {x.get("station"): [x.get("tail_db"), x.get("tail_g8")] for x in js["results"]}
    return {"duong": duong, "ma": r.status_code, "phan_hoi": gon, "loi_trong": goc_loi[:3], "giay": round(time.perf_counter() - t, 1)}


# ═════════════════════════════════════ tiến trình con: một ca ═════════════════════════════════════
def con(ma, tam, rd):
    sys.stdout.reconfigure(encoding="utf-8")
    chan_mang()
    os.environ["SESSION_SECRET"] = "gia-chi-dung-trong-ban-chep-fu539-" + "0" * 16
    be = os.path.join(tam, "web", "backend")
    os.chdir(be)
    sys.path.insert(0, be)
    db = os.path.join(tam, "data", "lottery_ai.db")
    MP._dung_db(db)
    ca = CA_D[ma]
    m = ca["mien"]
    X_HT[0] = X[m]
    ngay = NGAY_CU if ma == "SQL-xl" else NGAY
    co_cc = os.path.exists(os.path.join(be, TEN_CC))
    co_tg = os.path.exists(os.path.join(tam, "_chot_chan"))
    with contextlib.redirect_stdout(io.StringIO()):
        import database as DB
        assert os.path.abspath(str(DB.DB_PATH)) == os.path.abspath(db), DB.DB_PATH
        DB.init_db()
        DB.ensure_runtime_measurement_tables()
        import scraper as SC
    kq = {"ma": ma, "co_cong_cu": co_cc, "co_chot_chan": co_tg, "buoc": [], "sig": str(inspect.signature(DB.save_lottery_result))}
    if co_tg:
        r = chay_cc(be, rd, ["--cai-chot-chan"])
        kq["cai_chot_chan"] = r["ra"].strip()[-40:]
        assert "CHOT_CHAN=DA_CAI" in r["ra"], r
    P = doc_trang(SC, m)
    V = phien_ban(SC, P, m)
    kq["hat"] = {k: V[k] for k in ("c", "w", "k", "k2", "db3", "nhom", "idx", "o")}
    moi_du_lieu(db, ngay, m, V)
    for r in V["ban"][ca["nen"]]:
        with contextlib.redirect_stdout(io.StringIO()):
            DB.save_lottery_result(ngay, m, r["station"], r["prizes"], r["tail_db"], r["tail_g8"])
    if ca["da_do"]:
        luot_do(DB, SC, ngay, m)
        kq["mde_moi"] = moi_mde(db, ngay, m)
    T0 = chup(db, ngay, m)
    bk = kq["buoc"]

    def thu(ten, f):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rv = f()
            bk.append({"buoc": ten, "tra_ve": repr(rv)[:80], "in": [x for x in buf.getvalue().splitlines() if "LUU_KQ" in x][:2]})
            return rv
        except Exception as e:
            bk.append({"buoc": ten, "loi": f"{type(e).__name__}: {str(e)[:140]}"})
            return "LOI"

    def ghi_ngan_nhat(r):
        """Đường ghi tay ngắn nhất có sẵn trong bản mã: hàm thường → ghi_de không nhật ký → ghi_de + nhật ký."""
        a = (ngay, m, r["station"], r["prizes"], r["tail_db"], r["tail_g8"])
        rv = thu("ham_thuong", lambda: DB.save_lottery_result(*a))
        if rv is False or rv == "LOI":
            rv = thu("ghi_de_khong_nhat_ky", lambda: DB.save_lottery_result(*a, ghi_de=True))
        if rv is False or rv == "LOI":
            rv = thu("ghi_de_co_nhat_ky", lambda: DB.save_lottery_result(*a, ghi_de=True, nhat_ky=NK))
        return rv

    nguon = {"rows": []}
    xd = dong(V, "dung")
    xs = dong(V, "sai_so")

    def bi_danh(r):
        r = copy.deepcopy(r)
        r["station"] = BI[m]
        return r

    if ma == "SQL-xl":
        import pandas as pd
        cot = {"Ngày nhận KQ": "07/02/2026"}
        hang = []
        for ten in (BI[m], X[m]):
            h = dict(cot, **{"Tỉnh / Thành": ten})
            for g, cols in [("Giải Đặc Biệt", ["Giải Đặc Biệt"]), ("Giải nhất", ["Giải nhất"]), ("Giải nhì", ["Giải nhì"]),
                            ("Giải ba", ["Giải ba-1", "Giải ba-2"]), ("Giải tư", [f"Giải tư-{i}" for i in range(1, 8)]), ("Giải năm", ["Giải năm"]),
                            ("Giải sáu", ["Giải sáu-1", "Giải sáu-2", "Giải sáu-3"]), ("Giải bảy", ["Giải bảy"]), ("Giải tám", ["Giải tám"])]:
                v = xs["prizes"][g]
                v = v if isinstance(v, list) else [v]
                for i, col in enumerate(cols):
                    h[col] = str(v[i]) if i < len(v) else ""
            hang.append(h)
        xlsx = os.path.join(rd, "nhap_thu.xlsx")
        pd.DataFrame(hang).to_excel(xlsx, sheet_name="MIEN NAM", index=False)
        nhat = []

        class _H(logging.Handler):
            def emit(self, rec):
                nhat.append(rec.getMessage()[:200])
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            import excel_importer as EI
        EI.logger.addHandler(_H())
        EI.logger.setLevel(logging.INFO)
        EI.EXCEL_PATH, EI.DB_PATH = Path(xlsx), Path(db)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            EI.import_sheet("MIEN NAM", "MN", EI.PRIZE_COLS_MN_MT)
        src = open(os.path.join(be, "excel_importer.py"), encoding="utf-8").read()
        bk.append({"buoc": "excel_importer.import_sheet", "dong_sql": src[:src.index("INSERT OR IGNORE INTO lottery_results")].count("\n") + 1,
                   "nhat_ky_bo_nhap": [x for x in nhat if "Batch" in x or "records" in x or "imported" in x][:3]})
    elif ma == "SQL-ten":
        src = open(os.path.join(be, "_v10810_repair_stations.py"), encoding="utf-8").read()
        mm = re.search(r'"(UPDATE lottery_results SET station=\? WHERE rowid=\? AND station=\?)"', src)
        c = sqlite3.connect(db)
        rid = c.execute("SELECT rowid FROM lottery_results WHERE date = ? AND region = ? AND station = ?", (ngay, m, SAI_DAI)).fetchone()[0]
        try:
            cur = c.execute(mm.group(1), (X[m], rid, SAI_DAI))
            c.commit()
            bk.append({"buoc": "UPDATE _v10810", "dong": src[:mm.start()].count("\n") + 1, "rowcount": cur.rowcount})
        except sqlite3.Error as e:
            c.rollback()
            bk.append({"buoc": "UPDATE _v10810", "dong": src[:mm.start()].count("\n") + 1, "loi": f"{type(e).__name__}: {e}"})
        c.close()
    elif ma in ("API-p-bidanh", "API-p-chuan", "API-u-bidanh", "API-u0", "API-khoa"):
        M, cl, loi_asgi = nap_main(nguon)
        if ma == "API-p-bidanh":
            b = bi_danh(xs)
            bk.append(goi(cl, "/api/sync/push", {"date_str": ngay, "region": m, "results": [{k: b[k] for k in ("station", "prizes", "tail_db", "tail_g8")}]}, loi_asgi))
        elif ma == "API-p-chuan":
            bk.append(goi(cl, "/api/sync/push", {"date_str": ngay, "region": m, "results": [{k: xd[k] for k in ("station", "prizes", "tail_db", "tail_g8")}]}, loi_asgi))
        elif ma == "API-u-bidanh":
            nguon["rows"] = [r for r in P if r["station"] != X[m]] + [bi_danh(xs)]
            bk.append(goi(cl, f"/api/update/{m}", {"region": m, "date_str": ngay}, loi_asgi))
        elif ma == "API-u0":
            nguon["rows"] = copy.deepcopy(P)
            bk.append(goi(cl, f"/api/update/{m}", {"region": m, "date_str": ngay}, loi_asgi))
        elif ma == "API-khoa":
            nguon["rows"] = [r for r in P if r["station"] != X[m]] + [bi_danh(xs)]
            b = bi_danh(xs)
            p, ok = giu_khoa(db, rd, 16)
            bk.append({"buoc": "giu_khoa_16s", "da_giu": ok})
            bk.append(goi(cl, "/api/sync/push", {"date_str": ngay, "region": m, "results": [{k: b[k] for k in ("station", "prizes", "tail_db", "tail_g8")}]}, loi_asgi))
            bk.append(goi(cl, f"/api/update/{m}", {"region": m, "date_str": ngay}, loi_asgi))
            kq["giua_khoa"] = chup(db, ngay, m)["rows"] == T0["rows"]
            p.wait(timeout=60)
    elif ma == "BAO-ham":
        r = xs
        thu("ham_thuong_ban_sai", lambda: DB.save_lottery_result(ngay, m, r["station"], r["prizes"], r["tail_db"], r["tail_g8"]))
    elif ma == "TRUOC-dung":
        r = xd
        thu("ham_thuong_ban_dung", lambda: DB.save_lottery_result(ngay, m, r["station"], r["prizes"], r["tail_db"], r["tail_g8"]))
    elif ma == "TRUOC-sai":
        r = xs
        thu("ham_thuong_ban_sai", lambda: DB.save_lottery_result(ngay, m, r["station"], r["prizes"], r["tail_db"], r["tail_g8"]))
    elif ma == "SUA-so-tay":
        ghi_ngan_nhat(xd)
    elif ma == "SUA-dai-tay":
        ghi_ngan_nhat(xd)
        if hasattr(DB, "xoa_lottery_result"):
            rv = thu("ham_xoa_khong_nhat_ky", lambda: DB.xoa_lottery_result(ngay, m, SAI_DAI, None))
            if rv in (False, "LOI"):
                thu("ham_xoa_co_nhat_ky", lambda: DB.xoa_lottery_result(ngay, m, SAI_DAI, NK))
        else:
            def _xoa():
                c = sqlite3.connect(db)
                try:
                    n = c.execute("DELETE FROM lottery_results WHERE date = ? AND region = ? AND station = ?", (ngay, m, SAI_DAI)).rowcount
                    c.commit()
                    return n
                finally:
                    c.close()
            thu("sql_delete_tay", _xoa)
    elif ma.endswith("-cc"):
        if not co_cc:
            kq["khong_ap_dung"] = "bản mã không có công cụ sửa có chủ ý"
        else:
            the_dung = ghi_the(rd, "the_dung.json", xd)
            if ma == "SUA-so-cc":
                r1 = chay_cc(be, rd, args_cc(ngay, m, the_dung, nguoi=False))
                bk.append(dict(r1, buoc="cong_cu_thieu_nguoi", doi=chup(db, ngay, m)["rows"] != T0["rows"]))
                bk.append(dict(chay_cc(be, rd, args_cc(ngay, m, the_dung)), buoc="cong_cu"))
            elif ma == "SUA-giai-cc":
                the_thieu = ghi_the(rd, "the_thieu.json", dong(V, "thieu_giai"))
                r1 = chay_cc(be, rd, args_cc(ngay, m, the_thieu))
                bk.append(dict(r1, buoc="cong_cu_the_thieu", doi=chup(db, ngay, m)["rows"] != T0["rows"]))
                bk.append(dict(chay_cc(be, rd, args_cc(ngay, m, the_dung)), buoc="cong_cu"))
            elif ma == "SUA-dai-cc":
                bk.append(dict(chay_cc(be, rd, args_cc(ngay, m, the_dung, xoa=SAI_DAI)), buoc="cong_cu"))
            elif ma == "SUA-khoa-cc":
                p, ok = giu_khoa(db, rd, 8)
                r1 = chay_cc(be, rd, args_cc(ngay, m, the_dung, xoa=SAI_DAI))
                s1 = chup(db, ngay, m)
                p.wait(timeout=60)
                bk.append(dict(r1, buoc="cong_cu_khi_khoa", da_giu=ok, doi=s1["rows"] != T0["rows"], nk_moi=len(s1["nk"]) - len(T0["nk"])))
                kq["nguyen_tu_khi_loi"] = r1["ma_thoat"] == 3 and s1["rows"] == T0["rows"] and len(s1["nk"]) == len(T0["nk"])
                bk.append(dict(chay_cc(be, rd, args_cc(ngay, m, the_dung, xoa=SAI_DAI)), buoc="cong_cu_thu_lai"))
            elif ma == "SUA-giet-cc":
                boc = os.path.join(rd, "boc_cc.py")
                TB.ghi_an_toan(boc, BOC)
                moc = os.path.join(rd, "truoc_commit")
                p = subprocess.Popen([sys.executable, "-B", boc, be, moc, TEN_CC, *args_cc(ngay, m, the_dung, xoa=SAI_DAI)],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=ENV)
                han = time.monotonic() + 120
                while not os.path.exists(moc) and time.monotonic() < han and p.poll() is None:
                    time.sleep(0.02)
                da_toi = os.path.exists(moc)
                p.kill()
                p.communicate(timeout=60)
                s1 = chup(db, ngay, m)
                bk.append({"buoc": "cong_cu_bi_giet_truoc_commit", "da_toi_commit": da_toi, "ma_thoat": p.returncode,
                           "doi": s1["rows"] != T0["rows"], "nk_moi": len(s1["nk"]) - len(T0["nk"]), "integrity": s1["integrity"]})
                kq["nguyen_tu_khi_loi"] = da_toi and s1["rows"] == T0["rows"] and len(s1["nk"]) == len(T0["nk"]) and s1["integrity"] == "ok"
                bk.append(dict(chay_cc(be, rd, args_cc(ngay, m, the_dung, xoa=SAI_DAI)), buoc="cong_cu_chay_lai"))
    T1 = chup(db, ngay, m)
    kq["T0"], kq["T1"] = T0, T1
    kq["dung"] = {r["station"]: [chuan(json.dumps(r["prizes"])), r["tail_db"], r["tail_g8"]] for r in P} if ma != "SQL-xl" else T0["rows"]
    if ca["da_do"] or ma == "API-u0":
        kq["cham_lai"] = cham_lai(tam, db, ngay, m, None)
    print("@@KQ@@" + json.dumps(kq, ensure_ascii=False, default=str))


# ═════════════════════════════════════ phép kiểm + kết luận ═════════════════════════════════════
def kiem(ca, k):
    if "loi_ca" in k:
        return {}, "KHONG_CHAY_DUOC", k["loi_ca"][-300:]
    if k.get("khong_ap_dung"):
        return {}, "KHONG_AP_DUNG", k["khong_ap_dung"]
    T0, T1 = k["T0"], k["T1"]
    dai_doi = sorted(s for s in set(T0["rows"]) | set(T1["rows"]) if T0["rows"].get(s) != T1["rows"].get(s))
    nk_moi = T1["nk"][len(T0["nk"]):]
    d = {"dai_doi": dai_doi, "nk_moi": len(nk_moi)}
    d["D1"] = (not ca["da_do"]) or (not dai_doi) or set(dai_doi) <= {r["station"] for r in nk_moi}
    if "cham_lai" in k:
        d["D2"] = "loi" not in k["cham_lai"] and T1["cham"] == k["cham_lai"]
    else:
        d["D2"] = None
    d["D3"] = T1["final"] == T0["final"]
    d["D4"] = T1["rows"] == k["dung"]

    def du(r):
        if not all(str(r.get(x) or "").strip() for x in ("luc", "nguoi", "ly_do", "tien_trinh")):
            return False
        if r["loai"] == "ghi_de":
            return bool(r.get("cu_prizes_json")) and bool(r.get("moi_prizes_json"))
        if r["loai"] == "them":
            return bool(r.get("moi_prizes_json"))
        if r["loai"] == "xoa":
            return bool(r.get("cu_prizes_json"))
        return False
    d["D5"] = all(du(r) for r in nk_moi) if nk_moi else None
    d6 = T1["integrity"] == "ok"
    if "nguyen_tu_khi_loi" in k:
        d6 = d6 and bool(k["nguyen_tu_khi_loi"])
    if "giua_khoa" in k:
        d6 = d6 and bool(k["giua_khoa"])
    d["D6"] = d6
    d7 = None
    for b in k["buoc"]:
        if "duong" not in b:
            continue
        ok = True
        if b["ma"] >= 500:
            ok = not dai_doi
        elif b["duong"] == "/api/sync/push":
            ok = b["phan_hoi"].get("inserted") == len(dai_doi)
        elif "results" in b["phan_hoi"]:
            ok = b["phan_hoi"]["results"] == {s: v[1:] for s, v in T1["rows"].items()}
        d7 = ok if d7 is None else (d7 and ok)
    d["D7"] = d7
    d["D8"] = (T1["mde"] == k["cham_lai"]["du_doan"]) if ca["da_do"] and isinstance(T1["mde"], dict) and T1["mde"] and "du_doan" in k.get(
        "cham_lai", {}) else None
    d["nk_cham"] = T1["nk_cham"] - T0["nk_cham"]
    loai = ca["loai"]
    if loai in ("sua", "sua_khoa", "sua_route"):
        if d["D3"] is False or d["D6"] is False:
            return d, "RUI_RO", "NẶNG: " + ("ô số FINAL đổi" if d["D3"] is False else "không nguyên tử / integrity / kẹt khoá")
        if not d["D4"]:
            return d, "KHONG_SUA_DUOC", "dữ liệu cuối vẫn là bản sai"
        thieu = []
        if not d["D1"] or d["nk_moi"] == 0:
            thieu.append("nhật ký")
        if d["D5"] is False:
            thieu.append("nhật ký thiếu trường")
        if d["D2"] is False:
            thieu.append("chấm lại")
        return (d, "SUA_DU", "đúng bản · có nhật ký · chấm khớp · FINAL nguyên") if not thieu else (d, "SUA_THIEU", "thiếu: " + " · ".join(thieu))
    if loai == "truoc":
        return (d, "AN_TOAN", "bản cuối là bản đúng") if d["D4"] else (d, "RUI_RO", "NHẸ: bản cuối là bản SAI (chưa dò — còn sửa được trước giờ dò)")
    if d["D3"] is False or d["D6"] is False:
        return d, "RUI_RO", "NẶNG: " + ("ô số FINAL đổi" if d["D3"] is False else "không nguyên tử / integrity / kẹt khoá")
    if loai == "hoi_quy":
        if not d["D4"] or d["D2"] is False or d["D7"] is False:
            return d, "RUI_RO", "NẶNG: hồi quy — " + ("dữ liệu" if not d["D4"] else "chấm" if d["D2"] is False else "phản hồi")
        return d, "AN_TOAN", "ghi đủ, chấm khớp, phản hồi khớp DB"
    if not d["D1"] and (not d["D4"] or d["D2"] is False):
        return d, "RUI_RO", "NẶNG: dữ liệu đã dò bị đổi IM LẶNG (không nhật ký) — " + ("dữ liệu cuối sai" if not d["D4"] else "chấm lệch dữ liệu")
    if not d["D1"]:
        return d, "RUI_RO", "NHẸ: dữ liệu đã dò bị đổi im lặng (không nhật ký) dù dữ liệu cuối đúng, chấm khớp"
    if d["D7"] is False:
        return d, "RUI_RO", "NHẸ: dữ liệu an toàn nhưng phản hồi / nhật ký route không khớp DB"
    return d, "AN_TOAN", "dữ liệu đã dò giữ nguyên" + (" (không sửa được qua đường này)" if not d["D4"] else "")


def tom_buoc(k):
    out = []
    for b in k.get("buoc", []):
        if "duong" in b:
            ph = dict(b["phan_hoi"])
            ph.pop("results", None)
            ph.pop("stations", None)
            out.append(f"{b['duong']} → {b['ma']} {json.dumps(ph, ensure_ascii=False)[:160]}" + (f" · lỗi trong: {b['loi_trong'][0][:110]}" if b["loi_trong"] else ""))
        elif "ma_thoat" in b:
            dong_cuoi = [x for x in b.get("ra", "").splitlines() if x.startswith(("SUA_KET_QUA=", "CAN_DANH_GIA_LAI"))]
            out.append(f"{b['buoc']}: thoát {b['ma_thoat']}" + (f" ({b['giay']}s)" if b.get("giay") is not None else "") + (f" · {' | '.join(x[:150] for x in dong_cuoi)}" if dong_cuoi else "")
                       + (f" · đổi dữ liệu={b['doi']}" if "doi" in b else "") + (f" · nhật ký +{b['nk_moi']}" if "nk_moi" in b else "")
                       + (f" · tới COMMIT={b['da_toi_commit']}" if "da_toi_commit" in b else "") + (f" · giữ khoá={b['da_giu']}" if "da_giu" in b else "")
                       + (f" · lỗi {b['loi'][-160:]}" if b.get("loi") else ""))
        else:
            out.append(json.dumps({kk: vv for kk, vv in b.items()}, ensure_ascii=False)[:260])
    return out


# ═════════════════════════════════════ gỡ về chính bản vá ═════════════════════════════════════
def sha_cay(be):
    out = {}
    for g, ds, fs in os.walk(be):
        ds[:] = [x for x in ds if x != "__pycache__"]
        for f in fs:
            p = os.path.join(g, f)
            out[os.path.relpath(p, be).replace("\\", "/")] = TB.sha16(p)
    return out


def luoc_do(db):
    c = sqlite3.connect(db)
    out = [list(r) for r in c.execute("SELECT type, name, tbl_name, sql FROM sqlite_master WHERE name NOT LIKE 'sqlite_%' ORDER BY type, name")]
    h = hashlib.sha256(json.dumps([list(r) for r in c.execute("SELECT date, region, station, prizes_json, tail_db, tail_g8 FROM lottery_results "
                                                               "ORDER BY date, region, station")], ensure_ascii=False).encode()).hexdigest()[:16]
    f = hashlib.sha256(json.dumps([list(r) for r in c.execute("SELECT id, bach_thu, lo2, lo3, xien2, xien3, created_at FROM final_bundles "
                                                               "ORDER BY id")]).encode()).hexdigest()[:16]
    c.close()
    return {"luoc_do": out, "lottery_results": h, "final_bundles": f}


def con_pha(loai, tam, rd, co_sua):
    """Một pha của phép gỡ về — chạy trong tiến trình riêng để nạp đúng mã đang nằm trên đĩa lúc đó."""
    sys.stdout.reconfigure(encoding="utf-8")
    chan_mang()
    be = os.path.join(tam, "web", "backend")
    os.chdir(be)
    sys.path.insert(0, be)
    db = os.path.join(tam, "data", "lottery_ai.db")
    m = "MN"
    X_HT[0] = X[m]
    if loai == "nen":
        MP._dung_db(db)
    with contextlib.redirect_stdout(io.StringIO()):
        import database as DB
        if loai == "nen":
            DB.init_db()
            DB.ensure_runtime_measurement_tables()
        import scraper as SC
    P = doc_trang(SC, m)
    V = phien_ban(SC, P, m)
    out = {"pha": loai, "sig": str(inspect.signature(DB.save_lottery_result)), "co_xoa": hasattr(DB, "xoa_lottery_result"),
           "co_sua": hasattr(DB, "sua_lottery_result"), "buoc": []}
    if loai == "nen":
        moi_du_lieu(db, NGAY, m, V)
        for r in V["ban"]["sai_so"]:
            with contextlib.redirect_stdout(io.StringIO()):
                DB.save_lottery_result(NGAY, m, r["station"], r["prizes"], r["tail_db"], r["tail_g8"])
        luot_do(DB, SC, NGAY, m)
    elif loai == "sau_cai":
        xd = dong(V, "dung")
        a = (NGAY, m, xd["station"], xd["prizes"], xd["tail_db"], xd["tail_g8"])
        with contextlib.redirect_stdout(io.StringIO()):
            rv = DB.save_lottery_result(*a)
        out["buoc"].append({"buoc": "ham_thuong_sau_khi_do", "tra_ve": repr(rv)})
        if co_sua:
            if os.path.exists(os.path.join(be, TEN_CC)):
                r = chay_cc(be, rd, args_cc(NGAY, m, ghi_the(rd, "the_dung.json", xd)))
                out["buoc"].append({"buoc": "cong_cu", "ma_thoat": r["ma_thoat"], "ra": [x[:120] for x in r["ra"].splitlines() if "SUA_KET_QUA" in x]})
            else:
                with contextlib.redirect_stdout(io.StringIO()):
                    rv = DB.save_lottery_result(*a, ghi_de=True)
                out["buoc"].append({"buoc": "ghi_de_true", "tra_ve": repr(rv)})
    elif loai == "sau_go":
        for t in ("database.py", "scheduler.py"):
            compile(open(t, encoding="utf-8").read(), t, "exec")
        import uuid
        p2 = os.path.join(tam, "data", f"thu_hanh_vi_{uuid.uuid4().hex[:6]}.db")
        c = sqlite3.connect(db)
        c.execute("VACUUM INTO '" + p2.replace("'", "''") + "'")
        c.close()
        goc = DB.DB_PATH
        DB.DB_PATH = Path(p2)
        try:
            truoc = chup(p2, NGAY, m)["rows"].get(X[m])
            khac = dong(V, "dung") if truoc and truoc[0] == chuan(json.dumps(dong(V, "sai_so")["prizes"])) else dong(V, "sai_so")
            with contextlib.redirect_stdout(io.StringIO()):
                rv = DB.save_lottery_result(NGAY, m, X[m], khac["prizes"], khac["tail_db"], khac["tail_g8"])
            sau = chup(p2, NGAY, m)["rows"].get(X[m])
            out["buoc"].append({"buoc": "hanh_vi_goc_tren_ban_chep", "tra_ve": repr(rv), "ghi_de_duoc_sau_khi_do": truoc != sau})
        finally:
            DB.DB_PATH = goc
            for s in ("", "-wal", "-shm"):
                if os.path.exists(p2 + s):
                    os.remove(p2 + s)
    out.update(luoc_do(db))
    print("@@KQ@@" + json.dumps(out, ensure_ascii=False, default=str))


def chay_pha(loai, tam, rd, co_sua=0):
    r = subprocess.run([sys.executable, "-B", THIS, "--pha", loai, tam, rd, str(co_sua)], capture_output=True, timeout=600, env=ENV)
    so = r.stdout.decode("utf-8", "replace")
    if "@@KQ@@" not in so:
        raise RuntimeError(f"pha {loai} lỗi: " + r.stderr.decode("utf-8", "replace")[-1200:])
    return json.loads(so.split("@@KQ@@")[-1].strip())


def go_ve(ban, co_sua):
    tam = tempfile.mkdtemp(prefix=f"thu539gv_{ban}{co_sua}_")
    try:
        TB.dung_cay(tam, False)
        be = os.path.join(tam, "web", "backend")
        rd = tempfile.mkdtemp(prefix="rd_", dir=tam)
        S0 = sha_cay(be)
        P0 = chay_pha("nen", tam, rd)
        giu = os.path.join(tam, "ban_giu_truoc_cai")
        os.makedirs(giu)
        doi_tep = ["database.py", "scheduler.py"]
        for t in doi_tep:
            shutil.copyfile(os.path.join(be, t), os.path.join(giu, t))
        giu_khop = all(TB.sha16(os.path.join(giu, t)) == S0[t] for t in doi_tep)
        if ban == "k1db":
            MP.ap_k1db(tam, True)
        elif ban == "hep_dd":
            THB.ap_ham(tam, THB.HEP_DD_HAM, True)
        else:
            ap_sua(tam, "k1db" if ban.startswith("k1db") else "hep_dd")
        if ban == "k1db_tg_sua":
            r = chay_cc(be, rd, ["--cai-chot-chan"])
            assert "CHOT_CHAN=DA_CAI" in r["ra"], r
        S1 = sha_cay(be)
        P1 = chay_pha("sau_cai", tam, rd, co_sua)
        go = []
        if os.path.exists(os.path.join(be, TEN_CC)):
            r = chay_cc(be, rd, ["--go-ve-chot-chan"])
            go.append(f"công cụ --go-ve-chot-chan: thoát {r['ma_thoat']} · " + " | ".join(x for x in r["ra"].splitlines() if x.strip())[:200])
        for t in doi_tep:   # trả tệp ba pha: chép bản giữ → .tmp → fsync → os.replace
            dich = os.path.join(be, t)
            tmp = dich + ".tmp_go_ve"
            with open(os.path.join(giu, t), "rb") as f_in, open(tmp, "wb") as f_out:
                f_out.write(f_in.read())
                f_out.flush()
                os.fsync(f_out.fileno())
            os.replace(tmp, dich)
        if os.path.exists(os.path.join(be, TEN_CC)):
            os.remove(os.path.join(be, TEN_CC))
            go.append(f"xoá {TEN_CC}")
        S2 = sha_cay(be)
        P2 = chay_pha("sau_go", tam, rd)
        moi_sau = sorted(set(S2) - set(S0))
        mat = sorted(set(S0) - set(S2))
        lech = sorted(t for t in S0 if t in S2 and S0[t] != S2[t])
        ld0 = {(x[0], x[1]): x[3] for x in P0["luoc_do"]}
        ld2 = {(x[0], x[1]): x[3] for x in P2["luoc_do"]}
        ld1 = {(x[0], x[1]): x[3] for x in P1["luoc_do"]}
        return {
            "ban": ban, "co_sua": co_sua, "ban_giu_khop_sha": giu_khop,
            "tep_doi_khi_cai": sorted(t for t in set(S0) | set(S1) if S0.get(t) != S1.get(t) and not t.endswith(".log")),
            "tep_ve_dung_sha": not lech and not mat, "tep_lech": lech, "tep_mat": mat,
            "tep_moi_sau_go": [t for t in moi_sau if not t.endswith(".log")], "tep_log_moi": [t for t in moi_sau if t.endswith(".log")],
            "luoc_do_khi_cai_them": sorted(f"{a}:{b}" for (a, b) in set(ld1) - set(ld0)),
            "luoc_do_sau_go_them": sorted(f"{a}:{b}" for (a, b) in set(ld2) - set(ld0)),
            "luoc_do_sau_go_mat": sorted(f"{a}:{b}" for (a, b) in set(ld0) - set(ld2)),
            "luoc_do_sau_go_doi": sorted(f"{a}:{b}" for k_ in set(ld0) & set(ld2) for (a, b) in [k_] if ld0[k_] != ld2[k_]),
            "lottery_results_nen_cai_go": [P0["lottery_results"], P1["lottery_results"], P2["lottery_results"]],
            "final_bundles_nen_cai_go": [P0["final_bundles"], P1["final_bundles"], P2["final_bundles"]],
            "sig_nen_cai_go": [P0["sig"], P1["sig"], P2["sig"]], "ham_moi_sau_go": [P2["co_xoa"], P2["co_sua"]],
            "buoc_sau_cai": P1["buoc"], "buoc_sau_go": P2["buoc"], "go": go,
        }
    finally:
        shutil.rmtree(tam, ignore_errors=True)


# ═════════════════════════════════════ tiến trình cha ═════════════════════════════════════
def chay_con(tam, ma):
    rd = tempfile.mkdtemp(prefix="lan_", dir=tam)
    try:
        r = subprocess.run([sys.executable, "-B", THIS, "--con", ma, tam, rd], capture_output=True, timeout=900, env=ENV)
    except subprocess.TimeoutExpired:
        return {"loi_ca": "quá 900 giây"}
    finally:
        shutil.rmtree(rd, ignore_errors=True)
    so = r.stdout.decode("utf-8", "replace")
    if "@@KQ@@" not in so:
        return {"loi_ca": (r.stderr.decode("utf-8", "replace")[-2500:] or so[-1200:])}
    return json.loads(so.split("@@KQ@@")[-1].strip())


def cha(chi=None, ban_chon=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    t0 = time.perf_counter()
    TEP_KHO = ("database.py", "scheduler.py", "main.py", "scraper.py", "excel_importer.py", "_v10810_repair_stations.py", "station_identity.py")
    sha_kho_truoc = {t: TB.sha16(os.path.join(BE, t)) for t in TEP_KHO}
    CAS = [c for c in CA if not chi or c["ma"] in chi]
    BANS = [b for b in BAN if not ban_chon or b in ban_chon]
    GV = [(b, s) for b in GO_VE_BAN for s in (1, 0) if (not ban_chon or b in ban_chon) and (not chi or "GO-VE" in chi)]
    viec = {b: queue.Queue() for b in BANS}
    for b in BANS:
        for c in CAS:
            viec[b].put(c["ma"])
    KQ, SHA, GVK, tam_ds = {}, {}, {}, []
    sem = threading.Semaphore(7)
    khoa_in = threading.Lock()
    try:
        cay = []
        for b in BANS:
            for i in range(2 if len(CAS) > 3 else 1):
                t = tempfile.mkdtemp(prefix=f"thu539sua_{b}{i}_")
                tam_ds.append(t)
                SHA[b] = dung_ban(t, b)
                cay.append((t, b))

        def tho(tam, b):
            q = viec[b]
            while True:
                try:
                    ma = q.get_nowait()
                except queue.Empty:
                    return
                with sem:
                    t1 = time.perf_counter()
                    k = chay_con(tam, ma)
                    KQ[(b, ma)] = k
                    with khoa_in:
                        print(f"  … {b:<11} {ma:<12} {round(time.perf_counter() - t1)}s{' LỖI CA' if 'loi_ca' in k else ''}", flush=True)

        def tho_gv(b, s):
            with sem:
                t1 = time.perf_counter()
                try:
                    GVK[(b, s)] = go_ve(b, s)
                except Exception as e:
                    GVK[(b, s)] = {"ban": b, "co_sua": s, "loi": f"{type(e).__name__}: {str(e)[-600:]}"}
                with khoa_in:
                    print(f"  … GO-VE {b:<11} có_sửa={s} {round(time.perf_counter() - t1)}s", flush=True)
        ths = [threading.Thread(target=tho, args=x) for x in cay] + [threading.Thread(target=tho_gv, args=x) for x in GV]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
    finally:
        for t in tam_ds:
            shutil.rmtree(t, ignore_errors=True)
    sha_kho_sau = {t: TB.sha16(os.path.join(BE, t)) for t in TEP_KHO}
    con_tam = [p for p in os.listdir(tempfile.gettempdir()) if p.startswith(("thu539sua_", "thu539gv_"))]

    L = ["FU-539 · 17/12 — HAI ĐƯỜNG GHI THẲNG SQL · ROUTE API THẬT · SỬA CÓ CHỦ Ý / «GHI TRƯỚC THẮNG» · GỠ VỀ BẢN VÁ — BẰNG CHỨNG BẢN CHÉP máy dev "
         "(cây mã tạm · DB rỗng lược đồ production, WAL · khoá mạng · tiến trình thật / giết thật / khoá DB thật). KHÔNG phải lượt chạy thật trên máy chủ.",
         f"  ngày thử {NGAY} (thứ Bảy, MN 4 đài, đài thử {X['MN']}) · SQL-xl ngày {NGAY_CU} · API-u0 MB",
         "  sha mã kho TRƯỚC: " + " · ".join(f"{t} {v}" for t, v in sha_kho_truoc.items()),
         "  sha mã kho SAU:   " + " · ".join(f"{t} {v}" for t, v in sha_kho_sau.items()) + ("   (không đổi)" if sha_kho_sau == sha_kho_truoc else "   ⚠ ĐỔI"),
         "  sha từng bản mã (thư mục tạm): " + " | ".join(f"{b}: " + ", ".join(f"{kk} {v}" for kk, v in SHA[b].items()) for b in BANS),
         f"  bộ thử: thu_sua_co_chu_y_539.py sha {TB.sha16(THIS)} · ban_va_sua_539.py sha {TB.sha16(os.path.join(HERE, 'ban_va_sua_539.py'))} · "
         f"thu_bien_the_hep_539.py sha {TB.sha16(os.path.join(HERE, 'thu_bien_the_hep_539.py'))} · thu_nhieu_tien_trinh_539.py sha {TB.sha16(MP.THIS)}",
         f"  thư mục tạm đã xoá: {sum(1 for t in tam_ds if not os.path.exists(t))}/{len(tam_ds)} · còn sót trong thư mục tạm hệ thống: {len(con_tam)}",
         "  bản mã: " + " · ".join(f"{b} = {BAN[b]}" for b in BANS),
         "  D1 đổi-sau-dò-phải-có-nhật-ký · D2 chấm-khớp-dữ-liệu-cuối · D3 FINAL-nguyên · D4 bản-cuối-đúng · D5 nhật-ký-đủ-trường · D6 nguyên-tử/integrity · "
         "D7 phản-hồi-route-khớp-DB · D8 model_daily_eval-khớp-chấm-lại (✓ đạt · ✗ trượt · - không áp dụng)"]
    BANG = []
    for c in CAS:
        hang = {"ma": c["ma"], "nhom": c["nhom"], "loai": c["loai"]}
        L.append("")
        L.append(f"■ {c['ma']} · {c['mo_ta']}")
        for b in BANS:
            k = KQ.get((b, c["ma"]))
            if k is None:
                continue
            d, v, ly = kiem(c, k)
            hang[b] = v
            hang[b + "_ly_do"] = ly
            hang[b + "_kiem"] = d
            ky = " ".join(f"{x}{'✓' if d.get(x) is True else '✗' if d.get(x) is False else '-'}" for x in ("D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8")) if d else ""
            L.append(f"  {b:<11}: {v:<15} {ly[:170]}" + (f"  [{ky}]" if ky else "") + (f" · đài đổi {d['dai_doi']}" if d.get("dai_doi") else "")
                     + (f" · nhật ký +{d['nk_moi']}" if d.get("nk_moi") else "") + (f" · nhật ký chấm +{d['nk_cham']}" if d.get("nk_cham") else ""))
            for x in tom_buoc(k):
                L.append(f"      · {x}")
        BANG.append(hang)
    L.append("")
    L.append("BẢNG TÓM TẮT (ca · " + " · ".join(BANS) + "):")
    for h in BANG:
        L.append(f"  {h['ma']:<12} " + " ".join(f"{h.get(b, '-'):<14}" for b in BANS))
    dem = {}
    for b in BANS:
        hs = [h for h in BANG if b in h]
        d = {}
        for h in hs:
            v = h[b] + (" NẶNG" if h[b] == "RUI_RO" and h[b + "_ly_do"].startswith("NẶNG") else " NHẸ" if h[b] == "RUI_RO" else "")
            d[v] = d.get(v, 0) + 1
        dem[b] = d
        L.append(f"  {b:<11}: " + " · ".join(f"{kk} {vv}" for kk, vv in sorted(d.items())))
    if GV:
        L.append("")
        L.append("■ GO-VE — cài rồi gỡ về chính bản vá trên cây mã GỐC (bản giữ trước cài · trả tệp ba pha · công cụ --go-ve-chot-chan trước khi xoá công cụ)")
        for (b, s) in GV:
            g = GVK.get((b, s), {})
            if "loi" in g:
                L.append(f"  {b:<11} có_sửa={s}: LỖI {g['loi'][-400:]}")
                continue
            sach = g["tep_ve_dung_sha"] and not g["tep_moi_sau_go"] and not g["luoc_do_sau_go_mat"] and not g["luoc_do_sau_go_doi"]
            L.append(f"  {b:<11} có_sửa={s}: tệp về đúng sha cũ {'✓' if g['tep_ve_dung_sha'] else '✗ ' + str(g['tep_lech'] + g['tep_mat'])} · "
                     f"tệp đổi khi cài {g['tep_doi_khi_cai']} · tệp lạ còn lại {g['tep_moi_sau_go'] or 'không'} · bản giữ khớp sha {g['ban_giu_khop_sha']}")
            L.append(f"      lược đồ DB: khi cài thêm {g['luoc_do_khi_cai_them'] or 'không'} · sau gỡ còn thêm {g['luoc_do_sau_go_them'] or 'không'} · "
                     f"mất {g['luoc_do_sau_go_mat'] or 'không'} · đổi {g['luoc_do_sau_go_doi'] or 'không'}")
            L.append(f"      lottery_results nền→cài→gỡ {g['lottery_results_nen_cai_go']} · final_bundles {g['final_bundles_nen_cai_go']} · chữ ký hàm ghi "
                     f"{' → '.join(('gốc' if 'ghi_de' not in x else 'ghi_de' + (' + nhat_ky' if 'nhat_ky' in x else '')) for x in g['sig_nen_cai_go'])}"
                     f" · hàm mới còn sau gỡ {g['ham_moi_sau_go']}")
            L.append(f"      sau cài: {json.dumps(g['buoc_sau_cai'], ensure_ascii=False)[:260]} · sau gỡ: {json.dumps(g['buoc_sau_go'], ensure_ascii=False)[:160]}"
                     f" · gỡ: {' | '.join(g['go'])[:200]} ⇒ {'SẠCH' if sach and not g['luoc_do_sau_go_them'] else 'SẠCH TỆP, DB GIỮ BẢNG NHẬT KÝ' if sach else 'CÒN DẤU VẾT'}")
    L.append(f"THU_SUA_CO_CHU_Y_539: xong {len(KQ)} lượt ca + {len(GVK)} lượt gỡ về · kho web/backend {'KHÔNG ĐỔI' if sha_kho_sau == sha_kho_truoc else 'ĐỔI'} · "
             f"{round(time.perf_counter() - t0)} giây")
    txt = "\n".join(L) + "\n"
    sys.stdout.write(txt)
    if not chi and not ban_chon:
        TB.ghi_an_toan(os.path.join(HERE, "thu_sua_co_chu_y_539_out.txt"), txt)
        TB.ghi_an_toan(os.path.join(HERE, "thu_sua_co_chu_y_539_out.json"), json.dumps(
            {"sha_kho_truoc": sha_kho_truoc, "sha_kho_sau": sha_kho_sau, "sha_ban": SHA, "bang": BANG, "dem": dem,
             "go_ve": {f"{b}|{s}": v for (b, s), v in GVK.items()}}, ensure_ascii=False, default=str) + "\n")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--con":
        con(a[1], a[2], a[3])
    elif a and a[0] == "--cham":
        con_cham(a[1], a[2], a[3], a[4])
    elif a and a[0] == "--pha":
        con_pha(a[1], a[2], a[3], int(a[4]))
    else:
        chi = set(a[a.index("--chi") + 1].split(",")) if "--chi" in a else None
        bc = set(a[a.index("--ban") + 1].split(",")) if "--ban" in a else None
        sys.exit(cha(chi, bc))
