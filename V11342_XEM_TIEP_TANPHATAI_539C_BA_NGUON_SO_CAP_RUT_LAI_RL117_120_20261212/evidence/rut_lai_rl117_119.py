# -*- coding: utf-8 -*-
"""RL-117 · RL-118 · RL-119 (PRJ-RETRACTION-001) — ba chỗ em nói quá ở V11336 / V11339 / V11340 / V11341, phát hiện khi soát lại bài TanPhatAI 12/12.

  RL-117  «chặn sai ở gốc bằng 539c (+ 539b)» — 539c chỉ soát ngày trang xskt; bộ cào đua BA nguồn (minhngoc · xskt · xosodaiphat);
          xosodaiphat không soát ngày (ghi DB đầu tiên 5/21 miền-ngày 05 → 11/12), minhngoc giữ bảng không đọc được ngày; 539b chỉ cảnh báo sau khi ghi.
  RL-118  V11340 «chấm bằng tiền thật» · «khai 8 cách TRƯỚC» · «không cách nào / không có cách nào hơn may rủi» — tiền GIẢ ĐỊNH theo thước G6; viết
          trước lượt chạy nhưng sau khi đã xem dữ liệu; so cặp cùng tập ngày ⇒ CHƯA PHÂN BIỆT ĐƯỢC (1/21 |z| > 1,96 · 0/21 qua Bonferroni).
  RL-119  V11339 / V11341 «CHOT_1_SO bị tính ×1,0 thay vì ×1,5» · «lời chốt mạnh nhất» — hợp đồng prompt dùng «chốt 1 số» cho cả bậc YẾU;
          claude dùng nhãn này ở strength 3,4–6,4; tính ×1,5 đổi bạch thủ 0 ngày (R7).

  --ghi-so · --thu-chan · (khô) · --ghi     python docs/phien_20261206/chi_thi_1212/rut_lai_rl117_119.py [--ghi-so | --thu-chan | --ghi]
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PUB = os.path.abspath(os.path.join(REPO, "..", "Lottery_AI_Notion_Reports"))
BACKEND = os.path.join(REPO, "web", "backend")
sys.path.insert(0, BACKEND)
from _v11217_rut_lai import _doc, _ghi, chen_tep  # noqa: E402

V = "V11342"
NGAY = "2026-12-12"
R336 = "V11336_PROMPT_MT_MN_D_NGUON_KIP_LUOT_FU541_DO_XONG_FU292_DONG_20261210"
R339 = "V11339_VI_SAO_FINAL_BO_SO_AI_CACH_TINH_TOTAL_133_NGAY_20261212"
R340 = "V11340_COMBO_SUPER_NHIP_XEP_HANG_8_CACH_TOTAL_133_NGAY_20261212"
R341 = "V11341_TONG_HOP_VIEC_TU_LAM_GON_SACH_21_CAU_CHO_ANH_CHOT_20261212"
BC = "docs/phien_20261206/bao_cao"

# ── tiền đề: đọc lại số từ tệp kết quả, đổi thì dừng (RM-11) ──
_T = _doc(os.path.join(HERE, "fu539c2", "va_539c2_thu_out.txt"))
assert "THU_539C2=DAT · 32/32 ca" in _T, "thử 539c v2 đổi — đọc lại trước khi rút"
_S = _doc(os.path.join(HERE, "fu539c2", "soat_nguon_cao_may_chu_out.txt"))
assert "nguồn thắng LƯỢT ĐẦU (lượt ghi DB): {'xsdp': 5, 'xskt': 13, 'minhngoc': 3}" in _S
_P = _doc(os.path.join(HERE, "so_cap_cach_total_1212_out.txt"))
assert "TẬP CHUNG 106 ngày" in _P and "TẬP CHUNG 117 ngày" in _P and "TẬP CHUNG 118 ngày" in _P
assert "|z| > 1,96 (chưa hiệu chỉnh): 1 [('MT', 'R1', 2.09)] · |z| > 3,04 (Bonferroni 21 phép): 0." in _P
assert "KTC95 [+0.009; +0.197] · z cặp +2.09" in _P
assert len(re.findall(r"R7 FINAL sửa nhãn CHOT_1_SO .*khác R0 0 ngày", _P)) == 3
_N = _doc(os.path.join(HERE, "nhan_claude_strength_1212_out.txt"))
assert "claude «CHOT_1_SO»: 18 câu trả lời · strength < 4 (bậc TÍN HIỆU YẾU của hợp đồng): 4" in _N
assert "[3.4, 3.5, 3.8, 3.9, 4.1, 4.1, 4.1, 4.1, 4.1, 4.2, 4.2, 4.2, 4.4, 6.0, 6.0, 6.0, 6.1, 6.4]" in _N
_GA = _doc(os.path.join(BACKEND, "gpt_analyzer.py")).split("\n")
assert _GA[396].startswith("- Strength < 4: TÍN HIỆU YẾU — vẫn phải chốt 1 số")
assert _GA[766].startswith("→ CHỐT 1 SỐ: 12 (chính) — rủi ro: tín hiệu yếu")
assert _GA[594].startswith("- Nếu evidence mạnh chỉ cho 1 số → confidence = CAO")

DAU_HIEU = {
    "RL-117": ["chặn sai ở gốc", "chặn giá trị sai ngay ở gốc", "Chặn ở gốc (539c"],
    "RL-118": ["chấm bằng **tiền thật**", "không có cách nào hơn may rủi", "tiền thật 133 ngày", "Đo 8 cách, không cách nào"],
    "RL-119": ["thay vì ×1,5", "lời chốt mạnh nhất"],
}


def notes(rieng: bool) -> dict:
    def so(rl):
        return f"`docs/SO_RUT_LAI.json` {rl}" if rieng else f"sổ rút lại (kho riêng) {rl}"
    bc = f"REPORT_{V} mục 3"
    e = "`chi_thi_1212/" if rieng else "`"
    va = f"{e}fu539c2/va_539c2_thu_out.txt`" if rieng else "`va_539c2_thu_out.txt`"
    sc = f"{e}so_cap_cach_total_1212_out.txt`"
    nh = f"{e}nhan_claude_strength_1212_out.txt`"
    return {
        "117A": (f"> ⚠ **ĐÍNH CHÍNH RL-117 — câu «chặn giá trị sai ngay ở gốc bằng 539c (+ 539b)» ở mục này nói quá ({V}, 12/12/2026):** bộ cào "
                 "chạy song song BA nguồn (minhngoc · xskt · xosodaiphat), nguồn trả kết quả trước thì thắng. 539c chỉ soát ngày trang xskt. Nguồn "
                 "xosodaiphat KHÔNG soát ngày và là nguồn ghi DB đầu tiên ở 5/21 miền-ngày 05 → 11/12 (nhật ký máy chủ, chỉ đọc); minhngoc giữ bảng "
                 "không đọc được ô ngày (thử: trang bỏ ô ngày ⇒ bản đang chạy trộn 22 đài của 7 ngày dưới nhãn 11/12). 539b đối soát D-1 chỉ cảnh "
                 "báo SAU khi đã ghi, không chặn. ⇒ 539c + 539b chặn MỘT trong ba đường, chưa phải «ở gốc». Bản 539c v2 (đủ ba nguồn + bỏ nguồn "
                 f"không đọc được ngày) đã dựng, thử 32/32, CHƯA CÀI. Chưa quyết định nào của anh dựa trên câu này (FU-539 · FU-541 chờ anh). "
                 f"Chi tiết: {va} · {bc} · {so('RL-117')}."),
        "117B": (f"> ⚠ **ĐÍNH CHÍNH RL-117 — «Chặn ở gốc (539c soát ngày trang xskt · 539b đối soát D-1)» ở mục này nói quá ({V}, 12/12/2026):** "
                 "539c chỉ phủ nguồn xskt; nguồn xosodaiphat (không soát ngày, ghi DB đầu tiên 5/21 miền-ngày 05 → 11/12) và minhngoc (giữ bảng "
                 "không có ô ngày) vẫn hở; 539b chỉ cảnh báo sau khi ghi. Lý do khuyến nghị (a) của FU-541 vì thế yếu hơn đã viết — (a) vẫn là "
                 f"trạng thái đang chạy, không đổi số. Bản v2 ba nguồn: thử 32/32, chưa cài. Chi tiết: {bc} · {so('RL-117')}."),
        "117C": (f"> ⚠ **ĐÍNH CHÍNH RL-117 ({V}, 12/12/2026):** «chặn sai ở gốc bằng FU-539c / 539b» nói quá — 539c chỉ phủ một trong ba nguồn "
                 f"cào, 539b chỉ cảnh báo sau khi ghi. Xem ghi chú RL-117 ở mục 1 · {so('RL-117')}."),
        "118A": (f"> ⚠ **ĐÍNH CHÍNH RL-118 — ba chỗ ở mục 1 nói quá ({V}, 12/12/2026):** (i) «chấm bằng tiền thật» sai chữ — tiền ở đây là tiền "
                 "GIẢ ĐỊNH theo thước G6 bạch thủ trên phiếu đã lưu, không phải tiền đã chơi. (ii) «khai 8 cách TRƯỚC khi chạy»: danh sách viết "
                 "trong đầu tệp trước lượt chạy nhưng SAU khi đã xem dữ liệu nhiều phiên (V11330 → V11339) ⇒ KHÔNG phải đăng ký trước theo "
                 "PRJ-EXPERIMENT-GATE. (iii) «Đo 8 cách, không cách nào» và «không có cách nào hơn may rủi» kết luận quá dữ liệu: 8 cách được chấm "
                 "trên số ngày khác nhau (R6 · R7 trượt bước 0 ở 19 miền-ngày). So cặp với FINAL trên CÙNG tập ngày (MN 106 · MT 117 · MB 118): "
                 "1/21 phép có |z| > 1,96 (MT R1 10 phiếu ngang nhau +58,8tr, z +2,09, KTC95 [+0,009; +0,197] nháy/ngày), 0/21 qua ngưỡng "
                 "Bonferroni |z| > 3,04; khoảng tin cậy rộng (cỡ ±0,1 nháy/ngày ≈ ±0,49tr/ngày). Đúng chữ là «CHƯA PHÂN BIỆT ĐƯỢC với FINAL» "
                 "(RM-04), không phải «không có cách nào hơn». Không quyết định nào của anh dựa trên câu này (V11341 câu 8 đề xuất giữ QD-087 — "
                 f"giữ nguyên, nhưng căn cứ đúng chữ là «chưa phân biệt được»). Chi tiết: {sc} · {bc} · {so('RL-118')}."),
        "118B": (f"> ⚠ **ĐÍNH CHÍNH RL-118 ({V}, 12/12/2026):** dòng dưới ghi «(khai trước, tiền thật 133 ngày)» — đúng là: 8 cách viết trước "
                 "lượt chạy nhưng sau khi đã xem dữ liệu (không phải đăng ký trước); tiền GIẢ ĐỊNH theo thước G6, không phải tiền đã chơi; so cặp "
                 "cùng tập ngày: chưa phân biệt được với FINAL (1/21 |z| > 1,96 · 0/21 qua Bonferroni). Xem ghi chú RL-118 ở mục 1."),
        "119A": (f"> ⚠ **ĐÍNH CHÍNH RL-119 — tiêu đề ghi «CHOT_1_SO … bị tính ×1,0 thay vì ×1,5» ({V}, 12/12/2026):** dữ kiện «CHOT_1_SO tính ×1,0, "
                 "CHOT_HA ×1,5» ĐÚNG; phần «thay vì ×1,5» (ngụ ý đúng ra phải ×1,5) KHÔNG có căn cứ. Trong prompt, «chốt 1 số» dùng cho cả hai "
                 "nghĩa: bằng chứng mạnh chỉ cho 1 số (`gpt_analyzer.py:595`, nói về confidence) và bậc YẾU strength < 4 (`:397` «TÍN HIỆU YẾU — "
                 "vẫn phải chốt 1 số», ví dụ strength 3/10 ghi «→ CHỐT 1 SỐ: 12» `:767`); trường `decision` không có danh sách giá trị cho phép. "
                 "Dữ liệu 01/11 → 11/12: 18 câu CHOT_1_SO của claude có strength 3,4–6,4 (14/18 ở bậc 4–6,9, 4/18 dưới 4, không câu nào ≥ 7); "
                 "34/82 câu trả lời của claude dùng nhãn ngoài bộ mã FINAL nhận; tính CHOT_1_SO ×1,5 (R7) không đổi bạch thủ ngày nào. Việc thật "
                 "là hợp đồng nhãn thiếu danh sách giá trị — đổi thì đổi số ⇒ anh quyết (QD) + quét PRJ-PROMPT-COHERENCE. Chưa quyết định nào "
                 f"của anh dựa trên câu này (FU-531 chờ). Chi tiết: {nh} · {sc} · {so('RL-119')}."),
        "119B": (f"> ⚠ **ĐÍNH CHÍNH RL-119 — đề xuất (1) ở trên KHÔNG đứng ({V}, 12/12/2026):** «lời chốt mạnh nhất» sai — «chốt 1 số» trong "
                 "prompt dùng cho cả bậc tín hiệu YẾU (< 4, ví dụ strength 3/10), còn câu «evidence mạnh chỉ cho 1 số» (`gpt_analyzer.py:595`) nói "
                 "về confidence, không định nghĩa nhãn CHOT_1_SO. claude dùng CHOT_1_SO ở strength 3,4–6,4; tính nó ×1,5 đổi bạch thủ 0 ngày (R7). "
                 "Thay đề xuất: anh chọn cách chốt hợp đồng nhãn — (i) liệt kê nhãn cho phép trong prompt · (ii) suy bậc từ strength, bỏ nhãn chữ · "
                 f"(iii) bỏ qua nhãn — cả ba đổi số ⇒ QD. Chi tiết: {bc} · {so('RL-119')}."),
    }


K, KC = notes(True), notes(False)
HANG = {  # dòng chèn THẲNG vào bảng 5 cột của V11341 §9 — ghi chú khối «>» chèn giữa bảng sẽ cắt bảng, đặt trước bảng thì cách câu sai > 6 dòng
    "117T": (f"| 4′ | ⚠ **ĐÍNH CHÍNH RL-117** ({V}) | «chặn sai ở gốc bằng câu 1» nói quá: 539c chỉ phủ nguồn xskt; xosodaiphat (không soát ngày, "
             "ghi DB đầu tiên 5/21 miền-ngày 05 → 11/12) và minhngoc (giữ bảng không có ô ngày) vẫn hở; 539b chỉ cảnh báo sau khi ghi | (a) giữ "
             f"như đang chạy trong lúc kiểm (không đổi số); câu 1 nay là 539c v2 đủ ba nguồn — REPORT_{V} | — |"),
    "119T": (f"| 7′ | ⚠ **ĐÍNH CHÍNH RL-119** ({V}) | «thay vì ×1,5» và đề xuất «tính như CHỐT» không có căn cứ: CHOT_1_SO không có trong hợp đồng "
             "prompt; «chốt 1 số» dùng cả cho bậc YẾU < 4; claude dùng nhãn này ở strength 3,4–6,4; tính ×1,5 đổi bạch thủ 0 ngày (R7) | rút đề "
             f"xuất «tính như CHỐT»; thay: anh chọn cách chốt hợp đồng nhãn (liệt kê nhãn · suy từ strength · bỏ nhãn) — đổi số ⇒ QD — REPORT_{V} | — |"),
}

NEO = {
    "V11336": [("", "Khuyến nghị: **(a)**, và chặn giá trị sai ngay ở gốc bằng 539c (+ 539b).", "khoi", "117A"),
               ("", "Chặn ở gốc (539c soát ngày trang xskt · 539b đối soát D-1) có lợi cho cả ba miền", "khoi", "117B"),
               ("", "**«FU-541 (a) giữ»** — em khuyến nghị; chặn sai ở gốc bằng FU-539c / 539b.", "dong", "117C")],
    "V11339": [("", "# V11339 — Rạng sáng 12/12: owner «Sao các model AI", "dong", "119A"),
               ("", "**(1) nhãn «CHOT_1_SO» tính như «CHỐT»** (×1,5)", "khoi", "119B")],
    "V11340": [("", "chấm bằng **tiền thật** (thước G6 bạch thủ) 01/08 → 11/12", "khoi", "118A"),
               ("", "TanPhatAI cần làm: ghi V11340 — combo-super", "truoc_bang", "118B")],
}
NEO_HANG = {"V11341": [("| 4 | FU-541 | phép cộng đuôi ĐB MT cùng ngày vào LSTM MB |", "117T"),
                       ("| 7 | FU-531 (mới, V11339) | nhãn «CHOT_1_SO» của claude", "119T")]}
THU_MUC = {"V11336": R336, "V11339": R339, "V11340": R340, "V11341": R341}


def rieng(v):
    return f"{BC}/REPORT_{v}.md"


def cong_khai(v):
    return f"{THU_MUC[v]}/REPORT_{v}.md"


def chen_hang(tep, muc, ghi, goc_dir, thu_cong=False) -> int:
    """Chèn một hàng ghi chú NGAY DƯỚI hàng bảng chứa neo (cùng số cột, không dòng trống ⇒ bảng không vỡ). Chỉ thêm dòng, không sửa dòng cũ."""
    p = os.path.join(goc_dir, tep)
    goc = _doc(p)
    eol = "\r\n" if "\r\n" in goc else "\n"
    dong = goc.split(eol)
    chen = []
    for neo, khoa in muc:
        hang = HANG[khoa]
        hit = [i for i, l in enumerate(dong) if neo in l and l.lstrip().startswith("|")]
        assert len(hit) == 1, f"{tep}: neo bảng «{neo[:50]}» gặp {len(hit)} hàng (phải đúng 1)"
        i = hit[0]
        if any(hang[:70] in l for l in dong[i:i + 4]):
            print(f"  · {tep}:{i + 1} đã có hàng {khoa} — bỏ qua")
            continue
        assert dong[i + 1].lstrip().startswith("|"), f"{tep}:{i + 1} hàng neo không nằm giữa bảng"
        assert hang.count("|") == dong[i].count("|"), f"{khoa}: số cột lệch ({hang.count('|')} vs {dong[i].count('|')})"
        chen.append((i + 1, hang))
        print(f"  + {tep}:{i + 1} [hàng bảng] {khoa} ⇒ chèn ở dòng {i + 2}")
    if not chen:
        return 0
    moi = list(dong)
    for k, h in sorted(chen, key=lambda x: -x[0]):
        moi[k:k] = [h]
    text = eol.join(moi)
    assert len(moi) == len(dong) + len(chen) and len(text) > len(goc)
    it = iter(moi)
    assert all(any(x == y for y in it) for x in dong), f"{tep}: mất dòng cũ"
    if thu_cong:
        with tempfile.TemporaryDirectory() as td:
            q = os.path.join(td, os.path.basename(tep))
            with open(q, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            r = subprocess.run([sys.executable, os.path.join(BACKEND, "_v11085_cong_rut_lai.py"), "--tep", q], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
            tom = [l for l in r.stdout.splitlines() if l.strip()][-3:]
            print(f"    cổng _v11085 trên bản đã chèn: thoát {r.returncode} · " + " | ".join(t.strip()[:160] for t in tom))
            if r.returncode != 0:
                raise SystemExit(f"{tep}: cổng rút lại chặn bản đã chèn\n{r.stdout[-1500:]}")
    if ghi:
        _ghi(p, text)
        assert _doc(p) == text
    return len(chen)


def them_rl(ghi: bool) -> int:
    p = os.path.join(REPO, "docs", "SO_RUT_LAI.json")
    goc = _doc(p)
    d = json.loads(goc)
    assert json.dumps(d, ensure_ascii=False, indent=1) == goc.rstrip("\n")
    co = {x["id"] for x in d["muc"]}
    if {"RL-117", "RL-118", "RL-119"} <= co:
        print("  · SO_RUT_LAI đã có RL-117..119 — bỏ qua")
        return 0
    assert d["muc"][-1]["id"] == "RL-116", "mục cuối sổ không phải RL-116 — kiểm số trước khi thêm"
    tk = [t.lower() for t in d["_tu_khoa_rut_lai"]]
    for rl, ds in DAU_HIEU.items():
        assert not [x for x in ds if any(t in x.lower() for t in tk)], f"{rl}: dấu hiệu tự chứa từ khoá rút lại (tự tha)"
    pub = "kho riêng `docs/phien_20261206/bao_cao/` + công khai"
    d["muc"].append({
        "id": "RL-117", "ngay_rut": NGAY,
        "cho_goc": f"REPORT_V11336.md §1 (dòng «FU-541 đã đo xong…») · §4 (FU-541 khuyến nghị (a)) · §9 (FU-541) — V11336, 10/12/2026; REPORT_V11341.md "
                   f"§9 bảng câu 4 — V11341, 12/12/2026 ({pub} `{R336}/` · `{R341}/`).",
        "nguyen_van_cau_sai": "V11336 §1: «Khuyến nghị: **(a)**, và chặn giá trị sai ngay ở gốc bằng 539c (+ 539b).» · §4: «Chặn ở gốc (539c soát ngày trang "
                              "xskt · 539b đối soát D-1) có lợi cho cả ba miền và mọi model, không riêng LSTM MB.» · §9: «— em khuyến nghị; chặn sai ở gốc bằng "
                              "FU-539c / 539b.» · V11341 §9 câu 4: «**(a) giữ** — đúng bộ nguồn; chặn sai ở gốc bằng câu 1»",
        "dieu_dung": "scrape_region chạy song song ba nguồn minhngoc · xskt · xosodaiphat, nguồn trả trước thắng. 539c (bản 1, chưa cài) chỉ soát ngày trang xskt. "
                     "xosodaiphat không soát ngày ở cả hai hàm phân tích (MN/MT · MB) và là nguồn ghi DB đầu tiên ở 5/21 miền-ngày 05 → 11/12 (05/12 MN·MT·MB, "
                     "09/12 MB, 11/12 MT); minhngoc soát ô `td.ngay` nhưng GIỮ bảng không có ô ngày (thử B4: trang MN bỏ ô ngày ⇒ bản đang chạy trộn 22 đài của "
                     "7 ngày dưới nhãn 11/12). 539b (đối soát D-1) chỉ cảnh báo sau khi đã ghi. ⇒ 539c + 539b chặn một trong ba đường. Bản 539c v2 "
                     "(`fu539c2/va_539c2.py`, chưa cài): soát ngày đủ ba nguồn, bỏ nguồn sai ngày HOẶC không đọc được ngày; không nguồn nào qua ⇒ trả rỗng + "
                     "vòng thử lại 30 lượt (~27,5 phút) rồi [NO_RESULT_AFTER_RETRY], không ghi lottery_results. Còn phải kiểm: trang xosodaiphat CÙNG NGÀY có "
                     "tiêu đề mang ngày không (chụp tối 12/12) — nếu không, v2 sẽ luôn bỏ nguồn đó.",
        "phep_do_tai_lap": "docs/phien_20261206/chi_thi_1212/fu539c2/va_539c2.py --thu ⇒ va_539c2_thu_out.txt (THU_539C2=DAT 32/32, bản chép tạm scraper.py sha "
                           "dd6b3c448b420d32 = máy chủ) · fu539c2/soat_nguon_cao_may_chu.py ⇒ soat_nguon_cao_may_chu_out.txt (máy chủ chỉ đọc: sha khớp, nguồn "
                           "thắng lượt đầu xsdp 5 · xskt 13 · minhngoc 3) · fu539c2/chup_trang_cung_ngay.py (trang cùng ngày 12/12).",
        "quyet_dinh_da_dua_tren_so_sai": "Chưa có quyết định của owner (FU-539 · FU-541 chờ). Câu này là một phần lý do em khuyến nghị FU-541 (a) (V11336 §4 · §9; "
                                         "V11341 câu 4) và đề xuất câu 1 = 539c bản 1 — đề xuất câu 1 đổi thành 539c v2.",
        "dau_hieu": DAU_HIEU["RL-117"],
        "bao_cao": f"REPORT {V}"})
    d["muc"].append({
        "id": "RL-118", "ngay_rut": NGAY,
        "cho_goc": f"REPORT_V11340.md §1 (mục «Còn cách tính total nào…») + dòng «TanPhatAI cần làm:» — V11340, 12/12/2026 ({pub} `{R340}/`).",
        "nguyen_van_cau_sai": "«Còn cách tính total nào làm FINAL trúng hơn? — Đo 8 cách, không cách nào:» · «khai 8 cách TRƯỚC khi chạy: …» · «chấm bằng **tiền "
                              "thật** (thước G6 bạch thủ) 01/08 → 11/12, so dải chọn ngẫu nhiên: **0/21 phép so có |z| > 2** (không có cách nào hơn may rủi; …» · "
                              "dòng TanPhatAI: «So 8 cách tính total (khai trước, tiền thật 133 ngày): 0/21 ngoài dải ngẫu nhiên»",
        "dieu_dung": "(i) Tiền là tiền GIẢ ĐỊNH theo thước G6 bạch thủ trên phiếu đã lưu (cược 50 điểm × số đài × giá · trả 98.000/nháy), không phải tiền đã chơi. "
                     "(ii) Danh sách 8 cách viết trong đầu tệp lúc 01:25 trước lượt chạy, nhưng sau khi đã xem dữ liệu nhiều phiên (V11330 → V11339) ⇒ không phải "
                     "đăng ký trước (PRJ-EXPERIMENT-GATE). (iii) 8 cách chấm trên số ngày khác nhau (R4 · R5 · R6 · R7 thiếu ngày; R6 · R7 trượt bước 0 ở 19 "
                     "miền-ngày, công bố đủ danh sách). So cặp với R0 trên CÙNG tập ngày (MN 106 · MT 117 · MB 118, 11/08 → 11/12): 1/21 phép |z| > 1,96 "
                     "(MT R1 +58,8tr, +12 nháy, z +2,09, KTC95 [+0,009; +0,197] nháy/ngày), 0/21 qua Bonferroni |z| > 3,04; khoảng tin cậy cỡ ±0,1 "
                     "nháy/ngày ≈ ±0,49tr/ngày ⇒ «chưa phân biệt được với FINAL» (RM-04), không phải «không có cách nào hơn». Nền 1−0,99^n và m/100 lệch "
                     "dưới 0,4 điểm (MN 43,26% · 42,94%; MT 35,30% · 35,35%; MB 23,77% · 23,79%) ⇒ không đổi kết luận.",
        "phep_do_tai_lap": "docs/phien_20261206/chi_thi_1212/so_cap_cach_total_1212.py ⇒ so_cap_cach_total_1212_out.txt (phần A đọc chuỗi đã lưu "
                           "so_cach_total_1212_out.json; phần B máy chủ chỉ đọc) · chi_thi_1212/nen_hai_cach_1212.py ⇒ nen_hai_cach_1212_out.txt.",
        "quyet_dinh_da_dua_tren_so_sai": "Không có quyết định của owner. V11341 câu 8 đề xuất «giữ như QD-087» viện dẫn phép đo này — đề xuất giữ nguyên (không đổi "
                                         "số) nhưng căn cứ đúng chữ là «chưa phân biệt được».",
        "dau_hieu": DAU_HIEU["RL-118"],
        "bao_cao": f"REPORT {V}"})
    d["muc"].append({
        "id": "RL-119", "ngay_rut": NGAY,
        "cho_goc": f"REPORT_V11339.md tiêu đề + §4 đề xuất (1) — V11339, 12/12/2026; REPORT_V11341.md §9 bảng câu 7 — V11341, 12/12/2026 ({pub} "
                   f"`{R339}/` · `{R341}/`).",
        "nguyen_van_cau_sai": "V11339 tiêu đề: «nhãn «CHOT_1_SO» của claude bị tính ×1,0 thay vì ×1,5» · §4: «**(1) nhãn «CHOT_1_SO» tính như «CHỐT»** (×1,5): "
                              "prompt bảo model «evidence mạnh chỉ cho 1 số» thì chốt 1 số — mà mã lại tính lời chốt mạnh nhất NHẸ hơn «chốt hạ».» · V11341 câu 7: "
                              "«nhãn «CHOT_1_SO» của claude (18/33 câu trả lời) bị tính ×1,0 thay vì ×1,5 | **tính như CHỐT** (đi cùng A1)»",
        "dieu_dung": "Dữ kiện «CHOT_1_SO tính ×1,0, CHOT_HA ×1,5» đúng; suy luận «phải ×1,5» không có căn cứ. Prompt (gpt_analyzer.py) dùng «chốt 1 số» cho hai "
                     "nghĩa: bằng chứng mạnh chỉ cho 1 số (:595, nói về confidence) và bậc YẾU strength < 4 (:397 «TÍN HIỆU YẾU — vẫn phải chốt 1 số»; ví dụ "
                     "strength 3/10 :767 «→ CHỐT 1 SỐ: 12»); trường decision chỉ có một giá trị mẫu «CHOT_HA», không có danh sách giá trị cho phép. "
                     "Dữ liệu 01/11 → 11/12: claude 18 câu CHOT_1_SO, strength 3,4–6,4 (14 ở bậc 4–6,9 · 4 dưới 4 · 0 ≥ 7); 34/82 câu trả lời của claude "
                     "dùng nhãn ngoài bộ FINAL nhận (CHOT_1_SO 18 · DE_XUAT 14 · DU_DOAN 2). R7 (CHOT_1_SO ×1,5) không đổi bạch thủ ngày nào (MN 116 · "
                     "MT 133 · MB 131 ngày tính được). Việc thật: hợp đồng nhãn thiếu danh sách giá trị — owner chọn (i) liệt kê nhãn trong prompt · "
                     "(ii) suy bậc từ strength · (iii) bỏ qua nhãn; cả ba đổi số ⇒ QD + PRJ-PROMPT-COHERENCE.",
        "phep_do_tai_lap": "docs/phien_20261206/chi_thi_1212/nhan_claude_strength_1212.py ⇒ nhan_claude_strength_1212_out.txt (máy chủ chỉ đọc) · "
                           "chi_thi_1212/so_cap_cach_total_1212_out.txt (dòng R7) · đọc gpt_analyzer.py:395-397 · :595 · :738-740 · :767.",
        "quyet_dinh_da_dua_tren_so_sai": "Chưa có quyết định (FU-531 chờ owner). Câu này là căn cứ duy nhất của đề xuất «7 duyệt — tính như CHỐT» (V11341 câu 7) — "
                                         "đề xuất đó rút, thay bằng câu hỏi chọn cách chốt hợp đồng nhãn.",
        "dau_hieu": DAU_HIEU["RL-119"],
        "bao_cao": f"REPORT {V}"})
    d["_ban"] = (f"{NGAY} · RL-117 (539c+539b không chặn ở gốc — ba nguồn cào) · RL-118 (V11340: tiền giả định · không đăng ký trước · chưa phân biệt "
                 "được) · RL-119 (CHOT_1_SO ×1,5 không có căn cứ)")
    if ghi:
        _ghi(p, json.dumps(d, ensure_ascii=False, indent=1) + ("\n" if goc.endswith("\n") else ""))
    print(f"  {'đã thêm' if ghi else '(khô) sẽ thêm'} RL-117 · RL-118 · RL-119 · sổ {len(d['muc'])} mục")
    return 3


def _ghi_tep(p, txt):
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def thu_chan() -> int:
    import _v11085_cong_rut_lai as C
    so = C.doc_so()
    L, loi, n = ["# RM-15 — thử chặn RL-117 · RL-118 · RL-119 (cổng `_v11085` như nay)"], [], 0
    nhan = {"RL-117": K["117C"], "RL-118": K["118B"], "RL-119": K["119B"]}
    for rl, ds in DAU_HIEU.items():
        mm = next((x for x in so["muc"] if x["id"] == rl), None)
        assert mm and mm["dau_hieu"] == ds, f"sổ chưa có {rl} đúng dấu hiệu — chạy --ghi-so trước"
        for dh in ds:
            n += 1
            cau = f"# thử\n\nKết luận phiên: {dh}, dùng làm căn cứ.\n"
            chan = [v for v in C.quet_van_ban(cau, so) if v["id"] == rl]
            qua = not [v for v in C.quet_van_ban(cau + "\n" + nhan[rl] + "\n", so) if v["id"] == rl]
            ok = bool(chan) and qua
            L.append(f"  {'✓' if ok else '✗'} {rl} «{dh}»: không nhãn ⇒ {'CHẶN' if chan else 'LỌT'} · kèm ghi chú ⇒ {'QUA' if qua else 'CHẶN'}")
            if not ok:
                loi.append(f"{rl}:{dh}")
    mu = []
    tk = so["_tu_khoa_rut_lai"]
    for v in ("V11336", "V11339", "V11340", "V11341"):
        goc = _doc(os.path.join(PUB, cong_khai(v)))
        da_chen = any(f"ĐÍNH CHÍNH {rl}" in goc for rl in DAU_HIEU)
        bat = [x for x in C.quet_van_ban(goc, so) if x["id"] in DAU_HIEU]
        if da_chen:
            n += 1
            ok = not bat
            L.append(f"  {'✓' if ok else '✗'} {v} công khai đã chèn ⇒ cổng bắt {len(bat)} chỗ (phải 0)")
            if not ok:
                loi.append(v)
            continue
        if bat:
            n += 1
            L.append(f"  ✓ {v} công khai chưa chèn ⇒ cổng bắt {len(bat)} chỗ (phải ≥ 1)")
            continue
        # chưa chèn mà cổng không bắt: ĐIỂM MÙ của cổng (từ khoá chung nằm trong ±CUA_SO_DONG dòng) — ghi nhận, không tính là đạt
        dong = goc.splitlines()
        vet = []
        for i, d in enumerate(dong):
            for rl, ds in DAU_HIEU.items():
                for dh in ds:
                    if dh.lower() in d.lower():
                        tu = sorted({(t, j + 1) for j in range(max(0, i - C.CUA_SO_DONG), min(len(dong), i + C.CUA_SO_DONG + 1))
                                     for t in tk if t.lower() in dong[j].lower()})
                        vet.append(f"{rl} «{dh}» dòng {i + 1} — tha bởi " + ", ".join(f"«{t}» dòng {j}" for t, j in tu))
        mu.append(v)
        L.append(f"  ⚠ {v} công khai chưa chèn ⇒ cổng bắt 0 chỗ — ĐIỂM MÙ CỔNG (từ khoá rút lại chung nằm trong ±{C.CUA_SO_DONG} dòng):")
        L.extend(f"      {x}" for x in vet)
    L.append(f"THU_CHAN_RL117_119={'DAT' if not loi else 'HONG ' + str(loi)} · {n - len(loi)}/{n}"
             + (f" · điểm mù cổng {len(mu)} tệp ({', '.join(mu)}) — ghi FU-537, sửa cổng do owner quyết" if mu else ""))
    txt = "\n".join(L) + "\n"
    print(txt)
    _ghi_tep(os.path.join(HERE, "thu_chan_rl117_119_out.txt"), txt)
    return 0 if not loi else 1


def main() -> int:
    if "--thu-chan" in sys.argv:
        return thu_chan()
    if "--ghi-so" in sys.argv:
        from _v11044_cong_so_hieu import so_trong_tiep
        assert so_trong_tiep("V") == V, f"số hiệu kế tiếp không còn là {V}"
        them_rl(True)
        return 0
    g = "--ghi" in sys.argv
    n = 0
    print("── KHO RIÊNG ──")
    for v, muc in NEO.items():
        n += chen_tep(rieng(v), muc, K, g, goc_dir=REPO)
    for v, muc in NEO_HANG.items():
        n += chen_hang(rieng(v), muc, g, REPO)
    print("── KHO CÔNG KHAI ──")
    for v, muc in NEO.items():
        n += chen_tep(cong_khai(v), muc, KC, g, goc_dir=PUB, thu_cong=True)
    for v, muc in NEO_HANG.items():
        n += chen_hang(cong_khai(v), muc, g, PUB, thu_cong=True)
    print(f"{'GHI' if g else 'CHAY_KHO'} — {n} chỗ" + ("" if g else " · thêm --ghi để ghi"))
    if g:
        print("RUT_LAI_RL117_119=XONG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
