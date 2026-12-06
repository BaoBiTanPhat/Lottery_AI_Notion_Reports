# -*- coding: utf-8 -*-
"""FU-532 — ĐỀ XUẤT sửa bảng «Lịch sử /choi» hiện ✗ cho số của ngày CHƯA XỔ. CHỈ DỰNG ĐỀ XUẤT + ẢNH ĐỂ OWNER DUYỆT — KHÔNG CÀI.

Gốc lỗi (đọc mã, 06/12/2026): web/frontend/choi.html — panel lịch sử vẽ dấu từng số bằng `x.hit ? ✓ : ✗` mà KHÔNG xét `p.drawn`
(dòng `return esc(x.number)+(x.hit? ' ✓'… : ' ✗')`). API `_v10877_choi_history.compute_view` trả `hit = false` cho số của ngày chưa có
dòng kết quả ⇒ trang vẽ ✗ trước giờ xổ. Cột KQ đã đúng («CHƯA XỔ»); cột Nháy/Đài hiện «0».

Đề xuất (chỉ đổi hiển thị, KHÔNG đổi số, KHÔNG đổi cách chấm, KHÔNG đụng API):
  1. ngày chưa có kết quả: mỗi số hiện «⏳» thay «✗»; ô KQ «⏳ CHỜ KẾT QUẢ»; ô Nháy/Đài «—».
  2. ngày đã có kết quả: giữ nguyên ✓ / ✗ / ×nháy như hiện nay.
  3. lỗi API / chưa đăng nhập: giữ nguyên dòng báo («Chưa tải được (offline?)» / «Cần đăng nhập admin») — không vẽ dấu nào.

Phép kiểm (RM-15): dựng CẢ bản đang chạy và bản đề xuất bằng payload phát lại đã lưu (15:27 — cả 3 miền 06/12 chưa xổ; 16:45 — MN đã
xổ, MT/MB chưa) qua Edge headless; bản đang chạy PHẢI lộ ✗ ở dòng chưa xổ (tái hiện lỗi), bản đề xuất PHẢI không còn ✓/✗ ở dòng chưa xổ
và dòng đã xổ giữ đúng dấu theo per_number. Ảnh cắt đúng panel lịch sử để owner duyệt (QD-086 C4).

    python docs/phien_20261206/fu532/de_xuat_fu532.py
"""
import datetime as dt
import hashlib
import html as H
import json
import os
import re
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CHOI = os.path.join(REPO, "docs", "phien_20261206", "choi")
SRC = os.path.join(REPO, "web", "frontend", "choi.html")
DE_XUAT = os.path.join(HERE, "choi_fu532_de_xuat.html")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
TAM = tempfile.mkdtemp(prefix="fu532_")
_FONT = ('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" '
         'rel="stylesheet">')
SUA = [
    ("        var st = !p.drawn ? 'CHƯA XỔ' : (p.hit ? 'TRÚNG' : 'TRƯỢT');",
     "        var st = !p.drawn ? '⏳ CHỜ KẾT QUẢ' : (p.hit ? 'TRÚNG' : 'TRƯỢT');   // FU-532: chưa xổ ⇒ chờ, không phải thua"),
    ("          return esc(x.number)+(x.hit? ' ✓'+(x.nhay>1?('×'+x.nhay):'') : ' ✗');",
     "          return esc(x.number)+(!p.drawn ? ' ⏳' : (x.hit? ' ✓'+(x.nhay>1?('×'+x.nhay):'') : ' ✗'));   // FU-532"),
    ("           + '<td>'+esc(p.nhay_total)+'</td><td>'+esc(p.stations)+'</td>'",
     "           + '<td>'+(p.drawn ? esc(p.nhay_total) : '—')+'</td><td>'+(p.drawn ? esc(p.stations) : '—')+'</td>'   // FU-532"),
]


def sha(b: bytes) -> str:
    return hashlib.sha256(b.replace(b"\r", b"")).hexdigest()[:16]


def ghi_an_toan(p: str, t: str, newline: str = "\n") -> None:
    """Ghi .tmp → flush → fsync → os.replace → đọc lại so (cổng _v11019)."""
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline=newline) as fh:
        fh.write(t)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, p)
    with open(p, encoding="utf-8", newline="") as fh:
        assert len(fh.read()) >= len(t.replace("\r", "")), p


def dong_ho(iso_utc):
    return ("(function(){const T=Date.parse('" + iso_utc + "');const _D=Date;"
            "function FD(...a){if(!(this instanceof FD))return new _D(T).toString();return a.length?new _D(...a):new _D(T);}"
            "FD.prototype=_D.prototype;FD.now=()=>T;FD.UTC=_D.UTC;FD.parse=_D.parse;window.Date=FD;})();\n")


def tai_lieu(src, P, bo_lich_su=False, chi_panel=False):
    """Giả lập fetch bằng payload phát lại (cùng cách kiem_trang_that_choi.py); bo_lich_su ⇒ /api/admin/choi-history?days=30 lỗi."""
    r = {"money": P["money_board"], "h7": P["choi_history_7"], "h30": None if bo_lich_su else P["choi_history_30"],
         "bMN": P["bundle"]["MN"], "bMT": P["bundle"]["MT"], "bMB": P["bundle"]["MB"]}
    iso_utc = dt.datetime.fromisoformat(P["gio_vn"]).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    dau = ("<script>\n" + dong_ho(iso_utc) + "window.__P = " + json.dumps(r, ensure_ascii=False) + ";\n"
           "window.fetch = function(u, o){\n  u = String(u); var p = window.__P, k = null;\n"
           "  if (u.indexOf('/api/admin/money-board') === 0) k = 'money';\n"
           "  else if (u.indexOf('/api/admin/choi-history') === 0) k = (/[?&]days=7(&|$)/.test(u) ? 'h7' : 'h30');\n"
           "  else if (u.indexOf('/api/final-bundle/history') === 0) { var g = u.match(/region=(MN|MT|MB)/); k = g ? ('b' + g[1]) : null; }\n"
           "  var body = k ? p[k] : null;\n"
           "  if (k === 'h30' && !body) return Promise.reject(new Error('mô phỏng lỗi mạng'));\n"
           "  return Promise.resolve({ ok: !!body, status: body ? 200 : 404, json: function(){ return Promise.resolve(body || { success: false }); } });\n"
           "};\n</script>\n")
    duoi = ("<script>\n(function(){\n  function xong(){\n    var h = document.getElementById('choiHistoryPanel');\n"
            "    if (!h || /Đang tải/.test(h.textContent)) { setTimeout(xong, 40); return; }\n"
            "    var d = h.closest('details'); if (d) d.open = true;\n"
            + ("    var w = document.createElement('div'); w.style.cssText = 'padding:14px 18px;max-width:1240px';\n"
               "    Array.prototype.forEach.call(document.body.children, function(c){ c.style.display = 'none'; });\n"
               "    w.appendChild(d); document.body.insertBefore(w, document.body.firstChild); h.style.maxHeight = 'none';\n"
               if chi_panel else "")
            + "    setTimeout(function(){ var r = (d || h).getBoundingClientRect();\n"
            "      document.body.setAttribute('data-panel', JSON.stringify([Math.floor(r.top + window.scrollY), Math.ceil(r.bottom + window.scrollY)]));\n"
            "      document.body.setAttribute('data-h', String(Math.ceil(document.documentElement.scrollHeight))); document.title = 'XONG'; }, 200);\n"
            "  }\n  setTimeout(xong, 40);\n})();\n</script>\n")
    s = src
    assert s.count(_FONT) == 1 and s.count("<head>\n") == 1 and s.count("</body>") == 1
    s = s.replace(_FONT, "").replace("<head>\n", "<head>\n" + dau, 1)
    return s.replace("</body>", duoi + "</body>", 1)


def edge_dom(ten, src, P, bo=False):
    p = os.path.join(TAM, ten + ".html")
    ghi_an_toan(p, tai_lieu(src, P, bo))
    r = subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--virtual-time-budget=15000",
                        "--window-size=1280,900", "--dump-dom", "file:///" + p.replace("\\", "/")], capture_output=True, timeout=240)
    s = r.stdout.decode("utf-8", "replace")
    assert 'data-panel="' in s, f"Edge chưa dựng xong {ten}"
    return s, p


def chup(ten, src, P, rong=1280, cao=760):
    # chụp RIÊNG panel lịch sử: trang tự ẩn mọi khối khác và đưa panel lên đầu (lượt đầu cắt theo toạ độ bị lệch vì bố cục đổi theo cửa sổ)
    p = os.path.join(TAM, ten + "_panel.html")
    ghi_an_toan(p, tai_lieu(src, P, chi_panel=True))
    png = os.path.join(TAM, ten + "_panel.png")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--virtual-time-budget=15000",
                    f"--window-size={rong},{cao}", f"--screenshot={png}", "file:///" + p.replace("\\", "/")], capture_output=True, timeout=240)
    return png, 0, cao


def bang_lich_su(s):
    """[(ngày, miền, ô số, ô KQ, ô Nháy, ô Đài)] của bảng chi tiết trong panel lịch sử."""
    m = re.search(r'id="choiHistoryPanel"(.*?)</details>', s, re.S)
    blk = m.group(1) if m else ""
    tabs = re.findall(r"<table class=\"ch-ptable\"[^>]*>(.*?)</table>", blk, re.S)
    if len(tabs) < 2:
        return []
    out = []
    for tr in re.findall(r"<tr>(.*?)</tr>", tabs[1], re.S):
        td = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(td) >= 6:
            out.append(td)
    return out


def kiem(rows, P, ten):
    """Dòng chưa xổ: không có ✓/✗ trong ô số; dòng đã xổ: dấu từng số khớp per_number của API."""
    api = {(x["date"], x["region"]): x for x in P["choi_history_30"]["rows"]}
    loi, n_cho, n_xo = [], 0, 0
    for td in rows:
        x = api.get((td[0], td[1]))
        if not x:
            continue
        if not x["drawn"]:
            n_cho += 1
            if "✓" in td[2] or "✗" in td[2]:
                loi.append(f"{ten}: {td[0]} {td[1]} CHƯA XỔ mà ô số hiện «{td[2]}»")
        else:
            n_xo += 1
            for pn in x["per_number"]:
                dung_dau = "✓" if pn["hit"] else "✗"
                if not re.search(re.escape(pn["number"]) + r"\s*" + dung_dau, td[2]):
                    loi.append(f"{ten}: {td[0]} {td[1]} số {pn['number']} phải «{dung_dau}», ô là «{td[2]}»")
    return loi, n_cho, n_xo


def main() -> int:
    src = open(SRC, encoding="utf-8").read()
    print(f"bản đang chạy (kho = máy chủ sau V11298): sha {sha(src.encode())}")
    moi = src
    for a, b in SUA:
        assert moi.count(a) == 1, a[:50]
        moi = moi.replace(a, b)
    ghi_an_toan(DE_XUAT, moi)
    print(f"bản đề xuất: {os.path.relpath(DE_XUAT, REPO)} · sha {sha(moi.encode())} · đổi đúng {len(SUA)} dòng (chỉ hiển thị)")
    ket = {"sha_dang_chay": sha(src.encode()), "sha_de_xuat": sha(moi.encode()), "luot": []}
    tong_loi_moi, lo_cu = [], 0
    anh = []
    for nhan in ("1527", "1645"):
        P = json.load(open(os.path.join(CHOI, f"kiem_trang_that_choi_payload_20261206_{nhan}.json"), encoding="utf-8"))["D"]
        for ban, s_src in (("dang_chay", src), ("de_xuat", moi)):
            s, p = edge_dom(f"{ban}_{nhan}", s_src, P)
            rows = bang_lich_su(s)
            loi, n_cho, n_xo = kiem(rows, P, f"{ban} {nhan}")
            print(f"  payload {P['gio_vn'][11:16]} · {ban:9}: {len(rows)} dòng bảng · chưa xổ {n_cho} · đã xổ {n_xo} · lỗi {len(loi)}")
            for l in loi[:4]:
                print("     ", l)
            ket["luot"].append({"payload": nhan, "ban": ban, "dong": len(rows), "chua_xo": n_cho, "da_xo": n_xo, "loi": loi})
            if ban == "de_xuat":
                tong_loi_moi += loi
            else:
                lo_cu += len(loi)
            if nhan == "1645":
                png, top, bot = chup(f"{ban}_{nhan}", s_src, P)
                anh.append((ban, png, top, bot))
    # trạng thái lỗi API (bản đề xuất)
    P = json.load(open(os.path.join(CHOI, "kiem_trang_that_choi_payload_20261206_1645.json"), encoding="utf-8"))["D"]
    s, p = edge_dom("de_xuat_loi_api", moi, P, bo=True)
    m = re.search(r'id="choiHistoryPanel"[^>]*>(.*?)</div></details>', s, re.S)
    chu_loi = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else "?"
    print(f"  lỗi API (bản đề xuất): panel hiện «{chu_loi}» — không vẽ dấu nào")
    ket["loi_api"] = chu_loi
    # cắt ảnh panel lịch sử (bản đang chạy | bản đề xuất), dựng bằng PIL qua uv
    cat = os.path.join(TAM, "cat.py")
    ghi_an_toan(
        cat,
        "import sys, json\nfrom PIL import Image, ImageDraw, ImageFont\n"
        "a = json.loads(sys.argv[1]); out = sys.argv[2]\n"
        "ims = []\n"
        "for ten, png, top, bot in a:\n"
        "    im = Image.open(png).convert('RGB'); bot = min(bot, top + 900, im.height)\n"
        "    ims.append((ten, im.crop((0, max(0, top - 6), im.width, bot + 6))))\n"
        "w = sum(i.width for _, i in ims) + 30; h = max(i.height for _, i in ims) + 48\n"
        "can = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(can)\n"
        "try:\n    f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 22)\nexcept Exception:\n    f = None\n"
        "x = 0\n"
        "for ten, i in ims:\n"
        "    d.text((x + 12, 10), ten, fill=(25, 25, 25), font=f); can.paste(i, (x, 44)); x += i.width + 30\n"
        "can.save(out)\n")
    out_png = os.path.join(HERE, "anh_fu532_lich_su_truoc_sau_1645.png")
    arg = json.dumps([["BẢN ĐANG CHẠY (16:45 · MT/MB chưa xổ) — số của ngày chưa xổ vẫn hiện dấu X", anh[0][1], anh[0][2], anh[0][3]],
                      ["BẢN ĐỀ XUẤT FU-532 — ngày chưa xổ hiện «CHỜ KẾT QUẢ», số không có dấu", anh[1][1], anh[1][2], anh[1][3]]],
                     ensure_ascii=False)
    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.11", "--with", "pillow", "python", cat, arg, out_png], capture_output=True)
    print("  ảnh:", os.path.relpath(out_png, REPO) if os.path.exists(out_png) else "KHÔNG DỰNG ĐƯỢC " + r.stderr.decode("utf-8", "replace")[-300:])
    dat = not tong_loi_moi and lo_cu > 0
    ket["ket_luan"] = "DAT" if dat else "TRUOT"
    ghi_an_toan(os.path.join(HERE, "de_xuat_fu532_out.json"), json.dumps(ket, ensure_ascii=False, indent=1))
    print(f"FU532_DE_XUAT={'DAT' if dat else 'TRUOT'} · bản đang chạy tái hiện lỗi {lo_cu} chỗ · bản đề xuất lỗi {len(tong_loi_moi)} — CHƯA CÀI, chờ owner duyệt ảnh")
    return 0 if dat else 1


if __name__ == "__main__":
    sys.exit(main())
