# -*- coding: utf-8 -*-
"""FU-496 khung v2-3 (= FU-523 (b) bản 2) — /du-doan-test › thẻ «🧭 Luật → Prompt» (doctrine) của ba miền.

Vì sao: thẻ MB ghi CỨNG «PHƯƠNG PHÁP MỚI MB: Rules → Prompt (ĐANG CHẠY OFFICIAL THẬT)» · «Official MB hôm nay (đã áp doctrine)» ·
«MB là nguồn … doctrine áp thẳng vào số official MB … MN/MT đang mượn về thử ngầm» (main.py `_build_mb_doctrine_live` đặt
`live_official: True` cố định) — trong khi:
  · prompt AI chính thức MB KHÔNG còn khối luật từ lượt 04/12/2026 (gói thuần ngữ cảnh QD-094 · V11266, dump máy chủ 03/12 «khối luật MB:
    không» 9/9; gói cũ cũng chặn bằng `_GO_MB_RULE_STACK_14B` — QD-091 14b);
  · luật không cộng điểm vào số (`MINED_RULES_MODE = 'off'` — QD-091 14b);
  · bộ xếp hạng luật MB dừng (`scheduler.QD095_DUNG_JOB_LUAT = True` — QD-095 (A) 04/12) ⇒ bảng «Rules đã XẾP HẠNG … cho lượt …» là
    bảng đóng băng, không phải lượt kế tiếp.
  Thẻ MN/MT: nhãn ⏸ «đã dừng theo QD-085» (lượt A/B thật ra dừng 01/08 theo OD-20260801-B) nằm TRÊN dòng lịch «Lịch tự động: xếp hạng
  rules 20:35 … lượt đo MN 05:00 · MT 16:50» (bộ xếp hạng `_v10708` dừng 27/11 — QD-083 C mục 1B · V11204) ⇒ hai dòng nói ngược nhau;
  ghi chú MT «official MT chốt số bằng override nt_consensus» sai từ 01/08 (lớp V10640 MT `enabled: False` — OD-20260801-A); ghi chú MN
  «d_w06» cũ (V10640 MN nay «specialist»); «Quyết ~24/06 (GO nếu ≥ +5pp bền)» là mốc đã qua.

Bản 1 (FU-523 (b), 05/12) suy «đã dừng» từ «ảnh chụp cũ hơn hôm qua» — owner chặn 05/12 23:01:17. Bản này: mọi nhãn đọc từ CÔNG TẮC trong
mã (prompt · cộng điểm · lịch xếp hạng MB) hoặc SỔ QUYẾT ĐỊNH có mã (lịch crontab MN/MT — tiến trình web không đọc được crontab); dữ liệu
cũ mà công tắc bật ⇒ «dữ liệu cũ — chưa rõ vì sao»; đọc lỗi ⇒ «không xác định».

SUA[tệp] = danh sách (chuỗi cũ, chuỗi mới) áp lần lượt lên nội dung đã chuẩn hoá LF; mỗi chuỗi cũ khớp ĐÚNG MỘT lần. Tệp này KHÔNG ghi
tệp thật nào (QD-086 C4: chưa duyệt ảnh thì không cài).
    python docs/phien_20261206/chi_thi_1412/fu496/de_xuat_v2_3.py        ⇒ K1–K6 · in DE_XUAT_V2_3=AP_DUOC
"""
import ast
import difflib
import json
import os
import subprocess
import sys
import tempfile
import types

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
H = "web/frontend/du-doan-test.html"
M = "web/backend/main.py"

# ───────────────────────── main.py ─────────────────────────
HAM_TT = r'''def _trang_thai_doctrine(region: str, snap=None, ab_cuoi=None) -> list:
    """FU-496 v2-3 (FU-523 b · bản 2): trạng thái từng tầng của «luật → prompt», ĐỌC TỪ CÔNG TẮC trong mã hoặc SỔ QUYẾT ĐỊNH —
    không suy «đã dừng» từ tuổi dữ liệu (công tắc bật mà dữ liệu cũ ⇒ DU_LIEU_CU, chưa rõ vì sao). CHỈ ĐỌC.
    tt ∈ DA_DUNG · DANG_BAT · KHONG_CO · DU_LIEU_CU · KXD · nguon ∈ cong_tac · so_quyet_dinh · ma · loi."""
    region = (region or "").upper()

    def _dmy(s):
        return "/".join(reversed(str(s)[:10].split("-")))

    ra = []
    muc_p = "Prompt AI chính thức " + region
    if region != "MB":
        ra.append({"khoa": "prompt", "muc": muc_p, "tt": "KHONG_CO", "nguon": "ma",
                   "chu": "không có khối luật — khối luật chỉ từng vào prompt MB; " + region + " chỉ chạy thử ngầm A/B (V10707)"})
    else:
        try:
            import gpt_analyzer as _ga_tt
            if _ga_tt.context_only_cho_lane(False):
                ra.append({"khoa": "prompt", "muc": muc_p, "tt": "DA_DUNG", "nguon": "cong_tac",
                           "chu": "không còn khối luật — prompt thuần ngữ cảnh (LLM_CONTEXT_ONLY_V2_LANE=all · QD-094 · V11266, "
                                  "từ lượt 04/12/2026)"})
            elif getattr(_ga_tt, "_GO_MB_RULE_STACK_14B", False):
                ra.append({"khoa": "prompt", "muc": muc_p, "tt": "DA_DUNG", "nguon": "cong_tac",
                           "chu": "khối luật MB bị chặn trong mã (_GO_MB_RULE_STACK_14B · QD-091 14b)"})
            elif os.environ.get("MB_PROMPT_DOCTRINE_ENABLE", "0") == "1":
                ra.append({"khoa": "prompt", "muc": muc_p, "tt": "DANG_BAT", "nguon": "cong_tac",
                           "chu": "khối luật MB + doctrine đang vào prompt (MB_PROMPT_DOCTRINE_ENABLE=1)"})
            else:
                ra.append({"khoa": "prompt", "muc": muc_p, "tt": "DA_DUNG", "nguon": "cong_tac",
                           "chu": "cờ MB_PROMPT_DOCTRINE_ENABLE tắt"})
        except Exception as _e_tt:
            ra.append({"khoa": "prompt", "muc": muc_p, "tt": "KXD", "nguon": "loi",
                       "chu": "không đọc được công tắc prompt (" + type(_e_tt).__name__ + ")"})
    muc_x = "Xếp hạng luật hằng ngày " + region
    snap_txt = ("lần xếp cuối " + _dmy(snap)) if snap else "chưa có lần xếp nào"
    if region == "MB":
        try:
            import scheduler as _sch_tt
            _dung = getattr(_sch_tt, "QD095_DUNG_JOB_LUAT", None)
        except Exception:
            _dung = None
        if _dung is True:
            ra.append({"khoa": "xep_hang", "muc": muc_x, "tt": "DA_DUNG", "nguon": "cong_tac",
                       "chu": "dừng theo QD-095 (A) 04/12/2026 (QD095_DUNG_JOB_LUAT) — bảng luật đóng băng · " + snap_txt})
        elif _dung is False:
            _cu = True
            try:
                from datetime import timedelta as _td_tt
                _cu = (not snap) or str(snap)[:10] < (get_vn_now().date() - _td_tt(days=1)).isoformat()
            except Exception:
                pass
            if _cu:
                ra.append({"khoa": "xep_hang", "muc": muc_x, "tt": "DU_LIEU_CU", "nguon": "cong_tac",
                           "chu": "lịch đang bật nhưng " + snap_txt + " — chưa rõ vì sao"})
            else:
                ra.append({"khoa": "xep_hang", "muc": muc_x, "tt": "DANG_BAT", "nguon": "cong_tac", "chu": snap_txt})
        else:
            ra.append({"khoa": "xep_hang", "muc": muc_x, "tt": "KXD", "nguon": "loi",
                       "chu": "không đọc được công tắc lịch xếp hạng · " + snap_txt})
    else:
        ra.append({"khoa": "xep_hang", "muc": muc_x, "tt": "DA_DUNG", "nguon": "so_quyet_dinh",
                   "chu": "dừng 27/11/2026 theo QD-083 C (đợt 1 dọn dẹp, mục 1B · V11204) · " + snap_txt})
        ra.append({"khoa": "ab", "muc": "Lượt đo A/B CÓ / KHÔNG luật " + region, "tt": "DA_DUNG", "nguon": "so_quyet_dinh",
                   "chu": "dừng 01/08/2026 theo OD-20260801-B (nay thuộc QD-089 — lane test đã dừng) · "
                          + (("lượt đo cuối " + _dmy(ab_cuoi)) if ab_cuoi else "không có lượt đo nào")
                          + " — số «Tích lũy» bên dưới là số cũ, không cập nhật"})
    _mode = str(globals().get("MINED_RULES_MODE", "") or "")
    if _mode == "off":
        ra.append({"khoa": "diem", "muc": "Luật cộng điểm vào số", "tt": "DA_DUNG", "nguon": "cong_tac",
                   "chu": "công tắc luật = off (MINED_RULES_MODE · QD-091 14b)"})
    elif _mode:
        ra.append({"khoa": "diem", "muc": "Luật cộng điểm vào số", "tt": "DANG_BAT", "nguon": "cong_tac",
                   "chu": "công tắc luật = " + _mode})
    else:
        ra.append({"khoa": "diem", "muc": "Luật cộng điểm vào số", "tt": "KXD", "nguon": "loi",
                   "chu": "không đọc được công tắc luật"})
    return ra


'''

NOTE_MT = ("Lịch sử: so sánh cặp CÓ / KHÔNG luật chạy ngầm, không áp vào số chính thức MT. Ghi chú cũ «official MT chốt số bằng override "
           "nt_consensus» hết đúng từ 01/08/2026: lớp ghi đè V10640 MT đã tắt (OD-20260801-A). Mốc quyết ~24/06 đã qua.")
NOTE_MN = ("Lịch sử: so sánh cặp CÓ / KHÔNG luật chạy ngầm, không áp vào số chính thức MN. Ghi chú cũ «gộp đúng cách official MN (d_w06)» "
           "hết đúng: lớp V10640 MN nay chọn «specialist». Mốc quyết ~24/06 đã qua.")
NOTE_MB = ("Lịch sử: khối luật MB + doctrine vào prompt AI chính thức MB từ 05/06/2026 (V10701-M4-LIVE) tới lượt 03/12/2026; lượt thử "
           "ngầm MN/MT đã dừng, chưa từng áp vào số chính thức.")

SUA = {
    M: [
        ("def _build_doctrine_ab_watch(region: str, date_str: str) -> dict:\n",
         HAM_TT + "def _build_doctrine_ab_watch(region: str, date_str: str) -> dict:\n"),
        ('        out["schedule"] = ("Lịch tự động: xếp hạng rules 20:35 (sau chấm điểm 20:15) + lưới 04:40 "\n'
         '                           "+ tự-vá ngay trong run · lượt đo MN 05:00 · MT 16:50")\n'
         '        out["available"] = True\n'
         '        if region == "MT":\n'
         '            out["note"] = ("⚠️ QUAN TRỌNG: official MT chốt số bằng override nt_consensus (CHỈ model no-token) "\n'
         '                           "→ doctrine (tác động LLM) KHÔNG đổi được số official MT. Panel này chỉ cho thấy "\n'
         '                           "doctrine ảnh hưởng tầng LLM, chưa chuyển thành số official MT. Quyết ~24/06.")\n'
         '        else:\n'
         '            out["note"] = ("So sánh cặp (shadow) gộp ĐÚNG cách official MN (d_w06, gồm LLM): "\n'
         '                           "doctrine CÓ thể đổi số official MN. Quyết per-miền ~24/06 (GO nếu ≥ +5pp bền).")\n',
         '        # FU-496 v2-3: lịch «xếp hạng rules 20:35 … lượt đo MN 05:00 · MT 16:50» + hai ghi chú cũ hết đúng (bộ xếp hạng dừng 27/11 ·\n'
         '        # lượt A/B dừng 01/08 · lớp V10640 MT tắt 01/08, MN nay «specialist») ⇒ trạng thái đọc từ công tắc / sổ + ghi chú lịch sử.\n'
         '        out["schedule"] = None\n'
         '        out["available"] = True\n'
         '        out["ab_cuoi"] = (rows[-1]["run_date"] if rows else None)\n'
         '        out["trang_thai"] = _trang_thai_doctrine(region, (out.get("rule_stack") or {}).get("snapshot_date"), out["ab_cuoi"])\n'
         '        if region == "MT":\n'
         f'            out["note"] = {NOTE_MT!r}\n'
         '        else:\n'
         f'            out["note"] = {NOTE_MN!r}\n'),
        ('    xếp hạng (mined_rules_mb_daily: mb_rank/mb_composite/mb_lifecycle). READ-ONLY."""\n',
         '    xếp hạng (mined_rules_mb_daily: mb_rank/mb_composite/mb_lifecycle). READ-ONLY.\n\n'
         '    FU-496 v2-3: «doctrine chạy THẲNG trong official THẬT» là LỊCH SỬ (05/06 → lượt 03/12/2026); trạng thái hiện tại đọc từ\n'
         '    công tắc — _trang_thai_doctrine("MB"); live_official = prompt chính thức đang có khối luật."""\n'),
        ('    out = {"available": False, "region": "MB", "live_official": True, "date": date_str,\n',
         '    out = {"available": False, "region": "MB", "live_official": False, "date": date_str,\n'),
        ('        out["schedule"] = ("MB doctrine chạy TRONG official thật (bật 05/06) · rules xếp hạng daily "\n'
         '                           "trước khi prompt dùng.")\n'
         '        out["note"] = ("MB là NGUỒN của phương pháp rules→prompt — doctrine áp THẲNG vào số official MB "\n'
         '                       "(KHÔNG phải A/B shadow như MN/MT). Số official MB hôm nay = đã có doctrine. "\n'
         '                       "MN/MT đang MƯỢN phương pháp về thử ngầm để đo trước khi quyết áp.")\n',
         '        # FU-496 v2-3: «chạy TRONG official thật» · «Số official MB hôm nay = đã có doctrine» hết đúng từ lượt 04/12/2026 ⇒\n'
         '        # trạng thái đọc từ công tắc (_trang_thai_doctrine); ghi chú giữ ngày bật / tắt làm lịch sử.\n'
         '        out["schedule"] = None\n'
         '        out["trang_thai"] = _trang_thai_doctrine("MB", (out.get("rule_stack") or {}).get("snapshot_date"))\n'
         '        out["live_official"] = any(x.get("khoa") == "prompt" and x.get("tt") == "DANG_BAT" for x in out["trang_thai"])\n'
         f'        out["note"] = {NOTE_MB!r}\n'),
    ],
    H: [
        ("      function g4DeadBox(extra) {\n",
         "      // FU-496 v2-3: trạng thái từng tầng của «luật → prompt» — backend đọc công tắc / sổ quyết định (không suy từ tuổi dữ liệu)\n"
         "      function ttDoctrine(list, khoa) {\n"
         "        var f = safeList(list).filter(function(x) { return x && x.khoa === khoa; });\n"
         "        return f.length ? f[0] : null;\n"
         "      }\n"
         "      function ttNhan(x, chuBat) {\n"
         "        if (x && x.tt === 'DANG_BAT') return '<span style=\"color:#16a34a\">(' + chuBat + ')</span>';\n"
         "        if (x && x.tt === 'DA_DUNG') return '<span style=\"color:#94a3b8\">(ĐÃ DỪNG)</span>';\n"
         "        if (x && x.tt === 'KHONG_CO') return '<span style=\"color:#94a3b8\">(KHÔNG ÁP)</span>';\n"
         "        return '<span style=\"color:#fbbf24\">(KHÔNG XÁC ĐỊNH)</span>';\n"
         "      }\n"
         "      function ttDoctrineHtml(list) {\n"
         "        var TT = {DA_DUNG: ['⏸', 'đã dừng', '#cbd5e1'], DANG_BAT: ['▶', 'đang bật', '#4ade80'], KHONG_CO: ['—', 'không có', '#cbd5e1'],\n"
         "                  DU_LIEU_CU: ['⚠', 'dữ liệu cũ', '#fbbf24'], KXD: ['?', 'không xác định', '#fbbf24']};\n"
         "        var NG = {cong_tac: 'theo công tắc trong mã', so_quyet_dinh: 'theo sổ quyết định — trang không tự đọc được lịch crontab',\n"
         "                  ma: 'theo mã', loi: 'lỗi đọc'};\n"
         "        var rows = safeList(list).map(function(x) {\n"
         "          var t = TT[x && x.tt] || TT.KXD;\n"
         "          return '<div style=\"font-size:0.74rem;margin:2px 0;line-height:1.45\">' +\n"
         "            '<span style=\"color:' + t[2] + ';font-weight:700\">' + t[0] + ' ' + (x.muc || '') + ': ' + t[1] + '</span>' +\n"
         "            ' <span style=\"color:#cbd5e1\">— ' + (x.chu || '') + '</span>' +\n"
         "            (NG[x.nguon] ? ' <span style=\"color:#94a3b8;font-size:0.68rem\">(' + NG[x.nguon] + ')</span>' : '') + '</div>';\n"
         "        }).join('');\n"
         "        return rows ? ('<div class=\"tt-doctrine\" style=\"margin:4px 0 8px;padding:6px 10px;border:1px dashed rgba(148,163,184,.65);' +\n"
         "          'border-radius:8px;background:rgba(148,163,184,.10)\">' + rows + '</div>') : '';\n"
         "      }\n"
         "      function g4DeadBox(extra) {\n"),
        ("        var dab = data.doctrine_ab_watch || null;\n",
         "        // FU-496 v2-3: hai dòng trên là LỊCH SỬ (doctrine MB trong prompt chính thức tới lượt 03/12/2026; A/B MN/MT dừng 01/08) —\n"
         "        // trạng thái hiện tại = dab.trang_thai (backend đọc công tắc / sổ quyết định).\n"
         "        var dab = data.doctrine_ab_watch || null;\n"),
        ("            rsHtml = '<div style=\"font-size:0.74rem;color:#d8b4fe;margin:6px 0 2px\">📚 Rules đã XẾP HẠNG + vòng đời cho lượt '"
         "+(rs.weekday_label||'')+' '+(rs.snapshot_date||'')+' (PRODUCTION top 5 · MANUAL đối chiếu: '+(rs.manual_wd||0)+' rule):</div>'+\n",
         "            // FU-496 v2-3: bộ xếp hạng không chạy (đã dừng / dữ liệu cũ / không xác định) ⇒ không nói như lượt kế tiếp\n"
         "            var xh = ttDoctrine(dab.trang_thai, 'xep_hang');\n"
         "            var rsTieuDe = (xh && xh.tt !== 'DANG_BAT')\n"
         "              ? ('📚 Bảng luật xếp hạng lần cuối — lượt '+(rs.weekday_label||'')+' '+g4Day(rs.snapshot_date)+' · chỉ để tra lịch sử "
         "(PRODUCTION top 5 · MANUAL đối chiếu: '+(rs.manual_wd||0)+' rule):')\n"
         "              : ('📚 Rules đã XẾP HẠNG + vòng đời cho lượt '+(rs.weekday_label||'')+' '+(rs.snapshot_date||'')+' (PRODUCTION top 5 · "
         "MANUAL đối chiếu: '+(rs.manual_wd||0)+' rule):');\n"
         "            rsHtml = '<div style=\"font-size:0.74rem;color:#d8b4fe;margin:6px 0 2px\">' + rsTieuDe + '</div>'+\n"),
        ("          if (dab.live_official) {\n",
         "          if (dab.region === 'MB') {   // FU-496 v2-3: bố cục MB theo miền; live_official nay = prompt chính thức đang có khối luật\n"),
        ("              ? ('<div style=\"font-size:0.78rem;color:#e2e8f0;margin-bottom:4px\">Official MB hôm nay (đã áp doctrine): BT=<strong>'"
         "+mbT.official_bt+'</strong> '+resTxt(mbT.official_result)+'</div>')\n",
         "              ? ('<div style=\"font-size:0.78rem;color:#e2e8f0;margin-bottom:4px\">Số chính thức MB hôm nay'+(dab.live_official ? "
         "' (đã áp doctrine)' : '')+': BT=<strong>'+mbT.official_bt+'</strong> '+resTxt(mbT.official_result)+'</div>')\n"),
        ("              '<div style=\"font-size:0.8rem;color:#d8b4fe;font-weight:700;margin-bottom:4px\">🧭 PHƯƠNG PHÁP MỚI MB: Rules → Prompt "
         "<span style=\"color:#16a34a\">(ĐANG CHẠY OFFICIAL THẬT)</span></div>'+\n"
         "              mbToday +\n"
         "              '<div style=\"font-size:0.72rem;color:#cbd5e1;margin-bottom:2px\">MB là <strong>nguồn</strong> của phương pháp — doctrine áp "
         "thẳng vào số official MB (bật '+(dab.doctrine_since||'2026-06-05')+'), KHÔNG phải A/B shadow. MN/MT đang mượn về thử ngầm.</div>'+\n",
         "              '<div style=\"font-size:0.8rem;color:#d8b4fe;font-weight:700;margin-bottom:4px\">🧭 Luật → Prompt MB ' +\n"
         "                ttNhan(ttDoctrine(dab.trang_thai, 'prompt'), 'ĐANG CHẠY TRONG PROMPT CHÍNH THỨC') + '</div>'+\n"
         "              ttDoctrineHtml(dab.trang_thai) +\n"
         "              mbToday +\n"),
        ("              : '⏳ Chưa có ngày đo — lượt ĐẦU TIÊN: MN 05:00 / MT 16:50 sáng mai.';\n",
         "              : 'Không có ngày đo nào đã chấm.';   // FU-496 v2-3: câu cũ hẹn «lượt ĐẦU TIÊN … sáng mai» — lượt đo đã dừng 01/08\n"),
        ("              '<div style=\"font-size:0.8rem;color:#d8b4fe;font-weight:700;margin-bottom:4px\">🧭 PHƯƠNG PHÁP MỚI '+(dab.region||'')+': "
         "Rules → Prompt (so sánh cặp, shadow)</div>'+\n"
         "              // V11221 G4: nhãn ⏸ — ngày cuối = ngày lượt A/B gần nhất có trong lịch sử 30 ngày của payload.\n"
         "              g4Label(t.treatment_bt ? dab.date : g4LastLaneDate(data, /DOCTRINE_AB/),\n"
         "                'số «Tích lũy» dưới đây là số cũ của lượt A/B đã nghỉ, không cập nhật') +\n",
         "              '<div style=\"font-size:0.8rem;color:#d8b4fe;font-weight:700;margin-bottom:4px\">🧭 Luật → Prompt '+(dab.region||'')+' — "
         "so sánh cặp, shadow ' +\n"
         "                ttNhan(ttDoctrine(dab.trang_thai, 'ab'), 'ĐANG ĐO') + '</div>'+\n"
         "              // V11221 G4: nhãn ⏸ — ngày cuối = ngày lượt A/B gần nhất có trong lịch sử 30 ngày của payload.\n"
         "              // FU-496 v2-3: có dab.trang_thai ⇒ thay nhãn G4 (ghi QD-085, nhưng lượt A/B dừng 01/08 theo OD-20260801-B) bằng trạng\n"
         "              // thái từng tầng + ngày lượt đo cuối do backend ghi; backend cũ (chưa có trang_thai) ⇒ giữ nhãn G4.\n"
         "              (dab.trang_thai ? ttDoctrineHtml(dab.trang_thai) : g4Label(t.treatment_bt ? dab.date : g4LastLaneDate(data, /DOCTRINE_AB/),\n"
         "                'số «Tích lũy» dưới đây là số cũ của lượt A/B đã nghỉ, không cập nhật')) +\n"),
        ("              '<div style=\"font-size:0.68rem;color:#94a3b8;margin-top:5px\">'+(dab.schedule||'')+'<br>'+(dab.note||'')+'</div>'+\n",
         "              '<div style=\"font-size:0.68rem;color:#94a3b8;margin-top:5px\">'+[dab.schedule, dab.note].filter(Boolean).join('<br>')+'</div>'+\n"),
    ],
}

# chữ cũ phải biến mất khỏi mã / khỏi trang hiển thị (quét ngược §60.3)
CHU_CU = {
    "ĐANG CHẠY OFFICIAL THẬT": "tiêu đề MB",
    "MN/MT đang mượn về thử ngầm": "dòng MB «nguồn của phương pháp»",
    "Official MB hôm nay (đã áp doctrine)": "dòng số hôm nay",
    "Lịch tự động: xếp hạng rules 20:35": "lịch MN/MT",
    "Quyết per-miền ~24/06 (GO nếu ≥ +5pp bền)": "ghi chú MN",
    "official MT chốt số bằng override nt_consensus (CHỈ": "ghi chú MT",
    "Số official MB hôm nay = đã có doctrine": "ghi chú MB",
    "MB doctrine chạy TRONG official thật (bật 05/06)": "lịch MB",
    "lượt ĐẦU TIÊN: MN 05:00 / MT 16:50 sáng mai": "câu chưa có ngày đo",
    "PHƯƠNG PHÁP MỚI": "tiêu đề thẻ",
}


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


def doan_js(t):
    """Đoạn JS nguyên văn từ safeList … hết renderLaneCanonicalOutput (chỉ khai báo hàm + biến, không gọi gì)."""
    a = t.index("      function safeList(v) {")
    b = t.index("\n      function renderParallelTestOutput(data) {")
    return t[a:b]


def khoi_script(t):
    out, i = [], 0
    while True:
        a = t.find("<script>", i)
        if a < 0:
            return out
        b = t.index("</script>", a)
        out.append(t[a + 8:b])
        i = b + 9


def chay_node(js):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
        fh.write(js)
        p = fh.name
    try:
        r = subprocess.run(["node", p], capture_output=True, timeout=120)
        return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")
    finally:
        os.unlink(p)


def node_check(code):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
        fh.write(code)
        p = fh.name
    try:
        return subprocess.run(["node", "--check", p], capture_output=True, timeout=60).returncode == 0
    finally:
        os.unlink(p)


RENDER_JS = r'''
const vm = require("vm");
const J = JSON.parse(require("fs").readFileSync(process.argv[2], "utf8"));
const out = {};
for (const ten of Object.keys(J.ma)) {
  const ctx = vm.createContext({console});
  vm.runInContext(J.ma[ten] + "\nthis.__r = renderLaneCanonicalOutput;", ctx);
  out[ten] = {};
  for (const ca of Object.keys(J.ca)) {
    try { out[ten][ca] = ctx.__r(J.ca[ca]); } catch (e) { out[ten][ca] = "LOI:" + e.message; }
  }
}
process.stdout.write(JSON.stringify(out));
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


# ── K2: ma trận trạng thái của _trang_thai_doctrine (chạy NGUYÊN VĂN hàm trích từ main.py đã vá) ──
def ham_tt(moi_main):
    cay = ast.parse(moi_main)
    for nd in cay.body:
        if isinstance(nd, ast.FunctionDef) and nd.name == "_trang_thai_doctrine":
            return ast.get_source_segment(moi_main, nd)
    raise SystemExit("không thấy _trang_thai_doctrine")


def goi_tt(src, region, snap=None, ab=None, ga="ctx", sch=True, mode="off", env=None):
    import datetime as _dt
    luu = {k: sys.modules.get(k) for k in ("gpt_analyzer", "scheduler")}
    env_cu = os.environ.get("MB_PROMPT_DOCTRINE_ENABLE")
    try:
        if ga == "loi":
            sys.modules["gpt_analyzer"] = None          # import ⇒ ImportError
        else:
            g = types.ModuleType("gpt_analyzer")
            g.context_only_cho_lane = (lambda la_shadow: ga == "ctx")
            g._GO_MB_RULE_STACK_14B = (ga == "go14b")
            sys.modules["gpt_analyzer"] = g
        if sch == "loi":
            sys.modules["scheduler"] = None
        else:
            s = types.ModuleType("scheduler")
            if sch != "thieu":
                s.QD095_DUNG_JOB_LUAT = sch
            sys.modules["scheduler"] = s
        if env is None:
            os.environ.pop("MB_PROMPT_DOCTRINE_ENABLE", None)
        else:
            os.environ["MB_PROMPT_DOCTRINE_ENABLE"] = env
        ns = {"os": os, "get_vn_now": (lambda: _dt.datetime(2026, 12, 14, 23, 30))}
        if mode is not None:
            ns["MINED_RULES_MODE"] = mode
        exec(src, ns)
        return {x["khoa"]: x for x in ns["_trang_thai_doctrine"](region, snap, ab)}
    finally:
        for k, v in luu.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
        if env_cu is None:
            os.environ.pop("MB_PROMPT_DOCTRINE_ENABLE", None)
        else:
            os.environ["MB_PROMPT_DOCTRINE_ENABLE"] = env_cu


def k2(src):
    ca = [
        ("MB prompt: công tắc thuần bật", dict(region="MB"), "prompt", "DA_DUNG", "thuần ngữ cảnh"),
        ("MB prompt: thuần tắt, chặn 14b", dict(region="MB", ga="go14b"), "prompt", "DA_DUNG", "_GO_MB_RULE_STACK_14B"),
        ("MB prompt: thuần tắt, không chặn, .env=1", dict(region="MB", ga="khong", env="1"), "prompt", "DANG_BAT", "đang vào prompt"),
        ("MB prompt: thuần tắt, không chặn, .env tắt", dict(region="MB", ga="khong", env="0"), "prompt", "DA_DUNG", "tắt"),
        ("MB prompt: lỗi nạp gpt_analyzer", dict(region="MB", ga="loi"), "prompt", "KXD", "không đọc được công tắc prompt"),
        ("MN prompt: lỗi nạp gpt_analyzer vẫn KHONG_CO", dict(region="MN", ga="loi"), "prompt", "KHONG_CO", "chỉ từng vào prompt MB"),
        ("điểm: off", dict(region="MB"), "diem", "DA_DUNG", "= off"),
        ("điểm: hybrid", dict(region="MT", mode="hybrid"), "diem", "DANG_BAT", "= hybrid"),
        ("điểm: thiếu biến", dict(region="MB", mode=None), "diem", "KXD", "không đọc được"),
        ("MB xếp hạng: QD095 True", dict(region="MB", snap="2026-12-04"), "xep_hang", "DA_DUNG", "lần xếp cuối 04/12/2026"),
        ("MB xếp hạng: lịch bật, ảnh hôm nay", dict(region="MB", sch=False, snap="2026-12-14"), "xep_hang", "DANG_BAT", "14/12/2026"),
        ("MB xếp hạng: lịch bật, ảnh hôm qua (biên)", dict(region="MB", sch=False, snap="2026-12-13"), "xep_hang", "DANG_BAT", "13/12/2026"),
        ("MB xếp hạng: lịch bật, ảnh hôm kia", dict(region="MB", sch=False, snap="2026-12-12"), "xep_hang", "DU_LIEU_CU", "chưa rõ vì sao"),
        ("MB xếp hạng: lịch bật, chưa có ảnh", dict(region="MB", sch=False, snap=None), "xep_hang", "DU_LIEU_CU", "chưa có lần xếp nào"),
        ("MB xếp hạng: thiếu cờ", dict(region="MB", sch="thieu", snap="2026-12-04"), "xep_hang", "KXD", "không đọc được"),
        ("MB xếp hạng: lỗi nạp scheduler", dict(region="MB", sch="loi", snap="2026-12-04"), "xep_hang", "KXD", "không đọc được"),
        ("MN xếp hạng: theo sổ QD-083", dict(region="MN", snap="2026-11-27"), "xep_hang", "DA_DUNG", "QD-083 C"),
        ("MT A/B: có ngày cuối", dict(region="MT", ab="2026-07-30"), "ab", "DA_DUNG", "lượt đo cuối 30/07/2026"),
        ("MN A/B: không có lượt", dict(region="MN", ab=None), "ab", "DA_DUNG", "không có lượt đo nào"),
    ]
    dat = 0
    for ten, kw, khoa, tt, chu in ca:
        r = goi_tt(src, **kw)
        x = r.get(khoa) or {}
        ok = x.get("tt") == tt and chu in (x.get("chu") or "")
        dat += ok
        if not ok:
            print("   ✗", ten, "⇒", x)
    mb = goi_tt(src, "MB", "2026-12-04")
    mn = goi_tt(src, "MN", "2026-11-27", "2026-08-01")
    thu_tu = list(mb) == ["prompt", "xep_hang", "diem"] and list(mn) == ["prompt", "xep_hang", "ab", "diem"]
    print(f"K2 ma trận trạng thái: {dat}/{len(ca)} ca · thứ tự dòng MB {list(mb)} · MN {list(mn)}")
    return dat == len(ca) and thu_tu


def payload_gia(region, tt, live=False, rule_stack=True, cum=True):
    rs = {"snapshot_date": "2026-12-04", "weekday_label": "T6", "manual_wd": 3,
          "rules": [{"rank": 1, "source": "MN:xx:1", "prize_keys": "G1", "comp": 70, "lifecycle": "ON_DINH"}]} if rule_stack else None
    if region == "MB":
        dab = {"available": True, "region": "MB", "live_official": live, "date": "2026-12-14", "doctrine_since": "2026-06-05",
               "today": {"official_bt": "45", "official_result": "lose"}, "rule_stack": rs, "schedule": None, "note": NOTE_MB}
    else:
        dab = {"available": True, "region": region, "date": "2026-12-14", "today": None, "smoke": None, "rule_stack": rs,
               "cum": ({"n": 30, "treatment_pct": 40.0, "control_pct": 36.7, "delta_pp": 3.3, "bt_changed_days": 9} if cum else None),
               "schedule": None, "note": NOTE_MN, "ab_cuoi": "2026-08-01"}
    if tt is not None:
        dab["trang_thai"] = tt
    return {"region": region, "lane_canonical_output": {"region": region, "lane_health": "STOPPED", "lane_last_run_date": "2026-08-01"},
            "doctrine_ab_watch": dab, "test_history": []}


def main() -> int:
    ket = {}
    cu_h, cu_m = doc(H), doc(M)
    moi_h, moi_m = ban(H), ban(M)
    # K1 — áp được + biên dịch / cú pháp
    py_ok = True
    try:
        compile(moi_m, M, "exec")
    except SyntaxError as e:
        py_ok = False
        print("   main.py lỗi cú pháp:", e)
    js_cu = [node_check(b) for b in khoi_script(cu_h)]
    js_moi = [node_check(b) for b in khoi_script(moi_h)]
    ket["K1"] = py_ok and all(js_cu) and all(js_moi)
    print(f"K1 áp: main.py {len(SUA[M])}/{len(SUA[M])} · du-doan-test.html {len(SUA[H])}/{len(SUA[H])} · main.py biên dịch {py_ok} · "
          f"node --check cũ {sum(js_cu)}/{len(js_cu)} · mới {sum(js_moi)}/{len(js_moi)}")
    # K2 — ma trận trạng thái backend
    src = ham_tt(moi_m)
    ket["K2"] = k2(src)
    # K3 — ma trận hiển thị (hàm vẽ nguyên văn, payload giả theo từng trạng thái)
    tt_mb = [x for x in goi_tt(src, "MB", "2026-12-04").values()]
    tt_mb_bat = [dict(x, tt="DANG_BAT") if x["khoa"] == "prompt" else x for x in tt_mb]
    tt_mb_kxd = [dict(x, tt="KXD") if x["khoa"] == "prompt" else x for x in tt_mb]
    tt_mb_xh = [dict(x, tt="DANG_BAT") if x["khoa"] == "xep_hang" else x for x in tt_mb]
    tt_mb_cu = [dict(x, tt="DU_LIEU_CU") if x["khoa"] == "xep_hang" else x for x in tt_mb]
    tt_mn = [x for x in goi_tt(src, "MN", "2026-11-27", "2026-08-01").values()]
    ca = {
        "mb_dung": payload_gia("MB", tt_mb), "mb_bat": payload_gia("MB", tt_mb_bat, live=True), "mb_kxd": payload_gia("MB", tt_mb_kxd),
        "mb_xh_bat": payload_gia("MB", tt_mb_xh), "mb_xh_cu": payload_gia("MB", tt_mb_cu), "mb_cu_backend": payload_gia("MB", None, live=True),
        "mn_moi": payload_gia("MN", tt_mn), "mn_cu_backend": payload_gia("MN", None), "mn_khong_cum": payload_gia("MN", tt_mn, cum=False),
        "khong_dab": dict(payload_gia("MB", None), doctrine_ab_watch=None),
    }
    R = render({"cu": doan_js(cu_h), "moi": doan_js(moi_h)}, ca)
    n = R["moi"]
    kiem3 = [
        ("MB đã dừng: tiêu đề (ĐÃ DỪNG)", "Luật → Prompt MB <span style=\"color:#94a3b8\">(ĐÃ DỪNG)" in n["mb_dung"]),
        ("MB đã dừng: không «đã áp doctrine»", "đã áp doctrine" not in n["mb_dung"] and "Số chính thức MB hôm nay: BT=" in n["mb_dung"]),
        ("MB đã dừng: đủ 3 dòng trạng thái", n["mb_dung"].count("font-size:0.74rem;margin:2px 0;line-height:1.45") == 3),
        ("MB đã dừng: bảng luật «lần cuối … 04/12/2026»", "xếp hạng lần cuối — lượt T6 04/12/2026 · chỉ để tra lịch sử" in n["mb_dung"]),
        ("MB đang bật: tiêu đề xanh + «đã áp doctrine»", "(ĐANG CHẠY TRONG PROMPT CHÍNH THỨC)" in n["mb_bat"]
         and "Số chính thức MB hôm nay (đã áp doctrine)" in n["mb_bat"]),
        ("MB không xác định: tiêu đề vàng", "Luật → Prompt MB <span style=\"color:#fbbf24\">(KHÔNG XÁC ĐỊNH)" in n["mb_kxd"]),
        ("MB lịch xếp hạng bật: tiêu đề bảng như cũ", "Rules đã XẾP HẠNG + vòng đời cho lượt T6 2026-12-04" in n["mb_xh_bat"]),
        ("MB dữ liệu cũ: dòng ⚠ + bảng «lần cuối»", "⚠ Xếp hạng luật hằng ngày MB: dữ liệu cũ" in n["mb_xh_cu"]
         and "xếp hạng lần cuối" in n["mb_xh_cu"]),
        ("MB backend cũ: vẫn bố cục MB, nhãn KHÔNG XÁC ĐỊNH", "Luật → Prompt MB" in n["mb_cu_backend"]
         and "(KHÔNG XÁC ĐỊNH)" in n["mb_cu_backend"] and "so sánh cặp" not in n["mb_cu_backend"]),
        ("MN mới: 4 dòng trạng thái, không nhãn G4 QD-085", n["mn_moi"].count("font-size:0.74rem;margin:2px 0;line-height:1.45") == 4
         and "đã dừng theo QD-085" not in n["mn_moi"] and "(ĐÃ DỪNG)" in n["mn_moi"]),
        ("MN mới: chân thẻ không mở đầu bằng <br>", "margin-top:5px\"><br>" not in n["mn_moi"]),
        ("MN backend cũ: giữ nhãn G4", "đã dừng theo QD-085" in n["mn_cu_backend"]),
        ("MN chưa chấm: «Không có ngày đo nào đã chấm.»", "Không có ngày đo nào đã chấm." in n["mn_khong_cum"]),
        ("mã cũ (đối chứng) còn «ĐANG CHẠY OFFICIAL THẬT»", "ĐANG CHẠY OFFICIAL THẬT" in R["cu"]["mb_cu_backend"]),
        ("không có thẻ doctrine: cũ = mới", R["cu"]["khong_dab"] == n["khong_dab"]),
        ("không ca nào lỗi", not any(str(v).startswith("LOI:") for v in list(n.values()) + list(R["cu"].values()))),
    ]
    for ten, ok in kiem3:
        if not ok:
            print("   ✗", ten)
    ket["K3"] = all(ok for _, ok in kiem3)
    print(f"K3 ma trận hiển thị: {sum(ok for _, ok in kiem3)}/{len(kiem3)}")
    # K4 — quét ngược §60.3: chữ cũ trong MÃ (bỏ dòng chú thích) và trong TRANG đã vẽ
    def dem_ma(t, chu):
        n_ = 0
        for dong in t.split("\n"):
            s = dong.strip()
            if s.startswith("//") or s.startswith("#"):
                continue
            n_ += dong.count(chu)
        return n_
    k4 = True
    for chu, noi in CHU_CU.items():
        c = dem_ma(cu_h, chu) + dem_ma(cu_m, chu)
        m = dem_ma(moi_h, chu) + dem_ma(moi_m, chu)
        trang = sum(chu in v for k, v in n.items() if not k.endswith("cu_backend"))
        ok = (m == 0 and trang == 0)
        k4 &= ok
        print(f"   K4 «{chu[:44]}» ({noi}): mã cũ {c} → mới {m} · trang mới {trang}{'' if ok else '  ✗'}")
    ket["K4"] = k4
    # K5 — thay đổi CHỈ nằm trong vùng đã định (html: helper + khối dab · main: helper + hai hàm doctrine)
    def vung_doi(cu, moi):
        sm = difflib.SequenceMatcher(None, cu.split("\n"), moi.split("\n"), autojunk=False)
        return [(i1, i2) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
    hd = cu_h.split("\n")
    a_dab = next(i for i, d in enumerate(hd) if "V10707/V10709/V10715-UI: panel" in d)
    b_dab = next(i for i, d in enumerate(hd) if "V10990 — bốn panel đo độc lập" in d)
    a_g4 = next(i for i, d in enumerate(hd) if d.startswith("      function g4DeadBox(extra) {"))
    ok_h = all((a_dab <= i1 and i2 <= b_dab) or i1 == a_g4 == i2 or (i1 == a_g4 and i2 == a_g4 + 1) for i1, i2 in vung_doi(cu_h, moi_h))
    md = cu_m.split("\n")
    a_ab = next(i for i, d in enumerate(md) if d.startswith("def _build_doctrine_ab_watch("))
    a_mb = next(i for i, d in enumerate(md) if d.startswith("def _build_mb_doctrine_live("))
    b_mb = next(i for i, d in enumerate(md[a_mb + 1:], a_mb + 1) if d.startswith("def ") or d.startswith("async def ") or d.startswith("@app"))
    ok_m = all(a_ab <= i1 and i2 <= b_mb for i1, i2 in vung_doi(cu_m, moi_m))
    ket["K5"] = ok_h and ok_m
    print(f"K5 vùng đổi: html {len(vung_doi(cu_h, moi_h))} khối trong (helper g4DeadBox · khối dab) = {ok_h} · "
          f"main.py {len(vung_doi(cu_m, moi_m))} khối trong _build_doctrine_ab_watch … _build_mb_doctrine_live = {ok_m}")
    # K6 — payload THẬT (du_lieu_v2_3.json · doc_du_lieu_v2_3.py): TRƯỚC = mã cũ + payload mã cũ · SAU = mã mới + payload mã mới
    pj = os.path.join(HERE, "du_lieu_v2_3.json")
    if os.path.exists(pj):
        with open(pj, encoding="utf-8") as fh:
            D = json.load(fh)
        ca6 = {f"{k}_{rg}": D[k]["trang"][rg] for k in ("cu", "moi") for rg in ("MB", "MN", "MT")}
        R6 = render({"cu": doan_js(cu_h), "moi": doan_js(moi_h)}, ca6)
        truoc = {rg: R6["cu"][f"cu_{rg}"] for rg in ("MB", "MN", "MT")}
        sau = {rg: R6["moi"][f"moi_{rg}"] for rg in ("MB", "MN", "MT")}
        cu_con = {rg: [c for c in CHU_CU if c in truoc[rg]] for rg in truoc}
        moi_con = {rg: [c for c in CHU_CU if c in sau[rg]] for rg in sau}
        tt_that = {rg: [(x["khoa"], x["tt"]) for x in D["moi"]["trang"][rg]["doctrine_ab_watch"].get("trang_thai", [])] for rg in sau}
        ok6 = all(not v for v in moi_con.values()) and any(cu_con.values()) and all(tt_that.values())
        ket["K6"] = ok6
        print(f"K6 payload thật ({D.get('doc_luc')}): chữ cũ TRƯỚC {json.dumps(cu_con, ensure_ascii=False)}")
        print(f"   SAU còn {json.dumps(moi_con, ensure_ascii=False)} · trạng thái {json.dumps(tt_that, ensure_ascii=False)}")
    else:
        print("K6 bỏ qua — chưa có du_lieu_v2_3.json (chạy doc_du_lieu_v2_3.py)")
    dat = all(ket.values())
    print("DE_XUAT_V2_3=" + ("AP_DUOC" if dat else "TRUOT"), json.dumps(ket))
    return 0 if dat else 1


if __name__ == "__main__":
    sys.exit(main())
