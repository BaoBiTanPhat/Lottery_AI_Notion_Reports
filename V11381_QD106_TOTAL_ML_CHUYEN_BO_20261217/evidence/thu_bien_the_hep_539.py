# -*- coding: utf-8 -*-
"""FU-539 · 17/12/2026 — BIẾN THỂ HẸP so với gốc · K1 + K2 · K1-DB · K1-DB + K1 K2, trên ĐỦ 35 ca cũ (V11371) + 35 ca mới (V11380), BẢN CHÉP máy dev.

Owner chuyển bài TanPhatAI 17/12/2026 ~19:17 («xEM TIẾP DÙM ANH»), chỉ thị 2: «FU-539: thử tiếp khóa giao dịch và biến thể hẹp, bao gồm ghi thẳng SQL,
API, DB khóa, sửa có chủ ý và rollback. Không sửa ngược FINAL; trình so sánh trước khi cài.»

DÙNG LẠI NGUYÊN bộ thử V11380 `chi_thi_1512/fu539/nhieu_tien_trinh/thu_nhieu_tien_trinh_539.py` (MP): ca, tiến trình con (`--con`), phép kiểm G1–G13 ·
F1 · S1–S5 · DUNG, kết luận `ket_luan_moi`. Tiến trình con KHÔNG biết bản mã — bản mã chỉ là cây mã đã vá trong thư mục tạm — nên chạy được bản mới
mà không sửa một dòng nào của MP. Bản mã:

  goc · k1 · k1db · k1k1db   = y như V11380 (MP.dung_ban)  — «k1» ở đây = «K1 + K2» của sổ theo dõi (khoá miền trong bộ nhớ + E2 + soát cờ)
  hep_e2      MỚI = K1-DB (khoá giao dịch DB ở chốt ghi, đã có hàng HOẶC miền đã dò ⇒ không ghi) + dòng scheduler.py:1604
                    + E2 (bật cờ _updated khi lượt bổ sung đủ + dò) + soát cờ _verified trước bước dò của lượt bổ sung — KHÔNG khoá bộ nhớ
                    (đúng biến thể «hẹp hơn» V11380 mục 6.3 đề xuất mà chưa thử)
  hep_dd      MỚI = khoá giao dịch DB ở chốt ghi nhưng CHỈ từ chối khi miền ĐÃ DÒ (cờ {miền}_verified = 1); trước khi dò vẫn INSERT OR REPLACE như
                    mã gốc (người ghi sau thắng — nạp bù / ghi tay còn sửa được trước giờ dò) + dòng scheduler.py:1604
  hep_dd_e2   MỚI = hep_dd + E2 + soát cờ trước dò (tách riêng ảnh hưởng của phạm vi từ chối)

Mọi bản vá CHỈ áp trong thư mục tạm; web/backend của kho không đổi (soát sha trước/sau). Không mạng, không máy chủ, không AI.

    python -B thu_bien_the_hep_539.py                         ⇒ thu_bien_the_hep_539_out.txt + _out.json (toàn bộ)
    python -B thu_bien_the_hep_539.py --chi TAY-b_MN,MP-C2c_MT ⇒ chỉ in màn hình (mọi bản mã của các ca nêu)
    python -B thu_bien_the_hep_539.py --chi TAY-b_MN --ban hep_dd,k1db ⇒ chỉ các bản nêu
"""
import json
import os
import queue
import shutil
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
MP_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "chi_thi_1512", "fu539", "nhieu_tien_trinh"))
sys.path.insert(0, MP_DIR)
import thu_nhieu_tien_trinh_539 as MP  # noqa: E402

TB, DT = MP.TB, MP.DT
BE = TB.BE

# ── bản vá hep_dd: chỉ đổi ĐIỀU KIỆN từ chối của K1-DB ──
_DK_CU = "        if not ghi_de and (co is not None or da_do):\n"
_LY_CU = '            _LUU_KQ_TL.ly_do = "da_co_hang" if co is not None else "mien_da_do"\n'
_IN_CU = '(K1-DB)")'
assert MP.K1DB_HAM.count(_DK_CU) == 1 and MP.K1DB_HAM.count(_LY_CU) == 1 and MP.K1DB_HAM.count(_IN_CU) == 1
HEP_DD_HAM = (MP.K1DB_HAM
              .replace(_DK_CU, "        if not ghi_de and da_do:   # [BIẾN THỂ HẸP hep_dd] CHỈ từ chối khi miền đã dò; trước dò vẫn ghi đè như mã gốc\n")
              .replace(_LY_CU, '            _LUU_KQ_TL.ly_do = "mien_da_do"\n')
              .replace(_IN_CU, '(HẸP — chỉ khoá sau khi dò)")')
              .replace("[BẢN VÁ THỬ K1-DB — FU-539 · QD-105]", "[BIẾN THỂ HẸP hep_dd — FU-539 · 17/12] (khung K1-DB)"))

VA_SOAT_DO, VA_E2 = DT.CHO_VA[4], DT.CHO_VA[6]   # soát cờ _verified trước bước dò của lượt bổ sung · E2 bật cờ _updated


def ap_ham(tam: str, ham: str, sua_scheduler: bool = True) -> str:
    p = os.path.join(tam, "web", "backend", "database.py")
    s = open(p, encoding="utf-8").read()
    a, b = s.count("def save_lottery_result("), s.count("\ndef get_lottery_results(")
    assert a == 1 and b == 1, (a, b)
    i, j = s.index("def save_lottery_result("), s.index("\ndef get_lottery_results(")
    s = s[:i] + ham + s[j + 1:]
    TB.ghi_an_toan(p, s)
    compile(s, p, "exec")
    if sua_scheduler:
        q = os.path.join(tam, "web", "backend", "scheduler.py")
        t = open(q, encoding="utf-8").read()
        assert t.count(MP.K1DB_SCH_CU) == 1
        t = t.replace(MP.K1DB_SCH_CU, MP.K1DB_SCH_MOI)
        TB.ghi_an_toan(q, t)
        compile(t, q, "exec")
    return TB.sha16(p)


def ap_e2_soat(tam: str) -> str:
    q = os.path.join(tam, "web", "backend", "scheduler.py")
    t = open(q, encoding="utf-8").read()
    for cu, moi in (VA_SOAT_DO, VA_E2):
        assert t.count(cu) == 1, cu[:80]
        t = t.replace(cu, moi)
    TB.ghi_an_toan(q, t)
    compile(t, q, "exec")
    return TB.sha16(q)


BAN = {
    "goc": "mã gốc (= kho = máy chủ, sha khớp 17/12)",
    "k1": "K1 + K2 (V11371): khoá miền trong bộ nhớ + E2 + soát cờ",
    "k1db": "K1-DB (V11380): khoá giao dịch DB, đã có hàng hoặc miền đã dò ⇒ không ghi + dòng 1604",
    "k1k1db": "K1 + K2 + K1-DB",
    "hep_e2": "MỚI: K1-DB + dòng 1604 + E2 + soát cờ trước dò, KHÔNG khoá bộ nhớ",
    "hep_dd": "MỚI: khoá giao dịch DB, CHỈ từ chối khi miền đã dò (trước dò ghi đè như gốc) + dòng 1604",
    "hep_dd_e2": "MỚI: hep_dd + E2 + soát cờ trước dò",
}
MOI = ("hep_e2", "hep_dd", "hep_dd_e2")


def dung_ban(tam, ban):
    if ban in ("goc", "k1", "k1db", "k1k1db"):
        return MP.dung_ban(tam, ban)
    TB.dung_cay(tam, False)
    sh = {}
    if ban == "hep_e2":
        sh["database"] = ap_ham(tam, MP.K1DB_HAM, True)
        sh["scheduler_e2"] = ap_e2_soat(tam)
    elif ban == "hep_dd":
        sh["database"] = ap_ham(tam, HEP_DD_HAM, True)
    elif ban == "hep_dd_e2":
        sh["database"] = ap_ham(tam, HEP_DD_HAM, True)
        sh["scheduler_e2"] = ap_e2_soat(tam)
    sh["scheduler.py"] = TB.sha16(os.path.join(tam, "web", "backend", "scheduler.py"))
    sh["database.py"] = TB.sha16(os.path.join(tam, "web", "backend", "database.py"))
    return sh


def cha(chi=None, ban_chon=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    t0 = time.perf_counter()
    sha_kho_truoc = {t: TB.sha16(os.path.join(BE, t)) for t in ("scheduler.py", "database.py", "scraper.py", "main.py")}
    CA = [c for c in MP.ca_ds() if not chi or c["ma"] in chi]
    BANS = [b for b in BAN if not ban_chon or b in ban_chon]
    viec = {b: queue.Queue() for b in BANS}
    for b in BANS:
        for c in CA:
            viec[b].put(("con", c["ma"]))
    tb_ca = [] if chi else [x[0] for x in TB.CA]
    for b in BANS:
        if b in MOI:
            for ma in tb_ca:
                viec[b].put(("tb", ma))
    KQ, SHA, tam_ds = {}, {}, []
    sem = threading.Semaphore(7)
    khoa_in = threading.Lock()
    try:
        cay = []
        for b in BANS:
            for i in range(2):
                t = tempfile.mkdtemp(prefix=f"thu539hep_{b}{i}_")
                tam_ds.append(t)
                SHA[b] = dung_ban(t, b)
                cay.append((t, b))

        def tho(tam, b):
            q = viec[b]
            while True:
                try:
                    loai, ma = q.get_nowait()
                except queue.Empty:
                    return
                with sem:
                    t1 = time.perf_counter()
                    if loai == "tb":
                        k = DT.chay_mot([sys.executable, "-B", MP.TEP_TB, "--con", ma, tam], timeout=600)
                    else:
                        rd = tempfile.mkdtemp(prefix="lan_", dir=tam)
                        os.makedirs(os.path.join(rd, "ev"), exist_ok=True)
                        k = DT.chay_mot([sys.executable, "-B", MP.THIS, "--con", ma, tam, rd], timeout=600)
                        shutil.rmtree(rd, ignore_errors=True)
                    KQ[(b, loai, ma)] = k
                    with khoa_in:
                        print(f"  … {b:<9} {loai:<3} {ma:<11} {round(time.perf_counter() - t1)}s{' LỖI CA' if 'loi_ca' in k else ''}", flush=True)
        ths = [threading.Thread(target=tho, args=x) for x in cay]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
    finally:
        for t in tam_ds:
            shutil.rmtree(t, ignore_errors=True)
    sha_kho_sau = {t: TB.sha16(os.path.join(BE, t)) for t in sha_kho_truoc}

    L = ["FU-539 · 17/12 — BIẾN THỂ HẸP vs gốc · K1+K2 · K1-DB · K1+K2+K1-DB, cả ba miền, BẢN CHÉP máy dev (khoá mạng · DB rỗng lược đồ production, WAL "
         "· tiến trình thật / giết thật / khoá DB thật · không đụng web/backend, không đụng máy chủ). Ca + phép kiểm + kết luận = NGUYÊN bộ V11380.",
         f"  ngày thử {MP.NGAY} (thứ Bảy: MN 4 đài · MT 3 · MB 1)",
         "  sha mã kho TRƯỚC: " + " · ".join(f"{t} {v}" for t, v in sha_kho_truoc.items()),
         "  sha mã kho SAU:   " + " · ".join(f"{t} {v}" for t, v in sha_kho_sau.items())
         + ("   (không đổi)" if sha_kho_sau == sha_kho_truoc else "   ⚠ ĐỔI"),
         "  sha từng bản mã (trong thư mục tạm): " + " | ".join(f"{b}: " + ", ".join(f"{kk} {v}" for kk, v in SHA[b].items()) for b in BANS),
         f"  bộ thử dùng lại: thu_nhieu_tien_trinh_539.py sha {TB.sha16(MP.THIS)} · thu_dong_thoi_539.py sha "
         f"{TB.sha16(os.path.join(MP.CHA_DIR, 'thu_dong_thoi_539.py'))} · thu_bo_sung_dai.py sha {TB.sha16(MP.TEP_TB)}",
         f"  thư mục tạm đã xoá: {sum(1 for t in tam_ds if not os.path.exists(t))}/{len(tam_ds)}",
         "  bản mã: " + " · ".join(f"{b} = {BAN[b]}" for b in BANS)]
    BANG = []
    for c in CA:
        hang = {"ma": c["ma"], "nhom": c["nhom"], "mien": c["mien"]}
        L.append("")
        L.append(f"■ {c['ma']} · {c['mo_ta'][:260]}")
        for b in BANS:
            k = KQ.get((b, "con", c["ma"]))
            if k is None:
                continue
            v, ds, ly = MP.ket_luan_moi(c, k)
            hang[b] = v
            hang[b + "_ly_do"] = ly
            hang[b + "_truot"] = [x[0] for x in ds if x[3] != "-" and not x[2]]
            tc = [e for e in k.get("su_kien", []) if e.get("loai") == "ghi_tu_choi"]
            hang[b + "_tu_choi"] = len(tc)
            L.append(f"  KẾT {b:<9}: {v}" + (f" — {ly[:300]}" if ly else "") + (f" · từ chối ghi {len(tc)} lần" if tc else ""))
        BANG.append(hang)
    tb_kq = {}
    if tb_ca:
        L.append("")
        L.append("■ HỒI QUY: 15 ca của thu_bo_sung_dai.py (V11364) trên các bản MỚI")
        for b in BANS:
            if b not in MOI:
                continue
            dat = 0
            for ma in tb_ca:
                k = KQ.get((b, "tb", ma))
                if k is None or "loi_ca" in k or "loi" in k:
                    L.append(f"    ✗ {b} {ma}: LỖI CHẠY CA {str((k or {}).get('loi_ca') or (k or {}).get('loi'))[-300:]}")
                    continue
                ds = TB.kiem_ca(k)
                ok = all(v for _t, v in ds)
                dat += ok
                L.append(f"    {'✓' if ok else '✗'} {b} {ma}: {sum(v for _t, v in ds)}/{len(ds)} phép đạt"
                         + ("" if ok else " · trượt: " + " | ".join(t for t, v in ds if not v)))
            tb_kq[b] = dat
    L.append("")
    L.append("BẢNG TÓM TẮT (ca · " + " · ".join(BANS) + "):")
    for h in BANG:
        L.append(f"  {h['ma']:<11} " + " ".join(f"{b}={h.get(b, '-'):<15}" for b in BANS))
    dem = {}
    for nhom_ten, loc in (("35 ca cũ (V11371)", lambda h: h["ma"] in MP.MA_CU), ("35 ca mới (V11380)", lambda h: h["ma"] not in MP.MA_CU)):
        for b in BANS:
            hs = [h for h in BANG if loc(h) and b in h]
            if not hs:
                continue
            d = {v: sum(1 for h in hs if h[b] == v) for v in ("AN_TOAN", "RUI_RO", "KHONG_DUNG_DUOC")}
            nang = sum(1 for h in hs if h[b] == "RUI_RO" and "NẶNG" in h[b + "_ly_do"])
            dem[f"{nhom_ten}|{b}"] = dict(d, nang=nang, tong=len(hs))
            L.append(f"  {nhom_ten:<19} {b:<9}: {d['AN_TOAN']} AN_TOAN · {d['RUI_RO']} RUI_RO (NẶNG {nang}) · {d['KHONG_DUNG_DUOC']} KHONG_DUNG_DUOC "
                     f"/ {len(hs)}")
    if tb_kq:
        L.append("  hồi quy 15 ca thu_bo_sung_dai.py: " + " · ".join(f"{b} {v}/{len(tb_ca)}" for b, v in tb_kq.items()))
    L.append(f"THU_BIEN_THE_HEP_539: xong {len(KQ)} lượt · kho web/backend {'KHÔNG ĐỔI' if sha_kho_sau == sha_kho_truoc else 'ĐỔI'} · "
             f"{round(time.perf_counter() - t0)} giây")
    txt = "\n".join(L) + "\n"
    sys.stdout.write(txt)
    if not chi and not ban_chon:
        TB.ghi_an_toan(os.path.join(HERE, "thu_bien_the_hep_539_out.txt"), txt)
        TB.ghi_an_toan(os.path.join(HERE, "thu_bien_the_hep_539_out.json"), json.dumps(
            {"sha_kho_truoc": sha_kho_truoc, "sha_kho_sau": sha_kho_sau, "sha_ban": SHA, "bang": BANG, "dem": dem, "hoi_quy": tb_kq},
            ensure_ascii=False, default=str) + "\n")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    chi = set(a[a.index("--chi") + 1].split(",")) if "--chi" in a else None
    bc = set(a[a.index("--ban") + 1].split(",")) if "--ban" in a else None
    sys.exit(cha(chi, bc))
