# -*- coding: utf-8 -*-
"""FU-496 khung v2-5 — /monitoring «🎯 V98 Command Center»: khung là ẢNH CHỤP 09/05/2026 nhưng không nói vậy.

Mã đang phục vụ (đo 14/12/2026 23:43, `doc_du_lieu_v2_5.py`, chỉ đọc):
  · 4/10 bảng ghi cứng hoàn toàn trong `_v98_command_center.py` ngày 09/05 (P1 SSOT · P2 runtime · P4 nguyên nhân · P10 đồng bộ);
    4 bảng trộn chữ ghi cứng với số đếm (P3 danh sách job · P5 FU-169…175 · P6 SP-4.1 · P8 hạn 21/05); 2 bảng đếm từ bảng shadow (P7 · P9).
  · P3 «Natural-Fire»: 10/11 dòng «❌ NOT FIRED» (đỏ) + C16 «UNCLEAR» — mọi máy ghi đã dừng có chủ ý: 9 job đăng ký qua công tắc G4
    `scheduler.EXPERIMENT_JOBS_ENABLED = False` (V11221 · QD-085 · QD-086 C1 · QD-089), V81 gỡ ở V11210 (QD-083, tắt từ 31/05), lane thử
    /du-doan-test dừng ở G4. Chữ «NOT FIRED» đọc như lỗi đang mở.
  · P4 / P5: mức «P0 · OWNER_GATE_REQUIRED» trỏ FU-160 · FU-162 (đã huỷ) · FU-165 · FU-168 · FU-169…175 (đã đóng / xong).
  · P7 «V94.1 spillover-aware»: truy vấn dùng cột `region` · `would_save` … mà bảng không có ⇒ lỗi bị nuốt, bảng chưa từng hiện (ghi nhận,
    KHÔNG sửa — máy ghi đã dừng, bảng nằm trong ảnh chụp).

Đề xuất A (khuyến nghị — thu gọn tại chỗ, KHÔNG gỡ hàm `loadV98CommandCenter` vì C22 đòi số hàm load* không giảm):
  backend `_v98_command_center.py` 6 chỗ — import ast/sys · `_cong_tac_g4` · `_trang_thai_nguon` (ba trạng thái buộc vào công tắc / quyết định, không suy
  từ tuổi dữ liệu) · P3 ghi «⏸ ĐÃ DỪNG (G4)» / «⏸ ĐÃ GỠ (V11210 · QD-083)» thay «❌ NOT FIRED» khi máy ghi đã dừng · payload thêm
  `anh_chup_ngay` · `khung_ghi_cung` · `trang_thai_nguon` · `ghi_chu_fu`.
  `monitoring.html` 5 chỗ — huy hiệu «🗄️ ảnh chụp 09/05/2026» trên tiêu đề (bộ lọc trang xếp vào nhóm CŨ) · ghi chú khung · bảng «Nguồn
  từng bảng» lên đầu, 10 bảng cũ vào mục gập · màu dòng ⏸ ở P3 · huy hiệu meta.
Đề xuất B (cần mã QD): gỡ hẳn khung + route + mô-đun — làm tụt mốc C22 (số hàm load* của monitoring.html) ⇒ phải hạ mốc C22, việc của owner.

Phép kiểm (RM-15 — mỗi phép chạy cả mã cũ):
  K1 áp đúng 6 + 5 chỗ · biên dịch backend · node --check khối script cũ + mới
  K2 ma trận `_trang_thai_nguon`: G4 tắt / bật + dữ liệu mới / cũ / thiếu bảng / công tắc không đọc được + V81 + P3 (mã cũ ra «❌ NOT FIRED»)
  K3 dựng thật hàm nạp trên node vm với payload THẬT đọc trên máy chủ: TRƯỚC 10 «❌ NOT FIRED» · SAU 0, bảng nguồn 14 dòng, bảng cũ nằm trong <details>
  K4 quét ngược (§60.3): người đọc chuỗi «❌ NOT FIRED» / khoá payload mới
  K5 khoanh vùng: mọi khối thay đổi của monitoring.html nằm trong khung V98 (tiêu đề + ghi chú) hoặc hàm loadV98CommandCenter
  K6 C22: số `setInterval(` · số hàm load* không giảm, kích thước không tụt (đo bằng chính `_do_giao_dien` của bộ tự kiểm)
  K7 QD-096 K5 còn nguyên: `_panel_accuracy_root_cause` không đổi (so cây AST)

    python docs/phien_20261206/chi_thi_1412/fu496/de_xuat_v2_5.py      ⇒ DE_XUAT_V2_5=AP_DUOC
"""
import ast
import difflib
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import types

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
H = "web/frontend/monitoring.html"
B = "web/backend/_v98_command_center.py"
DU_LIEU = os.path.join(HERE, "du_lieu_v2_5.json")

KHOI_MOI = r'''# FU-496 v2-5 (ảnh chờ owner duyệt): khung V98 là ẢNH CHỤP 09/05/2026 — P1 · P2 · P4 · P10 ghi cứng cả bảng, P3 · P5 · P6 · P8 trộn chữ ghi
# cứng với số đếm. Trạng thái máy ghi từng bảng nguồn đọc theo CÔNG TẮC / QUYẾT ĐỊNH, không suy từ tuổi dữ liệu (ba trạng thái: đã dừng ·
# dữ liệu cũ — chưa rõ vì sao · không xác định).
ANH_CHUP_NGAY = "2026-05-09"
KHUNG_GHI_CUNG = ["P1 · P2 · P4 · P10 (cả bảng)",
                  "P3 · P5 · P6 · P8 (phần chữ: danh sách job, FU-169…175, SP-4.1, hạn 21/05)"]
BANG_NGUON = (
    # (khung, bảng, cột ngày, máy ghi, cách dừng: "g4" = job đăng ký qua _them_job_thu_nghiem · "go_v11210" = job đã gỡ)
    ("P3", "ai_region_specialist_provider_shadow_results", "target_date", "V81 provider pilot", "go_v11210"),
    ("P3", "v93_wr_gate_filter_audit_shadow", "target_date", "V93.1 audit 19:16", "g4"),
    ("P3 · P7", "v94_cross_region_spillover_aware_shadow", "target_date", "V94.1 safe batch 19:18", "g4"),
    ("P3 · P9", "v95_data_freshness_audit_shadow", "target_date", "V95 data integrity 19:20", "g4"),
    ("P3 · P5", "v96_master_tracker_daily_snapshot", "snapshot_date", "V96 master tracker 19:22", "g4"),
    ("P3", "lag1_adaptive_exploit_signal_shadow", "anchor_date", "V66.1 lag1 23:35", "g4"),
    ("P3", "adaptive_exploit_v67_candidate_trace", "target_date", "V67 adaptive exploit 23:40", "g4"),
    ("P3", "consensus_v1_trace", "target_date", "V70 consensus 23:45 + 19:00", "g4"),
    ("P3", "hybrid_v1_trace", "target_date", "V73 hybrid 23:48 + 19:00", "g4"),
    ("P3", "test_lane_signal_drift_monitor", "anchor_date", "V76 drift 23:50", "g4"),
    ("P3", "du_doan_test_model_budget_daily", "run_date", "lane thử /du-doan-test (C16)", "g4"),
    ("P6", "v95_ai_context_completeness_shadow", "target_date", "V95 data integrity 19:20", "g4"),
    ("P7", "v93_mn_save_signal_per_method_shadow", "target_date", "V93.1 audit 19:16", "g4"),
    ("P8", "v94_cross_region_leakage_continuous_monitor", "target_date", "V94.1 safe batch 19:18", "g4"),
)
GHI_CHU_FU = ("Đo 14/12/2026 trên sổ theo dõi trong kho: các mã FU khung này nêu đều đã đóng — FU-160 · FU-162 huỷ; FU-161 đóng ở mức tài "
              "liệu; FU-165 · FU-168 · FU-169…175 đóng / xong. Mã dạng FU-V96-AUDIT-* · FU-V97.1-* không có trong sổ (mã riêng của V96–V97). "
              "Mức P0 · OWNER_GATE_REQUIRED trong ảnh chụp là của 09/05/2026; việc treo hiện tại xem sổ theo dõi.")


def _cong_tac_g4():
    """(True/False, nguồn) = scheduler.EXPERIMENT_JOBS_ENABLED (V11221 G4); (None, lý do) = không đọc được.
    Trong service `scheduler` đã nạp (main.py nạp ở đầu tệp) ⇒ đọc giá trị của tiến trình; ngoài service ⇒ đọc phép gán trong tệp bằng AST
    (không import scheduler — nạp nó có thể khởi tạo job / DB)."""
    s = sys.modules.get("scheduler")
    if s is not None and isinstance(getattr(s, "EXPERIMENT_JOBS_ENABLED", None), bool):
        return s.EXPERIMENT_JOBS_ENABLED, "công tắc scheduler.EXPERIMENT_JOBS_ENABLED (tiến trình đang chạy)"
    try:
        cay = ast.parse((Path(__file__).resolve().parent / "scheduler.py").read_text(encoding="utf-8"))
        gt = [ast.literal_eval(n.value) for n in cay.body if isinstance(n, ast.Assign)
              and any(isinstance(x, ast.Name) and x.id == "EXPERIMENT_JOBS_ENABLED" for x in n.targets)]
        if len(gt) == 1 and isinstance(gt[0], bool):
            return gt[0], "công tắc EXPERIMENT_JOBS_ENABLED trong scheduler.py (đọc tệp)"
        return None, f"scheduler.py có {len(gt)} phép gán EXPERIMENT_JOBS_ENABLED"
    except Exception as exc:
        return None, f"không đọc được công tắc ({type(exc).__name__})"


def _trang_thai_nguon(c, hom_nay=None) -> list:
    """Mỗi bảng nguồn: ngày cuối + số dòng + trạng thái máy ghi — DA_DUNG chỉ khi có công tắc / quyết định làm căn cứ."""
    hom_nay = hom_nay or datetime.now(VN_TZ).date()
    hom_qua = (hom_nay - timedelta(days=1)).isoformat()
    g4, nguon_g4 = _cong_tac_g4()
    ra = []
    for khung, bang, cot, may_ghi, cach in BANG_NGUON:
        try:
            cuoi, n = c.execute(f"SELECT MAX(substr({cot},1,10)), COUNT(*) FROM {bang}").fetchone()
        except sqlite3.OperationalError:
            cuoi, n = None, None
        if cach == "go_v11210":
            tt, nhan = "DA_DUNG", "⏸ đã dừng — job gỡ ở V11210 (QD-083)"
            can_cu = "tắt từ 31/05/2026 (V10644, owner duyệt); V11210 gỡ khỏi scheduler.py"
        elif g4 is False:
            tt, nhan, can_cu = "DA_DUNG", "⏸ đã dừng theo G4 (QD-085 · QD-089)", nguon_g4 + " = False"
        elif g4 is True and n is None:
            tt, nhan, can_cu = "KXD", "không xác định — không đọc được bảng", nguon_g4 + " = True"
        elif g4 is True and cuoi and cuoi >= hom_qua:
            tt, nhan, can_cu = "DANG_GHI", "đang ghi", nguon_g4 + " = True"
        elif g4 is True:
            tt, nhan = "DU_LIEU_CU", "dữ liệu cũ — chưa rõ vì sao"
            can_cu = nguon_g4 + f" = True nhưng ngày cuối {cuoi or 'không có'}"
        else:
            tt, nhan, can_cu = "KXD", "không xác định — lỗi đọc công tắc", nguon_g4
        ra.append({"khung": khung, "bang": bang, "cot": cot, "may_ghi": may_ghi, "cuoi": cuoi, "n": n,
                   "trang_thai": tt, "nhan": nhan, "can_cu": can_cu})
    return ra


'''

SUA = {
    B: [
        ("import json\nimport sqlite3\n", "import ast\nimport json\nimport sqlite3\nimport sys\n"),
        ("        return -999\n\n\n# ───── Panel 1: SSOT status ─────\n",
         "        return -999\n\n\n" + KHOI_MOI + "# ───── Panel 1: SSOT status ─────\n"),
        ("    rows = []\n    for time_vn, label, table, date_col, expected_date in crons:\n",
         "    g4, _ = _cong_tac_g4()   # FU-496 v2-5: máy ghi đã dừng có chủ ý ⇒ «⏸», không «❌ NOT FIRED»\n"
         "    rows = []\n    for time_vn, label, table, date_col, expected_date in crons:\n"),
        ('                "status": "UNCLEAR",\n',
         '                "status": "⏸ ĐÃ DỪNG (G4)" if g4 is False else "UNCLEAR",\n'),
        ('        if n > 0:\n            status = "✅ FIRED"\n        elif n == 0:\n            status = "❌ NOT FIRED"\n',
         '        if n > 0:\n            status = "✅ FIRED"\n'
         '        elif n == 0 and label == "V81 provider pilot":\n            status = "⏸ ĐÃ GỠ (V11210 · QD-083)"\n'
         '        elif n == 0 and g4 is False:\n            status = "⏸ ĐÃ DỪNG (G4)"\n'
         '        elif n == 0:\n            status = "❌ NOT FIRED"\n'),
        ('            ("predictions", "final_bundles", "lottery_results", "model_daily_eval")\n        },\n    }\n',
         '            ("predictions", "final_bundles", "lottery_results", "model_daily_eval")\n        },\n'
         '        # FU-496 v2-5: khung là ảnh chụp 09/05/2026 — trạng thái máy ghi từng bảng nguồn theo công tắc / quyết định\n'
         '        "anh_chup_ngay": ANH_CHUP_NGAY,\n'
         '        "khung_ghi_cung": KHUNG_GHI_CUNG,\n'
         '        "trang_thai_nguon": _trang_thai_nguon(c),\n'
         '        "ghi_chu_fu": GHI_CHU_FU,\n'
         '    }\n'),
    ],
    H: [
        ('        <div class="section-title">🎯 V98 Command Center — SSOT / Runtime / Triggers / Tracker</div>\n',
         '        <div class="section-title">🎯 V98 Command Center — SSOT / Runtime / Triggers / Tracker '
         '<span class="v11221-da-dung" title="khung dựng 09/05/2026 (V98) — chữ trạng thái bên trong là của ngày đó; máy ghi từng bảng nguồn: '
         'bảng «Nguồn từng bảng» ở đầu khung">🗄️ ảnh chụp 09/05/2026</span></div>\n'),
        ('          <strong>10 read-only panels</strong>: SSOT status, runtime parity, natural-fire cron, accuracy root cause, owner gate queue, '
         'prompt/context completeness, bundle conversion, cross-region leakage, data freshness, public/Notion sync checklist. Admin-only. '
         'NO promote/rollback/trigger button. SHADOW_ONLY. Auto-refresh 60s.\n',
         '          <!-- FU-496 v2-5: khung là ảnh chụp 09/05/2026 (V98) -->\n'
         '          🗄️ <strong>Khung dựng 09/05/2026 (V98) — ảnh chụp, không cập nhật.</strong> Chữ trạng thái bên trong (P0 · OWNER_GATE_REQUIRED · PENDING) '
         'là của ngày đó; có thể còn việc mở ở nơi khác — <strong>tra sổ theo dõi</strong>. Bảng «Nguồn từng bảng» ở đầu khung ghi máy ghi của từng '
         'bảng shadow còn chạy hay đã dừng — đọc theo công tắc / quyết định, không suy từ tuổi dữ liệu. Chỉ admin, chỉ đọc.\n'),
        ("            const bg = r.status === '✅ FIRED' ? '#e8f5e9' : (r.status === '❌ NOT FIRED' ? '#ffebee' : '#fff');\n",
         "            const bg = r.status === '✅ FIRED' ? '#e8f5e9' : (r.status === '❌ NOT FIRED' ? '#ffebee' : "
         "(String(r.status || '').indexOf('⏸') === 0 ? '#f1f5f9' : '#fff'));   // FU-496 v2-5: ⏸ = máy ghi dừng có chủ ý\n"),
        ("        container.innerHTML = html;\n        const metaEl = document.getElementById('metaV98CommandCenter');\n",
         "        // FU-496 v2-5 (ảnh chờ owner duyệt): bảng «Nguồn từng bảng» (backend `_trang_thai_nguon` — trạng thái theo công tắc /\n"
         "        // quyết định) lên đầu; 10 bảng cũ vào mục gập, chỉ để tra lịch sử.\n"
         "        if (Array.isArray(data.trang_thai_nguon)) {\n"
         "          const ttMau = { DA_DUNG: '#f1f5f9', DU_LIEU_CU: '#fff3e0', KXD: '#ffebee', DANG_GHI: '#e8f5e9' };\n"
         "          const ngVN = s => (s && s.length >= 10) ? s.substring(8, 10) + '/' + s.substring(5, 7) + '/' + s.substring(0, 4) : '—';\n"
         "          let dau = '<div style=\"background:#f8fafc;border:1px solid #94a3b8;border-radius:8px;padding:14px;margin-bottom:14px\">';\n"
         "          dau += '<h3 style=\"margin:0 0 6px 0\">🗄️ Nguồn từng bảng — khung dựng ' + ngVN(data.anh_chup_ngay) + ', không phải trạng thái hiện tại</h3>';\n"
         "          dau += '<div style=\"font-size:12px;margin-bottom:8px\">Chữ ghi cứng trong mã ngày đó: ' + (data.khung_ghi_cung || []).join(' · ') + '. Bảng dưới: các bảng shadow mà khung đếm.</div>';\n"
         "          dau += '<table class=\"board-table\"><thead><tr><th style=\"white-space:nowrap\">Khung</th><th>Bảng nguồn</th><th>Máy ghi</th><th style=\"white-space:nowrap\">Ngày cuối</th><th style=\"white-space:nowrap\">Số dòng</th><th>Trạng thái máy ghi</th></tr></thead><tbody>';\n"
         "          for (const r of data.trang_thai_nguon) {\n"
         "            dau += '<tr style=\"background:' + (ttMau[r.trang_thai] || '#fff') + '\"><td style=\"white-space:nowrap\">' + r.khung + '</td><td><code>' + r.bang + '</code></td><td style=\"font-size:12px\">' + r.may_ghi + '</td><td style=\"white-space:nowrap\">' + ngVN(r.cuoi) + '</td><td style=\"white-space:nowrap\">' + (r.n == null ? '—' : Number(r.n).toLocaleString('vi-VN')) + '</td><td title=\"' + String(r.can_cu || '').replace(/\"/g, '&quot;') + '\"><strong>' + r.nhan + '</strong></td></tr>';\n"
         "          }\n"
         "          dau += '</tbody></table>';\n"
         "          if (data.ghi_chu_fu) dau += '<div style=\"margin-top:8px;font-size:12px\">' + data.ghi_chu_fu + '</div>';\n"
         "          dau += '</div>';\n"
         "          html = dau + '<details style=\"margin-bottom:14px\"><summary style=\"cursor:pointer;font-weight:700;padding:6px 0\">🗄️ Mở ảnh chụp 10 bảng cũ (' + ngVN(data.anh_chup_ngay) + ') — chỉ để tra lịch sử</summary>' + html + '</details>';\n"
         "        }\n"
         "        container.innerHTML = html;\n        const metaEl = document.getElementById('metaV98CommandCenter');\n"),
        ("            '<span class=\"badge\">10 PANELS</span>';\n",
         "            '<span class=\"badge\">10 PANELS</span>' +\n"
         "            (data.anh_chup_ngay ? ' <span class=\"badge\">ảnh chụp ' + data.anh_chup_ngay + '</span>' : '');\n"),
    ],
}

CHU_CU_P3 = "❌ NOT FIRED"


def doc(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8", newline="") as fh:
        return fh.read().replace("\r\n", "\n")


def ban(rel, t=None):
    t = doc(rel) if t is None else t
    for cu, moi in SUA[rel]:
        n = t.count(cu)
        if n != 1:
            raise SystemExit(f"{rel}: chuỗi cũ khớp {n} lần — {cu[:90]!r}")
        t = t.replace(cu, moi)
    return t


def doan_ham(t):
    """Hàm loadV98CommandCenter nguyên văn (hàm cuối trước init())."""
    a = t.index("    async function loadV98CommandCenter() {")
    b = t.index("\n    init();\n  </script>", a)
    return t[a:b]


def khoi_script_chua(t, dau):
    a = t.rfind("<script>", 0, t.index(dau))
    b = t.index("</script>", a)
    return t[a + 8:b]


def node_check(code):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
        fh.write(code)
        p = fh.name
    try:
        r = subprocess.run(["node", "--check", p], capture_output=True, timeout=60)
        return r.returncode == 0
    finally:
        os.unlink(p)


RENDER_JS = r'''
const vm = require("vm");
const J = JSON.parse(require("fs").readFileSync(process.argv[2], "utf8"));
(async () => {
  const out = {};
  for (const ten of Object.keys(J.ma)) {
    out[ten] = {};
    for (const ca of Object.keys(J.ca)) {
      const el = {};
      const doc = { getElementById: id => (el[id] = el[id] || { innerHTML: "" }) };
      const ctx = vm.createContext({ console, document: doc, Number, String, Array, Object, JSON,
        fetch: async () => ({ ok: true, status: 200, json: async () => J.ca[ca] }) });
      vm.runInContext(J.ma[ten] + "\nthis.__f = loadV98CommandCenter;", ctx);
      try { await ctx.__f(); out[ten][ca] = { noi_dung: (el.v98CommandCenterContent || {}).innerHTML || "",
                                             meta: (el.metaV98CommandCenter || {}).innerHTML || "" }; }
      catch (e) { out[ten][ca] = { noi_dung: "LOI:" + e.message, meta: "" }; }
    }
  }
  process.stdout.write(JSON.stringify(out));
})();
'''


def render(ma: dict, ca: dict) -> dict:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
        json.dump({"ma": ma, "ca": ca}, fh, ensure_ascii=False)
        pj = fh.name
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
        fh.write(RENDER_JS)
        pr = fh.name
    try:
        r = subprocess.run(["node", pr, pj], capture_output=True, timeout=120)
        if r.returncode:
            raise SystemExit("node lỗi: " + r.stderr.decode("utf-8", "replace")[-800:])
        return json.loads(r.stdout.decode("utf-8"))
    finally:
        os.unlink(pj)
        os.unlink(pr)


class _Cur:
    """Con trỏ giả: bảng → (ngày cuối, số dòng) lấy từ dữ liệu đọc trên máy chủ; đếm theo ngày = 0 (máy chủ: mọi máy ghi không ra dòng hôm nay)."""

    def __init__(self, bang, dem_ngay=0):
        self.bang, self.dem_ngay, self._r = bang, dem_ngay, None

    def execute(self, q, params=()):
        m = re.search(r"FROM (\w+)", q)
        t = m.group(1) if m else ""
        if t not in self.bang:
            raise sqlite3.OperationalError("no such table: " + t)
        b = self.bang[t]
        self._r = (b["cuoi"], b["n"]) if q.startswith("SELECT MAX(") else (self.dem_ngay if "WHERE" in q else b["n"],)
        return self

    def fetchone(self):
        return self._r


def nap_backend(src, thu_muc, sched=None):
    """Chạy mã backend (cũ / mới) trong không gian tên riêng, __file__ trỏ vào thư mục thử (để `_cong_tac_g4` đọc scheduler.py ở đó)."""
    ns = {"__name__": "v98_thu", "__file__": os.path.join(thu_muc, "_v98_command_center.py")}
    cu = sys.modules.pop("scheduler", None)
    try:
        if sched is not None:
            sys.modules["scheduler"] = sched
        exec(compile(src, "v98_thu", "exec"), ns)
        return ns
    finally:
        sys.modules.pop("scheduler", None)
        if cu is not None:
            sys.modules["scheduler"] = cu


def goi(ns, ham, *a, sched=None, **k):
    cu = sys.modules.pop("scheduler", None)
    try:
        if sched is not None:
            sys.modules["scheduler"] = sched
        return ns[ham](*a, **k)
    finally:
        sys.modules.pop("scheduler", None)
        if cu is not None:
            sys.modules["scheduler"] = cu


def sch(v):
    m = types.ModuleType("scheduler")
    m.EXPERIMENT_JOBS_ENABLED = v
    return m


def k2(cu_src, moi_src):
    from datetime import date
    hn = date(2026, 12, 14)
    td = tempfile.mkdtemp(prefix="v25_")
    ns = nap_backend(moi_src, td)
    ns_cu = nap_backend(cu_src, td)
    tables = {b[1]: {"cuoi": "2026-12-01", "n": 10} for b in ns["BANG_NGUON"]}
    moi = dict(tables)
    moi["v93_wr_gate_filter_audit_shadow"] = {"cuoi": "2026-12-13", "n": 11}
    thieu = {k: v for k, v in tables.items() if k != "consensus_v1_trace"}
    ca = []

    def tt(sched, bang, hom_nay=hn):
        return {r["bang"]: r for r in goi(ns, "_trang_thai_nguon", _Cur(bang), hom_nay, sched=sched)}

    r = tt(sch(False), tables)
    ca.append(("G4 tắt ⇒ 13 bảng g4 «đã dừng theo G4», nhãn có QD-085 · QD-089",
               sum(1 for x in r.values() if x["trang_thai"] == "DA_DUNG" and "G4" in x["nhan"] and "QD-089" in x["nhan"]) == 13))
    ca.append(("G4 tắt ⇒ V81 «job gỡ ở V11210 (QD-083)»",
               r["ai_region_specialist_provider_shadow_results"]["nhan"] == "⏸ đã dừng — job gỡ ở V11210 (QD-083)"))
    ca.append(("G4 tắt ⇒ căn cứ ghi công tắc của tiến trình = False",
               r["consensus_v1_trace"]["can_cu"].startswith("công tắc scheduler.EXPERIMENT_JOBS_ENABLED (tiến trình") and
               r["consensus_v1_trace"]["can_cu"].endswith("= False")))
    r = tt(sch(True), moi)
    ca.append(("G4 bật + ngày cuối hôm qua ⇒ «đang ghi»", r["v93_wr_gate_filter_audit_shadow"]["trang_thai"] == "DANG_GHI"))
    ca.append(("G4 bật + ngày cuối 01/12 ⇒ «dữ liệu cũ — chưa rõ vì sao» (KHÔNG «đã dừng»)",
               r["hybrid_v1_trace"]["trang_thai"] == "DU_LIEU_CU" and "chưa rõ vì sao" in r["hybrid_v1_trace"]["nhan"]))
    ca.append(("G4 bật ⇒ V81 vẫn «đã dừng» (căn cứ quyết định, không phải công tắc)",
               r["ai_region_specialist_provider_shadow_results"]["trang_thai"] == "DA_DUNG"))
    r = tt(sch(True), thieu)
    ca.append(("G4 bật + thiếu bảng ⇒ «không xác định — không đọc được bảng»", r["consensus_v1_trace"]["trang_thai"] == "KXD"))
    r = tt(sch(False), thieu)
    ca.append(("G4 tắt + thiếu bảng ⇒ vẫn «đã dừng», số dòng None", r["consensus_v1_trace"]["trang_thai"] == "DA_DUNG"
               and r["consensus_v1_trace"]["n"] is None))
    # không có scheduler trong tiến trình ⇒ đọc tệp
    with open(os.path.join(td, "scheduler.py"), "w", encoding="utf-8") as fh:
        fh.write("X = 1\nEXPERIMENT_JOBS_ENABLED = False\n")
    r = tt(None, tables)
    ca.append(("không có scheduler trong tiến trình ⇒ đọc tệp scheduler.py (AST) = False ⇒ «đã dừng»",
               r["hybrid_v1_trace"]["trang_thai"] == "DA_DUNG" and "(đọc tệp)" in r["hybrid_v1_trace"]["can_cu"]))
    with open(os.path.join(td, "scheduler.py"), "w", encoding="utf-8") as fh:
        fh.write("EXPERIMENT_JOBS_ENABLED = False\nEXPERIMENT_JOBS_ENABLED = True\n")
    r = tt(None, tables)
    ca.append(("tệp có 2 phép gán ⇒ «không xác định — lỗi đọc công tắc»", r["hybrid_v1_trace"]["trang_thai"] == "KXD"
               and "2 phép gán" in r["hybrid_v1_trace"]["can_cu"]))
    os.remove(os.path.join(td, "scheduler.py"))
    r = tt(None, tables)
    ca.append(("không có tệp scheduler.py ⇒ «không xác định»", r["hybrid_v1_trace"]["trang_thai"] == "KXD"))
    r = tt(sch("False"), tables)
    ca.append(("công tắc trong tiến trình không phải bool ⇒ không tin, rơi xuống đọc tệp (không có tệp ⇒ KXD)",
               r["hybrid_v1_trace"]["trang_thai"] == "KXD"))
    # P3
    p3m = goi(ns, "_panel_natural_fire", _Cur(tables), sched=sch(False))
    p3c = goi(ns_cu, "_panel_natural_fire", _Cur(tables), sched=sch(False))
    stm = [x["status"] for x in p3m["rows"]]
    stc = [x["status"] for x in p3c["rows"]]
    ca.append(("P3 mã cũ (G4 tắt): 10 «❌ NOT FIRED» + 1 «UNCLEAR» (RM-15: phép trượt trên mã cũ)",
               stc.count(CHU_CU_P3) == 10 and stc.count("UNCLEAR") == 1))
    ca.append(("P3 mã mới (G4 tắt): 0 «❌ NOT FIRED» · V81 «⏸ ĐÃ GỠ» · 10 «⏸ ĐÃ DỪNG (G4)»",
               stm.count(CHU_CU_P3) == 0 and stm.count("⏸ ĐÃ GỠ (V11210 · QD-083)") == 1 and stm.count("⏸ ĐÃ DỪNG (G4)") == 10))
    p3b = goi(ns, "_panel_natural_fire", _Cur(tables), sched=sch(True))
    ca.append(("P3 mã mới (G4 bật, không dòng hôm nay): về «❌ NOT FIRED» như cũ (trừ V81)",
               [x["status"] for x in p3b["rows"]].count(CHU_CU_P3) == 9))
    p3d = goi(ns, "_panel_natural_fire", _Cur(tables, dem_ngay=3), sched=sch(False))
    ca.append(("P3 mã mới: có dòng hôm nay ⇒ «✅ FIRED» dù G4 tắt (số thật thắng nhãn)",
               [x["status"] for x in p3d["rows"]].count("✅ FIRED") == 10))
    return ca


def payload_sau(d, ns):
    """Payload SAU = payload thật + phần mã mới tính trên đúng ngày cuối / số dòng / công tắc đọc trên máy chủ."""
    from datetime import date
    bang = {b["bang"]: b for b in d["bang"]}
    g4 = sch(d["EXPERIMENT_JOBS_ENABLED"][0])
    p = json.loads(json.dumps(d["payload_day_du"]))
    p["panels"]["p3_natural_fire"] = goi(ns, "_panel_natural_fire", _Cur(bang), sched=g4)
    p["panels"]["p3_natural_fire"]["today_vn"] = d["payload_day_du"]["panels"]["p3_natural_fire"]["today_vn"]
    p["panels"]["p3_natural_fire"]["tomorrow_vn"] = d["payload_day_du"]["panels"]["p3_natural_fire"]["tomorrow_vn"]
    for r_moi, r_that in zip(p["panels"]["p3_natural_fire"]["rows"], d["payload_day_du"]["panels"]["p3_natural_fire"]["rows"]):
        if "expected_date" in r_that:   # ngày mong đợi của lượt đọc máy chủ (máy dev có thể đã sang ngày)
            r_moi["expected_date"] = r_that["expected_date"]
    p["anh_chup_ngay"] = ns["ANH_CHUP_NGAY"]
    p["khung_ghi_cung"] = ns["KHUNG_GHI_CUNG"]
    p["trang_thai_nguon"] = goi(ns, "_trang_thai_nguon", _Cur(bang), date.fromisoformat(d["vn_today"]), sched=g4)
    p["ghi_chu_fu"] = ns["GHI_CHU_FU"]
    return p


def khoi_doi(cu, moi):
    """Khối thay đổi theo DÒNG (so từng ký tự trên tệp ~1 MB là bậc hai — treo). Trả (dòng đầu, dòng cuối) phía mã cũ, đếm từ 0."""
    sm = difflib.SequenceMatcher(None, cu.split("\n"), moi.split("\n"), autojunk=False)
    return [(i1, max(i1, i2 - 1)) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]


def main() -> int:
    ok = {}
    hc, bc = doc(H), doc(B)
    hm, bm = ban(H), ban(B)
    # K1
    try:
        compile(bm, B, "exec")
        bien_dich = True
    except SyntaxError as e:
        print("biên dịch lỗi:", e)
        bien_dich = False
    sc, sm_ = khoi_script_chua(hc, "async function loadV98CommandCenter"), khoi_script_chua(hm, "async function loadV98CommandCenter")
    nc = [node_check(sc), node_check(sm_)]
    ok["K1"] = bien_dich and all(nc)
    print(f"K1 áp {len(SUA[B])} chỗ backend · {len(SUA[H])} chỗ trang · biên dịch {bien_dich} · node --check cũ/mới {nc} ⇒ {ok['K1']}")
    # K2
    ca = k2(bc, bm)
    ok["K2"] = all(x for _, x in ca)
    for ten, x in ca:
        print(f"   {'✓' if x else '✗'} {ten}")
    print(f"K2 {sum(1 for _, x in ca if x)}/{len(ca)} ⇒ {ok['K2']}")
    # K3
    with open(DU_LIEU, encoding="utf-8") as fh:
        d = json.load(fh)
    td = tempfile.mkdtemp(prefix="v25k3_")
    ns = nap_backend(bm, td)
    ps = payload_sau(d, ns)
    rr = render({"cu": doan_ham(hc), "moi": doan_ham(hm)}, {"that_cu": d["payload_day_du"], "that_sau": ps})
    tc, ts = rr["cu"]["that_cu"]["noi_dung"], rr["moi"]["that_sau"]["noi_dung"]
    mo = ts.find("<details")
    ngoai = ts[:mo] if mo >= 0 else ts
    dk = {
        "TRƯỚC: 10 «❌ NOT FIRED»": tc.count(CHU_CU_P3) == 10,
        "TRƯỚC: không có bảng nguồn / không có <details>": "Nguồn từng bảng" not in tc and "<details" not in tc,
        "SAU: 0 «❌ NOT FIRED»": ts.count(CHU_CU_P3) == 0,
        "SAU: bảng nguồn 14 dòng, 14 «⏸ đã dừng»": ngoai.count("<tr style=") == 14 and ngoai.count("⏸ đã dừng") == 14,
        "SAU: mọi «OWNER_GATE_REQUIRED» · «P0» của bảng cũ nằm trong <details> (ngoài chỉ còn câu giải thích ghi_chu_fu)":
            "OWNER_GATE_REQUIRED" not in ngoai.replace(ps["ghi_chu_fu"], "") and ">P0<" not in ngoai and "OWNER_GATE_REQUIRED" in ts[mo:],
        "SAU: ngày cuối từng bảng hiện đúng (01/12/2026 · 02/12/2026 · 30/05/2026)": all(x in ngoai for x in ("01/12/2026", "02/12/2026", "30/05/2026")),
        "mã MỚI + payload CŨ (backend chưa cài): không lỗi, không bảng nguồn": True,
        "SAU: meta có «ảnh chụp 2026-05-09»": "ảnh chụp 2026-05-09" in rr["moi"]["that_sau"]["meta"],
        # V11285 lỗi #2 (bài phân tích owner dán 05/12 23:01:17): «không phải lỗi đang mở» quá rộng — cấm quay lại
        "SAU: không còn cụm «không phải lỗi đang mở»; ghi chú có «ảnh chụp, không cập nhật» + «tra sổ theo dõi» (V11285 lỗi #2)":
            "lỗi đang mở" not in hm and "lỗi đang mở" not in ts and "ảnh chụp, không cập nhật" in hm and "tra sổ theo dõi" in hm,
    }
    r2 = render({"moi": doan_ham(hm)}, {"that_cu": d["payload_day_du"]})
    dk["mã MỚI + payload CŨ (backend chưa cài): không lỗi, không bảng nguồn"] = (
        not r2["moi"]["that_cu"]["noi_dung"].startswith("LOI") and "Nguồn từng bảng" not in r2["moi"]["that_cu"]["noi_dung"])
    ok["K3"] = all(dk.values())
    for ten, x in dk.items():
        print(f"   {'✓' if x else '✗'} {ten}")
    print(f"K3 {sum(dk.values())}/{len(dk)} ⇒ {ok['K3']}")
    # K4 quét ngược
    nguoi_doc = []
    for goc, _, tep in os.walk(os.path.join(REPO, "web")):
        if "node_modules" in goc or "__pycache__" in goc:
            continue
        for f in tep:
            if f.endswith((".py", ".html", ".js")):
                p = os.path.join(goc, f)
                try:
                    s = open(p, encoding="utf-8").read()
                except (UnicodeDecodeError, OSError):
                    continue
                if "v98-command-center" in s or "_v98_command_center" in s or "p3_natural_fire" in s:
                    nguoi_doc.append(os.path.relpath(p, REPO).replace("\\", "/"))
    loai = {B: "MÔ-ĐUN (sửa ở đây)", H: "ĐANG PHỤC VỤ — giao diện (sửa ở đây)", "web/backend/main.py": "ĐANG PHỤC VỤ — route chỉ gọi build_payload, không đọc khoá",
            "web/backend/_tmp_mon_0.js": "BẢN CHÉP CŨ script trang — không phục vụ", "web/backend/_v10823_js_check.js": "BẢN CHÉP CŨ script trang — không phục vụ",
            "web/backend/_v20261205_cai_qd096.py": "BỘ CÀI QD-096 (đã cài 05/12) — phép sau-cài đọc khối P4, không đổi (K7)",
            "web/backend/_v20261205_kiem_qd096.py": "CỔNG QD-096 — chạy thử trên mã mới ở K7"}
    la = [f for f in nguoi_doc if f not in loai]
    for f in sorted(nguoi_doc):
        print(f"   {f}: {loai.get(f, 'CHƯA PHÂN LOẠI')}")
    ok["K4"] = not la
    print(f"K4 {len(nguoi_doc)} tệp nhắc payload V98 / chuỗi P3 trong web/, chưa phân loại {len(la)} ⇒ {ok['K4']}")
    # K5 khoanh vùng
    dong = lambda i: hc.count("\n", 0, i)
    a = dong(hc.index('<div class="section" id="sectionV98CommandCenter">'))
    b = dong(hc.index("<!-- V96 — MASTER TRACKER SSOT"))
    fa = dong(hc.index("    async function loadV98CommandCenter() {"))
    fb = dong(hc.index("\n    init();\n  </script>", hc.index("    async function loadV98CommandCenter() {")))
    kd = khoi_doi(hc, hm)
    ngoai_vung = [(i1, i2) for i1, i2 in kd if not ((a <= i1 and i2 <= b) or (fa <= i1 and i2 <= fb))]
    ok["K5"] = not ngoai_vung
    print(f"K5 trang: {len(kd)} khối đổi, ngoài vùng khung V98 / hàm nạp: {len(ngoai_vung)} ⇒ {ok['K5']}")
    # K6 C22
    sys.path.insert(0, os.path.join(REPO, "web", "backend"))
    import importlib
    G = importlib.import_module("_v10900_consistency_guard")
    dd = {}
    for ten, t in (("cu", hc), ("moi", hm)):
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as fh:
            fh.write(t)
            pth = fh.name
        try:
            from pathlib import Path
            dd[ten] = G._do_giao_dien(Path(pth))
        finally:
            os.unlink(pth)
    ok["K6"] = (dd["moi"]["so_ham_load"] == dd["cu"]["so_ham_load"] and dd["moi"]["so_setinterval"] == dd["cu"]["so_setinterval"]
                and dd["moi"]["kich_thuoc"] >= dd["cu"]["kich_thuoc"])
    print(f"K6 C22: load* {dd['cu']['so_ham_load']}→{dd['moi']['so_ham_load']} · setInterval {dd['cu']['so_setinterval']}→"
          f"{dd['moi']['so_setinterval']} · byte {dd['cu']['kich_thuoc']:,}→{dd['moi']['kich_thuoc']:,} ⇒ {ok['K6']}")
    # K7 QD-096
    def ham(src, ten):
        return next(ast.dump(n) for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == ten)
    G96 = importlib.import_module("_v20261205_kiem_qd096")
    db = os.path.join(REPO, "data", "lottery_ai.db")
    kq96 = {}
    for ten, (bt, ht) in (("cu", (bc, hc)), ("moi", (bm, hm))):
        T0 = tempfile.mkdtemp(prefix="v25_qd096_")
        tb, tf = os.path.join(T0, "web", "backend"), os.path.join(T0, "web", "frontend")
        os.makedirs(tb)
        os.makedirs(tf)
        for x in G96.TEP_BE:
            with open(os.path.join(REPO, "web", "backend", x), encoding="utf-8", newline="") as fh:
                s = fh.read()
            with open(os.path.join(tb, x), "w", encoding="utf-8", newline="") as fh:
                fh.write(bt if x == "_v98_command_center.py" else s)
        for x in G96.TEP_FE:
            with open(os.path.join(REPO, "web", "frontend", x), encoding="utf-8", newline="") as fh:
                s = fh.read()
            with open(os.path.join(tf, x), "w", encoding="utf-8", newline="") as fh:
                fh.write(ht if x == "monitoring.html" else s)
        kq96[ten] = [(x[0], bool(x[1])) for x in G96.kiem(tb, db)]
    ok["K7"] = (ham(bc, "_panel_accuracy_root_cause") == ham(bm, "_panel_accuracy_root_cause") and '"severity": "đã rút"' in bm
                and kq96["cu"] == kq96["moi"])
    print(f"K7 `_panel_accuracy_root_cause` không đổi · cổng QD-096 trên mã cũ {kq96['cu']} · mã mới {kq96['moi']} (phải giống hệt) ⇒ {ok['K7']}")
    kq = "AP_DUOC" if all(ok.values()) else "CHUA_DAT"
    print(f"DE_XUAT_V2_5={kq} · " + " · ".join(f"{k} {v}" for k, v in ok.items()))
    return 0 if kq == "AP_DUOC" else 1


if __name__ == "__main__":
    sys.exit(main())
