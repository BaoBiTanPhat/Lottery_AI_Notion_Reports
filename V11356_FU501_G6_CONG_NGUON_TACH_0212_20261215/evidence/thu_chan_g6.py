# -*- coding: utf-8 -*-
"""FU-501 · FU-327 · FU-478 — THỬ CHẶN (RM-15) + SO CŨ↔MỚI cho hai script G6 và bản tin đầu phiên [7]. Chạy trên MÁY DEV, không đụng máy chủ.

Dữ liệu: DB MINI dựng từ DB local (chỉ các bảng hai script G6 đọc) trong thư mục tạm của hệ điều hành — chỉ để so cơ chế; số liệu thật đo trên
máy chủ (`chay_tren_may_chu_g6.py`). Bản CŨ = `git show HEAD:<tệp>` (trước khi sửa). Ca dữ liệu: xoá vài dòng TRÊN BẢN CHÉP để một nguồn chết thật.

  TK1  den = ngày mới nhất: mục [1][2][3][4][5][7] cũ = mới từng dòng; [6] mới = [6] cũ chạy tới 01/12 (mới dừng ở 01/12 có chủ ý)
  TK2  den = 01/12: mọi mục chung cũ = mới từng dòng (kể cả [6]) ⇒ số đã công bố lượt 01/12 không đổi
  TK3  --thu-nguon-chet bundle:MB ⇒ thoát 1 · CHAN_NGUON_RONG · không in mục [1]
  TK4  bản chép mất bundle MB 3 ngày cuối: cũ thoát 0 + XONG (không thấy) · mới thoát 1 · CHAN (bundle:MB)
  TK5  bản chép mất kết quả MT 3 ngày cuối: cũ thoát 0 + XONG · mới thoát 1 · CHAN (ket_qua_xo:MT)
  TK6  --den cách kết quả mới nhất 8 ngày: cũ thoát 0 + XONG · mới thoát 2 · KHONG_DO_DUOC
  TK7  thiếu tệp cổng `_v11033_cong_nguon_rong.py` cạnh script: mới thoát 2 · KHONG_DO_DUOC
  TK8  bản sạch: mới thoát 0 · XONG · [0] ĐẠT · đủ 4 dòng ◆ ([0] [3b] [8] [9])
  XO1  kiểm nguồn năm: mọi dòng cũ = mới trừ dòng giờ chạy + khối cổng [0] (cần numpy · scipy — chạy qua `uv run`)
  XO2  --chi-cong ⇒ thoát 0 · CONG_NGUON_XO=DAT          XO3  --thu-nguon-chet MT --chi-cong ⇒ thoát 1 · CHAN
  XO4  bản chép mất kết quả MT 3 ngày cuối: cũ chạy hết + thoát 0 · mới thoát 1 · CHAN (ket_qua_xo:MT)
  XO5  --den cách 8 ngày --chi-cong ⇒ thoát 2 · KHONG_DO_DUOC
  SS1  bản tin đầu phiên đọc bản chép G6 dạng mới (đạt) ⇒ in đủ dòng ◆, không cảnh báo
  SS2  bản chép dạng CHẶN ⇒ cảnh báo «G6 … không ra kết luận (CHAN_NGUON_RONG)»
  SS3  bản chép thật 01/12 (không có ◆) ⇒ khối [7] y như bản tin đầu phiên cũ đã in (docs/_BRIEFING_DAU_PHIEN.txt)
  SS4  nguyên log nhiều lượt (01/12 XONG + lượt sau CHẶN) ⇒ chỉ đọc lượt cuối ⇒ cảnh báo CHẶN

    python docs/phien_20261206/chi_thi_1412/fu501/thu_chan_g6.py [--bo-xo]   → THU_CHAN_G6=DAT k/n
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from datetime import date, timedelta

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BE = os.path.join(REPO, "web", "backend")
DB_LOCAL = os.path.join(REPO, "data", "lottery_ai.db")
OUT = os.path.join(HERE, "thu_chan_g6_out.json")
BANG = {"lottery_results": None, "final_bundles": None, "money_board_daily_lock": None, "money_board_log": None,
        "money_board_verdict_lock": None, "edge_gate_daily": None,
        "predictions": "date >= '2026-07-01'", "scheduler_logs": "job_name = 't10_chot'"}


def ghi_an_toan(p: str, txt: str) -> None:
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, p)


def dung_mini(dich: str) -> str:
    from pathlib import Path  # noqa: PLC0415
    con = sqlite3.connect(Path(dich).as_uri(), uri=True)
    con.execute(f"ATTACH DATABASE '{Path(DB_LOCAL).as_uri()}?mode=ro' AS goc")
    for b, dk in BANG.items():
        sql = con.execute("SELECT sql FROM goc.sqlite_master WHERE type='table' AND name=?", (b,)).fetchone()
        if not sql:
            continue
        con.execute(sql[0])
        con.execute(f"INSERT INTO main.{b} SELECT * FROM goc.{b}" + (f" WHERE {dk}" if dk else ""))
    con.commit()
    con.execute("DETACH DATABASE goc")
    moi = con.execute("SELECT MAX(date) FROM lottery_results").fetchone()[0]
    con.close()
    return moi


def ban_cu(tep: str, dich_dir: str) -> str:
    r = subprocess.run(["git", "-C", REPO, "show", f"HEAD:web/backend/{tep}"], capture_output=True)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
    p = os.path.join(dich_dir, tep)
    with open(p + ".tmp", "wb") as fh:
        fh.write(r.stdout)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)
    return p


def chay(tep: str, db: str, argv: list[str], cwd: str, uv: bool = False, them_path: str | None = None) -> tuple[int, str]:
    """Nạp script từ ĐƯỜNG DẪN, vá hằng DB = bản chép, gọi main() với argv — cùng cách cho bản cũ và mới."""
    ma = ("import sys, importlib.util; sys.stdout.reconfigure(encoding='utf-8'); "
          + (f"sys.path.insert(0, {them_path!r}); " if them_path else "")
          + f"sys.path.insert(0, {os.path.dirname(tep)!r}); "
          f"s = importlib.util.spec_from_file_location('g6', {tep!r}); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); "
          f"m.DB = {db!r}; sys.argv = ['x'] + {argv!r}; raise SystemExit(m.main())")
    lenh = (["uv", "run", "--quiet", "--no-project", "--with", "numpy", "--with", "scipy", "python", "-B", "-c", ma] if uv
            else [sys.executable, "-B", "-c", ma])
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    env.pop("PYTHONPATH", None)
    r = subprocess.run(lenh, capture_output=True, cwd=cwd, env=env, timeout=1800)
    return r.returncode, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")


def muc(out: str) -> dict:
    """Tách đầu ra theo mục «[x] …» ở đầu dòng; phần trước mục đầu là «dau»; dòng giờ chạy bỏ ra."""
    kq, cur = {"dau": []}, "dau"
    for ln in out.splitlines():
        m = re.match(r"^\[(\w+)\] ", ln)
        if m:
            cur = m.group(1)
            kq[cur] = []
        if re.search(r"chạy \d{4}-\d\d-\d\d \d\d:\d\d:\d\d", ln) or ln.startswith(("TỔNG KẾT V11212 — DB", "KIỂM NGUỒN KẾT QUẢ XỔ V11212 — DB")):
            continue
        if ln.startswith("TONG_KET_V11212="):
            kq["ket"] = [ln]
            continue
        kq[cur].append(ln)
    for k in kq:
        while kq[k] and not kq[k][-1].strip():
            kq[k].pop()
    return kq


def cat_cong_xo(out: str) -> list[str]:
    """Kiểm nguồn năm: bỏ dòng giờ chạy + khối cổng (từ dòng «[0] CỔNG NGUỒN RỖNG» tới hết dòng ◆ của nó)."""
    giu, trong = [], False
    for ln in out.splitlines():
        if "[0] CỔNG NGUỒN RỖNG" in ln:
            trong = True
            if giu and not giu[-1].strip():
                giu.pop()                       # dòng trống do print("\n  [0] …") sinh ra
        if trong:
            if ln.strip().startswith("◆"):
                trong = False
            continue
        if ln.startswith("KIỂM NGUỒN KẾT QUẢ XỔ V11212 — DB"):
            continue
        giu.append(ln)
    while giu and not giu[-1].strip():
        giu.pop()
    return giu


def xoa(db: str, sql: str, ts: tuple) -> int:
    con = sqlite3.connect(db)
    n = con.execute(sql, ts).rowcount
    con.commit()
    con.close()
    return n


def main() -> int:
    bo_xo = "--bo-xo" in sys.argv
    ket: dict = {}
    tmp = tempfile.mkdtemp(prefix="g6_fu501_")
    try:
        mini = os.path.join(tmp, "mini.db")
        moi_nhat = dung_mini(mini)
        d3 = [(date.fromisoformat(moi_nhat) - timedelta(days=i)).isoformat() for i in range(3)]
        print(f"DB mini {os.path.getsize(mini) / 1e6:.0f} MB · kết quả mới nhất {moi_nhat} · ba ngày cuối {d3[-1]} → {d3[0]}")
        cu_dir = os.path.join(tmp, "cu")
        os.makedirs(cu_dir)
        tk_cu = ban_cu("_v11212_tong_ket.py", cu_dir)
        xo_cu = ban_cu("_v11212_kiem_nguon_xo.py", cu_dir)
        tk_moi = os.path.join(BE, "_v11212_tong_ket.py")
        xo_moi = os.path.join(BE, "_v11212_kiem_nguon_xo.py")

        def ca(ten: str, dat: bool, ghi: str) -> None:
            ket[ten] = {"dat": bool(dat), "ghi": ghi}
            print(f"  {'ĐẠT ' if dat else 'TRƯỢT'} {ten}: {ghi}")

        # ── TK1 / TK2 ──
        for ten, den in (("TK1", moi_nhat), ("TK2", "2026-12-01")):
            rc_c, o_c = chay(tk_cu, mini, ["--den", den], cu_dir)
            rc_m, o_m = chay(tk_moi, mini, ["--den", den], BE)
            mc, mm = muc(o_c), muc(o_m)
            chung = [k for k in ("dau", "1", "2", "3", "4", "5", "7", "ket") if k in mc]
            khac = [k for k in chung if mc[k] != mm.get(k)]
            if ten == "TK1":
                rc6, o6 = chay(tk_cu, mini, ["--den", "2026-12-01"], cu_dir)
                sau6 = muc(o6).get("6") == mm.get("6")
                ca(ten, rc_c == 0 and rc_m == 0 and not khac and sau6 and all(k in mm for k in ("0", "3b", "6b", "8", "9")),
                   f"cũ {rc_c} · mới {rc_m} · mục chung khác: {khac or 'không'} · [6] mới = [6] cũ tới 01/12: {sau6} · "
                   f"mục mới: {[k for k in mm if k not in mc]}")
            else:
                chung.append("6")
                khac = [k for k in chung if mc.get(k) != mm.get(k)]
                ca(ten, rc_c == 0 and rc_m == 0 and not khac and "6b" not in mm,
                   f"cũ {rc_c} · mới {rc_m} · mục chung khác (kể cả [6]): {khac or 'không'} · mục mới: {[k for k in mm if k not in mc]}")
        # ── TK3 ──
        rc, o = chay(tk_moi, mini, ["--den", moi_nhat, "--thu-nguon-chet", "bundle:MB"], BE)
        ca("TK3", rc == 1 and "TONG_KET_V11212=CHAN_NGUON_RONG" in o and "\n[1] " not in o, f"thoát {rc} · CHAN {'TONG_KET_V11212=CHAN_NGUON_RONG' in o}")
        # ── TK4 / TK5 (dữ liệu chết thật trên bản chép) ──
        for ten, sql, nguon in (("TK4", "DELETE FROM final_bundles WHERE region='MB' AND date IN (?,?,?)", "bundle:MB"),
                                ("TK5", "DELETE FROM lottery_results WHERE region='MT' AND date IN (?,?,?)", "ket_qua_xo:MT")):
            ban = os.path.join(tmp, f"{ten}.db")
            shutil.copyfile(mini, ban)
            n = xoa(ban, sql, tuple(d3))
            rc_c, o_c = chay(tk_cu, ban, ["--den", moi_nhat], cu_dir)
            rc_m, o_m = chay(tk_moi, ban, ["--den", moi_nhat], BE)
            dong = re.search(rf"│\s+{re.escape(nguon)}\s+0 dòng", o_m) is not None
            ca(ten, rc_c == 0 and "TONG_KET_V11212=XONG" in o_c and rc_m == 1 and "CHAN_NGUON_RONG" in o_m and dong,
               f"xoá {n} dòng · cũ thoát {rc_c} XONG {'TONG_KET_V11212=XONG' in o_c} (không thấy) · mới thoát {rc_m} · {nguon} = 0: {dong}")
        # ── TK6 ──
        den8 = (date.fromisoformat(moi_nhat) + timedelta(days=8)).isoformat()
        rc_c, o_c = chay(tk_cu, mini, ["--den", den8], cu_dir)
        rc_m, o_m = chay(tk_moi, mini, ["--den", den8], BE)
        ca("TK6", rc_c == 0 and "TONG_KET_V11212=XONG" in o_c and rc_m == 2 and "TONG_KET_V11212=KHONG_DO_DUOC" in o_m,
           f"--den {den8} · cũ thoát {rc_c} XONG {'TONG_KET_V11212=XONG' in o_c} · mới thoát {rc_m} KHONG_DO_DUOC {'KHONG_DO_DUOC' in o_m}")
        # ── TK7 ──
        rieng = os.path.join(tmp, "rieng")
        os.makedirs(rieng)
        shutil.copyfile(tk_moi, os.path.join(rieng, "_v11212_tong_ket.py"))
        rc, o = chay(os.path.join(rieng, "_v11212_tong_ket.py"), mini, ["--den", moi_nhat], rieng)
        ca("TK7", rc == 2 and "thiếu cổng" in o and "TONG_KET_V11212=KHONG_DO_DUOC" in o, f"thoát {rc} · báo thiếu cổng {'thiếu cổng' in o}")
        # ── TK8 ──
        rc, o_sach = chay(tk_moi, mini, ["--den", moi_nhat], BE)
        kim = [ln.strip() for ln in o_sach.splitlines() if ln.strip().startswith("◆")]
        ca("TK8", rc == 0 and "TONG_KET_V11212=XONG" in o_sach and "◆ cổng nguồn rỗng: ĐẠT" in o_sach and len(kim) == 4,
           f"thoát {rc} · ◆ {len(kim)} dòng: " + " | ".join(k[:60] for k in kim))
        ket["_tk8_dong_kim"] = kim
        _, o_chan = chay(tk_moi, mini, ["--den", moi_nhat, "--thu-nguon-chet", "money_board_log:MN"], BE)

        # ── XO ──
        if not bo_xo:
            rc_c, o_c = chay(xo_cu, mini, [], cu_dir, uv=True)
            rc_m, o_m = chay(xo_moi, mini, ["--den", moi_nhat], BE, uv=True)
            a, b = cat_cong_xo(o_c), cat_cong_xo(o_m)
            khac = [i for i in range(max(len(a), len(b))) if (a[i] if i < len(a) else None) != (b[i] if i < len(b) else None)]
            ca("XO1", rc_c == 0 and rc_m == 0 and not khac and "◆ cổng nguồn rỗng (kiểm nguồn năm): ĐẠT" in o_m,
               f"cũ {rc_c} · mới {rc_m} · {len(a)} dòng so · khác {len(khac)} dòng" + (f" (đầu: {a[khac[0]][:80]!r} ↔ {b[khac[0]][:80]!r})" if khac else "")
               + " · kết luận: " + (re.search(r"NGUON_XO_V11212=\S+", o_m).group(0) if re.search(r"NGUON_XO_V11212=\S+", o_m) else "?"))
            rc, o = chay(xo_moi, mini, ["--den", moi_nhat, "--chi-cong"], BE, uv=True)
            ca("XO2", rc == 0 and "CONG_NGUON_XO=DAT" in o, f"thoát {rc}")
            rc, o = chay(xo_moi, mini, ["--den", moi_nhat, "--chi-cong", "--thu-nguon-chet", "MT"], BE, uv=True)
            ca("XO3", rc == 1 and "NGUON_XO_V11212=CHAN_NGUON_RONG" in o, f"thoát {rc}")
            ban = os.path.join(tmp, "XO4.db")
            shutil.copyfile(mini, ban)
            n = xoa(ban, "DELETE FROM lottery_results WHERE region='MT' AND date IN (?,?,?)", tuple(d3))
            rc_c, o_c = chay(xo_cu, ban, [], cu_dir, uv=True)
            rc_m, o_m = chay(xo_moi, ban, ["--den", moi_nhat], BE, uv=True)
            ca("XO4", rc_c == 0 and "NGUON_XO_V11212=" in o_c and rc_m == 1 and "CHAN_NGUON_RONG" in o_m and "HỌ PHÉP THỬ" not in o_m,
               f"xoá {n} dòng · cũ thoát {rc_c} chạy hết {'HỌ PHÉP THỬ' in o_c} · mới thoát {rc_m} không chạy phép {'HỌ PHÉP THỬ' not in o_m}")
            rc, o = chay(xo_moi, mini, ["--den", den8, "--chi-cong"], BE, uv=True)
            ca("XO5", rc == 2 and "NGUON_XO_V11212=KHONG_DO_DUOC" in o, f"--den {den8} · thoát {rc}")

        # ── SS — bản tin đầu phiên đọc bản chép G6 (thư mục tạm trong docs, xoá ngay sau) ──
        thu_dir = os.path.join(REPO, "docs", "phien_29991231_thu_fu501")
        ten_ban = "g6_tong_ket_thang_20261201.txt"

        def ss(noi_dung: str | None) -> str:
            if noi_dung is not None:
                os.makedirs(thu_dir, exist_ok=True)
                ghi_an_toan(os.path.join(thu_dir, ten_ban), noi_dung)
            r = subprocess.run([sys.executable, "-B", os.path.join(BE, "_v10920_session_start.py")], capture_output=True, cwd=REPO,
                               env=dict(os.environ, PYTHONIOENCODING="utf-8"), timeout=300)
            o = r.stdout.decode("utf-8", "replace").replace("\r", "")      # Windows: tiến trình con in \r\n
            m = re.search(r"\n\[7\].*?(?=\n\[8\])", o, re.S)
            return m.group(0) if m else o[-1500:]
        try:
            k1 = ss(o_sach)
            ca("SS1", all(x[:50] in k1 for x in kim) and "KHÔNG ra kết luận" not in k1, f"in {sum(1 for x in kim if x[:50] in k1)}/{len(kim)} dòng ◆")
            k2 = ss(o_chan)
            ca("SS2", "KHÔNG ra kết luận: CHAN_NGUON_RONG" in k2, "cảnh báo CHAN có" if "CHAN_NGUON_RONG" in k2 else "KHÔNG có cảnh báo")
            that = open(sorted(p for p in __import__("glob").glob(os.path.join(REPO, "docs", "phien_2026*", "**", ten_ban), recursive=True))[-1],
                        encoding="utf-8").read()
            k4 = ss(that + "\n" + o_chan)
            ca("SS4", "KHÔNG ra kết luận: CHAN_NGUON_RONG" in k4 and "BT   3 miền" not in k4, "chỉ đọc lượt cuối" if "BT   3 miền" not in k4 else "đọc lẫn lượt cũ")
        finally:
            shutil.rmtree(thu_dir, ignore_errors=True)
        k3 = ss(None)
        brief = open(os.path.join(REPO, "docs", "_BRIEFING_DAU_PHIEN.txt"), encoding="utf-8", errors="replace").read().replace("\r", "")
        mb = re.search(r"\n\[7\].*?(?=\n\[8\])", brief, re.S)
        ca("SS3", bool(mb) and k3.strip() == mb.group(0).strip(), "khối [7] trùng bản tin đầu phiên cũ" if mb and k3.strip() == mb.group(0).strip()
           else f"khác — mới: {k3.strip()[:200]!r}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    so = [k for k in ket if not k.startswith("_")]
    dat = sum(ket[k]["dat"] for k in so)
    ghi_an_toan(OUT, json.dumps(ket, ensure_ascii=False, indent=1) + "\n")
    print(f"THU_CHAN_G6={'DAT' if dat == len(so) else 'TRUOT'} {dat}/{len(so)}")
    return 0 if dat == len(so) else 1


if __name__ == "__main__":
    sys.exit(main())
