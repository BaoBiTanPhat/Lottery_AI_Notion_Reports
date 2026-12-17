# -*- coding: utf-8 -*-
"""FU-539 · 17/12/2026 — chạy 70 ca V11371 + V11380 (+ 15 ca hồi quy V11364) trên HAI ỨNG VIÊN ghép, BẢN CHÉP máy dev:

  k1db_sua_e2     = K1-DB + dòng scheduler.py:1604 + E2 + soát cờ trước dò (= hep_e2, không khoá bộ nhớ) + ĐƯỜNG SỬA CÓ CHỦ Ý (ban_va_sua_539.py)
  k1db_tg_sua_e2  = k1db_sua_e2 + CHỐT CHẶN MỨC DB (3 trigger; cài ngay sau init_db của mỗi tiến trình thử — móc CHỈ dùng trong bộ thử)

Mục đích: chứng minh thêm đường sửa (ghi_de bắt buộc nhật ký) và trigger KHÔNG làm đổi kết quả của 70 ca + 15 ca hồi quy so với hep_e2.
Dùng nguyên bộ thử thu_bien_the_hep_539.py (THB.cha) — chỉ thêm hai bản mã. Không đụng web/backend của kho, không máy chủ, không mạng, không AI.

    python -B thu_ung_vien_539.py   ⇒ thu_ung_vien_539_out.txt
"""
import contextlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import thu_bien_the_hep_539 as THB  # noqa: E402
import ban_va_sua_539 as BVS  # noqa: E402

TB = THB.TB
MOC_INIT = '''


# [MÓC BỘ THỬ FU-539 · 17/12 — CHỈ trong cây mã tạm] cài chốt chặn mức DB ngay sau init_db để mọi ca thử chạy với trigger
_fu539_init_db_goc = init_db


def init_db():
    _fu539_init_db_goc()
    _c = get_connection()
    try:
        for _s in __CHOT__:
            _c.execute(_s)
        _c.commit()
    finally:
        _c.close()
'''.replace("__CHOT__", repr(BVS.CHOT_CHAN_SQL))

BAN_MOI = {
    "hep_e2": THB.BAN["hep_e2"],
    "k1db_sua_e2": "hep_e2 + đường sửa có chủ ý (ghi_de bắt buộc nhật ký · sua_lottery_result · công cụ chấm lại)",
    "k1db_tg_sua_e2": "k1db_sua_e2 + chốt chặn mức DB (3 trigger)",
}


def dung_ban(tam, ban):
    if ban == "hep_e2":
        return THB.dung_ban.__wrapped__(tam, ban)
    TB.dung_cay(tam, False)
    be = os.path.join(tam, "web", "backend")
    sh = {"database": THB.ap_ham(tam, BVS.ham_luu("k1db"), True), "scheduler_e2": THB.ap_e2_soat(tam)}
    p = os.path.join(be, "_fu539_sua_ket_qua.py")
    TB.ghi_an_toan(p, BVS.CONG_CU)
    if ban == "k1db_tg_sua_e2":
        q = os.path.join(be, "database.py")
        s = open(q, encoding="utf-8").read() + MOC_INIT
        TB.ghi_an_toan(q, s)
        compile(s, q, "exec")
    for t in ("scheduler.py", "database.py", "_fu539_sua_ket_qua.py"):
        sh[t] = TB.sha16(os.path.join(be, t))
    return sh


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    goc = THB.dung_ban
    dung_ban.__wrapped__ = goc
    THB.BAN = BAN_MOI
    THB.MOI = tuple(BAN_MOI)
    THB.dung_ban = dung_ban
    buf = io.StringIO()

    class Tee(io.TextIOBase):
        def write(self, s):
            buf.write(s)
            sys.__stdout__.write(s)
            sys.__stdout__.flush()
            return len(s)

        def reconfigure(self, **_k):
            return None
    a = sys.argv[1:]
    chi = set(a[a.index("--chi") + 1].split(",")) if "--chi" in a else None
    with contextlib.redirect_stdout(Tee()):
        THB.cha(chi, set(BAN_MOI))
    if chi:
        return 0
    txt = ("FU-539 · 17/12 — ỨNG VIÊN GHÉP trên 70 ca + 15 ca hồi quy (bộ thử thu_bien_the_hep_539.py, BẢN CHÉP máy dev). Ghi chú: «hep_e2» chạy lại "
           "trong cùng lượt làm mốc so.\n" + "\n".join(x for x in buf.getvalue().splitlines() if not x.startswith("  … ")) + "\n")
    TB.ghi_an_toan(os.path.join(HERE, "thu_ung_vien_539_out.txt"), txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
