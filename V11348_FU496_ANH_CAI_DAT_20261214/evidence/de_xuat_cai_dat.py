# -*- coding: utf-8 -*-
"""FU-496 · trang Cài đặt — BẢN SỬA ĐỀ XUẤT (CHƯA CÀI — chờ owner duyệt ảnh, QD-086 C4). Mỗi chỗ = (chuỗi cũ NGUYÊN VĂN, chuỗi mới), áp đúng một lần
trên bản đang phục vụ (đọc chuẩn LF). Hai phương án:
  A (nhóm 1 — chỉ chữ / bố cục / ngày, KHÔNG đổi số):
    a3   settings.html `.stat-value` chữ gradient trong suốt (#0D1F17→#1B4D35 trên nền thẻ #142E22→#1B4D35) ⇒ chữ màu thường (15 thẻ trên trang);
         cùng họ: ô «Luật» tô `var(--accent)` mà v2-polish-v3 đổi --accent thành màu NỀN ⇒ tím #a78bfa (+ dòng CSS giao diện sáng).
         7 chỗ chữ --accent còn lại ở tab khác (2266 · 2297 · 2328 · 2446 · 2672 · settings.js 1186 · 1375) = khung a3b, CHƯA trong tệp này
    v2-2 chú giải dưới 5 thẻ: nguồn · phạm vi · cộng dồn (bảng không lưu ngày bắt đầu) · cập nhật lần cuối · «trộn hai cách đếm — không phải tỉ lệ trúng»; bỏ tô màu
         xanh/đỏ theo ngưỡng 30/15 (màu gợi «tốt» cho một số không phải tỉ lệ trúng)
    ③    thẻ «Hot/Cold WR» đọc khoá `hot_cold` = «xác suất ML > 0,6» (khung ③ FU-523 phần 1) ⇒ nhãn «Xác suất ML cao»
    v2-1 thẻ «Manual Rules WR» đọc khoá `manual_rules` KHÔNG CÓ trong bảng (bảng chỉ có `manual_rule`, 5 dòng, đứng từ 20/02) ⇒ luôn «-» ⇒ thẻ đọc
         CÔNG TẮC từ lý giải combo hôm nay (`trang_thai_luat`): TẮT ⇒ «TẮT»; không đọc được ⇒ «không xác định» (v2-4)
    v2-6 «hôm nay» theo giờ VN (trước: `toISOString()` = UTC ⇒ 00:00–07:00 giờ VN hỏi lý giải NGÀY HÔM TRƯỚC và hiện như hôm nay)
    v2-9 không có lý giải ⇒ «—» + câu nói rõ (trước: hiện cứng 70% / 0% / 30% «Manual Rules» dù luật đã tắt) · nhãn ô thứ ba «Luật (combo)»
    G2   ô giờ: NHÃN «AI MN (04:15)» sai — lịch thật 05:15 (app_settings từ 31/07). value="04:15" / "04:00" trong HTML là chữ chết: settings.js
         đặt sẵn 05:15 / 05:00 ngay khi nạp (V11228 applyRuntimeDefaults) và chặn Lưu khi chưa đọc được máy chủ (V11221 G4) ⇒ KHÔNG ghi ngược được;
         đồng bộ value chỉ để HTML khỏi lệch mã (đọc lại 14/12 — câu «nạp hỏng thì ghi ngược 04:15» trong kế hoạch là sai)
  B (= A + v2-8, ĐỔI SỐ HIỂN THỊ ⇒ cần mã QD): 4 thẻ % ⇒ «—» + «chưa đủ cơ sở hiển thị» (số trộn hai cách đếm, V11285 §3.2)
    import: ban(rel, pa) → nội dung tệp sau khi áp phương án pa ('A' | 'B'); kiem() in số chỗ áp.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CRLF, LF = chr(13) + chr(10), chr(10)

CSS_CU = """      .stat-value {
        font-size: 1.5rem;
        font-weight: 800;
        background: var(--gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
      }"""
CSS_MOI = """      .stat-value {
        font-size: 1.5rem;
        font-weight: 800;
        /* FU-496 a3: trước là chữ gradient trong suốt #0D1F17→#1B4D35 trên nền thẻ cùng tông ⇒ chữ số gần như không đọc được */
        color: var(--text);
      }"""

LUOI_CU = """                <div class="stat-label">Hot/Cold WR</div>"""
LUOI_MOI = """                <div class="stat-label">Xác suất ML cao <small style="opacity:.7">(khoá hot_cold)</small></div>"""

THE5_CU = """                <div class="stat-label">Manual Rules WR</div>
              </div>
            </div>
"""
def the5_moi(an_so: bool) -> str:
    dau = ("4 thẻ đầu tạm không hiện số. Bảng <code>pattern_effectiveness</code> chỉ có lượt «đúng» / lượt «dùng»"
           if an_so else
           "Số trên 4 thẻ đầu = lượt «đúng» ÷ lượt «dùng» trong bảng <code>pattern_effectiveness</code>")
    return f"""                <div class="stat-label">Luật tay trong combo</div>
              </div>
            </div>
            <!-- FU-496 v2-2: chú giải — số trên thẻ không phải tỉ lệ trúng -->
            <div class="form-hint" id="eff-chu-giai" style="margin-top: 8px; line-height: 1.5">
              {dau}, cộng dồn mọi miền · mọi thứ từ khi bảng bắt đầu ghi (bảng không lưu ngày bắt đầu); cập nhật lần cuối
              <span id="eff-cap-nhat">—</span>. Bảng ghi TRỘN hai cách đếm (theo miền-ngày và theo từng số) ⇒ <b>không phải tỉ lệ trúng</b>,
              không so được giữa các thẻ, và không có nền ngẫu nhiên để so. Thẻ «Luật tay trong combo» đọc công tắc trong lý giải combo hôm nay
              (QD-091 câu 14b · QD-095).
            </div>
"""

GIO_MN_CU = """<label class="form-label" style="font-size: 0.75rem">🤖 AI MN (04:15)</label>
                <input type="time" id="ai_predict_mn_time" class="form-input" value="04:15" />"""
GIO_MN_MOI = """<label class="form-label" style="font-size: 0.75rem">🤖 AI MN (05:15)</label>
                <input type="time" id="ai_predict_mn_time" class="form-input" value="05:15" />"""
GIO_FREE_CU = """<input type="time" id="free_predict_time" class="form-input" value="04:00" />"""
GIO_FREE_MOI = """<input type="time" id="free_predict_time" class="form-input" value="05:00" />"""

MD_CU = [("                    70%\n                  </div>", "                    —\n                  </div>"),
         ("                    0%\n                  </div>", "                    —\n                  </div>"),
         # a3 (cùng họ): ô thứ ba tô `var(--accent)` — khối v2-polish-v3 đổi --accent thành MÀU NỀN #1c4d2e (sáng: #c9edd6) ⇒ chữ chìm ở cả hai
         # giao diện. Trả về tím theo tông nền ô (#a78bfa — tối; sáng có dòng CSS riêng). 7 chỗ chữ --accent khác ở tab khác: khung a3b.
         ("                      color: var(--accent);\n                    \"\n                    id=\"weight-manual-rules\"\n                  >\n"
          "                    30%\n                  </div>",
          "                      color: #a78bfa;\n                    \"\n                    id=\"weight-manual-rules\"\n                  >\n"
          "                    —\n                  </div>"),
         ("      [data-theme=\"light\"] .o-luat-tat #weight-manual-rules{color:#64748b !important;}\n",
          "      [data-theme=\"light\"] .o-luat-tat #weight-manual-rules{color:#64748b !important;}\n"
          "      /* FU-496 a3: chữ ô «Luật» khi BẬT / chưa có lý giải — giao diện sáng (tối dùng #a78bfa trong thẻ) */\n"
          "      [data-theme=\"light\"] #weight-manual-rules{color:#6d28d9 !important;}\n")]

JS_VONG_CU = """        Object.entries(factors).forEach(([key, elId]) => {
            const el = document.getElementById(elId);
            if (!el) return;
            if (aggMap[key] && aggMap[key].used > 0) {
                const wr = ((aggMap[key].correct / aggMap[key].used) * 100).toFixed(1);
                el.textContent = `${wr}%`;
                el.style.color = parseFloat(wr) >= 30 ? 'var(--success)' : parseFloat(wr) >= 15 ? 'var(--accent)' : 'var(--danger)';
            } else {
                el.textContent = '-';
            }
        });

        // Load real Source Weights from today's latest prediction reasoning
        await loadSourceWeightsFromDB();
"""


def js_vong_moi(an_so: bool) -> str:
    gia_tri = ("""                el.innerHTML = '—<div style="font-size:.62rem;font-weight:600;opacity:.75">chưa đủ cơ sở hiển thị</div>';"""
               if an_so else
               """                el.textContent = `${((aggMap[key].correct / aggMap[key].used) * 100).toFixed(1)}%`;""")
    return f"""        // FU-496 v2-2 · v2-1{' · v2-8' if an_so else ''}: 4 thẻ đầu đọc bảng (số trộn hai cách đếm{' ⇒ ẩn số' if an_so else ''}; bỏ tô màu theo ngưỡng 30/15);
        // thẻ thứ 5 KHÔNG đọc bảng (khoá `manual_rules` không có trong bảng) mà đọc công tắc luật trong lý giải combo — xem loadSourceWeightsFromDB.
        delete factors['manual_rules'];
        // «cập nhật lần cuối» = last_updated lớn nhất trong các khoá ĐANG HIỆN (bảng không có cột ngày bắt đầu ⇒ không ghi «từ ngày»)
        let capNhat = '';
        eff.forEach(e => {{
            const t = String(e.last_updated || '');
            if (factors[e.factor_type] && t > capNhat) capNhat = t;
        }});
        const elCn = document.getElementById('eff-cap-nhat');
        if (elCn) elCn.textContent = capNhat ? `${{capNhat.slice(8, 10)}}/${{capNhat.slice(5, 7)}}/${{capNhat.slice(0, 4)}} ${{capNhat.slice(11, 16)}}` : 'không đọc được';
        Object.entries(factors).forEach(([key, elId]) => {{
            const el = document.getElementById(elId);
            if (!el) return;
            el.style.color = 'var(--text)';
            if (aggMap[key] && aggMap[key].used > 0) {{
{gia_tri}
            }} else {{
                el.textContent = 'chưa có dữ liệu';
            }}
        }});

        // Load real Source Weights from today's latest prediction reasoning
        await loadSourceWeightsFromDB();
"""


VE_CU = """    if (v) v.textContent = tat ? 'TẮT' : txtPct;
    if (nhan) nhan.textContent = tat ? 'Luật' : 'Manual Rules';"""
VE_MOI = """    if (v) v.textContent = tat ? 'TẮT' : txtPct;
    if (nhan) nhan.textContent = tat ? 'Luật (combo)' : 'Manual Rules';"""

HAM5_CU = """async function loadSourceWeightsFromDB() {"""
HAM5_MOI = """// FU-496 v2-1 · v2-4: thẻ «Luật tay trong combo» hiện CÔNG TẮC đọc được từ lý giải combo hôm nay — TẮT / BẬT theo trường trang_thai_luat;
// không có lý giải hoặc lý giải không có trường ⇒ «không xác định» (không suy trạng thái từ thiếu dữ liệu).
function _veThe5(chu) {
    const the5 = document.getElementById('eff-manual-rules');
    if (the5) { the5.style.color = 'var(--text)'; the5.style.fontSize = chu.length > 4 ? '1.05rem' : ''; the5.textContent = chu; }
}

async function loadSourceWeightsFromDB() {"""

GOI5_CU = """                        _veOLuat(rj.trang_thai_luat && rj.trang_thai_luat.trang_thai === 'TAT', `${rW}%`);
                        foundWeights = true;"""
GOI5_MOI = """                        _veOLuat(rj.trang_thai_luat && rj.trang_thai_luat.trang_thai === 'TAT', `${rW}%`);
                        _veThe5(!rj.trang_thai_luat ? 'không xác định' : (rj.trang_thai_luat.trang_thai === 'TAT' ? 'TẮT' : 'BẬT'));
                        foundWeights = true;"""

NGAY_CU = """        // Get today's date
        const today = new Date().toISOString().split('T')[0];"""
NGAY_MOI = """        // FU-496 v2-6: «hôm nay» theo giờ VN (UTC+7) — trước dùng toISOString() = ngày UTC ⇒ 00:00–07:00 hỏi lý giải NGÀY HÔM TRƯỚC
        const today = new Date(Date.now() + 7 * 3600 * 1000).toISOString().split('T')[0];"""

DU_PHONG_CU = """        if (!foundWeights) {
            document.getElementById('weight-prompt').textContent = '70%';
            document.getElementById('weight-ai-learned').textContent = '0%';
            document.getElementById('weight-manual-rules').textContent = '30%';
        }"""
DU_PHONG_MOI = """        if (!foundWeights) {
            // FU-496 v2-9 · v2-4: không có lý giải ⇒ không hiện số giả 70/0/30; thẻ luật «không xác định» (không suy TẮT/BẬT từ thiếu dữ liệu)
            ['weight-prompt', 'weight-ai-learned', 'weight-manual-rules'].forEach(id => {
                const el = document.getElementById(id); if (el) el.textContent = '—';
            });
            const goiY = document.getElementById('weight-source-hint');
            if (goiY) goiY.textContent = `Chưa có lý giải combo-super ngày ${today} (lượt đầu: MN 05:15) — chưa có trọng số để hiện.`;
            const nhan = document.getElementById('weight-manual-rules-label');
            if (nhan) nhan.textContent = 'Luật (combo)';
            const oLuat = document.getElementById('weight-manual-rules-box');
            if (oLuat) oLuat.classList.remove('o-luat-tat');
            _veThe5('không xác định');
        }"""


def sua(pa: str) -> dict:
    html = [(CSS_CU, CSS_MOI), (LUOI_CU, LUOI_MOI), (THE5_CU, the5_moi(pa == "B")), (GIO_MN_CU, GIO_MN_MOI), (GIO_FREE_CU, GIO_FREE_MOI)] + MD_CU
    js = [(JS_VONG_CU, js_vong_moi(pa == "B")), (VE_CU, VE_MOI), (HAM5_CU, HAM5_MOI), (GOI5_CU, GOI5_MOI), (NGAY_CU, NGAY_MOI),
          (DU_PHONG_CU, DU_PHONG_MOI)]
    return {"web/frontend/settings.html": html, "web/frontend/settings.js": js}


def doc(rel: str) -> str:
    with open(os.path.join(REPO, rel), encoding="utf-8", newline="") as fh:
        return fh.read().replace(CRLF, LF)


def ban(rel: str, pa: str) -> str:
    t = doc(rel)
    for cu, moi in sua(pa)[rel]:
        assert t.count(cu) == 1, f"{rel}: chuỗi cũ khớp {t.count(cu)} lần — {cu[:70]!r}"
        t = t.replace(cu, moi)
    return t


K3_JS = ["function _veOLuat(tat, txtPct) {", "_veOLuat(rj.trang_thai_luat && rj.trang_thai_luat.trang_thai === 'TAT', `${rW}%`);",
         "if (reasoning.trang_thai_luat && reasoning.trang_thai_luat.trang_thai === 'TAT') {",
         "Luật:         TẮT (QD-091 14b · QD-095 — không cộng điểm)", "o.classList.toggle('o-luat-tat', !!tat);"]
K3_HT = ['id="weight-manual-rules-box"', 'id="weight-manual-rules-label"', 'id="weight-source-hint"',
         ".o-luat-tat{background:#1e293b !important;border:1px solid #475569;}"]


def kiem() -> None:
    import subprocess
    import tempfile
    for pa in ("A", "B"):
        for rel, ds in sua(pa).items():
            t = ban(rel, pa)
            mau = K3_JS if rel.endswith(".js") else K3_HT
            hong = [m for m in mau if t.count(m) != 1]
            assert not hong, f"{pa} {rel}: chuỗi cổng QD-096 K3 không còn đúng 1 lần — {hong}"
            if rel.endswith(".js"):
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8", newline=LF) as fh:
                    fh.write(t)
                r = subprocess.run(["node", "--check", fh.name], capture_output=True, text=True)
                os.remove(fh.name)
                assert r.returncode == 0, f"{pa} {rel}: node --check lỗi — {r.stderr[:300]}"
            print(f"  phương án {pa} · {rel}: áp {len(ds)}/{len(ds)} chỗ · chuỗi cổng K3 còn đủ"
                  + (" · node --check đạt" if rel.endswith(".js") else ""))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    kiem()
    print("DE_XUAT_CAI_DAT=AP_DUOC")
