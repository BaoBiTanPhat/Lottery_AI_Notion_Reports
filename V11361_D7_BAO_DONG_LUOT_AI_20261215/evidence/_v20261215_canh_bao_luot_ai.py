"""FU-493 D7 (QD-102 · 15/12/2026) — BÁO ĐỘNG LƯỢT AI CHÍNH THỨC CHẾT GIỮA CHỪNG / CHƯA XONG / KHÔNG CHẠY.

Vì sao (biên bản F05 `docs/phien_20261206/chi_thi_1412/fu493/BIEN_BAN_F05_20261215.md` §5, thử trên bản chép 15/12 00:38–00:58):
tiến trình chết giữa lượt AI để lại dấu `[AI_ONCE_DAILY_ATTEMPT] … state=RUNNING` mà không có `state=SUCCESS`. Hết lease 10 phút, lượt
chạy lại hoặc bị phép chặn trong ngày dừng (đã có dòng AI ⇒ mất 2/3 phiếu AI + combo-super cả ngày — F3c), hoặc bị lưới đỡ MB bỏ qua
vì tưởng chuỗi «đang chạy» (F3g) — chỉ để lại một dòng WARNING nhật ký, KHÔNG có cảnh báo nào. Cảnh báo thiếu model sẵn có
(`scheduler._v11210_bao_thieu_model`, loại OFFICIAL_MODEL_MISSING) chạy lúc kiểm kết quả — SAU giờ xổ — và không nói nguyên nhân, nên
đọc như model rơi vì hãng.

Vì sao là script đứng riêng chạy bằng cron, không đặt trong `scheduler.py`: ca cần báo chính là lúc tiến trình dịch vụ chết; bộ báo nằm
trong tiến trình đó sẽ chết theo.

CHỈ BÁO, KHÔNG ĐỔI HÀNH VI: không gọi model, không chạy lại, không gỡ phép chặn (D6 · D8 chờ owner). Đọc `scheduler_logs` ·
`predictions` · `final_bundles`; ghi DUY NHẤT bảng `system_alerts` — INSERT OR IGNORE (UNIQUE(date, alert_type, message) chống trùng khi
cron chạy lại với cùng trạng thái) và tự đóng cảnh báo AI_RUN_SLOW của chính nó khi lượt đó về SUCCESS.

Phán từng miền, chỉ khi đã qua giờ phán của miền đó:
  XONG        có state=SUCCESS                                          ⇒ không báo (trừ có lượt chết trước đó ⇒ INFO AI_RUN_RECOVERED)
  CHET        lượt mới nhất RUNNING quá lease 10 phút, không SUCCESS    ⇒ CRITICAL AI_RUN_DIED
  HONG        lượt mới nhất FAILED_RETRYABLE, không SUCCESS             ⇒ CRITICAL AI_RUN_FAILED
  DANG_CHAY   lượt mới nhất RUNNING còn trong lease                     ⇒ WARNING  AI_RUN_SLOW (tự đóng khi về SUCCESS)
  CHUA_CHAY   không có dấu RUNNING nào                                  ⇒ CRITICAL AI_RUN_NOT_STARTED

Giờ phán (giờ VN) MN 05:30 · MT 16:53 · MB 17:53 — từ thời lượng đo 45 lượt 30/11→14/12 (`fu493/do_thoi_luong_ai.py`): MN bắt đầu 05:15,
dài 39–138 s · MT bắt đầu 16:33–16:42, dài 36–223 s · MB bắt đầu 17:30–17:32, dài 42–202 s; cron dự phòng MT 16:42 · MB 17:42 ⇒ lease
cuối hết 16:52 · 17:52. Cron chạy 05:30 · 16:53 · 17:53 · 18:10; mỗi lượt xét MỌI miền đã qua giờ phán (lượt 18:10 xét lại MB sau lưới
đỡ 17:55 và xét lại MT nếu 16:53 còn «đang chạy»).

Giờ (CLAUDE.md §55): scheduler_logs.log_time naive UTC · predictions.created_at ISO +07:00 · final_bundles.created_at naive giờ VN ·
system_alerts.created_at để mặc định CURRENT_TIMESTAMP (UTC, như mọi writer khác của bảng). Phép phát lại một thời điểm cũ (--luc) chỉ
tính dòng có mặt TRƯỚC thời điểm đó.

Dùng:
  python _v20261215_canh_bao_luot_ai.py                                   # cron: phán theo giờ hiện tại, ghi system_alerts
  python _v20261215_canh_bao_luot_ai.py --chi-doc                         # in phán, không ghi
  python _v20261215_canh_bao_luot_ai.py --db <bản chép> --luc "2026-12-14 18:10" --chi-doc
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB_PATH = ROOT / "data" / "lottery_ai.db"
sys.path.insert(0, str(Path(__file__).resolve().parent))

VN = dt.timezone(dt.timedelta(hours=7))
LEASE_GIAY = 600                                      # trùng scheduler._owner_ai_token_attempt_exists._LEASE_GIAY
GIO_PHAN = {"MN": "05:30", "MT": "16:53", "MB": "17:53"}
HAN = {"MN": "15:45", "MT": "16:58", "MB": "17:58"}   # §55 hạn output cuối
LOAI = {
    "CHET": ("AI_RUN_DIED", "CRITICAL"),
    "HONG": ("AI_RUN_FAILED", "CRITICAL"),
    "DANG_CHAY": ("AI_RUN_SLOW", "WARNING"),
    "CHUA_CHAY": ("AI_RUN_NOT_STARTED", "CRITICAL"),
    "XONG_SAU_CHET": ("AI_RUN_RECOVERED", "INFO"),
}
DAU = "[AI_ONCE_DAILY_ATTEMPT]%"
_RE_STATE = re.compile(r"state=([A-Z_]+)")
_RE_RUN = re.compile(r"run_id=(\S+)")
_DAU_GAN_NHAT = ("AI_ONCE_DAILY_BLOCK", "[AI_TOKEN_STATE]", "DUPLICATE_PREDICT_PREVENTED", "[MB_WATCHDOG]")


def roster(mien: str):
    """(danh sách AI token được bỏ phiếu ở miền, có combo-super không) — đọc model_registry, không đoán (RM-10)."""
    try:
        import model_registry as mr
        du = set(mr.get_output_eligible_ids(mien))
        return sorted(du & set(mr.TOKEN_MODELS)), ("combo-super" in du)
    except Exception as e:  # không đọc được roster vẫn phán được theo dấu — chỉ thiếu phần đếm dòng
        print(f"⚠️ không đọc được roster {mien}: {e}")
        return None, True


def _utc_naive(luc_vn: dt.datetime) -> str:
    return luc_vn.astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


def _gio_vn(log_time_utc: str) -> str:
    try:
        t = dt.datetime.strptime(str(log_time_utc)[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc)
        return t.astimezone(VN).strftime("%H:%M:%S")
    except Exception:
        return str(log_time_utc)


def phan_xet(con: sqlite3.Connection, ngay: str, mien: str, luc_vn: dt.datetime) -> dict:
    """Phán một miền-ngày tại thời điểm luc_vn (chỉ dòng có mặt trước thời điểm đó)."""
    luc_utc = _utc_naive(luc_vn)
    luc_vn_s = luc_vn.strftime("%Y-%m-%d %H:%M:%S")
    dong = con.execute(
        "SELECT id, log_time, message FROM scheduler_logs WHERE date_str=? AND region=? AND job_name='ai_predict' "
        "AND message LIKE ? AND log_time<=? ORDER BY log_time, id", (ngay, mien, DAU, luc_utc)).fetchall()
    luot: dict = {}            # run_id -> {"bat_dau": log_time RUNNING, "ket": SUCCESS | FAILED_RETRYABLE | None}
    thu_tu: list = []
    co_success = co_cu = False
    for _id, lt, msg in dong:
        msg = msg or ""
        m_st = _RE_STATE.search(msg)
        if not m_st:
            co_cu = True       # dấu định dạng cũ (trước V11136) — scheduler coi là đã tiêu suất
            continue
        st = m_st.group(1)
        m_run = _RE_RUN.search(msg)
        rid = m_run.group(1) if m_run else f"khong_run_id_{_id}"
        if st == "RUNNING":
            if rid not in luot:
                thu_tu.append(rid)
            luot[rid] = {"bat_dau": lt, "ket": None}
        elif st in ("SUCCESS", "FAILED_RETRYABLE"):
            if st == "SUCCESS":
                co_success = True
            if rid in luot:
                luot[rid]["ket"] = st
    chet_truoc = [r for r in thu_tu if luot[r]["ket"] is None]
    kq = {"mien": mien, "ngay": ngay, "luc": luc_vn.strftime("%Y-%m-%d %H:%M"), "so_luot": len(thu_tu)}
    if co_success or co_cu:
        # có SUCCESS ⇒ lượt RUNNING nào không có kết của chính nó (mà không phải lượt cuối còn trong lease) là lượt đã chết rồi chạy lại
        kq["trang_thai"] = "XONG_SAU_CHET" if (co_success and chet_truoc) else "XONG"
        if kq["trang_thai"] == "XONG_SAU_CHET":
            kq["run_id"] = chet_truoc[0]
            kq["bat_dau"] = _gio_vn(luot[chet_truoc[0]]["bat_dau"])
    elif not thu_tu:
        kq["trang_thai"] = "CHUA_CHAY"
    else:
        rid = thu_tu[-1]
        kq["run_id"] = rid
        kq["bat_dau"] = _gio_vn(luot[rid]["bat_dau"])
        if luot[rid]["ket"] == "FAILED_RETRYABLE":
            kq["trang_thai"] = "HONG"
        else:
            tuoi = con.execute("SELECT CAST((julianday(?) - julianday(?)) * 86400 AS INTEGER)",
                               (luc_utc, luot[rid]["bat_dau"])).fetchone()[0]
            kq["tuoi_giay"] = tuoi
            kq["trang_thai"] = "DANG_CHAY" if (tuoi is not None and tuoi < LEASE_GIAY) else "CHET"
    if kq["trang_thai"] == "XONG":
        return kq
    # Bối cảnh cho người đọc cảnh báo: dòng AI đã lưu, combo-super, bundle, dấu chặn gần nhất — đều tính trước thời điểm phán.
    ai, co_combo = roster(mien)
    loc = ("AND COALESCE(run_source,'') NOT LIKE '%shadow%' "
           "AND main_numbers IS NOT NULL AND TRIM(main_numbers) NOT IN ('', '[]', 'null') "
           "AND substr(REPLACE(created_at,'T',' '),1,19) <= ?")
    if ai is not None:
        q = ",".join("?" * len(ai))
        co = {r[0] for r in con.execute(
            f"SELECT DISTINCT ai_model FROM predictions WHERE date=? AND target_region=? AND ai_model IN ({q}) {loc}",
            (ngay, mien, *ai, luc_vn_s))}
        kq["ai_co"], kq["ai_can"], kq["ai_thieu"] = len(co), len(ai), [m for m in ai if m not in co]
    if co_combo:
        kq["combo"] = bool(con.execute(
            f"SELECT 1 FROM predictions WHERE date=? AND target_region=? AND ai_model='combo-super' {loc} LIMIT 1",
            (ngay, mien, luc_vn_s)).fetchone())
    kq["bundle"] = bool(con.execute(
        "SELECT 1 FROM final_bundles WHERE date=? AND region=? AND created_at<=? LIMIT 1", (ngay, mien, luc_vn_s)).fetchone())
    dk = " OR ".join("message LIKE ?" for _ in _DAU_GAN_NHAT)
    r = con.execute(
        f"SELECT log_time, message FROM scheduler_logs WHERE date_str=? AND region=? AND log_time<=? AND ({dk}) "
        "ORDER BY log_time DESC, id DESC LIMIT 1", (ngay, mien, luc_utc, *[f"%{d}%" for d in _DAU_GAN_NHAT])).fetchone()
    if r:
        chu = re.sub(r"^[^\[]*", "", r[1] or "").strip()          # bỏ biểu tượng đầu dòng
        kq["dau_gan_nhat"] = f"{_gio_vn(r[0])} {chu[:150]}"
    return kq


def cau_bao(kq: dict) -> str:
    """Câu cảnh báo — KHÔNG chứa giờ chạy cron, để cùng trạng thái thì cùng câu (UNIQUE chống trùng)."""
    m, ngay, st = kq["mien"], kq["ngay"], kq["trang_thai"]
    phan = []
    if "ai_can" in kq:
        phan.append(f"AI đã lưu {kq['ai_co']}/{kq['ai_can']}" + (f" (thiếu {', '.join(kq['ai_thieu'])})" if kq["ai_thieu"] else ""))
    if "combo" in kq:
        phan.append("combo-super " + ("có" if kq["combo"] else "chưa có"))
    phan.append("bundle " + ("có" if kq["bundle"] else "chưa có"))
    boi_canh = " · ".join(phan)
    dau = f" · dấu gần nhất: {kq['dau_gan_nhat']}" if kq.get("dau_gan_nhat") else ""
    han = HAN[m]
    if st == "CHET":
        cau = (f"{m} {ngay}: LƯỢT AI CHẾT GIỮA CHỪNG — dấu RUNNING run_id={kq['run_id']} lúc {kq['bat_dau']} (giờ VN) quá 10 phút "
               f"không có SUCCESS · {boi_canh}{dau} · hạn {han}. Lượt chạy lại trong ngày bị chặn nếu đã có dòng AI (một lần/ngày, F05).")
    elif st == "HONG":
        cau = (f"{m} {ngay}: LƯỢT AI THẤT BẠI — run_id={kq['run_id']} lúc {kq['bat_dau']} ghi FAILED_RETRYABLE, chưa lượt nào SUCCESS · "
               f"{boi_canh}{dau} · hạn {han}.")
    elif st == "DANG_CHAY":
        cau = (f"{m} {ngay}: LƯỢT AI CHƯA XONG sau giờ phán {GIO_PHAN[m]} — RUNNING run_id={kq['run_id']} bắt đầu {kq['bat_dau']}, "
               f"còn trong lease 10 phút · {boi_canh} · hạn {han}. Máy tự đóng cảnh báo này khi lượt về SUCCESS.")
    elif st == "CHUA_CHAY":
        cau = (f"{m} {ngay}: KHÔNG CÓ LƯỢT AI nào bắt đầu trước giờ phán {GIO_PHAN[m]} (không dấu RUNNING) · {boi_canh}{dau} · hạn {han}.")
    else:  # XONG_SAU_CHET
        cau = (f"{m} {ngay}: đã có lượt AI chết giữa chừng (run_id={kq['run_id']} lúc {kq['bat_dau']}, không SUCCESS) rồi lượt sau "
               f"chạy trọn tới SUCCESS · {boi_canh}. Ghi để đo tần suất tiến trình chết (F05 §5).")
    return cau[:500]


def ghi(con_rw: sqlite3.Connection, kq: dict) -> str:
    """Ghi / đóng cảnh báo cho một kết quả phán. Trả mô tả việc đã làm."""
    st = kq["trang_thai"]
    if st == "XONG" or st == "XONG_SAU_CHET":
        n = 0 if not con_rw.execute(
            "SELECT 1 FROM system_alerts WHERE alert_type='AI_RUN_SLOW' AND date=? AND resolved=0 AND message LIKE ? LIMIT 1",
            (kq["ngay"], kq["mien"] + " %")).fetchone() else con_rw.execute(
            "UPDATE system_alerts SET resolved=1, resolved_at=? WHERE alert_type='AI_RUN_SLOW' AND date=? AND resolved=0 "
            "AND message LIKE ?", (dt.datetime.now(VN).isoformat(timespec="seconds"), kq["ngay"], kq["mien"] + " %")).rowcount
        viec = f"đóng {n} cảnh báo AI_RUN_SLOW" if n else "không có gì để ghi"
        if st == "XONG":
            return viec
    loai, muc = LOAI[st]
    # Chống trùng theo SỰ CỐ, không theo câu chữ: câu có phần «dấu gần nhất» / số dòng đổi giữa các lượt cron (vd nhật ký lưới đỡ
    # 17:55 xuất hiện) ⇒ UNIQUE(message) không đủ. Một lượt (run_id) chỉ một cảnh báo mỗi loại; «không chạy» một cảnh báo mỗi miền-ngày.
    mau = f"{kq['mien']} {kq['ngay']}: %" + (f"run_id={kq['run_id']} %" if kq.get("run_id") else "")
    if con_rw.execute("SELECT 1 FROM system_alerts WHERE date=? AND alert_type=? AND message LIKE ? LIMIT 1",
                      (kq["ngay"], loai, mau)).fetchone():
        them = f"{loai} đã có cho sự cố này (bỏ qua)"
        return (viec + " · " + them) if st == "XONG_SAU_CHET" else them
    cur = con_rw.execute("INSERT OR IGNORE INTO system_alerts (date, alert_type, severity, message) VALUES (?, ?, ?, ?)",
                         (kq["ngay"], loai, muc, cau_bao(kq)))
    them = f"ghi {loai} {muc}" if cur.rowcount else f"{loai} đã có (trùng câu, bỏ qua)"
    return (viec + " · " + them) if st == "XONG_SAU_CHET" else them


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="FU-493 D7 — báo động lượt AI chính thức chết / chưa xong / không chạy")
    ap.add_argument("--db", default=str(DB_PATH))
    ap.add_argument("--luc", help='giờ VN "YYYY-MM-DD HH:MM" để phát lại một thời điểm (mặc định: bây giờ)')
    ap.add_argument("--chi-doc", action="store_true", help="in phán, không ghi system_alerts")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    luc =(dt.datetime.strptime(a.luc, "%Y-%m-%d %H:%M").replace(tzinfo=VN) if a.luc else dt.datetime.now(VN))
    ngay, hm = luc.strftime("%Y-%m-%d"), luc.strftime("%H:%M")
    print(f"=== D7 canh bao luot AI · {luc.strftime('%Y-%m-%d %H:%M:%S')} gio VN · {'CHI DOC' if a.chi_doc else 'GHI'} ===")
    con = sqlite3.connect(Path(a.db).resolve().as_uri() + "?mode=ro", uri=True, timeout=30)
    try:
        kqs = []
        for mien in ("MN", "MT", "MB"):
            if hm < GIO_PHAN[mien]:
                print(f"{mien}: chưa tới giờ phán {GIO_PHAN[mien]} — bỏ qua")
                continue
            kq = phan_xet(con, ngay, mien, luc)
            kqs.append(kq)
            print(f"{mien}: {kq['trang_thai']}" + ("" if kq["trang_thai"] == "XONG" else f" — {cau_bao(kq)}"))
        # Ngày thường cả ba miền XONG và không còn AI_RUN_SLOW mở ⇒ KHÔNG mở kết nối ghi (không giành khoá ghi của dịch vụ).
        slow_mo = con.execute("SELECT COUNT(*) FROM system_alerts WHERE alert_type='AI_RUN_SLOW' AND date=? AND resolved=0",
                              (ngay,)).fetchone()[0]
        can_ghi = any(k["trang_thai"] != "XONG" for k in kqs) or slow_mo > 0
    finally:
        con.close()
    if not a.chi_doc and kqs and can_ghi:
        con_rw = sqlite3.connect(str(Path(a.db).resolve()), timeout=30)
        try:
            for kq in kqs:
                print(f"  {kq['mien']}: {ghi(con_rw, kq)}")
            con_rw.commit()
        finally:
            con_rw.close()
    tom = " ".join(f"{k['mien']}={k['trang_thai']}" for k in kqs) or "chua_toi_gio_phan"
    print(f"CANH_BAO_LUOT_AI=XONG {tom}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
