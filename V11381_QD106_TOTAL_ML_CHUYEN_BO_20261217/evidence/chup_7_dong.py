"""FU-496 · 17/12/2026 — chụp 7 khung trên webapp BẢN CHÉP CỤC BỘ (<máy chủ>:8765, dựng bởi dung_ban_chep_cuc_bo.py, mở bởi chay_ban_chep_cuc_bo.py).

Phiên admin CHỈ cho bản chạy cục bộ đó: cookie ký bằng SESSION_SECRET giả trong .env của bản chép (cùng cách SessionMiddleware của
Starlette ký: TimestampSigner(secret).sign(b64(json))). Không đụng máy chủ.

Chạy (máy dev chưa có playwright):
  PLAYWRIGHT_BROWSERS_PATH=<scratch>/pw_browsers uv run --no-project --with playwright --with itsdangerous \
      python docs/phien_20261206/chi_thi_1712/fu496/chup_7_dong.py <thư_mục_làm_việc>
Ra: chup_*.png + chup_van_ban.json (cùng thư mục)
"""
import datetime as dt
import json
import os
import sys
from base64 import b64encode
from pathlib import Path

import itsdangerous
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
GOC_URL = "http://<máy chủ>:8765"
VN = dt.timezone(dt.timedelta(hours=7))
GIO_GIA = dt.datetime(2026, 12, 17, 3, 0, tzinfo=VN)   # 03:00 sáng giờ VN = 20:00 UTC ngày 16/12 ⇒ mã cũ (toISOString) ra 2026-12-16


def cookie(lam: Path) -> str:
    sec = [l.split("=", 1)[1].strip() for l in (lam / "goc" / ".env").read_text(encoding="utf-8").splitlines() if l.startswith("SESSION_SECRET=")][0]
    data = b64encode(json.dumps({"authenticated": True, "username": "admin", "role": "admin", "user_id": 1, "display_name": "admin"}).encode())
    return itsdangerous.TimestampSigner(sec).sign(data).decode()


def ghi_an_toan(p: Path, s: str) -> None:
    with open(str(p) + ".tmp", "w", encoding="utf-8", newline="") as fh:
        fh.write(s)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(str(p) + ".tmp", p)


def cho(page, ms=2500):
    try:
        page.wait_for_load_state("networkidle", timeout=45000)
    except Exception:
        pass
    page.wait_for_timeout(ms)


def chup_phan_tu(page, sel, ten, vb, khoa):
    loc = page.locator(sel).first
    try:
        loc.scroll_into_view_if_needed(timeout=8000)
        loc.screenshot(path=str(HERE / ten), timeout=20000)
        vb[khoa] = loc.inner_text(timeout=8000)[:6000]
        return True
    except Exception as e:
        vb[khoa] = f"KHÔNG CHỤP ĐƯỢC: {type(e).__name__}: {str(e)[:200]}"
        return False


def to_tien(page, chu, ten, vb, khoa, lop=("section-card", "card", "supp-section", "section", "monitor-section")):
    """Chụp phần tử tổ tiên gần nhất (theo lớp) của phần tử chứa chữ `chu`."""
    h = page.evaluate_handle("""([chu, lop]) => {
        const it = document.evaluate(`//*[contains(normalize-space(text()), "${chu}")]`, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
        if (!it) return null;
        let e = it;
        while (e && e !== document.body) { if (e.classList && lop.some(c => e.classList.contains(c))) return e; e = e.parentElement; }
        return it.parentElement;
    }""", [chu, list(lop)])
    el = h.as_element()
    if not el:
        vb[khoa] = f"KHÔNG THẤY CHỮ «{chu}»"
        return False
    try:
        el.scroll_into_view_if_needed(timeout=8000)
        el.screenshot(path=str(HERE / ten), timeout=20000)
        vb[khoa] = el.inner_text()[:8000]
        return True
    except Exception as e:
        vb[khoa] = f"KHÔNG CHỤP ĐƯỢC: {type(e).__name__}: {str(e)[:200]}"
        return False


def main() -> int:
    lam = Path(sys.argv[1]).resolve()
    vb, ck = {}, cookie(lam)
    with sync_playwright() as p:
        b = p.chromium.launch()

        def trang(gio_gia=None, w=1400):
            ctx = b.new_context(viewport={"width": w, "height": 1000}, timezone_id="Asia/Ho_Chi_Minh", locale="vi-VN")
            ctx.add_cookies([{"name": "session", "value": ck, "domain": "<máy chủ>", "path": "/"}])
            pg = ctx.new_page()
            loi = []
            pg.on("pageerror", lambda e: loi.append(str(e)[:200]))
            if gio_gia:
                pg.clock.set_fixed_time(gio_gia)
            return ctx, pg, loi

        # ---- dòng 1 + 2: /settings ----
        ctx, pg, loi = trang()
        pg.goto(GOC_URL + "/settings")
        cho(pg, 4000)
        vb["settings_ten_dang_nhap"] = pg.evaluate("document.body.innerText.slice(0,300)")
        pg.evaluate("switchLearningTab('effectiveness')")
        cho(pg, 2500)
        chup_phan_tu(pg, "#learningEffectivenessTab", "chup_d1_hieu_qua_toi.png", vb, "d1_hieu_qua")
        to_tien(pg, "AI MN (", "chup_d1_o_gio_ai_mn.png", vb, "d1_o_gio_ai_mn", lop=("form-group", "section-card"))
        vb["d1_nhan_gio"] = pg.evaluate("""[...document.querySelectorAll('label')].filter(l=>/AI MN|Free-Model/.test(l.textContent)).map(l=>l.textContent.trim()+' → '+((l.parentElement.querySelector('input')||{}).value||''))""")
        # a3b — tối
        pg.evaluate("switchRuleTab('basic')")
        cho(pg, 1200)
        chup_phan_tu(pg, "#section-rules", "chup_d2_cau_hinh_luat_toi.png", vb, "d2_cau_hinh_luat")
        pg.evaluate("switchRuleTab('advanced')")
        cho(pg, 1200)
        chup_phan_tu(pg, "#section-rules", "chup_d2_luat_tay_toi.png", vb, "d2_luat_tay")
        pg.evaluate("switchLearningTab('rules')")
        cho(pg, 2500)
        chup_phan_tu(pg, "#section-ai-learning", "chup_d2_bo_loc_phan_trang_toi.png", vb, "d2_bo_loc_phan_trang")
        vb["d2_mau_chu"] = pg.evaluate("""(() => {
            const r = {}; const cs = e => e ? getComputedStyle(e).color : null;
            const tim = t => document.evaluate(`//*[contains(normalize-space(text()), "${t}")]`, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
            for (const t of ['Phương Pháp Pha','Phương Pháp Thống Kê','Thống Kê Nâng Cao','Import Prompt Chuẩn','Trang 1/']) r[t] = cs(tim(t));
            r['--accent'] = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim();
            r['--chu-nhan'] = getComputedStyle(document.documentElement).getPropertyValue('--chu-nhan').trim();
            r['--text-secondary'] = getComputedStyle(document.documentElement).getPropertyValue('--text-secondary').trim();
            return r; })()""")
        # Đài Đích (mẫu thêm luật, chọn Thứ 2)
        try:
            pg.evaluate("showAddRuleModal()")
            cho(pg, 1200)
            vb["d2_chon_thu"] = pg.evaluate("""(() => { const s=[...document.querySelectorAll('select')].find(s=>[...s.options].some(o=>/Thứ 2|T2/.test(o.textContent)) && s.offsetParent);
                if(!s) return 'không thấy ô Thứ'; const o=[...s.options].find(o=>/Thứ 2|T2/.test(o.textContent)); s.value=o.value; s.dispatchEvent(new Event('change',{bubbles:true})); return 'đã chọn '+o.textContent.trim(); })()""")
            cho(pg, 1000)
            to_tien(pg, "Đài Đích", "chup_d2_dai_dich_toi.png", vb, "d2_dai_dich", lop=("modal-content", "modal", "form-group"))
            vb["d2_mau_dai_dich"] = pg.evaluate("""(() => { const e=document.evaluate('//*[contains(normalize-space(text()), "Đài Đích")]', document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; return e?getComputedStyle(e).color:null })()""")
        except Exception as e:
            vb["d2_dai_dich"] = f"lỗi {e}"
        # a3b — sáng
        pg.reload()
        cho(pg, 3000)
        pg.evaluate("document.documentElement.setAttribute('data-theme','light')")
        pg.evaluate("switchRuleTab('basic')")
        cho(pg, 800)
        chup_phan_tu(pg, "#section-rules", "chup_d2_cau_hinh_luat_sang.png", vb, "d2_cau_hinh_luat_sang")
        pg.evaluate("switchRuleTab('advanced')")
        cho(pg, 800)
        chup_phan_tu(pg, "#section-rules", "chup_d2_luat_tay_sang.png", vb, "d2_luat_tay_sang")
        vb["settings_loi_js"] = loi[:10]
        ctx.close()

        # ---- dòng 3: ngày VN, đồng hồ giả 03:00 sáng 17/12 giờ VN ----
        ngay = {}
        ctx, pg, loi = trang(GIO_GIA)
        pg.goto(GOC_URL + "/search")
        cho(pg, 2500)
        ngay["search_o_ngay_luc_mo"] = pg.evaluate("[...document.querySelectorAll('input[type=date]')].map(i=>i.id+'='+i.value)")
        nut = {}
        for t in ("Hôm nay", "Hôm qua", "2 ngày trước", "1 tuần trước"):
            try:
                pg.get_by_role("button", name=t).first.click(timeout=4000)
                pg.wait_for_timeout(500)
                nut[t] = pg.evaluate("[...document.querySelectorAll('input[type=date]')].map(i=>i.value).join(',')")
            except Exception as e:
                nut[t] = f"không bấm được ({type(e).__name__})"
        ngay["search_nut_nhanh"] = nut
        to_tien(pg, "Nhanh", "chup_d3_search.png", vb, "d3_search", lop=("search-box", "card", "section-card", "filter-bar"))
        pg.goto(GOC_URL + "/accuracy")
        cho(pg, 3000)
        ngay["accuracy_tu_den"] = pg.evaluate("[...document.querySelectorAll('input[type=date]')].map(i=>i.id+'='+i.value)")
        pg.goto(GOC_URL + "/pnl-tracker")
        cho(pg, 3000)
        ngay["pnl_o_ngay_sau_nap"] = pg.evaluate("[...document.querySelectorAll('input[type=date]')].map(i=>i.id+'='+i.value)")
        ngay["pnl_todayVN_trong_trang"] = pg.evaluate("typeof todayVN==='function' ? todayVN() : 'không có hàm todayVN'")
        pg.goto(GOC_URL + "/settings")
        cho(pg, 4000)
        pg.evaluate("switchLearningTab('reasoning')")
        cho(pg, 2000)
        ngay["settings_ly_giai_o_ngay"] = pg.evaluate("[...document.querySelectorAll('#learningReasoningTab input[type=date], input[type=date]')].filter(i=>i.offsetParent).map(i=>i.id+'='+i.value)")
        pg.evaluate("switchLearningTab('effectiveness')")
        cho(pg, 2500)
        ngay["settings_trong_so_nguon_ghi_chu"] = pg.evaluate("(document.getElementById('learningEffectivenessTab')||document.body).innerText.split('\\n').filter(l=>/lý giải|Chưa có|ngày 20/.test(l)).slice(0,6)")
        chup_phan_tu(pg, "#learningEffectivenessTab", "chup_d3_trong_so_nguon_0300.png", vb, "d3_trong_so_nguon_0300")
        ngay["date_now_trong_trang"] = pg.evaluate("new Date().toString()")
        ngay["loi_js"] = loi[:10]
        vb["d3_ngay_vn"] = ngay
        ctx.close()

        # ---- dòng 4: / khung «Chất lượng dự đoán» ----
        ctx, pg, loi = trang(w=1500)
        pg.goto(GOC_URL + "/")
        cho(pg, 4000)
        try:
            pg.evaluate("toggleQualityPanel()")
        except Exception as e:
            vb["d4_mo"] = f"lỗi {e}"
        cho(pg, 4000)
        chup_phan_tu(pg, "#qualityPanel", "chup_d4_chat_luong.png", vb, "d4_chat_luong")
        vb["d4_loi_js"] = loi[:10]
        ctx.close()

        # ---- dòng 5: /du-doan-test thẻ Luật → Prompt ----
        ctx, pg, loi = trang()
        pg.goto(GOC_URL + "/du-doan-test")
        cho(pg, 6000)
        vb["d5_so_khoi_do_song_song"] = pg.evaluate("[...document.querySelectorAll('.supp-section h2')].map(h=>h.textContent.trim())")
        n = pg.locator(".supp-section:has(h2:has-text('Đo song song'))").count()
        for i in range(n):
            loc = pg.locator(".supp-section:has(h2:has-text('Đo song song'))").nth(i)
            loc.scroll_into_view_if_needed()
            loc.screenshot(path=str(HERE / f"chup_d5_do_song_song_{i + 1}.png"))
            vb[f"d5_do_song_song_{i + 1}"] = loc.inner_text()[:5000]
        vb["d5_loi_js"] = loi[:10]
        ctx.close()

        # ---- dòng 6 + 7: /monitoring V87 · V98 ----
        ctx, pg, loi = trang(w=1600)
        pg.goto(GOC_URL + "/monitoring")
        cho(pg, 15000)
        vb["d67_bo_loc"] = pg.evaluate("(() => { const b=[...document.querySelectorAll('#panelFilterBar [data-filt]')].map(x=>x.dataset.filt+':'+x.textContent.trim()); applyPanelFilter('old'); return b; })()")
        cho(pg, 2500)
        chup_phan_tu(pg, "#sectionV87MasterIndex", "chup_d6_v87.png", vb, "d6_v87")
        vb["d6_nut_tab"] = pg.evaluate("[...document.querySelectorAll('#sectionV87MasterIndex button')].map(b=>b.textContent.trim()).filter(Boolean)")
        vb["d6_so_tab_nhan"] = pg.evaluate("[...document.querySelectorAll('#sectionV87MasterIndex .v87-so-tab')].map(e=>e.textContent)")
        chup_phan_tu(pg, "#sectionV98CommandCenter", "chup_d7_v98.png", vb, "d7_v98")
        try:
            pg.locator("#sectionV98CommandCenter summary").first.click(timeout=5000)
            pg.wait_for_timeout(1500)
            chup_phan_tu(pg, "#sectionV98CommandCenter", "chup_d7_v98_mo_gap.png", vb, "d7_v98_mo_gap")
        except Exception as e:
            vb["d7_v98_mo_gap"] = f"không bấm mở mục gập: {type(e).__name__}"
        vb["d67_loi_js"] = loi[:10]
        ctx.close()
        b.close()
    ghi_an_toan(HERE / "chup_van_ban.json", json.dumps(vb, ensure_ascii=False, indent=1))
    print(json.dumps({k: (v if isinstance(v, (list, dict)) else str(v)[:160]) for k, v in vb.items()}, ensure_ascii=False, indent=1)[:9000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
