# -*- coding: utf-8 -*-
"""FU-539 K1 (bản vá THỬ E1+E2, chưa cài) — chạy tới HAI NHÁNH CHƯA THỬ của bản vá trên bản chép (máy dev · khoá mạng · DB rỗng theo lược đồ
production · không đụng web/backend, không đụng máy chủ):

  C7a (lưới «soát lại trước khi ghi»): lượt bổ sung giữ khoá miền, nguồn của nó đứng chờ tới khi job cào chính BẮT ĐẦU CÀO; job cào chính chờ
       khoá QUÁ TRẦN ⇒ ghi cảnh báo rồi chạy tiếp KHÔNG khoá ⇒ lượt bổ sung phải soát lại ngay trước khi ghi và BỎ (không ghi, không dò).
  C7b (lưới «soát lại trước khi dò»): lượt bổ sung ghi đài thiếu rồi đứng chờ sau lần đọc DB thứ 3 tới khi job cào chính CHẠY XONG; job cào
       chính hết trần chờ, chạy không khoá và dò ⇒ lượt bổ sung soát lại trước khi dò và BỎ (không dò lại).

Dùng lại nguyên khung thu_dong_thoi_539.py (V11371): NAP/BS/CAO · nguồn giả = bộ đọc thật trên trang thật · hai luồng thật · hàm chấm thật ·
phép kiểm chung G1–G13. Hai bản mã, cả hai chỉ trong thư mục tạm:
  «va»            = đúng bản vá thử E1+E2 của thu_dong_thoi_539.CHO_VA (7 chỗ thay)
  «va_khong_luoi» = như trên nhưng BỎ hai lưới (VA_GHI · VA_CHAM) — để thấy hai lưới có tác dụng thật (RM-15: trượt khi thiếu, đạt khi có)
Ở CẢ HAI bản, trần chờ _FU539_CHO_KHOA_GIAY hạ từ 120 xuống TRAN giây để khỏi đợi 2 phút mỗi ca — logic nhánh giữ nguyên; bộ thử tự soát
«bản va với trần đặt lại 120 = đúng từng byte bản vá thử của thu_dong_thoi_539.ap_ban_va».

    python thu_k1_hai_nhanh_539.py           ⇒ thu_k1_hai_nhanh_539_out.txt + _out.json (tên mới, không đè tệp _out đã commit)
    python thu_k1_hai_nhanh_539.py --chi C7a_MN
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
sys.path.insert(0, HERE)
import thu_dong_thoi_539 as TD  # noqa: E402

TB = TD.TB
TRAN = 1.5                                   # trần chờ khoá (giây) CHỈ trong bản chép của bộ thử này; bản vá thử gốc là 120
CHO_B_DUNG = 20.0                            # C7b: lượt bổ sung đứng chờ job cào chính xong (trần giây)
MOC_TRAN = "_FU539_CHO_KHOA_GIAY = 120\n"
BO_LUOI = {TD.VA_GHI_CU, TD.VA_CHAM_CU}      # hai mốc của hai lưới soát lại


def ca_c7():
    CA = []
    for m in TD.MIEN:
        X, gb, P, XB = TD.THIEU[m], TD.GIO_BS[m], f"{m}_P", f"{m}_XB"
        co_san = f"{TD.KY_VONG[m] - 1}/{TD.KY_VONG[m]}"
        pre = [TD.NAP(m, bo=[X])]
        CA.append(dict(ma=f"C7a_{m}", mien=m, nhom="C7a", mo_ta=(
            f"{m} có {co_san} (thiếu {X}); lượt bổ sung {gb} giữ khoá miền, nguồn của nó đứng chờ tới khi job cào chính bắt đầu cào; job cào "
            f"chính chờ khoá quá trần {TRAN}s ⇒ chạy tiếp KHÔNG khoá (nguồn của nó đứng chờ lượt bổ sung xong) ⇒ lượt bổ sung phải bỏ ngay trước "
            f"khi ghi; hai nguồn KHÁC nhau một ô {TD.NHOM_DOI[m]} của {X}"),
            buoc=pre + [("luong", gb, [TD.BS("B", m, "sau_tran", khoa=TD.K(m, XB), cho=("A_dang_cao", TD.CHO)),
                                       TD.CAO("A", m, khoa=TD.K(m, P), cho=("B_xong", TD.CHO))],
                         [("B", None, 0), ("A", "B_dang_cao", TD.CHO)])]))
        CA.append(dict(ma=f"C7b_{m}", mien=m, nhom="C7b", mo_ta=(
            f"{m} có {co_san}; lượt bổ sung {gb} giữ khoá miền, cào + ghi {X} rồi đứng chờ sau lần đọc DB thứ 3 (trước khi dò) tới khi job cào "
            f"chính xong; job cào chính hết trần chờ {TRAN}s, chạy KHÔNG khoá và dò ⇒ lượt bổ sung phải bỏ ngay trước khi dò; hai nguồn KHÁC nhau "
            f"một ô {TD.NHOM_DOI[m]} của {X}"),
            buoc=pre + [("luong", gb, [TD.BS("B", m, "sau_tran", khoa=TD.K(m, XB), dung_sau_doc=(3, "A_xong", CHO_B_DUNG, m)),
                                       TD.CAO("A", m, khoa=TD.K(m, P))],
                         [("B", None, 0), ("A", "B_dang_cao", TD.CHO)])]))
    return CA


def van_ban_va(s: str, luoi: bool) -> str:
    for cu, moi in TD.CHO_VA:
        if not luoi and cu in BO_LUOI:
            continue
        n = s.count(cu)
        assert n == 1, f"mốc vá xuất hiện {n} lần (phải đúng 1): {cu[:80]!r}"
        s = s.replace(cu, moi)
    assert s.count(MOC_TRAN) == 1, "mốc trần chờ phải xuất hiện đúng 1 lần"
    return s.replace(MOC_TRAN, f"_FU539_CHO_KHOA_GIAY = {TRAN}\n")


def ap(tam: str, luoi: bool) -> str:
    p = os.path.join(tam, "web", "backend", "scheduler.py")
    s = van_ban_va(open(p, encoding="utf-8").read(), luoi)
    TB.ghi_an_toan(p, s)
    compile(s, p, "exec")
    return TB.sha16(p)


def soat_chi_doi_tran() -> tuple:
    """(1) bản «va» của bộ thử này, đặt trần lại 120 = đúng bản vá thử của thu_dong_thoi_539 (cùng cách thay, cùng nguồn);
    (2) bản «va_khong_luoi» không còn dòng nào của hai lưới."""
    goc = open(os.path.join(TD.BE, "scheduler.py"), encoding="utf-8").read()
    s_td = goc
    for cu, moi in TD.CHO_VA:
        s_td = s_td.replace(cu, moi)
    s_nay = van_ban_va(goc, True).replace(f"_FU539_CHO_KHOA_GIAY = {TRAN}\n", MOC_TRAN)
    khong_luoi = van_ban_va(goc, False)
    return s_nay == s_td, "soát lại trước khi ghi" not in khong_luoi and "soát lại trước khi dò" not in khong_luoi


def kiem_c7(c, k, luoi: bool):
    m, X, nh = c["mien"], TD.THIEU[c["mien"]], c["nhom"]
    out = []
    het = [x for x in k["au_log"] if "[FU539_KHOA_MIEN]" in x and f"quá {TRAN}s" in x and "KHÔNG khoá" in x]
    if nh == "C7a":
        cho_b = [e for e in TD.EV(k, "nguon_cho", "B") if "A_dang_cao" in e["chi"]]
        ok = bool(het) and bool(TD.EV(k, "nguon_goi", "A")) and bool(cho_b) and all(e.get("ok") for e in cho_b)
        out.append(("DUNG", f"dựng được: job cào chính hết trần chờ {TRAN}s, chạy tiếp không khoá và gọi nguồn trong lúc nguồn của lượt bổ sung "
                            f"đang đứng chờ nó", ok, "-"))
        out.append(("S1", "lượt bổ sung soát lại ngay trước khi ghi ⇒ dấu SKIP «soát lại trước khi ghi», KHÔNG ghi, KHÔNG chấm",
                    bool(TD.bl(k, "soát lại trước khi ghi")) and not TD.EV(k, "ghi", "B") and TD.so_cham(k, "B", m) == (0, 0), "NANG"))
        out.append(("S2", f"job cào chính ghi {X} và chấm", TD.dau(k, "ghi", "A", m, X) is not None and TD.so_cham(k, "A", m)[1] >= 1, "NANG"))
    else:
        dc = TD.EV(k, "dung_chen", "B")
        ok = bool(het) and bool(dc) and all(e.get("ok") for e in dc) and TD.dau(k, "ghi", "B", m, X) is not None \
            and (TD.dau(k, "cham_bundle", "A", m) or 10 ** 12) < (TD.dau(k, "ket_thuc", "B") or 0)
        out.append(("DUNG", f"dựng được: lượt bổ sung ghi {X} rồi đứng chờ trước khi dò; job cào chính hết trần chờ {TRAN}s, chạy không khoá và "
                            f"dò trong lúc đó", ok, "-"))
        out.append(("S1", "lượt bổ sung soát lại ngay trước khi dò ⇒ dấu SKIP «soát lại trước khi dò», KHÔNG chấm",
                    bool(TD.bl(k, "soát lại trước khi dò")) and TD.so_cham(k, "B", m) == (0, 0), "NANG"))
        out.append(("S2", "job cào chính dò (≥1 lần chấm bundle)", TD.so_cham(k, "A", m)[1] >= 1, "NANG"))
    # job cào chính TỰ gọi verify_prediction hai lần khi số đài tăng (một lần force_reverify + một lần thường) — hành vi có sẵn của mã gốc,
    # không phải dò lặp; phép này đếm theo LUỒNG: chỉ một luồng được dò miền, và bundle chỉ chấm đúng một lần.
    out.append(("S3", "chỉ MỘT luồng dò miền (không có chuyện cả job cào chính lẫn lượt bổ sung cùng dò) · bundle chấm đúng một lần",
                not (any(TD.so_cham(k, "A", m)) and any(TD.so_cham(k, "B", m))) and len(TD.EV(k, "cham_bundle", mien=m)) == 1, "NHE"))
    return out


def ket_luan(c, k, luoi):
    if "loi_ca" in k:
        return "KHONG_DUNG_DUOC", [("CHAY", "ca chạy được", False, "-")], "ca văng lỗi: " + k["loi_ca"][-400:]
    ds = TD.kiem_chung(c, k) + kiem_c7(c, k, luoi)
    dung = [x for x in ds if x[0] == "DUNG"]
    if dung and not dung[0][2]:
        return "KHONG_DUNG_DUOC", ds, "thứ tự chồng nhau định dựng không xảy ra (xem dòng thời gian)"
    truot = [x for x in ds if x[0] != "DUNG" and not x[2]]
    if not truot:
        return "AN_TOAN", ds, ""
    muc = "NẶNG" if any(x[3] == "NANG" for x in truot) else "NHẸ"
    return "RUI_RO", ds, f"mức {muc}: " + " · ".join(f"{x[0]} {x[1]}" for x in truot)


def cha(chi=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    t0 = time.perf_counter()
    CA = [c for c in ca_c7() if not chi or c["ma"] in chi]
    khop, sach_luoi = soat_chi_doi_tran()
    L = ["FU-539 K1 · QD-104 — chạy tới HAI NHÁNH CHƯA THỬ của bản vá thử E1+E2 (hết trần chờ khoá ⇒ chạy không khoá · hai lưới soát lại trước "
         "ghi / trước dò), cả ba miền, trên BẢN CHÉP (máy dev · khoá mạng · DB rỗng theo lược đồ production · không đụng web/backend, không đụng "
         "máy chủ). Chưa cài.",
         f"  ngày thử {TD.NGAY} (thứ Bảy: MN 4 đài · MT 3 · MB 1) · khung dùng lại: thu_dong_thoi_539.py sha {TB.sha16(os.path.join(HERE, 'thu_dong_thoi_539.py'))}",
         "  sha mã GỐC (= kho): " + " · ".join(f"{t} {TB.sha16(os.path.join(TD.BE, t))}" for t in ("scheduler.py", "database.py", "scraper.py")),
         f"  trần chờ khoá trong bản chép: {TRAN}s (bản vá thử gốc 120s) · bản «va» với trần đặt lại 120 = đúng bản vá thử của "
         f"thu_dong_thoi_539: {'ĐÚNG' if khop else 'KHÔNG — DỪNG'} · bản «va_khong_luoi» không còn hai lưới: "
         f"{'ĐÚNG' if sach_luoi else 'KHÔNG — DỪNG'}"]
    if not (khop and sach_luoi):
        sys.stdout.write("\n".join(L) + "\n")
        return 2
    q = queue.Queue()
    for c in CA:
        for b in ("va", "va_khong_luoi"):
            q.put((b, c["ma"]))
    KQ, tam_ds, sha = {}, [], {}
    try:
        cay = []
        for b in ("va", "va_khong_luoi"):
            for i in range(2):
                t = tempfile.mkdtemp(prefix=f"thu539k1_{b}{i}_")
                TB.dung_cay(t, False)
                sha[b] = ap(t, b == "va")
                cay.append((t, b))
                tam_ds.append(t)
        L.append(f"  sha scheduler.py bản chép: va {sha['va']} · va_khong_luoi {sha['va_khong_luoi']}")
        khoa_in = threading.Lock()
        viec = {b: queue.Queue() for b in ("va", "va_khong_luoi")}
        while not q.empty():
            b, ma = q.get()
            viec[b].put(ma)

        def tho(tam, b):
            while True:
                try:
                    ma = viec[b].get_nowait()
                except queue.Empty:
                    return
                t1 = time.perf_counter()
                k = TD.chay_mot([sys.executable, os.path.abspath(__file__), "--con", ma, tam])
                KQ[(b, ma)] = k
                with khoa_in:
                    print(f"  … {b:<14} {ma:<8} {round(time.perf_counter() - t1)}s{' LỖI CA' if 'loi_ca' in k else ''}", flush=True)
        ths = [threading.Thread(target=tho, args=x) for x in cay]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
    finally:
        for t in tam_ds:
            shutil.rmtree(t, ignore_errors=True)
        L.append(f"  thư mục tạm đã xoá: {sum(1 for t in tam_ds if not os.path.exists(t))}/{len(tam_ds)}")

    BANG = []
    for c in CA:
        m = c["mien"]
        L.append("")
        L.append(f"■ {c['ma']} · {c['mo_ta']}")
        kl = {}
        for b in ("va", "va_khong_luoi"):
            k = KQ[(b, c["ma"])]
            v, ds, ly = ket_luan(c, k, b == "va")
            kl[b] = v
            L.append(f"  KẾT bản {b}: {v}" + (f" — {ly}" if ly else ""))
            for x in ds:
                L.append(f"    {'✓' if x[2] else '✗'} {x[0]} {x[1]}")
            if "loi_ca" in k:
                L.append("    LỖI CHẠY CA: " + k["loi_ca"].replace("\n", " ⏎ ")[-1200:])
                continue
            L.append(f"  [{b}] dòng thời gian (ms thật từ đầu ca · giờ giả VN · luồng):")
            L.extend(TD.tom_dong_thoi_gian(k, m))
            L.append(f"  [{b}] số lần chấm {m}: " + (" · ".join(
                f"{lu}: dự đoán {a} / bundle {bb}" for lu in ("A", "B") for a, bb in [TD.so_cham(k, lu, m)] if a or bb) or "không"))
            L.append(f"  [{b}] lottery_results cuối {m}: " + " · ".join(f"{s} sha={vv[0]} tạo={vv[1][11:23]}" for s, vv in k["cuoi"].items()))
            L.append(f"  [{b}] bản nguồn: " + " · ".join(f"{kh}[{TD.THIEU[m]}]={vv.get(TD.THIEU[m], '—')}" for kh, vv in k["ban_nguon"].items()))
            L.append(f"  [{b}] daily_stats {m}: {k['ds']}")
            for lv, msg in k["bs_log"]:
                if f"] {m} " in msg:
                    L.append(f"  [{b}] nhật ký bổ sung {lv}: {msg[:240]}")
            for msg in k["au_log"]:
                L.append(f"  [{b}] nhật ký job chính: {msg[:240]}")
        BANG.append((c["ma"], kl["va"], kl["va_khong_luoi"]))
    L.append("")
    L.append("BẢNG TÓM TẮT (ca · bản vá thử đủ hai lưới · bản vá thử bỏ hai lưới):")
    for ma, a, b in BANG:
        L.append(f"  {ma:<8} va={a:<16} va_khong_luoi={b}")
    n_dat = sum(1 for x in BANG if x[1] == "AN_TOAN")
    n_kd = sum(1 for x in BANG for v in x[1:] if v == "KHONG_DUNG_DUOC")
    n_kl_truot = sum(1 for x in BANG if x[2] == "RUI_RO")
    L.append(f"THU_K1_HAI_NHANH_539: bản vá đủ lưới {n_dat}/{len(BANG)} AN_TOAN · bản bỏ lưới {n_kl_truot}/{len(BANG)} RUI_RO · "
             f"{n_kd} lượt KHONG_DUNG_DUOC · HAI_NHANH_DAT={'CO' if n_dat == len(BANG) and n_kd == 0 else 'KHONG'} · "
             f"{round(time.perf_counter() - t0)} giây")
    txt = "\n".join(L) + "\n"
    sys.stdout.write(txt)
    if not chi:
        TB.ghi_an_toan(os.path.join(HERE, "thu_k1_hai_nhanh_539_out.txt"), txt)
        TB.ghi_an_toan(os.path.join(HERE, "thu_k1_hai_nhanh_539_out.json"), json.dumps(
            {"tran": TRAN, "sha": sha, "bang": BANG, "ket_qua": {f"{b}:{m}": v for (b, m), v in KQ.items()}}, ensure_ascii=False, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "--con":
        TD.ca_ds = ca_c7                 # TD.con tra ca theo tên trong ca_ds() của module ⇒ trỏ sang bộ ca C7
        TD.con_an_toan(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 3 and sys.argv[1] == "--chi":
        sys.exit(cha(set(sys.argv[2].split(","))))
    else:
        sys.exit(cha())
