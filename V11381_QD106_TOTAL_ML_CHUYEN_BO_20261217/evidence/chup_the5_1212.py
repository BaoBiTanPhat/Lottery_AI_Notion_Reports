"""FU-496 · 17/12/2026 — dòng 1 nhánh «có lý giải combo»: đồng hồ trình duyệt 12/12/2026 12:00 giờ VN (bản chép có dữ liệu tới 12/12) ⇒ thẻ 5 + ô trọng số nguồn
phải đọc công tắc thật. Chạy như chup_7_dong.py. Ra: chup_d1_hieu_qua_1212.png + dòng in ra."""
import datetime as dt, importlib.util, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("chup_7_dong", HERE / "chup_7_dong.py"); C7 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(C7)
lam = Path(sys.argv[1]).resolve(); ck = C7.cookie(lam)
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={"width": 1700, "height": 1000}, timezone_id="Asia/Ho_Chi_Minh")
    ctx.add_cookies([{"name": "session", "value": ck, "domain": "<máy chủ>", "path": "/"}])
    pg = ctx.new_page(); pg.clock.set_fixed_time(dt.datetime(2026, 12, 12, 12, 0, tzinfo=C7.VN))
    pg.goto(C7.GOC_URL + "/settings"); C7.cho(pg, 4000); pg.evaluate("switchLearningTab('effectiveness')"); C7.cho(pg, 3000)
    vb = {}; C7.chup_phan_tu(pg, "#learningEffectivenessTab", "chup_d1_hieu_qua_1212.png", vb, "t")
    print(vb["t"][:1400]); b.close()
