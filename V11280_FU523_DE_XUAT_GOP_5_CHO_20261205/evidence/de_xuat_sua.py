# -*- coding: utf-8 -*-
"""FU-523 — ĐỀ XUẤT GỘP 5 chỗ (owner 05/12/2026 12:24:38 «có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em.»).

Các hàm ở đây là phép biến đổi THUẦN trên chuỗi (vào: nội dung tệp đã chuẩn hoá LF · ra: nội dung đề xuất). Mỗi mốc phải khớp
ĐÚNG MỘT lần, lệch là dừng. Ảnh đề xuất (anh_de_xuat_gop.py) dựng từ CHÍNH các hàm này; khi owner duyệt ảnh, bộ cài dùng lại
đúng các hàm này (QD-086 C4: chưa duyệt ảnh thì KHÔNG ghi tệp thật — tệp này không ghi gì cả).

Nền là bản làm việc SAU QD-096 (cài 21:41 05/12): settings.js / settings.html / monitoring.html / main.py đã mang thay đổi QD-096.

  (a) Cài đặt › «📊 Hiệu Quả Pattern» — settings.html + settings.js
      a1 thẻ «Manual Rules WR» đang hiện «-» (trang tìm yếu tố `manual_rules`, bảng pattern_effectiveness chưa từng có dòng nào
         tên ấy — chỉ 5 lượt tên cũ `manual_rule` 19–20/02/2026) ⇒ hiện «TẮT» + chú giải (QD-091 14b · QD-095).
      a2 JS tô màu số theo ngưỡng (≥30% xanh · ≥15% · còn lại đỏ) — nhưng «WR» = tỉ lệ miền-ngày có ≥1 số mang yếu tố ra trong bảng
         kết quả CẢ NGÀY, nền ngẫu nhiên đã 28–69% tuỳ miền (đo 05/12) ⇒ bỏ tô màu theo ngưỡng; nhãn ghi nghĩa thật (98% lượt chấm
         là combo-no-token: «AI Confirm» = ≥2 phiếu ML · «Hot/Cold» = ≥3 phiếu ML); một dòng chú giải dưới lưới.
      a3 chữ số thẻ CHÌM: CSS `.stat-value` tô chữ bằng var(--gradient) (#0D1F17→#1B4D35) qua `-webkit-text-fill-color: transparent`
         trên nền `.stat-card` cũng xanh tối ⇒ số gần như không đọc được, và màu JS gán (style.color) KHÔNG BAO GIỜ hiện. Cùng lớp:
         15 thẻ trang Cài đặt (thống kê DB ×4 · phiên bản/khớp/lệch ×3 · lịch chạy ×3 · hiệu quả ×5). Nền thẻ cố định tối ở cả hai
         chế độ (không có luật [data-theme=light] cho .stat-card) ⇒ một khối CSS: chữ sáng cố định.
  (b) /du-doan-test khung doctrine — du-doan-test.html + main.py
      MB: «(ĐANG CHẠY OFFICIAL THẬT)» · «Official MB hôm nay (đã áp doctrine)» · «doctrine áp thẳng vào số official MB» SAI từ lượt
      04/12 (QD-094 · V11266 thuần ngữ cảnh; trace V11269) ⇒ nhãn «⏸ đã dừng theo QD-094 · QD-095» ĐỌC THEO CÔNG TẮC THẬT
      (gpt_analyzer.context_only_cho_lane) — công tắc tắt thì tự về chữ cũ. Bảng xếp hạng luật: ảnh chụp cũ hơn hôm qua ⇒ «CUỐI CÙNG».
      MN/MT: lịch «xếp hạng rules 20:35 …» đã dừng 27/11 (V11204 · QD-083); ghi chú MT «official MT chốt số bằng override
      nt_consensus» sai từ 01/08 (lớp V10640 MT `enabled: False` — OD-20260801-A); ghi chú MN «d_w06» cũ (MN nay `specialist`).
  (c) review-dashboard — KHÔNG đổi: trang đã gỡ 03/12 (FU-497): /review-dashboard.html 404 · /review-dashboard 307 → /filter 410.
  (d) /monitoring khung V98 command center — monitoring.html: huy hiệu G4 «⏸ đã dừng theo QD-085 · dữ liệu tới 02/12» (13 bảng nguồn
      động, ngày = MAX) + thay dòng giới thiệu bằng ghi chú «ảnh chụp 09/05/2026 · chữ P0/PENDING/❌ NOT FIRED không phải lỗi đang mở».
  (e) ngày UTC — settings.js (ô trọng số + ngày mặc định khung Lý giải) và cùng họ: search.html · accuracy.js · pnl-tracker.html
      (`todayVN()` cộng lệch múi giờ bằng 0 với trình duyệt giờ VN — bị `snap.today` của máy chủ che ngay sau đó).

Chạy thử (không ghi gì):  python docs/phien_20261205/de_xuat_gop/de_xuat_sua.py
"""
import os
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))

# ── chữ dùng chung (backend ghi · ảnh đề xuất dựng lại payload SAU bằng đúng các chữ này) ──
DA_DUNG_MB = {"het_tu_luot": "2026-12-04", "ap_tu": "2026-06-05", "ap_den": "2026-12-03",
              "can_cu_prompt": "QD-094 · V11266, cài 19:18 03/12", "can_cu_bang_luat": "QD-095 (A), dừng 21:44 04/12"}
SCHEDULE_MB_DUNG = ("ĐÃ DỪNG — doctrine MB áp trong official 05/06 → 03/12/2026; từ lượt 04/12 prompt AI chính thức thuần ngữ cảnh "
                    "(QD-094 · V11266) · bộ xếp hạng luật MB dừng 04/12 (QD-095).")
NOTE_MB_DUNG = ("Khung giữ lại để tra lịch sử. Số official MB từ 04/12 KHÔNG còn khối luật trong prompt (trace 04/12: CONTEXT_ONLY_V2, "
                "không có khối MB RULE STACK — V11269). Lượt thử ngầm MN/MT đã nghỉ (MN 01/08 · MT 30/07).")
BANG_DUNG_MB = "bộ xếp hạng luật MB dừng theo QD-095"
BANG_DUNG_MNMT = "bộ xếp hạng luật MN/MT dừng theo QD-083 (V11204)"
SCHEDULE_MNMT_DUNG = "ĐÃ DỪNG — bộ xếp hạng luật MN/MT dừng 27/11 (V11204 · QD-083); lượt đo A/B dừng 01/08 (MN) · 30/07 (MT)."
NOTE_MT_DUNG = ("Ghi chú cũ «official MT chốt số bằng override nt_consensus» hết đúng từ 01/08/2026: lớp ghi đè V10640 MT đã tắt "
                "(OD-20260801-A). Lượt A/B doctrine MT nghỉ từ 30/07.")
NOTE_MN_DUNG = ("Ghi chú cũ «gộp đúng cách official MN (d_w06)» hết đúng: lớp V10640 MN nay chọn «specialist». "
                "Lượt A/B doctrine MN nghỉ từ 01/08; hạn quyết ~24/06 đã qua.")
GHI_CHU_WR = ("ℹ️ Số trên thẻ = tỉ lệ miền-ngày có <strong>ít nhất 1 số</strong> mang yếu tố này ra trong bảng kết quả <strong>cả ngày</strong> "
              "(lô) — không phải tỉ lệ trúng bạch thủ. Chọn ngẫu nhiên cùng số lượng số cũng đạt khoảng 28–69% tuỳ miền, nên số cao "
              "không có nghĩa là yếu tố tốt (đo 05/12/2026 · FU-523).")
NHAN_THE = {"ML Consensus WR": "Mọi số combo · ML Consensus", "AI Confirm WR": "≥2 phiếu ML · AI Confirm",
            "Cross Region WR": "Số liên miền · Cross Region", "Hot/Cold WR": "≥3 phiếu ML · Hot/Cold",
            "Manual Rules WR": "Luật tay · Manual Rules"}
V98_BANG = ("v96_master_tracker_daily_snapshot:snapshot_date,v95_ai_context_completeness_shadow:target_date,"
            "v94_cross_region_spillover_aware_shadow:target_date,v93_mn_save_signal_per_method_shadow:target_date,"
            "v94_cross_region_leakage_continuous_monitor:target_date,v95_data_freshness_audit_shadow:target_date,"
            "ai_region_specialist_provider_shadow_results:target_date,v93_wr_gate_filter_audit_shadow:target_date,"
            "lag1_adaptive_exploit_signal_shadow:anchor_date,adaptive_exploit_v67_candidate_trace:target_date,"
            "consensus_v1_trace:target_date,hybrid_v1_trace:target_date,test_lane_signal_drift_monitor:anchor_date")
V98_NGAY = "2026-12-02"   # MAX(cột ngày) 13 bảng trên DB máy chủ, đo 05/12 (do_nguon_5_cho_out_20261205.txt mục 4)


def _thay(s: str, cu: str, moi: str, ten: str) -> str:
    n = s.count(cu)
    if n != 1:
        raise SystemExit(f"[{ten}] mốc khớp {n} lần (phải đúng 1): {cu[:90]!r}")
    return s.replace(cu, moi)


# ───────────────────────── (a) settings.html ─────────────────────────
def sua_settings_html(s: str) -> str:
    the_cu = ("      .stat-value {\n        font-size: 1.5rem;\n        font-weight: 800;\n        background: var(--gradient);\n"
              "        -webkit-background-clip: text;\n        -webkit-text-fill-color: transparent;\n        background-clip: text;\n      }\n")
    s = _thay(s, the_cu, the_cu +
              "      /* FU-523 (a3): chữ số thẻ đọc được — tô bằng var(--gradient) (#0D1F17→#1B4D35) trên nền thẻ cũng xanh tối nên gần như chìm,\n"
              "         và màu JS gán (style.color) không hiện vì text-fill trong suốt. Nền .stat-card cố định tối ở cả hai chế độ ⇒ chữ sáng cố định. */\n"
              "      .stat-value {\n        background: none;\n        -webkit-text-fill-color: currentColor;\n        color: #e6f4ea;\n      }\n",
              "a3 CSS chữ số")
    for cu, moi in NHAN_THE.items():
        s = _thay(s, f'<div class="stat-label">{cu}</div>', f'<div class="stat-label">{moi}</div>', "a2 nhãn thẻ")
    neo = '            <div style="margin-top: 12px">\n              <label class="form-label"\n                >📈 Source Weights'
    ghi = ('            <!-- FU-523 (a2): «WR» không phải tỉ lệ trúng — nền ngẫu nhiên của phép đếm này 28–69% (đo 05/12/2026) -->\n'
           f'            <div class="form-hint" id="eff-ghi-chu" style="margin-top: 8px">{GHI_CHU_WR}</div>\n')
    return _thay(s, neo, ghi + neo, "a2 chú giải")


# ───────────────────────── (a)(e) settings.js ─────────────────────────
def sua_settings_js(s: str) -> str:
    s = _thay(s,
              "            if (aggMap[key] && aggMap[key].used > 0) {\n"
              "                const wr = ((aggMap[key].correct / aggMap[key].used) * 100).toFixed(1);\n"
              "                el.textContent = `${wr}%`;\n"
              "                el.style.color = parseFloat(wr) >= 30 ? 'var(--success)' : parseFloat(wr) >= 15 ? 'var(--accent)' : 'var(--danger)';\n"
              "            } else {\n"
              "                el.textContent = '-';\n"
              "            }\n",
              "            // FU-523 (a): «WR» = tỉ lệ miền-ngày có ≥1 số mang yếu tố ra trong bảng kết quả CẢ NGÀY — nền ngẫu nhiên 28–69% tuỳ miền\n"
              "            // (đo 05/12/2026) ⇒ bỏ tô xanh/đỏ theo ngưỡng 30%/15% (ngưỡng không có nền). Luật tay chưa có lượt chấm nào (tắt theo\n"
              "            // QD-091 14b · QD-095) ⇒ thẻ hiện «TẮT» thay cho «-».\n"
              "            el.style.color = '';\n"
              "            el.title = '';\n"
              "            if (aggMap[key] && aggMap[key].used > 0) {\n"
              "                const wr = ((aggMap[key].correct / aggMap[key].used) * 100).toFixed(1);\n"
              "                el.textContent = `${wr}%`;\n"
              "            } else if (key === 'manual_rules') {\n"
              "                el.textContent = 'TẮT';\n"
              "                el.style.color = '#94a3b8';\n"
              "                el.title = 'Luật tay tắt theo QD-091 14b · QD-095 — chưa có lượt chấm nào cho yếu tố này';\n"
              "            } else {\n"
              "                el.textContent = '-';\n"
              "            }\n", "a1/a2 tô màu")
    s = _thay(s, "async function loadSourceWeightsFromDB() {\n",
              "// FU-523 (e): ngày lịch Asia/Ho_Chi_Minh YYYY-MM-DD (cùng cách getVNDateISO · V10964) — KHÔNG dùng toISOString() trần\n"
              "// (giờ UTC: 00:00–07:00 giờ VN ra ngày hôm qua).\n"
              "function _ngayVN(lechNgay = 0) {\n"
              "    const s = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Ho_Chi_Minh' }).format(new Date());\n"
              "    const [y, m, d] = s.split('-').map(Number);\n"
              "    return new Date(Date.UTC(y, m - 1, d + lechNgay)).toISOString().slice(0, 10);\n"
              "}\n\n"
              "async function loadSourceWeightsFromDB() {\n", "e _ngayVN")
    s = _thay(s,
              "        // Get today's date\n"
              "        const today = new Date().toISOString().split('T')[0];\n"
              "        const regions = ['MN', 'MT', 'MB'];\n"
              "        let foundWeights = false;\n\n"
              "        // Try each region to find a prediction with reasoning_json\n"
              "        for (const region of regions) {\n",
              "        // FU-523 (e): ngày VIỆT NAM; chưa có lượt combo hôm nay (00:00–05:15) ⇒ lấy lượt hôm qua, ghi rõ ngày ở dòng gợi ý\n"
              "        const ngays = [_ngayVN(0), _ngayVN(-1)];\n"
              "        const regions = ['MN', 'MT', 'MB'];\n"
              "        let foundWeights = false;\n\n"
              "        // Try each region to find a prediction with reasoning_json\n"
              "        for (const today of ngays) for (const region of regions) {\n", "e ngày ô trọng số")
    s = _thay(s,
              "                        _veOLuat(rj.trang_thai_luat && rj.trang_thai_luat.trang_thai === 'TAT', `${rW}%`);\n"
              "                        foundWeights = true;\n",
              "                        _veOLuat(rj.trang_thai_luat && rj.trang_thai_luat.trang_thai === 'TAT', `${rW}%`);\n"
              "                        const _h = document.getElementById('weight-source-hint');\n"
              "                        if (_h) _h.textContent += ` (lượt combo ${today.slice(8, 10)}/${today.slice(5, 7)} · ${region})`;\n"
              "                        foundWeights = true;\n", "e gợi ý ngày")
    s = _thay(s,
              "        if (!foundWeights) {\n"
              "            document.getElementById('weight-prompt').textContent = '70%';\n"
              "            document.getElementById('weight-ai-learned').textContent = '0%';\n"
              "            document.getElementById('weight-manual-rules').textContent = '30%';\n"
              "        }\n",
              "        if (!foundWeights) {\n"
              "            // FU-523 (e): không có lượt combo hôm nay lẫn hôm qua ⇒ không bày số mặc định cứng 70/0/30 như thể số thật\n"
              "            document.getElementById('weight-prompt').textContent = '—';\n"
              "            document.getElementById('weight-ai-learned').textContent = '—';\n"
              "            document.getElementById('weight-manual-rules').textContent = '—';\n"
              "            const _h = document.getElementById('weight-source-hint');\n"
              "            if (_h) _h.textContent = 'Chưa có lượt combo hôm nay và hôm qua — chưa có trọng số để hiện.';\n"
              "        }\n", "e dự phòng")
    s = _thay(s,
              "        if (dateEl && !dateEl.value) {\n"
              "            const today = new Date();\n"
              "            dateEl.value = today.toISOString().split('T')[0];\n"
              "        }\n",
              "        if (dateEl && !dateEl.value) {\n"
              "            dateEl.value = _ngayVN(0);  // FU-523 (e): ngày VN, không phải ngày UTC\n"
              "        }\n", "e ngày Lý giải")
    return s


# ───────────────────────── (b) du-doan-test.html ─────────────────────────
def sua_du_doan_test(s: str) -> str:
    s = _thay(s, "      function g4DeadBox(extra) {\n",
              "      // FU-523 (b): nhãn ⏸ cùng kiểu G4 nhưng ghi đúng quyết định dừng (G4_STOP_NOTE cố định QD-085)\n"
              "      function g4LabelTheo(qd, lastDate, extra) {\n"
              "        return g4Label(lastDate, extra).replace(G4_STOP_NOTE, '⏸ đã dừng theo ' + qd);\n"
              "      }\n"
              "      function g4DeadBox(extra) {\n", "b g4LabelTheo")
    s = _thay(s,
              "            rsHtml = '<div style=\"font-size:0.74rem;color:#d8b4fe;margin:6px 0 2px\">📚 Rules đã XẾP HẠNG + vòng đời cho lượt '"
              "+(rs.weekday_label||'')+' '+(rs.snapshot_date||'')+' (PRODUCTION top 5 · MANUAL đối chiếu: '+(rs.manual_wd||0)+' rule):</div>'+\n",
              "            // FU-523 (b): ảnh chụp xếp hạng cũ hơn hôm qua (backend ghi rs.da_dung) ⇒ «CUỐI CÙNG», không nói như lượt kế tiếp\n"
              "            rsHtml = '<div style=\"font-size:0.74rem;color:#d8b4fe;margin:6px 0 2px\">'+(rs.da_dung\n"
              "                ? ('📚 Bảng luật xếp hạng CUỐI CÙNG — lượt '+(rs.weekday_label||'')+' '+g4Day(rs.snapshot_date)+' · ⏸ '+rs.da_dung+"
              "' (chỉ để tra lịch sử · MANUAL đối chiếu: '+(rs.manual_wd||0)+' rule):')\n"
              "                : ('📚 Rules đã XẾP HẠNG + vòng đời cho lượt '+(rs.weekday_label||'')+' '+(rs.snapshot_date||'')+"
              "' (PRODUCTION top 5 · MANUAL đối chiếu: '+(rs.manual_wd||0)+' rule):'))+'</div>'+\n", "b tiêu đề bảng luật")
    s = _thay(s,
              "            var mbToday = mbT.official_bt\n"
              "              ? ('<div style=\"font-size:0.78rem;color:#e2e8f0;margin-bottom:4px\">Official MB hôm nay (đã áp doctrine): BT=<strong>'"
              "+mbT.official_bt+'</strong> '+resTxt(mbT.official_result)+'</div>')\n",
              "            var dd = dab.da_dung || null;   // FU-523 (b): doctrine MB đã dừng — backend đọc công tắc thuần ngữ cảnh thật\n"
              "            var mbToday = mbT.official_bt\n"
              "              ? ('<div style=\"font-size:0.78rem;color:#e2e8f0;margin-bottom:4px\">'+(dd ? 'Official MB hôm nay' : "
              "'Official MB hôm nay (đã áp doctrine)')+': BT=<strong>'+mbT.official_bt+'</strong> '+resTxt(mbT.official_result)+\n"
              "                 (dd ? ' <span style=\"color:#94a3b8;font-size:0.72rem\">(không còn áp doctrine từ lượt '+g4Day(dd.het_tu_luot)+')</span>' : '')+'</div>')\n",
              "b dòng official hôm nay")
    s = _thay(s,
              "              '<div style=\"font-size:0.8rem;color:#d8b4fe;font-weight:700;margin-bottom:4px\">🧭 PHƯƠNG PHÁP MỚI MB: Rules → Prompt "
              "<span style=\"color:#16a34a\">(ĐANG CHẠY OFFICIAL THẬT)</span></div>'+\n"
              "              mbToday +\n"
              "              '<div style=\"font-size:0.72rem;color:#cbd5e1;margin-bottom:2px\">MB là <strong>nguồn</strong> của phương pháp — doctrine áp "
              "thẳng vào số official MB (bật '+(dab.doctrine_since||'2026-06-05')+'), KHÔNG phải A/B shadow. MN/MT đang mượn về thử ngầm.</div>'+\n",
              "              '<div style=\"font-size:0.8rem;color:#d8b4fe;font-weight:700;margin-bottom:4px\">'+(dd\n"
              "                ? '🧭 PHƯƠNG PHÁP MB: Rules → Prompt <span style=\"color:#94a3b8\">(ĐÃ DỪNG)</span>'\n"
              "                : '🧭 PHƯƠNG PHÁP MỚI MB: Rules → Prompt <span style=\"color:#16a34a\">(ĐANG CHẠY OFFICIAL THẬT)</span>')+'</div>'+\n"
              "              (dd ? g4LabelTheo('QD-094 · QD-095', rs && rs.snapshot_date, 'prompt official MB thôi nhận khối luật từ lượt '+"
              "g4Day(dd.het_tu_luot)+' ('+dd.can_cu_prompt+') · bảng xếp hạng luật: '+dd.can_cu_bang_luat) : '')+\n"
              "              mbToday +\n"
              "              (dd\n"
              "                ? '<div style=\"font-size:0.72rem;color:#cbd5e1;margin-bottom:2px\">Doctrine từng áp thẳng vào số official MB từ '+"
              "g4Day(dd.ap_tu)+' tới lượt '+g4Day(dd.ap_den)+'. Lượt thử ngầm MN/MT đã nghỉ.</div>'\n"
              "                : '<div style=\"font-size:0.72rem;color:#cbd5e1;margin-bottom:2px\">MB là <strong>nguồn</strong> của phương pháp — doctrine "
              "áp thẳng vào số official MB (bật '+(dab.doctrine_since||'2026-06-05')+'), KHÔNG phải A/B shadow. MN/MT đang mượn về thử ngầm.</div>')+\n",
              "b khung MB")
    return s


# ───────────────────────── (b) main.py ─────────────────────────
_HAM_CU = ("                try:\n"
           "                    from vn_timezone import vn_now as _vn_now_fu523\n"
           "                    from datetime import timedelta as _td_fu523\n"
           "                    _bang_cu = {snap} < (_vn_now_fu523().date() - _td_fu523(days=1)).isoformat()\n"
           "                except Exception:\n"
           "                    _bang_cu = False\n")


def sua_main(s: str) -> str:
    # MB — bảng xếp hạng: ảnh chụp cũ hơn hôm qua ⇒ đã dừng (bộ xếp hạng chạy 04:45 + 20:30 mỗi ngày khi còn bật)
    s = _thay(s, "                out[\"rule_stack\"] = {\n                    \"snapshot_date\": snap, \"weekday_label\": _wd_lab, \"manual_wd\": _man_n,\n",
              "                # FU-523 (b): bộ xếp hạng MB chạy mỗi ngày khi còn bật ⇒ ảnh chụp cũ hơn hôm qua = đã dừng\n"
              + _HAM_CU.format(snap="snap") +
              "                out[\"rule_stack\"] = {\n                    \"snapshot_date\": snap, \"weekday_label\": _wd_lab, \"manual_wd\": _man_n,\n"
              f"                    \"da_dung\": ({BANG_DUNG_MB!r} if _bang_cu else None),\n", "b main MB bảng")
    s = _thay(s, "MN/MT đang MƯỢN phương pháp về thử ngầm để đo trước khi quyết áp.\")\n        out[\"available\"] = True",
              "MN/MT đang MƯỢN phương pháp về thử ngầm để đo trước khi quyết áp.\")\n"
              "        # FU-523 (b): doctrine MB = khối luật trong prompt official. QD-094 (V11266, cài 19:18 03/12) ⇒ prompt official thuần ngữ\n"
              "        # cảnh ⇒ khung báo ĐÃ DỪNG theo ĐÚNG công tắc đang chạy; công tắc về «off» thì tự về chữ cũ.\n"
              "        try:\n"
              "            from gpt_analyzer import context_only_cho_lane as _co_fu523\n"
              "            _thuan = bool(_co_fu523(False))\n"
              "        except Exception:\n"
              "            _thuan = False\n"
              "        if _thuan:\n"
              f"            out[\"da_dung\"] = {DA_DUNG_MB!r}\n"
              f"            out[\"schedule\"] = {SCHEDULE_MB_DUNG!r}\n"
              f"            out[\"note\"] = {NOTE_MB_DUNG!r}\n"
              "        out[\"available\"] = True", "b main MB chữ")
    # MN/MT — bảng xếp hạng + lịch + ghi chú
    s = _thay(s, "                out[\"rule_stack\"] = {\n                    \"snapshot_date\": _snap_date, \"weekday_label\": _wd_lab, \"manual_wd\": _man_n,\n",
              "                # FU-523 (b): bộ xếp hạng MN/MT (05:40 + 20:35) dừng 27/11 ⇒ ảnh chụp cũ hơn hôm qua = đã dừng\n"
              + _HAM_CU.format(snap="_snap_date") +
              "                out[\"rule_stack\"] = {\n                    \"snapshot_date\": _snap_date, \"weekday_label\": _wd_lab, \"manual_wd\": _man_n,\n"
              f"                    \"da_dung\": ({BANG_DUNG_MNMT!r} if _bang_cu else None),\n", "b main MNMT bảng")
    s = _thay(s, "doctrine CÓ thể đổi số official MN. Quyết per-miền ~24/06 (GO nếu ≥ +5pp bền).\")\n    except Exception:",
              "doctrine CÓ thể đổi số official MN. Quyết per-miền ~24/06 (GO nếu ≥ +5pp bền).\")\n"
              "        if (out.get(\"rule_stack\") or {}).get(\"da_dung\"):   # FU-523 (b): lịch + ghi chú cũ hết đúng\n"
              f"            out[\"schedule\"] = {SCHEDULE_MNMT_DUNG!r}\n"
              f"            out[\"note\"] = {NOTE_MT_DUNG!r} if region == \"MT\" else {NOTE_MN_DUNG!r}\n"
              "    except Exception:", "b main MNMT chữ")
    return s


# ───────────────────────── (d) monitoring.html ─────────────────────────
def sua_monitoring(s: str) -> str:
    dd = f"{V98_NGAY[8:10]}/{V98_NGAY[5:7]}"
    s = _thay(s, '        <div class="section-title">🎯 V98 Command Center — SSOT / Runtime / Triggers / Tracker</div>\n',
              '        <div class="section-title">🎯 V98 Command Center — SSOT / Runtime / Triggers / Tracker '
              f'<span class="v11221-da-dung" data-v11221-bang="{V98_BANG}" data-v11221-ngay="{V98_NGAY}" '
              'title="khung ảnh chụp 09/05/2026 (V98) · máy ghi: v93 · v94 · v95 · v96 + trace lane V66–V76 · G4 · ngày = MAX(cột ngày) bảng nguồn">'
              f'⏸ đã dừng theo QD-085 · dữ liệu tới {dd}</span></div>\n', "d huy hiệu V98")
    cu = ('        <div class="section-note">\n'
          '          <strong>10 read-only panels</strong>: SSOT status, runtime parity, natural-fire cron, accuracy root cause, owner gate queue, '
          'prompt/context completeness, bundle conversion, cross-region leakage, data freshness, public/Notion sync checklist. Admin-only. '
          'NO promote/rollback/trigger button. SHADOW_ONLY. Auto-refresh 60s.\n'
          '        </div>\n')
    moi = ('        <div class="section-note">\n'
           '          <!-- FU-523 (d): khung là ảnh chụp 09/05/2026 — nguồn động dừng ở G4 (02/12) -->\n'
           '          🗄️ <strong>Ảnh chụp ngày 09/05/2026 (V98)</strong> — chữ trạng thái trong khung (P0 · OWNER_GATE_REQUIRED · PENDING · '
           '❌ NOT FIRED) là của ngày đó, hoặc của job đã dừng có chủ ý ở G4 (02/12) — <strong>không phải lỗi đang mở</strong>. '
           'Bốn số ở bảng P4 (D_2 «MN +11.67pp» · CHON_CAN_THAN «36.4% &gt; 22%» · «14/19 AI pick 56» · «47.6–52.4%») chưa ai đo lại '
           'sau 05/2026. Trạng thái hiện tại: sổ theo dõi.\n'
           '        </div>\n')
    return _thay(s, cu, moi, "d ghi chú V98")


# ───────────────────────── (e) cùng họ ngày UTC ─────────────────────────
_HAM_JS_NGAY = ("function ngayVN_fu523(lechNgay) {\n"
                "  // FU-523 (e): ngày lịch Asia/Ho_Chi_Minh — toISOString() trần là giờ UTC (00:00–07:00 VN ra ngày hôm qua)\n"
                "  var s = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Ho_Chi_Minh' }).format(new Date());\n"
                "  var p = s.split('-').map(Number);\n"
                "  return new Date(Date.UTC(p[0], p[1] - 1, p[2] + (lechNgay || 0))).toISOString().slice(0, 10);\n"
                "}\n")


def sua_search(s: str) -> str:
    s = _thay(s, "            const today = new Date().toISOString().split('T')[0];\n",
              "            const today = ngayVN_fu523(0);  // FU-523 (e)\n", "e search hôm nay")
    s = _thay(s, "            const date = new Date();\n            date.setDate(date.getDate() - daysAgo);\n"
                 "            document.getElementById('searchDate').value = date.toISOString().split('T')[0];\n",
              "            document.getElementById('searchDate').value = ngayVN_fu523(-daysAgo);  // FU-523 (e)\n", "e search nút nhanh")
    return _thay(s, "        function setQuickDate(daysAgo) {\n",
                 "        " + _HAM_JS_NGAY.replace("\n", "\n        ").rstrip() + "\n\n        function setQuickDate(daysAgo) {\n", "e search hàm")


def sua_accuracy(s: str) -> str:
    s = _thay(s, "    document.getElementById('btEnd').value = today.toISOString().split('T')[0];\n"
                 "    document.getElementById('btStart').value = thirtyDaysAgo.toISOString().split('T')[0];\n",
              "    document.getElementById('btEnd').value = ngayVN_fu523(0);      // FU-523 (e)\n"
              "    document.getElementById('btStart').value = ngayVN_fu523(-30);  // FU-523 (e)\n", "e accuracy")
    return _thay(s, "// ============ Init ============\n", _HAM_JS_NGAY + "\n// ============ Init ============\n", "e accuracy hàm")


def sua_pnl(s: str) -> str:
    return _thay(s, "        const d = new Date();\n        d.setHours(d.getHours() + (d.getTimezoneOffset() / 60) + 7);\n"
                    "        return d.toISOString().slice(0, 10);\n",
                 "        // FU-523 (e): cộng (getTimezoneOffset()/60 + 7) giờ = 0 với trình duyệt giờ VN ⇒ trả ngày UTC. Dùng lịch Asia/Ho_Chi_Minh.\n"
                 "        return new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Ho_Chi_Minh' }).format(new Date());\n", "e pnl todayVN")


SUA = {  # tệp → (hàm, kiểu xuống dòng gốc)
    "web/frontend/settings.html": (sua_settings_html, "CRLF"),
    "web/frontend/settings.js": (sua_settings_js, "LF"),
    "web/frontend/du-doan-test.html": (sua_du_doan_test, "LF"),
    "web/backend/main.py": (sua_main, "LF"),
    "web/frontend/monitoring.html": (sua_monitoring, "LF"),
    "web/frontend/search.html": (sua_search, "CRLF"),
    "web/frontend/accuracy.js": (sua_accuracy, "LF"),
    "web/frontend/pnl-tracker.html": (sua_pnl, "CRLF"),
}


def doc(rel: str) -> str:
    with open(os.path.join(REPO, rel), encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def ban_de_xuat(rel: str) -> str:
    return SUA[rel][0](doc(rel))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    import ast
    import difflib
    tong = 0
    for rel in SUA:
        cu = doc(rel)
        moi = ban_de_xuat(rel)
        if rel.endswith(".py"):
            ast.parse(moi)
        d = [x for x in difflib.unified_diff(cu.split("\n"), moi.split("\n"), lineterm="", n=0) if x[:1] in "+-" and x[:3] not in ("+++", "---")]
        tong += len(d)
        print(f"{rel:<34} +{sum(1 for x in d if x[0] == '+'):>3} −{sum(1 for x in d if x[0] == '-'):>3}")
    print(f"DE_XUAT_SUA=CHAY_KHO_DAT · {len(SUA)} tệp · {tong} dòng đổi · KHÔNG ghi tệp nào")
