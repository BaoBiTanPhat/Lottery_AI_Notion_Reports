# -*- coding: utf-8 -*-
"""FU-496 đợt 1 (QD-102) — ghép 4 khung MỘT phương án owner đã duyệt ảnh, rồi thử trên máy dev TRƯỚC khi lập phiếu cài:
    a3b      chữ nhấn tab khác trang Cài đặt: 7 chỗ `var(--accent)` (màu NỀN sau v2-polish-v3) ⇒ biến chữ `--chu-nhan` (+ dòng định nghĩa)
    v2-11    «hôm nay» theo giờ VN: search.html 2 · accuracy.js 1 · pnl-tracker.html 1 · settings.js 2 (v2-6 NGAY · NGAY2)
    G3       chữ «Rules hỗ trợ» khi luật TẮT: main.py 2 (thêm trường che_do_luat · bỏ đoạn «rules hỗ trợ» khi off) · app.js 8
    v2-3     thẻ «🧭 Luật → Prompt» /du-doan-test: main.py 5 · du-doan-test.html 9
KHÔNG gồm (chờ owner chọn A/B hoặc cần mã QD): khung «Hiệu quả» trang Cài đặt (che 4 số · đổi nhãn ô · giờ mặc định form), F, v2-5, a3c/a3d,
G3-số. Ô «weight-manual-rules» vẫn tô `var(--accent)` — nó thuộc khung «Hiệu quả» (đổi số «30%» ⇒ «—»), để nguyên tới khi owner chọn.

Chuỗi cũ/mới lấy NGUYÊN từ các tệp đề xuất đã trình ảnh (chi_thi_1412/fu496/de_xuat_*.py) — không chép tay. Đổi chuỗi phiên bản ?v= ba tệp JS
để trình duyệt không giữ bản cũ; cổng QD-096 (`_v20261205_kiem_qd096.py`) dò đúng chuỗi phiên bản settings.js ⇒ đổi theo (dòng dò + ca thử chặn).

Phép thử (không ghi gì vào kho; chỉ ghi tệp kết quả cạnh tệp này):
    T1  mỗi chuỗi cũ khớp ĐÚNG 1 lần trên bản gốc · áp tuần tự = áp ngược thứ tự (không chồng nhau) · kiểu xuống dòng từng tệp giữ nguyên
    T2  main.py · cổng QD-096 biên dịch được · node --check 3 tệp JS + MỌI khối <script> nội tuyến (khối nào bản cũ đạt thì bản mới phải đạt)
    T3  a3b: settings.html còn đúng 1 chữ tô `var(--accent)` (ô weight-manual-rules, khung «Hiệu quả») · settings.js 0 · `--chu-nhan` định nghĩa
        1 lần · bản cũ có 0 `var(--chu-nhan)` (phép chặn được — RM-15)
    T4  chuỗi cổng QD-096 K3 còn đúng 1 lần
    T5  v2-11: chạy NGUYÊN VĂN mã trang trong Node, đồng hồ giả, 3 múi giờ máy × 8 mốc — mới đúng mọi ca, cũ sai ≥ 1 ca ở máy giờ VN
    T6  G3: de_xuat_g3.kiem() trên bản ghép (K1 máy chủ cũ y hệt · K2 luật bật y hệt · K3 luật tắt hết chữ cũ · K4 dữ liệu route)
    T7  v2-3: de_xuat_v2_3.main() trên bản ghép, nền = main.py đã có G3 (K5 ⇒ phần v2-3 chỉ nằm trong vùng doctrine) · K1–K6
    T8  chuỗi phiên bản ?v= mới có 1 lần, cũ 0 lần
    T9  cổng QD-096 chạy trên cây tạm chứa bản ghép ⇒ KIEM_QD096=DAT · --thu-chan ⇒ THU_CHAN_QD096=DAT (cây tạm xoá sau khi chạy)
    python docs/phien_20261206/chi_thi_1512/fu496_dot1/va_fu496_dot1.py      ⇒ thu_fu496_dot1_out.txt · in THU_FU496_DOT1=DAT
    import: ban_moi() → {tệp: bytes mới, giữ kiểu xuống dòng của tệp gốc} · ban_cu() → {tệp: bytes gốc} · SUA
"""
import contextlib
import hashlib
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
FU = os.path.join(REPO, "docs", "phien_20261206", "chi_thi_1412", "fu496")
CR, LF = chr(13), chr(10)
CRLF = CR + LF
PHIEN = "20261215-fu496d1"


def _nap(ten):
    sp = importlib.util.spec_from_file_location(ten, os.path.join(FU, ten + ".py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


C = _nap("de_xuat_cai_dat")
NG = _nap("de_xuat_ngay_vn")
G3 = _nap("de_xuat_g3")
V23 = _nap("de_xuat_v2_3")

MAIN, APP, SET_H, SET_J = "web/backend/main.py", "web/frontend/app.js", "web/frontend/settings.html", "web/frontend/settings.js"
SEARCH, ACC_J, PNL, DDT = "web/frontend/search.html", "web/frontend/accuracy.js", "web/frontend/pnl-tracker.html", "web/frontend/du-doan-test.html"
IDX, ACC_H, QD096 = "web/frontend/index.html", "web/frontend/accuracy.html", "web/backend/_v20261205_kiem_qd096.py"
assert (G3.M, G3.A, V23.M, V23.H) == (MAIN, APP, MAIN, DDT)
assert (NG.S, NG.A, NG.P, NG.J) == (SEARCH, ACC_J, PNL, SET_J)

BUMP = {
    IDX: [('<script src="app.js?v=20261202-v11224-fu496"></script>', f'<script src="app.js?v={PHIEN}"></script>')],
    ACC_H: [('<script src="/accuracy.js?v=20261202-v11224-fu496"></script>', f'<script src="/accuracy.js?v={PHIEN}"></script>')],
    SET_H: [('<script src="/settings.js?v=20261205-qd096"></script>', f'<script src="/settings.js?v={PHIEN}"></script>')],
}
SUA_QD096 = [
    ("      reasoning.trang_thai_luat TẮT; settings.html — id ô / nhãn / gợi ý, lớp .o-luat-tat, settings.js?v=20261205-qd096.",
     f"      reasoning.trang_thai_luat TẮT; settings.html — id ô / nhãn / gợi ý, lớp .o-luat-tat, settings.js?v={PHIEN} (FU-496 đợt 1 · 15/12;\n"
     "      trước đó 20261205-qd096)."),
    ("        \"phiên bản settings.js\": '<script src=\"/settings.js?v=20261205-qd096\"></script>',",
     f"        \"phiên bản settings.js\": '<script src=\"/settings.js?v={PHIEN}\"></script>',"),
    ('    ("K3", "../frontend/settings.html", lambda s: _tt(s, "settings.js?v=20261205-qd096", "settings.js?v=20261202-v11221")),',
     f'    ("K3", "../frontend/settings.html", lambda s: _tt(s, "settings.js?v={PHIEN}", "settings.js?v=20261205-qd096")),'),
]

SUA = {
    SET_H: C.A3B_HTML + [C.MD_CU[-1]] + BUMP[SET_H],
    SET_J: C.A3B_JS + [(C.NGAY_CU, C.NGAY_MOI), (C.NGAY2_CU, C.NGAY2_MOI)],
    SEARCH: NG.SUA[SEARCH],
    ACC_J: NG.SUA[ACC_J],
    PNL: NG.SUA[PNL],
    MAIN: G3.SUA[MAIN] + V23.SUA[MAIN],
    APP: G3.SUA[APP],
    DDT: V23.SUA[DDT],
    IDX: BUMP[IDX],
    ACC_H: BUMP[ACC_H],
    QD096: SUA_QD096,
}
KHUNG = {SET_H: "a3b + phiên bản", SET_J: "a3b + v2-6", SEARCH: "v2-11", ACC_J: "v2-11", PNL: "v2-11", MAIN: "G3 (2) + v2-3 (5)",
         APP: "G3", DDT: "v2-3", IDX: "phiên bản app.js", ACC_H: "phiên bản accuracy.js", QD096: "cổng QD-096 theo phiên bản"}


def doc_tho(rel):
    with open(os.path.join(REPO, rel), "rb") as fh:
        return fh.read()


def lf(b):
    return b.decode("utf-8").replace(CRLF, LF)


def kieu_dong(b):
    """'crlf' nếu tệp gốc dùng CRLF, 'lf' nếu không — kho trộn cả hai kiểu (main.py · app.js · settings.js … LF; settings.html … CRLF)."""
    return "crlf" if CRLF.encode() in b else "lf"


def ve_kieu(t, kieu):
    return (t.replace(LF, CRLF) if kieu == "crlf" else t).encode("utf-8")


def ap(t, ds, rel=""):
    for cu, moi in ds:
        n = t.count(cu)
        assert n == 1, f"{rel}: chuỗi cũ khớp {n} lần — {cu[:80]!r}"
        t = t.replace(cu, moi)
    return t


def ban_cu():
    return {rel: doc_tho(rel) for rel in SUA}


def ban_moi():
    ra = {}
    for rel, ds in SUA.items():
        goc = doc_tho(rel)
        t, kieu = lf(goc), kieu_dong(goc)
        assert ve_kieu(t, kieu) == goc, f"{rel}: tệp gốc trộn CRLF với LF — ghép sẽ đổi xuống dòng"
        ra[rel] = ve_kieu(ap(t, ds, rel), kieu)
    return ra


def sha(b, bo_cr=False):
    return hashlib.sha256(b.replace(CR.encode(), b"") if bo_cr else b).hexdigest()


def node_check(code):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8", newline=LF) as fh:
        fh.write(code)
    try:
        r = subprocess.run(["node", "--check", fh.name], capture_output=True, text=True)
        return r.returncode == 0
    finally:
        os.remove(fh.name)


def khoi_script(t):
    return [m.group(1) for m in re.finditer(r"<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>", t)]


def t1(cu, moi):
    dong = []
    for rel, ds in SUA.items():
        t0 = lf(cu[rel])
        for c_, _ in ds:
            assert t0.count(c_) == 1, f"T1 {rel}: chuỗi cũ khớp {t0.count(c_)} lần trên bản gốc — {c_[:70]!r}"
        nguoc = ap(t0, list(reversed(ds)), rel)
        assert nguoc == lf(moi[rel]), f"T1 {rel}: áp ngược thứ tự ra khác — hai chỗ sửa chồng nhau"
        kieu = kieu_dong(cu[rel])
        n_crlf, n_lf = moi[rel].count(CRLF.encode()), moi[rel].count(LF.encode())
        assert (n_crlf == n_lf) if kieu == "crlf" else (n_crlf == 0), f"T1 {rel}: kiểu xuống dòng bản mới khác bản gốc ({kieu})"
        dong.append(f"  {rel:34} {KHUNG[rel]:24} áp {len(ds):>2}/{len(ds):<2} · {kieu:4} · sha {sha(cu[rel])[:12]} → {sha(moi[rel])[:12]}")
    return dong


def t2(cu, moi):
    dong = []
    for rel in (MAIN, QD096):
        compile(lf(moi[rel]), rel, "exec")
    dong.append("  main.py · _v20261205_kiem_qd096.py biên dịch được")
    for rel in (SET_J, ACC_J, APP):
        assert node_check(lf(moi[rel])), f"T2 {rel}: node --check lỗi"
    dong.append("  settings.js · accuracy.js · app.js: node --check đạt")
    for rel in (SET_H, SEARCH, PNL, DDT, IDX, ACC_H):
        kc, km = khoi_script(lf(cu[rel])), khoi_script(lf(moi[rel]))
        assert len(kc) == len(km), f"T2 {rel}: số khối <script> nội tuyến đổi {len(kc)} → {len(km)}"
        oc, om = [node_check(k) for k in kc], [node_check(k) for k in km]
        hong = [i for i, (a, b) in enumerate(zip(oc, om)) if a and not b]
        assert not hong, f"T2 {rel}: khối <script> {hong} bản cũ đạt mà bản mới lỗi"
        dong.append(f"  {rel}: {len(km)} khối <script> nội tuyến · node --check cũ {sum(oc)}/{len(oc)} · mới {sum(om)}/{len(om)}")
    return dong


MAU_ACCENT = re.compile(r"(?<![-\w])color: *var\(--accent\)")


def t3(cu, moi):
    h, j, h0, j0 = lf(moi[SET_H]), lf(moi[SET_J]), lf(cu[SET_H]), lf(cu[SET_J])
    con_h = [m.start() for m in MAU_ACCENT.finditer(h)]
    assert len(con_h) == 1 and 'id="weight-manual-rules"' in h[con_h[0]:con_h[0] + 120], \
        f"T3: settings.html còn {len(con_h)} chữ tô var(--accent) (phải đúng 1 — ô weight-manual-rules)"
    assert not MAU_ACCENT.findall(j), "T3: settings.js còn chữ tô var(--accent)"
    assert h.count(":root{--chu-nhan:#a78bfa;}") == 1, "T3: thiếu / trùng định nghĩa --chu-nhan"
    dung_h, dung_j = h.count("var(--chu-nhan)"), j.count("var(--chu-nhan)")
    assert (dung_h, dung_j) == (4, 2), f"T3: số chỗ dùng var(--chu-nhan) {dung_h}/{dung_j} (phải 4/2)"
    assert "var(--chu-nhan)" not in h0 + j0 and "--chu-nhan:" not in h0, "T3: bản cũ đã có --chu-nhan — phép không chặn được gì"
    assert len(MAU_ACCENT.findall(h0)) == 6 and len(MAU_ACCENT.findall(j0)) == 2, "T3: bản cũ không đúng 6 + 2 chữ --accent như lúc dựng ảnh"
    assert h.count("color: var(--accent-foreground);") == h0.count("color: var(--accent-foreground);") + 1
    return [f"  chữ tô var(--accent): settings.html 6 → 1 (ô weight-manual-rules, khung «Hiệu quả» chưa duyệt) · settings.js 2 → 0",
            f"  var(--chu-nhan): html {dung_h} · js {dung_j} · định nghĩa 1 · ô đếm luật #a78bfa cố định · nút Import chữ --accent-foreground"]


def t4(moi):
    h, j = lf(moi[SET_H]), lf(moi[SET_J])
    hong = [m for m in C.K3_JS if j.count(m) != 1] + [m for m in C.K3_HT if h.count(m) != 1]
    assert not hong, f"T4: chuỗi cổng QD-096 K3 không còn đúng 1 lần — {hong}"
    return [f"  chuỗi cổng QD-096 K3: {len(C.K3_JS)} trong settings.js + {len(C.K3_HT)} trong settings.html, mỗi chuỗi đúng 1 lần"]


def t5(moi):
    goc = NG.noi_dung
    NG.noi_dung = lambda rel, b: goc(rel, "cu") if b == "cu" else lf(moi[rel])
    try:
        kq = NG.chay_thu()
    finally:
        NG.noi_dung = goc
    sai_cu_vn = sai_moi = 0
    dong = []
    for ten, nhan in NG.NOI.items():
        for tz in NG.MUI:
            dc = dm = 0
            for i, m in enumerate(NG.MOC):
                md = NG.mong_doi(ten, m)
                c, n = kq[(ten, "cu", tz, i)], kq[(ten, "moi", tz, i)]
                dc += c == md
                dm += n == md
                sai_moi += n != md
                sai_cu_vn += (c != md) and tz == NG.MUI[0]
            dong.append(f"  {nhan:44} {tz:18} cũ đúng {dc}/{len(NG.MOC)} · mới đúng {dm}/{len(NG.MOC)}")
    assert sai_moi == 0, f"T5: bản mới sai {sai_moi} ca"
    assert sai_cu_vn > 0, "T5: bản cũ không sai ca nào ở máy giờ VN — phép không chặn được gì (RM-15)"
    dong.append(f"  ⇒ cũ sai {sai_cu_vn} ca ở máy giờ VN · mới sai 0 ca trên cả 3 múi giờ")
    return dong


def _cam(f):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = f()
    return r, buf.getvalue()


def _nguon_du_lieu(ten):
    """Dữ liệu route: ưu tiên bản chạy với main.py ĐÃ GHÉP (doc_du_lieu_dot1.py, thư mục này); không có thì bản của đề xuất gốc."""
    return HERE if os.path.exists(os.path.join(HERE, ten)) else FU


def t6(moi):
    goc, goc_here = G3.ban, G3.HERE
    G3.ban = lambda rel: lf(moi[rel])
    G3.HERE = _nguon_du_lieu("du_lieu_g3.json")
    try:
        _, out = _cam(G3.kiem)
    finally:
        G3.ban, G3.HERE = goc, goc_here
    nguon = "doc_du_lieu_dot1.py (main.py ghép)" if _nguon_du_lieu("du_lieu_g3.json") == HERE else "doc_du_lieu_g3.py (đề xuất gốc)"
    return [f"  dữ liệu route: {nguon}"] + ["  " + x.strip() for x in out.strip().splitlines()]


def t7(cu, moi):
    nen_main = ap(lf(cu[MAIN]), G3.SUA[MAIN], MAIN)
    gd, gb, gh = V23.doc, V23.ban, V23.HERE
    V23.doc = lambda rel: nen_main if rel == MAIN else lf(cu[rel])
    V23.ban = lambda rel, t=None: lf(moi[rel])
    V23.HERE = _nguon_du_lieu("du_lieu_v2_3.json")
    try:
        rc, out = _cam(V23.main)
    finally:
        V23.doc, V23.ban, V23.HERE = gd, gb, gh
    assert rc == 0, "T7: de_xuat_v2_3.main() trượt trên bản ghép —\n" + out
    nguon = "doc_du_lieu_dot1.py (main.py ghép)" if _nguon_du_lieu("du_lieu_v2_3.json") == HERE else "doc_du_lieu_v2_3.py (đề xuất gốc)"
    return [f"  dữ liệu route: {nguon}"] + ["  " + x.rstrip() for x in out.strip().splitlines() if x.strip()]


def t8(moi):
    dong = []
    for rel, ds in BUMP.items():
        (c_, m_), = ds
        t = lf(moi[rel])
        assert t.count(m_) == 1 and t.count(c_) == 0, f"T8 {rel}"
        nguon = re.search(r'src="([^"]+)"', m_).group(1)
        dong.append(f"  {rel}: {nguon}")
    return dong


def t9(moi):
    T0 = tempfile.mkdtemp(prefix="thu_dot1_qd096_")
    tb, tf = os.path.join(T0, "web", "backend"), os.path.join(T0, "web", "frontend")
    os.makedirs(tb)
    os.makedirs(tf)
    try:
        for t in ("gpt_analyzer.py", "combo_super.py", "_v98_command_center.py"):
            shutil.copy2(os.path.join(REPO, "web", "backend", t), tb)
        shutil.copy2(os.path.join(REPO, "web", "frontend", "monitoring.html"), tf)
        for rel in (MAIN, QD096, SET_J, SET_H):
            with open(os.path.join(T0, rel), "wb") as fh:
                fh.write(moi[rel])
        db = os.path.join(REPO, "data", "lottery_ai.db")
        dong = []
        for them, dau in (([], "KIEM_QD096=DAT"), (["--thu-chan"], "THU_CHAN_QD096=DAT")):
            r = subprocess.run([sys.executable, os.path.join(tb, "_v20261205_kiem_qd096.py"), "--thu-muc", tb, "--db", db] + them,
                               capture_output=True, timeout=600, env=dict(os.environ, PYTHONIOENCODING="utf-8"))
            out = r.stdout.decode("utf-8", "replace")
            assert r.returncode == 0 and dau in out, f"T9 {' '.join(them) or 'kiểm'}: trượt —\n{out[-1500:]}"
            dong.append("  " + [x for x in out.splitlines() if x.strip()][-1].strip())
        return dong
    finally:
        shutil.rmtree(T0, ignore_errors=True)


def ghi_an_toan(p, t):
    with open(p + ".tmp", "w", encoding="utf-8", newline=LF) as fh:
        fh.write(t)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)
    with open(p, encoding="utf-8", newline=LF) as fh:
        assert fh.read() == t


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cu, moi = ban_cu(), ban_moi()
    dong = ["FU-496 đợt 1 (QD-102) — a3b · v2-11 ngày VN (+ v2-6) · G3 chữ · v2-3 — thử trên máy dev, bản gốc = tệp trong kho (khớp máy chủ)", ""]
    for ten, f in (("T1 áp + không chồng nhau + CRLF", lambda: t1(cu, moi)), ("T2 cú pháp", lambda: t2(cu, moi)),
                   ("T3 a3b", lambda: t3(cu, moi)), ("T4 chuỗi cổng QD-096 K3", lambda: t4(moi)),
                   ("T5 v2-11 ngày VN (Node, đồng hồ giả)", lambda: t5(moi)), ("T6 G3 (de_xuat_g3.kiem trên bản ghép)", lambda: t6(moi)),
                   ("T7 v2-3 (de_xuat_v2_3.main trên bản ghép, nền main.py đã có G3)", lambda: t7(cu, moi)),
                   ("T8 chuỗi phiên bản", lambda: t8(moi)), ("T9 cổng QD-096 trên cây tạm", lambda: t9(moi))):
        dong.append(ten)
        dong += f()
        dong.append("")
    dong.append("sha bản mới (bỏ CR — so được với sha máy chủ tính kiểu bỏ CR):")
    dong += [f"  {rel:34} {sha(moi[rel], True)}" for rel in SUA]
    dong.append("")
    dong.append("THU_FU496_DOT1=DAT")
    ghi_an_toan(os.path.join(HERE, "thu_fu496_dot1_out.txt"), LF.join(dong) + LF)
    print(LF.join(dong))
    return 0


if __name__ == "__main__":
    sys.exit(main())
