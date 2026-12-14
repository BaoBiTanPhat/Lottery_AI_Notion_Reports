# -*- coding: utf-8 -*-
"""FU-496 khung G3 — trang chủ (admin) › bảng «📊 Chất lượng dự đoán»: phần «luật» vẫn trình bày như CÔNG CỤ HỖ TRỢ QUYẾT ĐỊNH dù luật đã TẮT trong
mọi đường dự đoán (main.MINED_RULES_MODE = 'off' từ 03/12/2026 · QD-091 14b; luật tay theo cùng cổng · QD-095 C1). BẢN SỬA ĐỀ XUẤT (CHƯA CÀI — chờ
owner duyệt ảnh, QD-086 C4). Chỉ đổi CHỮ / NHÃN — không đổi số nào.
  máy chủ  main.py /api/prediction-quality (2 chỗ) ⇒ lúc cài phải KHỞI ĐỘNG LẠI `lottery` (so PID) + băm 4 bảng khoá:
    · THÊM trường `rule_support[miền].che_do_luat` = main.MINED_RULES_MODE — CÙNG nguồn combo_super PHASE 3c / 4 đọc
    · công tắc 'off' ⇒ lý do khuyến nghị (why_recommended, in thẳng ra /app ở dòng 💡) không ghi «Có N rules hỗ trợ (…)»
  giao diện app.js renderQualityPanel (8 chỗ) — khi che_do_luat === 'off' (ĐỌC công tắc, không gõ cứng; máy chủ cũ không có trường ⇒ hiện y như trước):
    ô «📐 Rules»       «5/35 💪» (màu mạnh/yếu)        ⇒ «⏸ đã dừng · 5/35» (xám)
    ô «🎯 Rule HR»     «64.7%» trắng                   ⇒ «⏸ 64.7%» (xám) — KHÔNG ẩn số (ẩn số = nhóm 2, cần QD)
    ô «🔗 Rules-Model» «✅ Phù hợp / 🟡 Tạm ổn / ⚠️»    ⇒ «⏸ luật đã dừng»
    thẻ «📐 CÓ RULES» / «📐 RULES YẾU»                 ⇒ một thẻ xám «⏸ LUẬT ĐÃ DỪNG»
    tiêu đề «📐 Rules hôm nay — hỗ trợ quyết định:»    ⇒ «📐 Luật hôm nay — ⏸ đã dừng trong dự đoán (QD-091 14b), chỉ để tra cứu:»
    câu chốt «Rules ủng hộ mạnh — nên tin tưởng khuyến nghị» (HR ≥ 60) ⇒ «⏸ Luật đang TẮT trong mọi đường dự đoán … không dùng để đánh giá
                       khuyến nghị». (Khi luật BẬT câu cũ vẫn sai nền — luật «đạt» trúng 60,0% vs nền 60,4%, RL-092 — sửa định nghĩa = nhóm 2.)
    bảng «WR 14 ngày»  dấu ✅/🟡 cạnh tên model (= nhãn Rules-Model ALIGNED/MODERATE) ⇒ không gắn
  NHÓM 2 (cần mã QD, KHÔNG làm ở đây — nhom2_g3.py): «⭐ Điểm tổng hợp» / «Tin cậy» cộng 25% điểm luật (điểm luật > 100 nên vượt trần) · thẻ
    «✅ AN TOÀN» có vế «luật mạnh/TB». MB hôm 14/12: «Tin cậy: CAO» chỉ nhờ phần luật (bỏ ⇒ TB).
Phép thử (dữ liệu THẬT du_lieu_g3.json — route chạy trên bản chép máy chủ, mã cũ và mã vá): chạy NGUYÊN VĂN renderQualityPanel trong Node:
  K1 mã vá + dữ liệu KHÔNG có trường ⇒ HTML y hệt mã cũ (máy chủ cũ không đổi gì)
  K2 mã vá + che_do_luat 'soft' ⇒ y hệt mã cũ (chỉ đổi khi TẮT)
  K3 mã vá + che_do_luat 'off' ⇒ có «⏸», không còn «nên tin tưởng khuyến nghị» / «hỗ trợ quyết định» / «CÓ RULES» / «✅ Phù hợp» …, bảng WR không
     còn dấu Rules-Model; mã cũ cùng dữ liệu ⇒ còn các chuỗi + dấu đó (RM-15: phép chặn được)
  K4 dữ liệu mã vá = dữ liệu mã cũ + trường che_do_luat mỗi miền − đoạn «Có N rules hỗ trợ (…)» trong why_recommended; ngoài hai mốc giờ chạy
     (computed_at · data_health.last_updated) KHÔNG khác gì — máy chủ không đổi số nào; máy chủ cũ phải có đoạn đó (RM-15)
    python docs/phien_20261206/chi_thi_1412/fu496/de_xuat_g3.py   ⇒ in DE_XUAT_G3=AP_DUOC
"""
import copy
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CRLF, LF = chr(13) + chr(10), chr(10)
M, A = "web/backend/main.py", "web/frontend/app.js"

SUA = {
    M: [("""                "execution_window": "12W",
                "stability_window": "16W",
                "top_rules": []
            }""",
         """                "execution_window": "12W",
                "stability_window": "16W",
                # FU-496 G3: công tắc luật (QD-091 14b) — CÙNG nguồn combo_super PHASE 3c / 4 đọc (main.MINED_RULES_MODE). 'off' ⇒ luật không vào
                # đường dự đoán nào; /app hiện «⏸ đã dừng». Chỉ THÊM trường — không đổi số nào của khối này.
                "che_do_luat": MINED_RULES_MODE,
                "top_rules": []
            }"""),
        ("""                if rs.get("strength") in ("strong", "moderate"):
                    why_parts.append(f"Có {rs.get('today_rules',0)} rules hỗ trợ ({rs.get('strength')})")""",
         """                # FU-496 G3: luật TẮT (QD-091 14b) ⇒ không ghi «rules hỗ trợ» vào lý do khuyến nghị (câu này in thẳng ra /app)
                if rs.get("strength") in ("strong", "moderate") and MINED_RULES_MODE != 'off':
                    why_parts.append(f"Có {rs.get('today_rules',0)} rules hỗ trợ ({rs.get('strength')})")""")],
    A: [
        ("""        const primaryAlignColor = primaryLabel === 'ALIGNED' ? '#4CAF50' : primaryLabel === 'MODERATE' ? '#FFA726' : '#A8C8A8';""",
         """        const primaryAlignColor = primaryLabel === 'ALIGNED' ? '#4CAF50' : primaryLabel === 'MODERATE' ? '#FFA726' : '#A8C8A8';
        // FU-496 G3: luật đã dừng? ĐỌC công tắc máy chủ (rule_support.che_do_luat = main.MINED_RULES_MODE, QD-091 14b). Máy chủ cũ không có
        // trường ⇒ hiện y như trước (không suy trạng thái từ thiếu dữ liệu)
        const luatDung = rs.che_do_luat === 'off';"""),
        ("""                    <span style="color:${primaryAlignColor};font-weight:600;">
                        ${primaryLabel === 'ALIGNED' ? '✅ Phù hợp' : primaryLabel === 'MODERATE' ? '🟡 Tạm ổn' : '⚠️ Chưa rõ'}""",
         """                    <span style="color:${luatDung ? '#A8C8A8' : primaryAlignColor};font-weight:600;">
                        ${luatDung ? '⏸ luật đã dừng' : primaryLabel === 'ALIGNED' ? '✅ Phù hợp' : primaryLabel === 'MODERATE' ? '🟡 Tạm ổn' : '⚠️ Chưa rõ'}"""),
        ("""                <span style="color:${strengthColor[strength]};font-weight:600;">
                    ${rs.today_rules||0}/${rs.total_rules||0} ${strengthEmoji[strength]}""",
         """                <span style="color:${luatDung ? '#A8C8A8' : strengthColor[strength]};font-weight:600;">
                    ${luatDung ? '⏸ đã dừng · ' : ''}${rs.today_rules||0}/${rs.total_rules||0} ${luatDung ? '' : strengthEmoji[strength]}"""),
        ("""                <span style="color:#FFFFFF;font-weight:600;">${rs.avg_hit_rate||0}%</span>""",
         """                <span style="color:${luatDung ? '#A8C8A8' : '#FFFFFF'};font-weight:600;">${luatDung ? '⏸ ' : ''}${rs.avg_hit_rate||0}%</span>"""),
        ("""                'RULE_SUPPORTED': { text: '📐 CÓ RULES', color: '#22c55e', tip: 'Có rules hỗ trợ cho dự đoán hôm nay' },
            };
            html += '<div style="margin-bottom:6px;">';
            riskTags.forEach(t => {""",
         """                'RULE_SUPPORTED': { text: '📐 CÓ RULES', color: '#22c55e', tip: 'Có rules hỗ trợ cho dự đoán hôm nay' },
                'LUAT_DA_DUNG': { text: '⏸ LUẬT ĐÃ DỪNG', color: '#A8C8A8', tip: 'Luật không vào đường dự đoán nào (QD-091 14b)' },
            };
            html += '<div style="margin-bottom:6px;">';
            // FU-496 G3: luật đã dừng ⇒ hai thẻ đánh giá «có / yếu rules» gộp thành một thẻ xám «⏸ LUẬT ĐÃ DỪNG»
            const theLuat = ['RULE_SUPPORTED', 'LOW_RULE_SUPPORT'];
            const theHien = luatDung
                ? riskTags.filter(t => !theLuat.includes(t)).concat(riskTags.some(t => theLuat.includes(t)) ? ['LUAT_DA_DUNG'] : [])
                : riskTags;
            theHien.forEach(t => {"""),
        ("""                <span style="font-size:0.65rem;font-weight:700;color:#7C3AED;">📐 Rules hôm nay — hỗ trợ quyết định:</span>`;""",
         """                <span style="font-size:0.65rem;font-weight:700;color:${luatDung ? '#A8C8A8' : '#7C3AED'};">${luatDung
                    ? '📐 Luật hôm nay — ⏸ đã dừng trong dự đoán (QD-091 14b), chỉ để tra cứu:' : '📐 Rules hôm nay — hỗ trợ quyết định:'}</span>`;"""),
        ("""            const ruleDecision = avgHR >= 60 ? '📐 Rules ủng hộ mạnh — nên tin tưởng khuyến nghị'
                               : avgHR >= 40 ? '📐 Rules ủng hộ trung bình — nên kiểm tra thêm'
                               : '📐 Rules yếu — cần thận trọng, xem xét model khác';
            const ruleDecColor = avgHR >= 60 ? '#22c55e' : avgHR >= 40 ? '#f59e0b' : '#ef4444';""",
         """            // FU-496 G3: luật đã dừng (công tắc máy chủ) ⇒ không đưa lời khuyên tin / không tin khuyến nghị dựa trên luật
            const ruleDecision = luatDung ? '⏸ Luật đang TẮT trong mọi đường dự đoán (QD-091 14b) — số trên chỉ để tra cứu, không dùng để đánh giá khuyến nghị'
                               : avgHR >= 60 ? '📐 Rules ủng hộ mạnh — nên tin tưởng khuyến nghị'
                               : avgHR >= 40 ? '📐 Rules ủng hộ trung bình — nên kiểm tra thêm'
                               : '📐 Rules yếu — cần thận trọng, xem xét model khác';
            const ruleDecColor = luatDung ? '#A8C8A8' : avgHR >= 60 ? '#22c55e' : avgHR >= 40 ? '#f59e0b' : '#ef4444';"""),
        ("""                const alIcon = alLabel === 'ALIGNED' ? '✅' : alLabel === 'MODERATE' ? '🟡' : '';""",
         """                // FU-496 G3: dấu ✅/🟡 = nhãn «Rules-Model» (ALIGNED cần luật mạnh/TB) ⇒ luật đã dừng thì không gắn
                const alIcon = luatDung ? '' : alLabel === 'ALIGNED' ? '✅' : alLabel === 'MODERATE' ? '🟡' : '';"""),
    ],
}
# app.js:2297 có MỘT dấu cách cuối dòng sau «khuyến nghị'» — công cụ ghi tệp cắt dấu cách cuối dòng ⇒ dựng lại bằng chr(32), cả chuỗi cũ lẫn mới
_KN = "nên tin tưởng khuyến nghị'" + LF
SUA[A] = [(cu.replace(_KN, _KN[:-1] + chr(32) + LF), moi.replace(_KN, _KN[:-1] + chr(32) + LF)) for cu, moi in SUA[A]]
CU_KHUYEN = ["nên tin tưởng khuyến nghị", "Rules ủng hộ trung bình", "Rules yếu — cần thận trọng", "hỗ trợ quyết định", "📐 CÓ RULES", "📐 RULES YẾU",
             "✅ Phù hợp", "🟡 Tạm ổn"]


def doc(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8", newline="") as fh:
        return fh.read().replace(CRLF, LF)


def ban(rel):
    t = doc(rel)
    for cu, moi in SUA[rel]:
        assert t.count(cu) == 1, f"{rel}: chuỗi cũ khớp {t.count(cu)} lần — {cu[:70]!r}"
        t = t.replace(cu, moi)
    return t


def khoi_ham(src, dau):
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


def ma_ve(b):                              # b: 'cu' | 'moi' — renderQualityPanel + hàm phụ nó gọi, NGUYÊN VĂN
    t = doc(A) if b == "cu" else ban(A)
    return khoi_ham(t, "function getModelShortName(model)") + LF + khoi_ham(t, "function renderQualityPanel(data)")


NODE = r"""
const vm = require('vm');
const job = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = [];
for (const c of job) {
  const box = { innerHTML: '' };
  const ctx = { console, window: {}, __data: c.data, document: { getElementById: id => (id === 'qualityContent' ? box : null) } };
  try { vm.runInNewContext(c.ma + '\nrenderQualityPanel(__data);', ctx); out.push({ id: c.id, html: box.innerHTML }); }
  catch (e) { out.push({ id: c.id, loi: String(e && e.stack || e) }); }
}
process.stdout.write(JSON.stringify(out));
"""


def ve(ca):
    r = subprocess.run(["node", "-e", NODE], input=json.dumps(ca).encode("utf-8"), capture_output=True, timeout=120)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")[:600]
    kq = {x["id"]: x for x in json.loads(r.stdout.decode("utf-8"))}
    for k, x in kq.items():
        assert "loi" not in x, f"{k}: {x['loi'][:400]}"
    return {k: x["html"] for k, x in kq.items()}


def bo_truong(d):
    d = copy.deepcopy(d)
    for v in d.get("rule_support", {}).values():
        v.pop("che_do_luat", None)
    return d


def kiem():
    # tĩnh: áp được · python biên dịch được · node --check
    m = ban(M)
    compile(m, "main.py", "exec")
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8", newline=LF) as fh:
        fh.write(ban(A))
    r = subprocess.run(["node", "--check", fh.name], capture_output=True, text=True)
    os.remove(fh.name)
    assert r.returncode == 0, r.stderr[:300]
    print(f"  main.py: áp {len(SUA[M])}/{len(SUA[M])} chỗ · biên dịch được · app.js: áp {len(SUA[A])}/{len(SUA[A])} chỗ · node --check đạt")
    p = os.path.join(HERE, "du_lieu_g3.json")
    if not os.path.exists(p):
        print("  (chưa có du_lieu_g3.json — bỏ phép thử chạy hàm vẽ)")
        return
    with open(p, encoding="utf-8") as fh:
        D = json.load(fh)
    cu, moi = D["cu"]["data"], D["moi"]["data"]
    assert D["cu"]["mode"] == D["moi"]["mode"] == "off", (D["cu"]["mode"], D["moi"]["mode"])
    # K4: máy chủ vá chỉ đổi ĐÚNG hai thứ: thêm trường che_do_luat mỗi miền + bỏ đoạn «Có N rules hỗ trợ (…)» khỏi why_recommended
    for rg in ("MN", "MT", "MB"):
        assert moi["rule_support"][rg].get("che_do_luat") == "off", rg
        assert "che_do_luat" not in cu["rule_support"][rg], rg
    a, b = bo_truong(moi), copy.deepcopy(cu)
    for d in (a, b):                       # hai lượt chạy cách nhau vài giây ⇒ bỏ ĐÚNG hai mốc giờ chạy, không bỏ gì khác
        d.pop("computed_at", None)
        d.get("data_health", {}).pop("last_updated", None)
    so_bo = 0
    for v in b["recommended"].values():
        parts = v.get("why_recommended", "").split(" | ")
        giu = [x for x in parts if not re.match(r"^Có \d+ rules hỗ trợ \([a-z_]+\)$", x)]
        so_bo += len(parts) - len(giu)
        v["why_recommended"] = " | ".join(giu) if giu else "Chưa đủ dữ liệu"
    assert so_bo > 0, "K4: máy chủ cũ không có đoạn «rules hỗ trợ» nào — phép không chặn được gì (RM-15)"
    assert "rules hỗ trợ" not in json.dumps(moi["recommended"], ensure_ascii=False), "K4: máy chủ vá vẫn ghi «rules hỗ trợ»"
    assert a == b, "K4: dữ liệu mã vá khác dữ liệu mã cũ ngoài hai thay đổi đã khai"
    soft = copy.deepcopy(moi)
    for v in soft["rule_support"].values():
        v["che_do_luat"] = "soft"
    H = ve([{"id": "cu_cu", "ma": ma_ve("cu"), "data": cu}, {"id": "moi_cu", "ma": ma_ve("moi"), "data": cu},
            {"id": "cu_soft", "ma": ma_ve("cu"), "data": soft}, {"id": "moi_soft", "ma": ma_ve("moi"), "data": soft},
            {"id": "cu_moi", "ma": ma_ve("cu"), "data": moi}, {"id": "moi_moi", "ma": ma_ve("moi"), "data": moi}])
    assert H["moi_cu"] == H["cu_cu"], "K1: máy chủ cũ (không trường) mà mã vá vẽ khác"
    assert H["moi_soft"] == H["cu_soft"], "K2: luật BẬT mà mã vá vẽ khác"
    con = [s for s in CU_KHUYEN if s in H["moi_moi"]]
    assert not con, f"K3: mã vá + luật TẮT còn chữ cũ {con}"
    assert "⏸" in H["moi_moi"], "K3: không thấy nhãn ⏸"
    cu_con = [s for s in CU_KHUYEN if s in H["cu_moi"]]
    assert cu_con, "K3: mã cũ cùng dữ liệu cũng không có chữ nào — phép không chặn được gì (RM-15)"
    AL = 'min-width:12px;">'               # ô dấu Rules-Model cạnh tên model ở bảng WR
    dau_cu = sum(H["cu_moi"].count(AL + x) for x in ("✅", "🟡"))
    dau_moi = sum(H["moi_moi"].count(AL + x) for x in ("✅", "🟡"))
    assert dau_moi == 0, f"K3: bảng WR còn {dau_moi} dấu Rules-Model"
    assert dau_cu > 0, "K3: mã cũ không có dấu Rules-Model nào trong dữ liệu này — phép dấu không chặn được gì (RM-15)"
    print(f"  K1 máy chủ cũ ⇒ y hệt · K2 luật bật ⇒ y hệt · K3 luật tắt ⇒ «⏸» {H['moi_moi'].count('⏸')} chỗ, không còn chữ cũ"
          f" (mã cũ còn {len(cu_con)}/{len(CU_KHUYEN)}: {', '.join(cu_con)}) · dấu Rules-Model bảng WR {dau_cu} ⇒ 0"
          f" · K4 máy chủ chỉ thêm che_do_luat + bỏ {so_bo} đoạn «rules hỗ trợ» khỏi lý do khuyến nghị")
    return H


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    kiem()
    print("DE_XUAT_G3=AP_DUOC")
