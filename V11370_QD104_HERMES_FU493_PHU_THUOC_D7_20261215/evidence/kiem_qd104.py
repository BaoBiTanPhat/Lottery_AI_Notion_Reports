# -*- coding: utf-8 -*-
"""QD-104 (owner 15/12/2026 18:52:23 «Xem và xử lý tiếp nha em», kèm bài TanPhatAI) — phép máy cho phần «Hermes cô lập, không vào đường chính thức».

  K1  Không tệp mã nào của ĐƯỜNG SỐ CHÍNH THỨC nạp / gọi Hermes: trong DUONG_CHINH (cào · dự đoán · gộp · FINAL · chấm · lịch chạy) không có dòng
      `import`/`from` mang tên có «hermes», và không có chuỗi «hermes» ngoài dòng chú thích (RM-09: chú thích ghi lịch sử không phải lệnh — được giữ).
  K2  Cổng thử nghiệm `_v11208_cong_thu_nghiem.py` vẫn đạt (mọi mục mới từ 29/11 phải có owner_duyet mã QD — QD-104 là mã duyệt cho mục Hermes
      trong phạm vi cô lập, mỗi mục VẪN phải khai trước giả thuyết · nền · MDE · n cần · ngày đọc).

    python docs/phien_20261206/chi_thi_1512/kiem_qd104.py              ⇒ KIEM_QD104=DAT|TRUOT
    python docs/phien_20261206/chi_thi_1512/kiem_qd104.py --thu-chan   ⇒ RM-15: chèn `import hermes_*` / chuỗi lệnh có «hermes» vào bản chép ⇒ K1 TRƯỢT;
                                                                          chú thích có «Hermes» ⇒ vẫn ĐẠT; bản thật ⇒ ĐẠT
"""
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
BE = os.path.join(REPO, "web", "backend")
# Đường chính thức = MỌI mô-đun chạy thật trong web/backend (tên KHÔNG bắt đầu bằng «_»; tệp «_v…» là công cụ đo/cài/kiểm — trong đó có
# _v20261215_dong_goi_hermes.py nhắc Hermes là đúng chỗ). Không dùng danh sách tay: bản nháp đầu 15/12 ghi tên đoán smart_ml.py · smart_ensemble.py
# (không tồn tại — RM-10) và phép kiểm lặng lẽ bỏ qua. Nay đếm thật, sàn SAN_MO_DUN để danh sách không thể co lại im lặng.
SAN_MO_DUN = 60
BAT_BUOC = ("main.py", "scheduler.py", "gpt_analyzer.py", "combo_super.py", "database.py", "prediction_guard.py", "strength_calibrator.py",
            "scraper.py", "ml_models.py", "model_registry.py")
RE_NAP = re.compile(r"^\s*(?:import|from)\s+[\w.]*hermes", re.I)


def duong_chinh() -> list:
    return sorted(t for t in os.listdir(BE) if t.endswith(".py") and not t.startswith("_"))


def k1_tep(src: str) -> list:
    loi = []
    for n, d in enumerate(src.splitlines(), 1):
        if RE_NAP.search(d):
            loi.append((n, "nạp", d.strip()[:120]))
            continue
        ma = d.split("#", 1)[0]
        if "hermes" in ma.lower():
            loi.append((n, "chuỗi lệnh", d.strip()[:120]))
    return loi


def k1(doc=lambda p: open(p, encoding="utf-8", errors="replace").read()) -> tuple:
    co, loi = duong_chinh(), []
    thieu = [t for t in BAT_BUOC if t not in co]
    if thieu or len(co) < SAN_MO_DUN:
        loi.append(("(danh sách)", 0, "thiếu tệp bắt buộc / dưới sàn", f"thiếu {thieu} · {len(co)} < {SAN_MO_DUN}" if len(co) < SAN_MO_DUN else f"thiếu {thieu}"))
    for t in co:
        loi += [(t, *x) for x in k1_tep(doc(os.path.join(BE, t)))]
    return co, loi


def k2() -> tuple:
    r = subprocess.run([sys.executable, os.path.join(BE, "_v11208_cong_thu_nghiem.py")], capture_output=True, timeout=120, cwd=REPO)
    return r.returncode == 0, r.stdout.decode("utf-8", "replace").strip().splitlines()[-1:] if r.stdout else []


def thu_chan() -> int:
    ket = []
    goc = "def f():\n    return 1\n"
    ket.append(("T0 sạch ⇒ K1 không lỗi", k1_tep(goc) == []))
    ket.append(("T1 chèn `import hermes_lab` ⇒ K1 TRƯỢT", bool(k1_tep(goc + "import hermes_lab\n"))))
    ket.append(("T2 chèn `from tools.hermes import x` ⇒ K1 TRƯỢT", bool(k1_tep(goc + "from tools.hermes import x\n"))))
    ket.append(("T3 lệnh đọc kết quả Hermes `p = 'data/hermes_out.json'` ⇒ K1 TRƯỢT", bool(k1_tep(goc + "p = 'data/hermes_out.json'\n"))))
    ket.append(("T4 chú thích `# QD-104: Hermes cô lập` ⇒ K1 vẫn ĐẠT", k1_tep(goc + "# QD-104: Hermes cô lập\n") == []))
    global duong_chinh
    that = duong_chinh
    duong_chinh = lambda: [t for t in that() if t != "scheduler.py"]  # noqa: E731
    ket.append(("T6 danh sách mất scheduler.py (tệp bắt buộc) ⇒ K1 TRƯỢT", bool(k1()[1])))
    duong_chinh = lambda: that()[:10]  # noqa: E731
    ket.append(("T7 danh sách co còn 10 tệp (dưới sàn) ⇒ K1 TRƯỢT", bool(k1()[1])))
    duong_chinh = that
    co, loi = k1()
    ket.append((f"T5 bản thật {len(co)} tệp ⇒ K1 ĐẠT", bool(co) and not loi))
    for t, ok in ket:
        print(f"  {'DAT ' if ok else 'TRUOT'} {t}")
    dat = all(ok for _, ok in ket)
    print(f"THU_CHAN_QD104={'DAT' if dat else 'TRUOT'} ({sum(ok for _, ok in ket)}/{len(ket)})")
    return 0 if dat else 1


def main() -> int:
    if "--thu-chan" in sys.argv:
        return thu_chan()
    co, loi = k1()
    ok2, dong2 = k2()
    print(f"QD-104 · K1 đường chính thức không nạp/gọi Hermes: {len(co)} tệp soát · {len(loi)} chỗ vi phạm")
    for x in loi:
        print(f"    ✗ {x}")
    print(f"QD-104 · K2 cổng thử nghiệm _v11208: {'✓' if ok2 else '✗'} {' '.join(dong2)}")
    dat = bool(co) and not loi and ok2
    print(f"KIEM_QD104={'DAT' if dat else 'TRUOT'}")
    return 0 if dat else 1


if __name__ == "__main__":
    sys.exit(main())
