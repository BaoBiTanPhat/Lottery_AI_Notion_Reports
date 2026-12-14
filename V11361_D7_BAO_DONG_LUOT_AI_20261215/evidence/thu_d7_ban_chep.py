"""FU-493 D7 (QD-102) — thử script báo động lượt AI `web/backend/_v20261215_canh_bao_luot_ai.py` trên DB TẠM (không chạm DB thật).

Dựng lại các ca của biên bản F05 §5 (F3a chết sau 1 dòng AI · F3c chạy lại bị chặn · F3d chết trước dòng đầu · F3e chết rồi chạy lại trọn ·
F3g lưới đỡ MB bỏ qua) + các ca biên: còn trong lease · không có lượt nào · FAILED_RETRYABLE · dòng ghi SAU thời điểm phán · dòng shadow ·
dòng ngày khác · chưa tới giờ phán · chạy lại cùng trạng thái (chống trùng) · tự đóng AI_RUN_SLOW · chế độ chỉ đọc.

Thử đột biến (RM-15): chép script, làm hỏng một chỗ (bỏ lease · bỏ lọc thời điểm · bỏ lọc shadow), chạy lại bộ ca ⇒ phải có ca TRƯỢT.

Chạy: python docs/phien_20261206/chi_thi_1512/d7/thu_d7_ban_chep.py      ⇒ dòng cuối THU_D7=DAT
"""
from __future__ import annotations

import contextlib
import datetime as dt
import importlib.util
import io
import sqlite3
import sys
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parents[4]
BE = GOC / "web" / "backend"
SCRIPT = BE / "_v20261215_canh_bao_luot_ai.py"
sys.path.insert(0, str(BE))
NGAY = "2026-12-14"
VN = dt.timezone(dt.timedelta(hours=7))

LUOC_DO = [
    """CREATE TABLE scheduler_logs (id INTEGER PRIMARY KEY AUTOINCREMENT, log_time TEXT DEFAULT CURRENT_TIMESTAMP,
       log_level TEXT DEFAULT 'INFO', message TEXT NOT NULL, job_name TEXT, region TEXT, date_str TEXT)""",
    """CREATE TABLE system_alerts (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT NOT NULL, alert_type TEXT NOT NULL,
       severity TEXT NOT NULL DEFAULT 'WARNING', message TEXT NOT NULL, resolved INTEGER DEFAULT 0, resolved_at TEXT,
       created_at TEXT DEFAULT CURRENT_TIMESTAMP, UNIQUE(date, alert_type, message))""",
    """CREATE TABLE final_bundles (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT NOT NULL, region TEXT NOT NULL,
       bach_thu TEXT NOT NULL, lo2 TEXT NOT NULL, created_at TEXT DEFAULT (datetime('now','localtime')), UNIQUE(date, region))""",
    """CREATE TABLE predictions (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, target_region TEXT, ai_model TEXT,
       main_numbers TEXT, run_source TEXT, created_at TEXT)""",
]


def utc(gio_vn: str, ngay: str = NGAY) -> str:
    t = dt.datetime.strptime(f"{ngay} {gio_vn}", "%Y-%m-%d %H:%M:%S").replace(tzinfo=VN)
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


class Db:
    def __init__(self, thu_muc: Path, ten: str):
        self.p = thu_muc / f"{ten}.db"
        c = sqlite3.connect(self.p)
        for s in LUOC_DO:
            c.execute(s)
        c.commit()
        c.close()

    def _x(self, sql, args):
        c = sqlite3.connect(self.p)
        c.execute(sql, args)
        c.commit()
        c.close()

    def dau(self, mien, gio_vn, state, run_id, ngay=NGAY, src="ai_chain"):
        self._x("INSERT INTO scheduler_logs (log_time, message, job_name, region, date_str) VALUES (?,?,?,?,?)",
                (utc(gio_vn, ngay), f"[AI_ONCE_DAILY_ATTEMPT] {mien} {ngay}: source={src} state={state} run_id={run_id}",
                 "ai_predict", mien, ngay))

    def log(self, mien, gio_vn, msg, job="ai_predict", ngay=NGAY):
        self._x("INSERT INTO scheduler_logs (log_time, message, job_name, region, date_str) VALUES (?,?,?,?,?)",
                (utc(gio_vn, ngay), msg, job, mien, ngay))

    def du_doan(self, mien, model, gio_vn, src="ai_chain", so='["12","34"]', ngay=NGAY):
        self._x("INSERT INTO predictions (date, target_region, ai_model, main_numbers, run_source, created_at) VALUES (?,?,?,?,?,?)",
                (ngay, mien, model, so, src, f"{ngay}T{gio_vn}+07:00"))

    def bundle(self, mien, gio_vn, ngay=NGAY):
        self._x("INSERT INTO final_bundles (date, region, bach_thu, lo2, created_at) VALUES (?,?,?,?,?)",
                (ngay, mien, "12", "[]", f"{ngay} {gio_vn}"))

    def xong(self, mien, bat_dau, ket_thuc, run_id):
        """Một lượt bình thường: RUNNING → 3 AI + combo → bundle → SUCCESS."""
        self.dau(mien, bat_dau, "RUNNING", run_id)
        for m in ("claude-opus-4-6", "gemini-2.5-flash", "gpt-oss-120b", "combo-super"):
            self.du_doan(mien, m, ket_thuc)
        self.bundle(mien, ket_thuc)
        self.dau(mien, ket_thuc, "SUCCESS", run_id)

    def canh_bao(self):
        c = sqlite3.connect(self.p)
        r = c.execute("SELECT alert_type, severity, message, resolved FROM system_alerts ORDER BY id").fetchall()
        c.close()
        return r


def nap_module(nguon: str, ten: str):
    tam = Path(tempfile.mkdtemp(prefix="d7mod_")) / f"{ten}.py"
    tam.write_bytes(nguon.encode("utf-8"))
    spec = importlib.util.spec_from_file_location(ten, tam)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def chay(mod, db: Db, luc: str, chi_doc=False) -> str:
    buf = io.StringIO()
    argv = ["--db", str(db.p), "--luc", f"{NGAY} {luc}"] + (["--chi-doc"] if chi_doc else [])
    with contextlib.redirect_stdout(buf):
        rc = mod.main(argv)
    assert rc == 0, f"thoát {rc}"
    return buf.getvalue()


def bo_ca(mod, thu_muc: Path):
    """Trả list (mã ca, đạt?, ghi chú)."""
    kq = []

    def ca(ma, dieu_kien, ghi_chu=""):
        kq.append((ma, bool(dieu_kien), ghi_chu))

    def nen(ten):  # MN + MT chạy bình thường, chỉ MB thay đổi theo ca
        d = Db(thu_muc, ten)
        d.xong("MN", "05:15:00", "05:16:40", "MN1")
        d.xong("MT", "16:36:00", "16:38:30", "MT1")
        return d

    # C1 — cả ba miền chạy trọn ⇒ không cảnh báo nào
    d = nen("c1"); d.xong("MB", "17:30:05", "17:32:40", "MB1")
    out = chay(mod, d, "18:10")
    ca("C1_xong_ca_ba", d.canh_bao() == [] and "MN=XONG MT=XONG MB=XONG" in out, out.strip().splitlines()[-1])

    # C2 — F3a: chết sau dòng AI thứ nhất (claude), phán lúc 17:53
    d = nen("c2"); d.dau("MB", "17:30:05", "RUNNING", "MB1"); d.du_doan("MB", "claude-opus-4-6", "17:31:10")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C2_F3a_chet_sau_1_dong", len(cb) == 1 and cb[0][0] == "AI_RUN_DIED" and cb[0][1] == "CRITICAL"
       and cb[0][2].startswith("MB ") and "AI đã lưu 1/3" in cb[0][2] and "combo-super chưa có" in cb[0][2]
       and "bundle chưa có" in cb[0][2] and "run_id=MB1" in cb[0][2] and "17:30:05" in cb[0][2], cb)
    # C3 — cron chạy lại lúc 18:10, có thêm nhật ký lưới đỡ 17:55 (câu «dấu gần nhất» đổi) ⇒ KHÔNG thêm dòng cho cùng sự cố
    d.log("MB", "17:55:00", "✅ [MB_WATCHDOG] 2026-12-14: MB upstream OK", job="mb_watchdog")
    chay(mod, d, "18:10")
    ca("C3_chong_trung_theo_su_co", len(d.canh_bao()) == 1, d.canh_bao())

    # C4 — F3c: chạy lại sau lease bị chặn vì đã có dòng AI ⇒ câu nêu dấu chặn
    d = nen("c4"); d.dau("MB", "17:30:05", "RUNNING", "MB1"); d.du_doan("MB", "claude-opus-4-6", "17:31:10")
    d.log("MB", "17:42:00", "🚫 [AI_ONCE_DAILY_BLOCK] MB (2026-12-14): token/provider AI already attempted today "
                             "(token_prediction_rows=1). Owner contract: no manual refill")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C4_F3c_bi_chan", len(cb) == 1 and cb[0][0] == "AI_RUN_DIED" and "AI_ONCE_DAILY_BLOCK" in cb[0][2]
       and "token_prediction_rows=1" in cb[0][2], cb)

    # C5 — F3d: chết trước dòng AI đầu
    d = nen("c5"); d.dau("MB", "17:30:05", "RUNNING", "MB1")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C5_F3d_chet_0_dong", len(cb) == 1 and cb[0][0] == "AI_RUN_DIED" and "AI đã lưu 0/3" in cb[0][2], cb)

    # C6 — F3e: chết rồi cron dự phòng 17:42 chạy trọn ⇒ INFO AI_RUN_RECOVERED (đo tần suất chết)
    d = nen("c6"); d.dau("MB", "17:30:05", "RUNNING", "MB1"); d.xong("MB", "17:42:00", "17:44:30", "MB2")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C6_F3e_chet_roi_chay_lai_tron", len(cb) == 1 and cb[0][0] == "AI_RUN_RECOVERED" and cb[0][1] == "INFO"
       and "run_id=MB1" in cb[0][2] and "AI đã lưu 3/3" in cb[0][2], cb)

    # C7 — F3g: lưới đỡ 17:55 bỏ qua «already in progress», T-chốt chốt bundle chỉ từ ML ⇒ lượt 18:10 vẫn CHET, nêu dấu lưới đỡ
    d = nen("c7"); d.dau("MB", "17:30:05", "RUNNING", "MB1")
    d.log("MB", "17:55:00", "⏳ [MB_WATCHDOG] 2026-12-14: MB AI chain already in progress; no duplicate run", job="mb_watchdog")
    d.bundle("MB", "17:55:30")
    chay(mod, d, "18:10"); cb = d.canh_bao()
    ca("C7_F3g_luoi_do_bo_qua", len(cb) == 1 and cb[0][0] == "AI_RUN_DIED" and "MB_WATCHDOG" in cb[0][2]
       and "bundle có" in cb[0][2], cb)

    # C8 — còn trong lease lúc phán ⇒ WARNING AI_RUN_SLOW; về SUCCESS rồi lượt 18:10 tự đóng
    d = nen("c8"); d.dau("MB", "17:47:00", "RUNNING", "MB1")
    chay(mod, d, "17:53"); cb1 = d.canh_bao()
    for m in ("claude-opus-4-6", "gemini-2.5-flash", "gpt-oss-120b", "combo-super"):
        d.du_doan("MB", m, "17:55:10")
    d.bundle("MB", "17:55:20"); d.dau("MB", "17:55:30", "SUCCESS", "MB1")
    chay(mod, d, "18:10"); cb2 = d.canh_bao()
    ca("C8_dang_chay_roi_tu_dong", len(cb1) == 1 and cb1[0][0] == "AI_RUN_SLOW" and cb1[0][1] == "WARNING" and cb1[0][3] == 0
       and len(cb2) == 1 and cb2[0][3] == 1, (cb1, cb2))

    # C9 — MT không có lượt nào (upstream chặn) ⇒ CRITICAL AI_RUN_NOT_STARTED nêu dấu AI_TOKEN_STATE
    d = Db(thu_muc, "c9"); d.xong("MN", "05:15:00", "05:16:40", "MN1")
    d.log("MT", "16:42:00", "[AI_TOKEN_STATE] MT 2026-12-14: state=BLOCKED_PRECONDITION run_id=MTx source=fallback reason=upstream")
    chay(mod, d, "16:53"); cb = d.canh_bao()
    ca("C9_khong_co_luot", len(cb) == 1 and cb[0][0] == "AI_RUN_NOT_STARTED" and cb[0][2].startswith("MT ")
       and "BLOCKED_PRECONDITION" in cb[0][2], cb)

    # C10 — FAILED_RETRYABLE ⇒ AI_RUN_FAILED
    d = nen("c10"); d.dau("MB", "17:30:05", "RUNNING", "MB1"); d.dau("MB", "17:30:50", "FAILED_RETRYABLE", "MB1")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C10_failed_retryable", len(cb) == 1 and cb[0][0] == "AI_RUN_FAILED", cb)

    # C11 — cửa sổ thời điểm: SUCCESS + dòng AI ghi SAU 17:53 không được thấy khi phán 17:53
    d = nen("c11"); d.dau("MB", "17:30:05", "RUNNING", "MB1"); d.du_doan("MB", "gpt-oss-120b", "17:57:00")
    d.dau("MB", "17:58:00", "SUCCESS", "MB1")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C11_cua_so_thoi_diem", len(cb) == 1 and cb[0][0] == "AI_RUN_DIED" and "AI đã lưu 0/3" in cb[0][2], cb)

    # C12 — dòng shadow không tính là dòng AI đã lưu
    d = nen("c12"); d.dau("MB", "17:30:05", "RUNNING", "MB1"); d.du_doan("MB", "claude-opus-4-6", "17:31:00", src="shadow_auto_eval")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C12_bo_shadow", len(cb) == 1 and "AI đã lưu 0/3" in cb[0][2], cb)

    # C13 — dấu / dòng của NGÀY KHÁC không lọt sang
    d = nen("c13"); d.dau("MB", "17:30:05", "RUNNING", "MB1")
    d.dau("MB", "17:32:00", "SUCCESS", "MB0", ngay="2026-12-13"); d.du_doan("MB", "claude-opus-4-6", "17:31:00", ngay="2026-12-13")
    chay(mod, d, "17:53"); cb = d.canh_bao()
    ca("C13_ngay_khac", len(cb) == 1 and cb[0][0] == "AI_RUN_DIED" and "AI đã lưu 0/3" in cb[0][2], cb)

    # C14 — chưa tới giờ phán: 16:40 chỉ phán MN; MB chết sẵn cũng chưa báo
    d = nen("c14"); d.dau("MB", "05:20:00", "RUNNING", "MBsom")
    out = chay(mod, d, "16:40")
    ca("C14_chua_toi_gio_phan", d.canh_bao() == [] and "MT: chưa tới giờ phán" in out and "MB: chưa tới giờ phán" in out
       and "MN=XONG" in out, out.strip().splitlines()[-1])

    # C15 — chế độ chỉ đọc không ghi
    d = nen("c15"); d.dau("MB", "17:30:05", "RUNNING", "MB1")
    out = chay(mod, d, "17:53", chi_doc=True)
    ca("C15_chi_doc", d.canh_bao() == [] and "MB=CHET" in out, out.strip().splitlines()[-1])

    # C16 — dấu định dạng cũ (không state=) coi như đã tiêu suất ⇒ không báo (khớp scheduler)
    d = nen("c16"); d.log("MB", "17:30:05", "[AI_ONCE_DAILY_ATTEMPT] MB 2026-12-14: source=ai_chain")
    chay(mod, d, "17:53")
    ca("C16_dau_cu", d.canh_bao() == [], d.canh_bao())
    return kq


DOT_BIEN = [
    ("bo_lease", "LEASE_GIAY = 600 ", "LEASE_GIAY = 10**9 "),
    ("bo_loc_thoi_diem", "AND message LIKE ? AND log_time<=? ORDER BY log_time, id\", (ngay, mien, DAU, luc_utc)",
     "AND message LIKE ? AND log_time<=? ORDER BY log_time, id\", (ngay, mien, DAU, '9999')"),
    ("bo_loc_shadow", "AND COALESCE(run_source,'') NOT LIKE '%shadow%' ", ""),
    ("bo_chong_trung_su_co", "    if con_rw.execute(\"SELECT 1 FROM system_alerts WHERE date=? AND alert_type=? AND message LIKE ? LIMIT 1\",",
     "    if False and con_rw.execute(\"SELECT 1 FROM system_alerts WHERE date=? AND alert_type=? AND message LIKE ? LIMIT 1\","),
]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    nguon = SCRIPT.read_text(encoding="utf-8")
    tm = Path(tempfile.mkdtemp(prefix="d7thu_"))
    print(f"=== THỬ D7 trên DB tạm ({tm}) · script {SCRIPT.name} ===")
    (tm / "sach").mkdir()
    sach = bo_ca(nap_module(nguon, "d7_sach"), tm / "sach")
    dat_sach = all(ok for _, ok, _ in sach)
    for ma, ok, gc in sach:
        print(f"  {'ĐẠT ' if ok else 'TRƯỢT'} {ma}" + ("" if ok else f" — {gc}"))
    print(f"BẢN SẠCH: {sum(ok for _, ok, _ in sach)}/{len(sach)}")
    bat_duoc = 0
    for ten, cu, moi in DOT_BIEN:
        if cu not in nguon:
            print(f"  ĐỘT BIẾN {ten}: KHÔNG tìm thấy chuỗi gốc — bộ thử lỗi thời")
            continue
        (tm / ten).mkdir()
        try:
            kq = bo_ca(nap_module(nguon.replace(cu, moi, 1), f"d7_{ten}"), tm / ten)
            truot = [ma for ma, ok, _ in kq if not ok]
        except Exception as e:
            truot = [f"ngoại lệ {type(e).__name__}"]
        print(f"  ĐỘT BIẾN {ten}: {'BẮT ĐƯỢC' if truot else 'LỌT'} — ca trượt {truot}")
        bat_duoc += bool(truot)
    dat = dat_sach and bat_duoc == len(DOT_BIEN)
    print(f"ĐỘT BIẾN BẮT ĐƯỢC: {bat_duoc}/{len(DOT_BIEN)}")
    print(f"THU_D7={'DAT' if dat else 'KHONG_DAT'}")
    return 0 if dat else 1


if __name__ == "__main__":
    sys.exit(main())
