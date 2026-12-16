# -*- coding: utf-8 -*-
"""FU-539 · QD-105 (3) — ĐO thời gian một lần gọi database.save_lottery_result trên mã gốc và mã K1-DB (máy dev, bản chép, không mạng).

Ba phép đo, mỗi bản mã một cây thư mục tạm riêng (dựng bằng dung_ban của thu_nhieu_tien_trinh_539.py), DB rỗng theo lược đồ production + WAL:
  1. ghi_moi     : 200 lần ghi hàng MỚI (200 ngày khác nhau, MN, Long An), tuần tự, một tiến trình.
  2. ghi_da_co   : 200 lần ghi lại đúng các hàng đó (mã gốc: INSERT OR REPLACE ghi đè · K1-DB: từ chối «da_co_hang»).
  3. tranh_chap  : HAI tiến trình cùng bắt đầu (chờ chung một tệp hiệu), mỗi tiến trình 100 lần ghi hàng mới ⇒ đo thời gian chờ khi giành quyền ghi.
Mỗi lần gọi đo bằng time.perf_counter; báo trung vị · p95 · lớn nhất (ms). Đây là số trên MÁY DEV (ổ cứng máy dev), không phải số máy chủ.

    python -B do_thoi_gian_ghi_539.py   ⇒ do_thoi_gian_ghi_539_out.json + in bảng ra màn hình
"""
import contextlib
import io
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

N_TUAN_TU = 200
N_TRANH = 100


def _tk(ds):
    ds = sorted(ds)
    if not ds:
        return {}
    p95 = ds[min(len(ds) - 1, int(round(0.95 * (len(ds) - 1))))]
    return {"n": len(ds), "trung_vi_ms": round(statistics.median(ds), 3), "p95_ms": round(p95, 3), "lon_nhat_ms": round(ds[-1], 3)}


def _nap(tam, dung_db):
    be = os.path.join(tam, "web", "backend")
    os.chdir(be)
    sys.path.insert(0, be)
    db = os.path.join(tam, "data", "lottery_ai.db")
    import thu_nhieu_tien_trinh_539 as H
    if dung_db:
        H._dung_db(db)
    with contextlib.redirect_stdout(io.StringIO()):
        import database as DB
        assert os.path.abspath(str(DB.DB_PATH)) == os.path.abspath(db), DB.DB_PATH
        if dung_db:
            DB.init_db()
    return DB


def _ngay(i):
    import datetime as d
    return (d.date(2025, 1, 1) + d.timedelta(days=i)).isoformat()


def con_tuan_tu(tam):
    DB = _nap(tam, True)
    prizes = {"G8": ["12"], "DB": ["123456"]}
    moi, da_co, kq_moi, kq_da_co = [], [], [], []
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for i in range(N_TUAN_TU):
            t = time.perf_counter()
            r = DB.save_lottery_result(_ngay(i), "MN", "Long An", prizes, "56", "12")
            moi.append((time.perf_counter() - t) * 1000)
            kq_moi.append(r)
        for i in range(N_TUAN_TU):
            t = time.perf_counter()
            r = DB.save_lottery_result(_ngay(i), "MN", "Long An", prizes, "56", "12")
            da_co.append((time.perf_counter() - t) * 1000)
            kq_da_co.append(r)
    con = DB.get_connection()
    so_hang = con.execute("SELECT COUNT(*) FROM lottery_results").fetchone()[0]
    con.close()
    print(json.dumps({"ghi_moi": _tk(moi), "ghi_da_co": _tk(da_co), "so_hang_cuoi": so_hang,
                      "tra_ve_ghi_moi": sorted({str(x) for x in kq_moi}), "tra_ve_ghi_da_co": sorted({str(x) for x in kq_da_co})}))


def con_tranh(tam, khoi, hieu):
    DB = _nap(tam, False)
    prizes = {"G8": ["12"], "DB": ["123456"]}
    ds, loi = [], []
    while not os.path.exists(hieu):
        time.sleep(0.001)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for i in range(N_TRANH):
            t = time.perf_counter()
            try:
                DB.save_lottery_result(_ngay(1000 + khoi * N_TRANH + i), "MN", "Long An", prizes, "56", "12")
            except Exception as e:  # noqa: BLE001
                loi.append(f"{type(e).__name__}: {e}")
            ds.append((time.perf_counter() - t) * 1000)
    print(json.dumps({"ds": ds, "loi": loi}))


def _chay(args):
    p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__)] + args, capture_output=True, timeout=600)
    out = p.stdout.decode("utf-8", "replace").strip().splitlines()
    if p.returncode != 0 or not out:
        raise RuntimeError(f"tiến trình con lỗi rc={p.returncode}: {p.stderr.decode('utf-8', 'replace')[-800:]}")
    return json.loads(out[-1])


def cha():
    import thu_nhieu_tien_trinh_539 as H
    TB = H.TB
    kq = {"ghi_chu": "máy dev, bản chép, DB rỗng lược đồ production + WAL; số ms là thời gian một lần gọi save_lottery_result", "ban": {}}
    tams = []
    try:
        for ban in ("goc", "k1db"):
            tam = tempfile.mkdtemp(prefix="thu539mp_do_")
            tams.append(tam)
            sh = H.dung_ban(tam, ban)
            r = _chay(["--tuan-tu", tam])
            hieu = os.path.join(tam, "hieu_bat_dau")
            ps = [subprocess.Popen([sys.executable, "-B", os.path.abspath(__file__), "--tranh", tam, str(k), hieu],
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE) for k in (0, 1)]
            time.sleep(3.0)
            os.close(os.open(hieu, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            ds, loi = [], []
            for p in ps:
                o, e = p.communicate(timeout=600)
                if p.returncode != 0:
                    raise RuntimeError(e.decode("utf-8", "replace")[-800:])
                j = json.loads(o.decode("utf-8").strip().splitlines()[-1])
                ds += j["ds"]
                loi += j["loi"]
            r["tranh_chap_2_tien_trinh"] = _tk(ds)
            r["tranh_chap_loi"] = loi
            r["sha"] = sh
            kq["ban"][ban] = r
    finally:
        xoa = 0
        for t in tams:
            shutil.rmtree(t, ignore_errors=True)
            xoa += 0 if os.path.exists(t) else 1
        kq["thu_muc_tam_da_xoa"] = f"{xoa}/{len(tams)}"
    TB.ghi_an_toan(os.path.join(HERE, "do_thoi_gian_ghi_539_out.json"), json.dumps(kq, ensure_ascii=False, indent=1) + "\n")
    for ban, r in kq["ban"].items():
        print(f"{ban:5s} ghi_moi {r['ghi_moi']} · ghi_da_co {r['ghi_da_co']} (trả về {r['tra_ve_ghi_da_co']}) · "
              f"tranh_chap {r['tranh_chap_2_tien_trinh']} · lỗi {len(r['tranh_chap_loi'])} · hàng cuối {r['so_hang_cuoi']}")
    print("thư mục tạm đã xoá:", kq["thu_muc_tam_da_xoa"])


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) > 1 and sys.argv[1] == "--tuan-tu":
        con_tuan_tu(sys.argv[2])
    elif len(sys.argv) > 1 and sys.argv[1] == "--tranh":
        con_tranh(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    else:
        cha()
