# -*- coding: utf-8 -*-
"""QD-098 — kiem_code (máy kiểm được, chỉ đọc tệp trong kho; kho = máy chủ sau mỗi bộ cài):
  (1) FU-532: web/frontend/choi.html có ĐỦ 3 dòng sửa «ngày chưa xổ ⇒ ⏳ CHỜ KẾT QUẢ, số ⏳, Nháy/Đài —» và KHÔNG còn dòng vẽ dấu cũ `x.hit ? ✓ : ✗`
      không xét `p.drawn`;
  (2) FU-528: web/backend/_v10759_money_board.py có khối «qua mốc CUTOFF thì trả nhãn + mức vốn ĐÃ KHOÁ» (đọc money_board_verdict_lock, gán verdict/stake).
Owner duyệt 06/12/2026 ~23:55 «mục cần anh đồng ý xử lý hết đi em …» (trả lời mục «Cần anh» của tin V11300).
    python web/backend/_v20261207_kiem_qd098.py              → KIEM_QD098=DAT, thoát 0
    python web/backend/_v20261207_kiem_qd098.py --thu-chan   → RM-15: bỏ từng dấu hiệu ⇒ phải TRƯỢT; bản thật ⇒ ĐẠT
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
CHOI = os.path.join(REPO, "web", "frontend", "choi.html")
MB = os.path.join(REPO, "web", "backend", "_v10759_money_board.py")
CHOI_PHAI = [
    "var st = !p.drawn ? '⏳ CHỜ KẾT QUẢ' : (p.hit ? 'TRÚNG' : 'TRƯỢT');",
    "return esc(x.number)+(!p.drawn ? ' ⏳' : (x.hit? ' ✓'+(x.nhay>1?('×'+x.nhay):'') : ' ✗'));",
    "'<td>'+(p.drawn ? esc(p.nhay_total) : '—')+'</td><td>'+(p.drawn ? esc(p.stations) : '—')+'</td>'",
]
CHOI_CAM = "return esc(x.number)+(x.hit? ' ✓'+(x.nhay>1?('×'+x.nhay):'') : ' ✗');"
MB_PHAI = [
    'SELECT verdict, stake, verdict_at FROM money_board_verdict_lock WHERE date=? AND region=?',
    "_v11210_gio < CUTOFF[_fu528_mien]",
    '_fu528_r["verdict"] = _fu528_k["verdict"]',
    '_fu528_r["stake"] = _fu528_k["stake"]',
]


def kiem(choi: str, mb: str) -> list:
    loi = [f"choi.html thiếu dòng FU-532: {x[:60]}" for x in CHOI_PHAI if choi.count(x) != 1]
    if CHOI_CAM in choi:
        loi.append("choi.html còn dòng vẽ dấu cũ không xét p.drawn")
    loi += [f"_v10759_money_board.py thiếu khối FU-528: {x[:60]}" for x in MB_PHAI if x not in mb]
    return loi


def main() -> int:
    with open(CHOI, encoding="utf-8") as fh:
        choi = fh.read()
    with open(MB, encoding="utf-8") as fh:
        mb = fh.read()
    if "--thu-chan" in sys.argv:
        bat = 0
        ca = [(choi.replace(x, ""), mb) for x in CHOI_PHAI] + [(choi + CHOI_CAM, mb)] + [(choi, mb.replace(x, "")) for x in MB_PHAI]
        for c, m in ca:
            bat += bool(kiem(c, m))
        sach = not kiem(choi, mb)
        print(f"THU_CHAN_QD098={'DAT' if sach and bat == len(ca) else 'TRUOT'} · bắt {bat}/{len(ca)} · bản thật {'ĐẠT' if sach else 'TRƯỢT'}")
        return 0 if sach and bat == len(ca) else 1
    loi = kiem(choi, mb)
    for l in loi:
        print("  ✗ " + l)
    print("KIEM_QD098=" + ("DAT" if not loi else "TRUOT"))
    return 0 if not loi else 1


if __name__ == "__main__":
    sys.exit(main())
