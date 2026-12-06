# -*- coding: utf-8 -*-
"""FU-528 — dựng BẢN SỬA (staging, CHƯA CÀI) của web/backend/_v10759_money_board.py: qua mốc CUTOFF của miền thì compute_board trả NHÃN + MỨC VỐN
ĐÃ KHOÁ trước giờ xổ (money_board_verdict_lock) thay vì nhãn tính lại với kết quả hôm nay; giữ nhãn tính lại ở trường riêng `verdict_tinh_lai_sau_xo`
(minh bạch, trang không đọc) + `verdict_khoa_luc`. Không đổi số, không đổi khoá số, không đổi cách chấm; trước mốc: y hệt bản đang chạy.
    python docs/phien_20261206/fu528/dung_ban_sua_fu528.py      ⇒ staging/_v10759_money_board.py + staging/_v10759_money_board.diff
"""
import difflib
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
GOC = os.path.join(REPO, "web", "backend", "_v10759_money_board.py")
RA = os.path.join(HERE, "staging", "_v10759_money_board.py")
NEO = """        for _sql, _args in pending_writes:
            try: cur.execute(_sql, _args)
            except Exception: pass
        if own:"""
THEM = """        # ═══ FU-528 (V11300 · đề xuất, chờ owner): QUA MỐC thì trang hiện NHÃN + MỨC VỐN ĐÃ KHOÁ trước giờ xổ ═══
        # TRƯỚC: sau CUTOFF compute_board vẫn tính lại verdict/stake với chuỗi đã gồm kết quả HÔM NAY ⇒ /choi buổi tối nói khác sổ khoá
        # (đo 28/11–06/12: 13/27 miền-ngày MT/MB — docs/phien_20261206/fu528/do_fu528_out.txt). NAY: có dòng khoá thì trả dòng khoá.
        for _fu528_mien, _fu528_r in (out.get("regions") or {}).items():
            if _fu528_mien not in CUTOFF or _v11210_gio < CUTOFF[_fu528_mien] or not isinstance(_fu528_r, dict):
                continue
            try:
                _fu528_k = cur.execute("SELECT verdict, stake, verdict_at FROM money_board_verdict_lock WHERE date=? AND region=?",
                                       (today, _fu528_mien)).fetchone()
            except Exception:
                _fu528_k = None
            if _fu528_k and _fu528_k["verdict"]:
                if (_fu528_k["verdict"], _fu528_k["stake"]) != (_fu528_r.get("verdict"), _fu528_r.get("stake")):
                    _fu528_r["verdict_tinh_lai_sau_xo"] = {"verdict": _fu528_r.get("verdict"), "stake": _fu528_r.get("stake")}
                _fu528_r["verdict"] = _fu528_k["verdict"]
                _fu528_r["stake"] = _fu528_k["stake"]
                _fu528_r["verdict_khoa_luc"] = _fu528_k["verdict_at"]

"""


def sha(s: str) -> str:
    return hashlib.sha256(s.replace("\r", "").encode()).hexdigest()[:16]


def main() -> int:
    with open(GOC, encoding="utf-8", newline="") as fh:
        s = fh.read()
    nl = "\r\n" if "\r\n" in s else "\n"
    neo = NEO.replace("\n", nl)
    assert s.count(neo) == 1, s.count(neo)
    moi = s.replace(neo, THEM.replace("\n", nl) + neo)
    os.makedirs(os.path.dirname(RA), exist_ok=True)
    for p, t in ((RA, moi), (RA.replace(".py", ".diff"), "".join(difflib.unified_diff(
            s.replace("\r", "").splitlines(True), moi.replace("\r", "").splitlines(True), "web/backend/_v10759_money_board.py (đang chạy)",
            "staging/_v10759_money_board.py (FU-528)")))):
        with open(p + ".tmp", "w", encoding="utf-8", newline="") as fh:
            fh.write(t)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(p + ".tmp", p)
    compile(moi, RA, "exec")
    print(f"bản đang chạy (kho) sha {sha(s)} → bản sửa sha {sha(moi)} · thêm {THEM.count(chr(10))} dòng trước khối ghi DB cuối compute_board · biên dịch OK")
    print("DUNG_BAN_SUA_FU528=XONG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
