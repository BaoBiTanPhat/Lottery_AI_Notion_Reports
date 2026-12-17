# -*- coding: utf-8 -*-
"""Dựng lại MB_WATCHDOG 17:55 trên BẢN CHÉP máy dev (chỉ thị 1712 mục 3) — KHÔNG đụng máy chủ, KHÔNG gọi AI.

Tệp này được bộ điều khiển `chay_thu_watchdog.py` chép vào `<bản chép>/web/backend/` rồi chạy tại đó.
`database.DB_PATH` suy từ vị trí mô-đun ⇒ trỏ vào `<bản chép>/data/lottery_ai.db`. Từ chối chạy nếu trỏ về kho thật.

    python thu_watchdog_ban_chep.py <KICH_BAN> <NGAY> <KHO_THAT>

Kịch bản (trạng thái DB đã được bộ điều khiển dựng sẵn trên bản chép; tệp này chỉ chạy hàm và ghi nhận):
    W0 W1 W2 W3 W4  → chạy `scheduler._run_mb_prediction_watchdog()` lúc giả 17:55:30
    T10             → chạy watchdog rồi `scheduler._run_t10_chot_job("MB")` lúc giả 17:55:40
Giả lập:
    · đồng hồ: `datetime.datetime` thay bằng lớp con có now() cố định (VN) — trước mọi import dự án;
    · mạng: socket.connect / create_connection ném lỗi;
    · AI: `scheduler._run_ai_models_predict` thay bằng hàm GHI NHẬN (không gọi hãng, không ghi dòng dự đoán);
    · `main.generate_final_bundle` bọc để GHI NHẬN lời gọi rồi chạy hàm THẬT trên bản chép.
In đúng một dòng `KQ=<json>`.
"""
from __future__ import annotations

import datetime as _dtmod
import json
import os
import socket
import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
KICH_BAN, NGAY, KHO_THAT = sys.argv[1], sys.argv[2], os.path.realpath(sys.argv[3])
if os.path.realpath(HERE).lower().startswith(KHO_THAT.lower()):
    print("KQ=" + json.dumps({"loi": "TU_CHOI: đang chạy trong kho thật"}))
    sys.exit(2)

_REAL = _dtmod.datetime
_VN = _dtmod.timezone(_dtmod.timedelta(hours=7))
_GIAY = 40 if KICH_BAN == "T10" else 30
_MOC_VN = _REAL.strptime(f"{NGAY} 17:55:{_GIAY:02d}", "%Y-%m-%d %H:%M:%S").replace(tzinfo=_VN)


class _GioGia(_REAL):
    @classmethod
    def now(cls, tz=None):
        m = _MOC_VN
        if tz is None:
            m = m.replace(tzinfo=None)  # máy dev đặt giờ VN ⇒ giờ trần = giờ VN
        else:
            m = m.astimezone(tz)
        return cls(m.year, m.month, m.day, m.hour, m.minute, m.second, m.microsecond, m.tzinfo)

    @classmethod
    def utcnow(cls):
        m = _MOC_VN.astimezone(_dtmod.timezone.utc).replace(tzinfo=None)
        return cls(m.year, m.month, m.day, m.hour, m.minute, m.second)

    @classmethod
    def today(cls):
        return cls.now()


sqlite3.register_adapter(_GioGia, lambda v: v.isoformat(" "))


def _bat_gio_gia() -> int:
    """Thay đồng hồ SAU khi đã nạp mã dự án + thư viện C (thay trước làm pandas/numpy kiểm cỡ kiểu thất bại).
    Thay cả `datetime.datetime` (cho `from datetime import datetime` cục bộ trong hàm) lẫn tên `datetime` đã nạp sẵn
    trong từng mô-đun."""
    for _ten in ("numpy", "pandas", "sklearn", "joblib"):
        try:
            __import__(_ten)
        except Exception:
            pass
    _dtmod.datetime = _GioGia
    n = 0
    for _m in list(sys.modules.values()):
        try:
            if getattr(_m, "datetime", None) is _REAL:
                setattr(_m, "datetime", _GioGia)
                n += 1
        except Exception:
            pass
    return n


def _chan_mang(*a, **k):
    raise OSError("MANG_BI_CHAN_TRONG_BO_THU")


socket.socket.connect = _chan_mang
socket.create_connection = _chan_mang
for _k in list(os.environ):
    if any(t in _k.upper() for t in ("API_KEY", "TOKEN", "SECRET")):
        os.environ.pop(_k, None)
os.environ["SESSION_SECRET"] = "ban-chep-thu-watchdog-khong-phai-bi-mat-that-0123456789"
sys.path.insert(0, HERE)

import database  # noqa: E402

_db = os.path.realpath(str(database.DB_PATH))
if _db.lower().startswith(KHO_THAT.lower()):
    print("KQ=" + json.dumps({"loi": "TU_CHOI: DB_PATH là kho thật"}))
    sys.exit(2)

con = sqlite3.connect(_db)
log_id_truoc = con.execute("SELECT COALESCE(MAX(id),0) FROM scheduler_logs").fetchone()[0]
con.close()

import scheduler  # noqa: E402

for _m in (database, scheduler):
    if os.path.realpath(_m.__file__).lower().startswith(KHO_THAT.lower()):
        print("KQ=" + json.dumps({"loi": f"TU_CHOI: {_m.__name__} nạp từ kho thật"}))
        sys.exit(2)

goi_ai: list = []
goi_bundle: list = []


def _ai_gia(target_region, date_str, run_source="auto_daily", **kw):
    goi_ai.append({"mien": target_region, "ngay": date_str, "run_source": run_source})
    return None


scheduler._run_ai_models_predict = _ai_gia

nap_main = "THAT"
try:
    import main as _main  # noqa: E402
    _that = _main.generate_final_bundle

    def _bundle_boc(date_str, region, notes=None):
        b = _that(date_str, region, notes=notes)
        goi_bundle.append({"mien": region, "notes": notes,
                           "bt": (b or {}).get("bach_thu") if isinstance(b, dict) else None,
                           "version": (b or {}).get("bundle_version") if isinstance(b, dict) else None,
                           "frozen": (b or {}).get("frozen_time_lock") if isinstance(b, dict) else None})
        return b

    _main.generate_final_bundle = _bundle_boc
except Exception as e:  # không nạp được main trên máy dev ⇒ ghi rõ, không giả kết quả
    nap_main = f"LOI: {type(e).__name__}: {str(e)[:200]}"

so_mo_dun_doi_gio = _bat_gio_gia()
loi_chay = None
try:
    scheduler._run_mb_prediction_watchdog()
    if KICH_BAN == "T10":
        scheduler._run_t10_chot_job("MB")
except Exception as e:
    loi_chay = f"{type(e).__name__}: {str(e)[:300]}"

con = sqlite3.connect(_db)
con.row_factory = sqlite3.Row
logs = [dict(job=r["job_name"], muc=r["log_level"], tin=(r["message"] or "")[:230])
        for r in con.execute("SELECT job_name, log_level, message FROM scheduler_logs WHERE id>? ORDER BY id", (log_id_truoc,))
        if (r["job_name"] in ("mb_watchdog", "ai_predict", "t10_chot") or "MB" in (r["message"] or ""))]
fb = con.execute("SELECT COUNT(*), MAX(bach_thu), MAX(bundle_version) FROM final_bundles WHERE date=? AND region='MB'",
                 (NGAY,)).fetchone()
dad = con.execute("SELECT prediction_completed, ai_chain_rows, final_bundle_exists, notes FROM draw_availability_daily "
                  "WHERE date=? AND region='MB'", (NGAY,)).fetchone()
con.close()
print("KQ=" + json.dumps({
    "kich_ban": KICH_BAN, "ngay": NGAY, "gio_gia_vn": _MOC_VN.strftime("%H:%M:%S"), "nap_main": nap_main,
    "so_mo_dun_doi_gio": so_mo_dun_doi_gio, "kiem_gio_gia": scheduler.datetime.now(scheduler.VN_TZ).strftime("%H:%M:%S")
    if hasattr(scheduler, "VN_TZ") else _dtmod.datetime.now().strftime("%H:%M:%S"),
    "loi_chay": loi_chay, "goi_ai_gia": goi_ai, "goi_bundle": goi_bundle,
    "bundle_MB_sau": {"so_dong": fb[0], "bt": fb[1], "version": fb[2]},
    "draw_availability_MB": dict(dad) if dad else None,
    "log_moi": logs[:40], "so_log_moi": len(logs),
}, ensure_ascii=False))
