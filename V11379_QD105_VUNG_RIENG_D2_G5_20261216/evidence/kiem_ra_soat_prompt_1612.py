# -*- coding: utf-8 -*-
"""Soát chữ trích trong RA_SOAT_PROMPT_THEO_MUC_20261216.md (QD-105 mục 4) với ba bản dump prompt thật 14/12 (RM-11 · RM-14).

Mỗi câu trích ghi «MN<dòng>» phải nằm ĐÚNG dòng đó của prompt_day_du_MN_20261214.txt (so sau khi bỏ khoảng trắng cuối dòng). Đếm thêm số dòng «- G5:»
từng miền (dẫn trong mục 4). Không mạng, không DB, không AI.

    python kiem_ra_soat_prompt_1612.py   ⇒ kiem_ra_soat_prompt_1612_out.txt (ghi an toàn .tmp → fsync → replace)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROMPT = os.path.join(HERE, "..", "chi_thi_1512", "prompt")
TRICH = {
    51: "- Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng",
    52: "- Strength 6-7.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm",
    68: "→ CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH",
    74: "→ CHỐT HẠ: 47 (chính) — CHỌN CẨN THẬN (74 bỏ: không có evidence độc lập)",
    205: "🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY (MN, Thứ Hai):",
    212: "  📋 TP. HCM (3 kỳ gần nhất):",
    230: "4. **FOCUS VÀO THỨ**: Thứ Hai — xem lịch sử các đài xổ hôm nay",
    240: "  • KHÔNG \"chắc chắn\"/\"chốt hạ\" — DỰ ĐOÁN chưa verify",
}
DAU_246 = "- SỐ PHỤ không được là BIẾN THỂ của số chính — đảo vị trí (34→43) hoặc ±1 một chữ số (34→35/33/44/24)."
HIST = {213: "2026-12-12", 214: "2026-12-07", 215: "2026-12-05"}


def doc(m):
    with open(os.path.join(PROMPT, f"prompt_day_du_{m}_20261214.txt"), encoding="utf-8") as f:
        return f.read().split("\n")


def ghi_an_toan(p, s):
    tam = p + ".tmp"
    with open(tam, "w", encoding="utf-8", newline="") as f:
        f.write(s)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tam, p)


def main():
    out, sai = [], 0
    mn = doc("MN")
    for so, cau in TRICH.items():
        ok = mn[so - 1].rstrip() == cau.rstrip()
        sai += not ok
        out.append(f"{'DAT ' if ok else 'SAI '} MN{so}: {cau}" + ("" if ok else f"  <> dump: {mn[so - 1]!r}"))
    ok = mn[245].startswith(DAU_246)
    sai += not ok
    out.append(f"{'DAT ' if ok else 'SAI '} MN246 bắt đầu bằng: {DAU_246}")
    for so, ngay in HIST.items():
        ok = mn[so - 1].strip().startswith(ngay)
        sai += not ok
        out.append(f"{'DAT ' if ok else 'SAI '} MN{so} là kỳ {ngay}: {mn[so - 1].strip()}")
    for m in ("MN", "MT", "MB"):
        n = sum(1 for d in doc(m) if d.lstrip().startswith("- G5:"))
        out.append(f"G5 {m}: {n} dòng «- G5:»")
    out.append(f"KIEM_RA_SOAT_PROMPT={'DAT' if sai == 0 else 'TRUOT'} · sai {sai}")
    s = "\n".join(out) + "\n"
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(s, end="")
    ghi_an_toan(os.path.join(HERE, "kiem_ra_soat_prompt_1612_out.txt"), s)
    return 0 if sai == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
