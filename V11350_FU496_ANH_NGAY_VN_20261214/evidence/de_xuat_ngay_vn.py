# -*- coding: utf-8 -*-
"""FU-496 khung v2-11 (+ v2-6) — «hôm nay» tính theo UTC ⇒ mở trang 00:00–07:00 giờ VN thì ô ngày hiện NGÀY HÔM TRƯỚC.
BẢN SỬA ĐỀ XUẤT (CHƯA CÀI — chờ owner duyệt ảnh, QD-086 C4) cho ba trang; hai chỗ của trang Cài đặt nằm trong de_xuat_cai_dat.py (cùng tệp,
cùng lượt cài):
    search.html:1231   ô «Ngày xổ» mặc định                     new Date().toISOString()  (ngày UTC)
    search.html:1236   nút nhanh «Hôm nay / Hôm qua / 2 ngày / 1 tuần»  new Date() + setDate() rồi toISOString() (trộn giờ máy với ngày UTC)
    accuracy.js:519    «Từ ngày / Đến ngày» backtest (30 ngày)  như trên
    pnl-tracker.html:1104  todayVN(): cộng độ lệch múi giờ máy RỒI toISOString() — máy đặt giờ VN thì hai bước triệt tiêu ⇒ vẫn ngày UTC.
                           NHẸ: reloadAll() nạp xong ghi đè ô bằng `snap.today` của máy chủ (vn_now) ⇒ chỉ sai lúc đang nạp / khi nạp lỗi
                           (doc_du_lieu_ngay_vn.py: 3/28 lệnh cược thật khoá 00:00–07:00, mang ngày hôm trước — không quy được cho lỗi này)
    settings.js:926 · :1705  (de_xuat_cai_dat.py — NGAY2 · NGAY)
Cách sửa thống nhất: `new Date(Date.now() + 7 giờ)` rồi đọc bằng trường UTC (toISOString / setUTCDate) — đúng ở MỌI múi giờ máy (VN không đổi giờ
mùa hè). review-dashboard.html:925 đã sửa đúng họ lỗi này từ V10964 (chú thích ở đó tả đúng lối sai) — các trang này thì chưa.

Phép thử (RM-15) — chạy NGUYÊN VĂN mã trang (đoạn cắt từ tệp, không chép tay) trong Node, đồng hồ giả, dưới 3 múi giờ máy (Asia/Ho_Chi_Minh ·
UTC · America/New_York) × 8 mốc giờ VN (00:00:30 · 03:00 · 06:59 · 07:00 · 09:00 · 23:59 ngày 15/12/2026 · 01/01/2027 03:00 · 31/12/2026 23:59):
SAU phải đúng MỌI ca; TRƯỚC phải sai ít nhất một ca ở múi giờ VN (không thì phép không chặn được gì).
    python docs/phien_20261206/chi_thi_1412/fu496/de_xuat_ngay_vn.py   ⇒ thu_ngay_vn.txt · in DE_XUAT_NGAY_VN=AP_DUOC
    import: ban(rel) → nội dung tệp sau khi áp; doan(ten, ban) → đoạn mã chạy thử.
"""
import datetime as dt
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CRLF, LF = chr(13) + chr(10), chr(10)
_sp = importlib.util.spec_from_file_location("de_xuat_cai_dat", os.path.join(HERE, "de_xuat_cai_dat.py"))
DX = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(DX)

S, A, P, J = "web/frontend/search.html", "web/frontend/accuracy.js", "web/frontend/pnl-tracker.html", "web/frontend/settings.js"

SUA = {
    S: [
        ("""            const today = new Date().toISOString().split('T')[0];
            document.getElementById('searchDate').value = today;""",
         """            // FU-496 v2-11: ngày VN (UTC+7) — trước toISOString() = ngày UTC ⇒ mở trang 00:00–07:00 giờ VN thì ô ngày hiện hôm trước
            const today = new Date(Date.now() + 7 * 3600 * 1000).toISOString().split('T')[0];
            document.getElementById('searchDate').value = today;"""),
        ("""            const date = new Date();
            date.setDate(date.getDate() - daysAgo);""",
         """            // FU-496 v2-11: lùi ngày trên lịch VN (UTC+7), đọc bằng trường UTC cho khớp toISOString() bên dưới
            const date = new Date(Date.now() + 7 * 3600 * 1000);
            date.setUTCDate(date.getUTCDate() - daysAgo);"""),
    ],
    A: [
        ("""    const today = new Date();
    const thirtyDaysAgo = new Date(today);
    thirtyDaysAgo.setDate(today.getDate() - 30);""",
         """    // FU-496 v2-11: ngày VN (UTC+7) — trước toISOString() = ngày UTC ⇒ mở trang 00:00–07:00 giờ VN thì «Đến ngày» là hôm trước
    const today = new Date(Date.now() + 7 * 3600 * 1000);
    const thirtyDaysAgo = new Date(today);
    thirtyDaysAgo.setUTCDate(today.getUTCDate() - 30);"""),
    ],
    P: [
        ("""        const d = new Date();
        d.setHours(d.getHours() + (d.getTimezoneOffset() / 60) + 7);
        return d.toISOString().slice(0, 10);""",
         """        // FU-496 v2-11: cộng độ lệch múi giờ máy RỒI gọi toISOString() (luôn UTC) là tính hai lần — máy đặt giờ VN thì hai bước
        // triệt tiêu ⇒ ra ngày UTC (00:00–07:00 giờ VN hiện hôm trước). toISOString() đọc trường UTC nên chỉ cần dời đúng +7 giờ
        return new Date(Date.now() + 7 * 3600 * 1000).toISOString().slice(0, 10);"""),
    ],
}


def doc(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8", newline="") as fh:
        return fh.read().replace(CRLF, LF)


def ban(rel):
    t = doc(rel)
    for cu, moi in SUA[rel]:
        assert t.count(cu) == 1, f"{rel}: chuỗi cũ khớp {t.count(cu)} lần — {cu[:70]!r}"
        t = t.replace(cu, moi)
    return t


def noi_dung(rel, b):                       # b: 'cu' (đang phục vụ) | 'moi' (sau đề xuất)
    if rel == J:
        return DX.doc(J) if b == "cu" else DX.ban(J, "A")
    return doc(rel) if b == "cu" else ban(rel)


def khoi_ngoac(src, dau):
    i = src.index(dau)
    j = src.index("{", i)
    d = 0
    for k in range(j, len(src)):
        if src[k] == "{":
            d += 1
        elif src[k] == "}":
            d -= 1
            if d == 0:
                return src[i:k + 1]
    raise SystemExit(f"không khép ngoặc: {dau}")


def doan(ten, b):
    """Đoạn mã NGUYÊN VĂN của trang (bản b) + câu dò kết quả."""
    if ten == "search":
        t = noi_dung(S, b)
        a, z = t.index("        // Set default date to today"), t.index("        async function searchResults")
        return (t[a:z], "__ra.homnay = __el('searchDate').value; for (const n of [0, 1, 2, 7]) { setQuickDate(n); "
                        "__ra['q' + n] = __el('searchDate').value; }")
    if ten == "accuracy":
        return khoi_ngoac(noi_dung(A, b), "// ============ Init ============") + ");", \
            "__ra.den = __el('btEnd').value; __ra.tu = __el('btStart').value;"
    if ten == "pnl":
        return khoi_ngoac(noi_dung(P, b), "      function todayVN()"), "__ra.homnay = todayVN();"
    if ten == "set926":
        return khoi_ngoac(noi_dung(J, b), "    if (tab === 'reasoning') {"), "__ra.homnay = __el('reasoningDate').value;"
    if ten == "set1705":
        ham = khoi_ngoac(noi_dung(J, b), "async function loadSourceWeightsFromDB")
        return re.search(r"const today = [^\n]*;", ham).group(0), "__ra.homnay = today;"
    raise KeyError(ten)


NOI = {"search": "search.html ô «Ngày xổ» + 4 nút nhanh", "accuracy": "accuracy.js «Từ ngày / Đến ngày»",
       "pnl": "pnl-tracker.html todayVN() ô «Ngày»", "set926": "settings.js:926 ô ngày tab «Lý giải»",
       "set1705": "settings.js:1705 «hôm nay» trọng số nguồn"}
MUI = ["Asia/Ho_Chi_Minh", "UTC", "America/New_York"]
MOC = [(2026, 12, 15, 0, 0, 30), (2026, 12, 15, 3, 0, 0), (2026, 12, 15, 6, 59, 0), (2026, 12, 15, 7, 0, 0), (2026, 12, 15, 9, 0, 0),
       (2026, 12, 15, 23, 59, 0), (2027, 1, 1, 3, 0, 0), (2026, 12, 31, 23, 59, 0)]
VN = dt.timezone(dt.timedelta(hours=7))


def ms(m):
    return int(dt.datetime(*m, tzinfo=VN).timestamp() * 1000)


def mong_doi(ten, m):
    d = dt.date(*m[:3])
    s = lambda k: (d - dt.timedelta(days=k)).isoformat()  # noqa: E731
    if ten == "search":
        return {"homnay": s(0), "q0": s(0), "q1": s(1), "q2": s(2), "q7": s(7)}
    if ten == "accuracy":
        return {"den": s(0), "tu": s(30)}
    return {"homnay": s(0)}


NODE = r"""
const vm = require('vm');
const job = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = [];
for (const c of job) {
  const nen = `
    const __T = ${c.T};
    const __D = Date;
    class __DongHo extends __D { constructor(...a) { if (a.length === 0) super(__T); else super(...a); } static now() { return __T; } }
    globalThis.Date = __DongHo;
    var __o = {};
    function __el(id) { if (!__o[id]) __o[id] = { id, value: '', style: {}, addEventListener() {}, classList: { add() {}, remove() {}, toggle() {} } }; return __o[id]; }
    var document = { getElementById: __el, querySelector: () => ({ dispatchEvent() {} }), addEventListener: (ev, fn) => { if (ev === 'DOMContentLoaded') fn(); } };
    var loadDashboard = () => {};
    var Event = class { constructor(t) { this.type = t; } };
    var tab = 'reasoning';
    var __ra = {};
  `;
  try {
    const ra = vm.runInNewContext(nen + '\n' + c.ma + '\n' + c.do + '\nJSON.stringify(__ra)', {});
    out.push({ id: c.id, ra: JSON.parse(ra) });
  } catch (e) { out.push({ id: c.id, loi: String(e) }); }
}
process.stdout.write(JSON.stringify(out));
"""


def chay_thu():
    ca, kq = [], {}
    for ten in NOI:
        for b in ("cu", "moi"):
            ma, do = doan(ten, b)
            for i, m in enumerate(MOC):
                ca.append({"id": f"{ten}|{b}|{i}", "T": ms(m), "ma": ma, "do": do})
    for tz in MUI:
        r = subprocess.run(["node", "-e", NODE], input=json.dumps(ca).encode("utf-8"), capture_output=True,
                           env=dict(os.environ, TZ=tz), timeout=120)
        assert r.returncode == 0, r.stderr.decode("utf-8", "replace")[:500]
        for x in json.loads(r.stdout.decode("utf-8")):
            ten, b, i = x["id"].split("|")
            kq[(ten, b, tz, int(i))] = x.get("ra") or {"LOI": x.get("loi")}
    return kq


def kiem_cu_phap():
    for rel in (S, A, P):
        for b in ("cu", "moi"):
            t = noi_dung(rel, b)
            khoi = [t] if rel.endswith(".js") else [m.group(1) for m in re.finditer(r"<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>", t)]
            for k in khoi:
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8", newline=LF) as fh:
                    fh.write(k)
                r = subprocess.run(["node", "--check", fh.name], capture_output=True, text=True)
                os.remove(fh.name)
                assert r.returncode == 0, f"{rel} ({b}): node --check lỗi — {r.stderr[:300]}"
        print(f"  {rel}: áp {len(SUA[rel])}/{len(SUA[rel])} chỗ · node --check đạt (bản cũ và bản mới)")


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
    kiem_cu_phap()
    kq = chay_thu()
    dong = ["FU-496 v2-11 (+ v2-6) — chạy NGUYÊN VĂN mã trang trong Node, đồng hồ giả. «đúng» = ô ngày ra đúng ngày lịch VN của mốc giờ.",
            "Mốc giờ VN: " + " · ".join(f"{m[2]:02d}/{m[1]:02d}/{m[0]} {m[3]:02d}:{m[4]:02d}" for m in MOC), "",
            f"{'chỗ':44} {'múi giờ máy':18} {'TRƯỚC đúng':>11} {'SAU đúng':>9}"]
    sai_cu_vn, sai_moi, vi_du = 0, 0, []
    for ten, nhan in NOI.items():
        for tz in MUI:
            dc = dm = 0
            for i, m in enumerate(MOC):
                md = mong_doi(ten, m)
                c, n = kq[(ten, "cu", tz, i)], kq[(ten, "moi", tz, i)]
                dc += c == md
                dm += n == md
                if n != md:
                    sai_moi += 1
                    vi_du.append(f"  SAU SAI {ten} {tz} mốc {i}: {n} ≠ {md}")
                if c != md and tz == MUI[0]:
                    sai_cu_vn += 1
                    if len([v for v in vi_du if v.startswith(f"  TRƯỚC {ten} ")]) < 2:
                        vi_du.append(f"  TRƯỚC {ten} (máy giờ VN) mốc {m[2]:02d}/{m[1]:02d} {m[3]:02d}:{m[4]:02d}: ra {c} — đúng phải {md}")
            dong.append(f"{nhan:44} {tz:18} {dc:>8}/{len(MOC)} {dm:>6}/{len(MOC)}")
    dong += ["", "Ví dụ TRƯỚC sai (máy đặt giờ VN — như máy owner):"] + [v for v in vi_du if v.startswith("  TRƯỚC")]
    dong += [v for v in vi_du if v.startswith("  SAU SAI")]
    dong.append("")
    dong.append(f"TRƯỚC sai {sai_cu_vn} ca ở máy giờ VN · SAU sai {sai_moi} ca trên cả 3 múi giờ")
    ghi_an_toan(os.path.join(HERE, "thu_ngay_vn.txt"), LF.join(dong) + LF)
    print(LF.join(dong))
    assert sai_moi == 0, "SAU còn sai — không đạt"
    assert sai_cu_vn > 0, "TRƯỚC không sai ca nào ở múi giờ VN — phép thử không chặn được gì (RM-15)"
    print("DE_XUAT_NGAY_VN=AP_DUOC")


if __name__ == "__main__":
    main()
