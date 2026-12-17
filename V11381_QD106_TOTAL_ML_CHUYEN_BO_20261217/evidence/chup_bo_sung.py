"""FU-496 · 17/12/2026 — lượt chụp bổ sung trên bản chép cục bộ: «Đài Đích» (a3b ⑤, tối + sáng) · màu chữ 6 chỗ a3b ở giao diện sáng ·
/du-doan-test thẻ «Luật → Prompt» cho MT và MB (trang mở mặc định MN) · khung «Chất lượng dự đoán» giao diện sáng.

Chạy giống chup_7_dong.py (uv + playwright + itsdangerous; PLAYWRIGHT_BROWSERS_PATH trỏ thư mục tạm của phiên).
Ra: chup_bs_*.png + chup_bo_sung_van_ban.json
"""
import importlib.util
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("chup_7_dong", HERE / "chup_7_dong.py")
C7 = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(C7)

MAU_JS = """(() => {
    const r = {}; const cs = e => e ? getComputedStyle(e).color : null; const bg = e => e ? getComputedStyle(e).backgroundColor : null;
    const tim = t => document.evaluate(`//*[contains(normalize-space(text()), "${t}")]`, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
    for (const t of ['Phương Pháp Pha','Phương Pháp Thống Kê','Thống Kê Nâng Cao','Cụm Dao Động (Cluster)','Trang 1/','Đài Đích']) r[t] = cs(tim(t));
    const nut = [...document.querySelectorAll('button')].find(b => /Import Prompt Chuẩn/.test(b.textContent));
    r['nút Import Prompt Chuẩn (chữ / nền)'] = nut ? cs(nut) + ' / ' + bg(nut) : null;
    const pc = tim('Prompt Chuẩn (Handcoded'); r['«Prompt Chuẩn (Handcoded…)» trong ô gợi ý'] = cs(pc);
    const dem = document.getElementById('rulesFilterCount') || [...document.querySelectorAll('span,div')].find(e => e.children.length === 0 && /^\\d+$/.test(e.textContent.trim()) && e.closest('#section-ai-learning'));
    r['ô đếm bộ lọc luật'] = dem ? dem.textContent.trim() + ' · ' + cs(dem) : null;
    r['data-theme'] = document.documentElement.getAttribute('data-theme');
    r['--chu-nhan'] = getComputedStyle(document.documentElement).getPropertyValue('--chu-nhan').trim();
    return r; })()"""


def main() -> int:
    lam = Path(sys.argv[1]).resolve()
    vb, ck = {}, C7.cookie(lam)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for theme in ("dark", "light"):
            ctx = b.new_context(viewport={"width": 1400, "height": 1000}, timezone_id="Asia/Ho_Chi_Minh", locale="vi-VN")
            ctx.add_cookies([{"name": "session", "value": ck, "domain": "<máy chủ>", "path": "/"}])
            pg = ctx.new_page()
            pg.goto(C7.GOC_URL + "/settings")
            C7.cho(pg, 4000)
            # trang ghi cứng <html data-theme="dark"> ⇒ localStorage không đè được; nút đổi giao diện (layout-v2.js setTheme) đặt thuộc tính này
            pg.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')")
            pg.evaluate("switchLearningTab('rules')")
            C7.cho(pg, 2000)
            pg.evaluate("showAddRuleModal()")
            C7.cho(pg, 1000)
            vb[f"dai_dich_{theme}_chon"] = pg.evaluate("(() => { const s=document.getElementById('rule_day'); s.value='0'; s.dispatchEvent(new Event('change',{bubbles:true})); showStationSchedule('target'); return s.options[s.selectedIndex].textContent.trim(); })()")
            pg.wait_for_timeout(800)
            C7.chup_phan_tu(pg, "#stationScheduleTarget", f"chup_bs_dai_dich_{theme}.png", vb, f"dai_dich_{theme}")
            vb[f"mau_{theme}"] = pg.evaluate(MAU_JS)
            pg.evaluate("document.querySelectorAll('.modal, .modal-overlay').forEach(m => m.style.display='none')")
            pg.evaluate("switchRuleTab('advanced')")
            vb[f"mau_{theme}_tab_nang_cao"] = pg.evaluate(MAU_JS)
            if theme == "light":
                pg.evaluate("switchLearningTab('rules')")
                C7.cho(pg, 1500)
                C7.chup_phan_tu(pg, "#section-ai-learning", "chup_bs_bo_loc_phan_trang_sang.png", vb, "bo_loc_phan_trang_sang")
            ctx.close()
        # /du-doan-test MT · MB
        ctx = b.new_context(viewport={"width": 1400, "height": 1000}, timezone_id="Asia/Ho_Chi_Minh", locale="vi-VN")
        ctx.add_cookies([{"name": "session", "value": ck, "domain": "<máy chủ>", "path": "/"}])
        pg = ctx.new_page()
        pg.goto(C7.GOC_URL + "/du-doan-test")
        C7.cho(pg, 6000)
        for rg in ("MT", "MB"):
            pg.evaluate(f"setRegion('{rg}')")
            C7.cho(pg, 6000)
            loc = pg.locator(".supp-section:has(h2:has-text('Đo song song'))")
            vb[f"d5_{rg}_so_khoi"] = loc.count()
            if loc.count():
                loc.first.scroll_into_view_if_needed()
                loc.first.screenshot(path=str(HERE / f"chup_bs_d5_do_song_song_{rg}.png"))
                vb[f"d5_{rg}"] = loc.first.inner_text()[:5000]
        ctx.close()
        # / khung chất lượng — giao diện sáng (ảnh duyệt có anh_g3_sang.png)
        ctx = b.new_context(viewport={"width": 1500, "height": 1000}, timezone_id="Asia/Ho_Chi_Minh", locale="vi-VN")
        ctx.add_cookies([{"name": "session", "value": ck, "domain": "<máy chủ>", "path": "/"}])
        pg = ctx.new_page()
        pg.goto(C7.GOC_URL + "/")
        C7.cho(pg, 4000)
        pg.evaluate("document.documentElement.setAttribute('data-theme','light')")
        pg.evaluate("toggleQualityPanel()")
        C7.cho(pg, 4000)
        C7.chup_phan_tu(pg, "#qualityPanel", "chup_bs_d4_chat_luong_sang.png", vb, "d4_chat_luong_sang")
        ctx.close()
        b.close()
    C7.ghi_an_toan(HERE / "chup_bo_sung_van_ban.json", json.dumps(vb, ensure_ascii=False, indent=1))
    print(json.dumps({k: (v if isinstance(v, (list, dict, int)) else str(v)[:300]) for k, v in vb.items()}, ensure_ascii=False, indent=1)[:8000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
