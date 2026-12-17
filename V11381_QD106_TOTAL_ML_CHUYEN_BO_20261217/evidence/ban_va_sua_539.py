# -*- coding: utf-8 -*-
"""FU-539 · 17/12/2026 — BẢN VÁ THỬ cho đường SỬA CÓ CHỦ Ý (chỉ áp lên bản chép trong thư mục tạm; KHÔNG cài).

Ba mảnh, mỗi mảnh là CHUỖI MÃ để bộ thử chép vào cây mã tạm:

1. `ham_luu(dieu_kien)` — thân MỚI của `database.save_lottery_result` (khung K1-DB V11380) + hàm MỚI `xoa_lottery_result` · `sua_lottery_result` (xoá đài ghi nhầm + ghi bản đúng trong MỘT giao dịch):
     · `ghi_de=True` BẮT BUỘC kèm `nhat_ky={"nguoi": …, "ly_do": …}` — thiếu ⇒ ValueError, không ghi;
     · ghi đè / xoá có chủ ý ghi MỘT dòng nhật ký (giá trị cũ → mới, giờ, người, lý do, tiến trình) vào bảng `lottery_results_sua_log`
       TRONG CÙNG giao dịch với lần ghi — hoặc cả hai cùng có, hoặc cả hai cùng không;
     · `dieu_kien` = "k1db" (đã có hàng HOẶC miền đã dò ⇒ lần ghi thường bị từ chối) hoặc "hep_dd" (CHỈ khi miền đã dò);
     · nếu DB có chốt chặn (mảnh 3) thì lần ghi có chủ ý tự đặt «giấy phép» một dòng trong cùng giao dịch rồi xoá ngay.
2. `CONG_CU` — tệp MỚI `_fu539_sua_ket_qua.py`: lệnh sửa có chủ ý một đài (ghi đè bản đúng, có thể xoá kèm một đài ghi nhầm tên), soát đủ thẻ
   giải, rồi CHẤM LẠI miền đó (force) và ghi trạng thái chấm trước → sau vào bảng `lottery_results_sua_cham_log`. KHÔNG đụng các ô số của
   final_bundles (bach_thu · lo2 · lo3 · xien2 · xien3) — chỉ cột trạng thái chấm do verify_final_bundle tự cập nhật.
   Cùng tệp có `--cai-chot-chan` / `--go-ve-chot-chan` cho mảnh 3.
3. CHỐT CHẶN MỨC DB (tuỳ chọn) — ba trigger trên `lottery_results` (BEFORE INSERT / UPDATE / DELETE): miền-ngày đã dò ⇒ từ chối MỌI lệnh ghi,
   kể cả ghi thẳng SQL không qua chốt ghi (excel_importer.py:158 · _v10810_repair_stations.py:109), trừ khi có giấy phép của đường sửa có chủ ý.
   Chèn lại đúng nội dung đang có (INSERT OR IGNORE trùng / INSERT OR REPLACE y hệt) không bị chặn.
"""

NHAT_KY_DDL = '''CREATE TABLE IF NOT EXISTS lottery_results_sua_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT, luc TEXT NOT NULL, loai TEXT NOT NULL,
            date TEXT NOT NULL, region TEXT NOT NULL, station TEXT NOT NULL,
            cu_prizes_json TEXT, cu_tail_db TEXT, cu_tail_g8 TEXT, cu_created_at TEXT,
            moi_prizes_json TEXT, moi_tail_db TEXT, moi_tail_g8 TEXT,
            nguoi TEXT NOT NULL, ly_do TEXT NOT NULL, tien_trinh TEXT)'''


def ham_luu(dieu_kien: str) -> str:
    assert dieu_kien in ("k1db", "hep_dd")
    if dieu_kien == "k1db":
        dk = "co is not None or da_do"
        ly = '"da_co_hang" if co is not None else "mien_da_do"'
    else:
        dk = "da_do"
        ly = '"mien_da_do"'
    return r'''_LUU_KQ_TL = __import__("threading").local()   # [BẢN VÁ THỬ FU-539 · 17/12] lý do từ chối của lần ghi cuối trong luồng
_FU539_NHAT_KY_DDL = """''' + NHAT_KY_DDL + r'''"""


def _fu539_nhat_ky_hop_le(nhat_ky) -> bool:
    return isinstance(nhat_ky, dict) and bool(str(nhat_ky.get("nguoi") or "").strip()) and bool(str(nhat_ky.get("ly_do") or "").strip())


def _fu539_co_chot_chan(conn) -> bool:
    return conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='lottery_results_sua_cho_phep'").fetchone() is not None


def _fu539_ghi_nhat_ky(conn, loai, date_str, region, station, cu, moi, nhat_ky):
    import os as _os
    import socket as _so
    conn.execute(_FU539_NHAT_KY_DDL)
    cu = dict(cu) if cu is not None else {}
    moi = moi or {}
    conn.execute(
        "INSERT INTO lottery_results_sua_log (luc, loai, date, region, station, cu_prizes_json, cu_tail_db, cu_tail_g8, cu_created_at, "
        "moi_prizes_json, moi_tail_db, moi_tail_g8, nguoi, ly_do, tien_trinh) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (vn_now().isoformat(), loai, date_str, region, station, cu.get("prizes_json"), cu.get("tail_db"), cu.get("tail_g8"), cu.get("created_at"),
         moi.get("prizes_json"), moi.get("tail_db"), moi.get("tail_g8"), str(nhat_ky.get("nguoi")).strip(), str(nhat_ky.get("ly_do")).strip(),
         f"pid {_os.getpid()} · {_so.gethostname()[:20]}"))


def save_lottery_result(date_str: str, region: str, station: str,
                        prizes: Dict[str, Any], tail_db: str, tail_g8: str, ghi_de: bool = False, nhat_ky: Optional[Dict] = None):
    """Save a single lottery result.

    V10810: canonicalize station at the single write choke point.

    [BẢN VÁ THỬ FU-539 · 17/12 — ''' + dieu_kien + r'''] chốt ghi duy nhất, khoá ở mức GIAO DỊCH DB (BEGIN IMMEDIATE): đọc lại hàng + cờ
    {miền}_verified TRONG cùng giao dịch; lần ghi thường bị từ chối khi ''' + dk + r''' (trả False). Ghi đè có chủ ý = ghi_de=True + nhat_ky
    {nguoi, ly_do} BẮT BUỘC; nhật ký cũ → mới ghi trong cùng giao dịch với lần ghi.
    """
    if ghi_de and not _fu539_nhat_ky_hop_le(nhat_ky):
        raise ValueError("FU-539: ghi_de=True bắt buộc nhat_ky có «nguoi» và «ly_do» — không ghi")
    try:
        from station_identity import canonical_station
        station = canonical_station(station) or station
    except Exception:
        pass
    _LUU_KQ_TL.ly_do = None
    conn = get_connection()
    conn.isolation_level = None
    try:
        conn.execute("BEGIN IMMEDIATE")
        co = conn.execute("SELECT prizes_json, tail_db, tail_g8, created_at FROM lottery_results WHERE date = ? AND region = ? AND station = ?",
                          (date_str, region, station)).fetchone()
        st = conn.execute("SELECT * FROM daily_stats WHERE date = ?", (date_str,)).fetchone()
        da_do = bool(st) and str(dict(st).get(f"{str(region).lower()}_verified") or "") == "1"
        if not ghi_de and (''' + dk + r'''):
            conn.execute("ROLLBACK")
            _LUU_KQ_TL.ly_do = ''' + ly + r'''
            print(f"[LUU_KQ_TU_CHOI] {date_str} {region} {station}: {_LUU_KQ_TL.ly_do} — không ghi")
            return False
        moi = {"prizes_json": json.dumps(prizes), "tail_db": tail_db, "tail_g8": tail_g8}
        giay = False
        if ghi_de:
            _fu539_ghi_nhat_ky(conn, "ghi_de" if co is not None else "them", date_str, region, station, co, moi, nhat_ky)
            if _fu539_co_chot_chan(conn):
                conn.execute("INSERT INTO lottery_results_sua_cho_phep (date, region, station) VALUES (?,?,?)", (date_str, region, station))
                giay = True
        conn.execute("""
            INSERT OR REPLACE INTO lottery_results
            (date, region, station, prizes_json, tail_db, tail_g8, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (date_str, region, station, moi["prizes_json"], tail_db, tail_g8, vn_now().isoformat()))
        if giay:
            conn.execute("DELETE FROM lottery_results_sua_cho_phep WHERE date = ? AND region = ? AND station = ?", (date_str, region, station))
        conn.execute("COMMIT")
        return True
    except BaseException:
        try:
            conn.execute("ROLLBACK")
        except Exception:
            pass
        raise
    finally:
        conn.close()


def _fu539_xoa_trong_gd(conn, date_str, region, station, nhat_ky) -> bool:
    co = conn.execute("SELECT prizes_json, tail_db, tail_g8, created_at FROM lottery_results WHERE date = ? AND region = ? AND station = ?",
                      (date_str, region, station)).fetchone()
    if co is None:
        return False
    _fu539_ghi_nhat_ky(conn, "xoa", date_str, region, station, co, None, nhat_ky)
    giay = _fu539_co_chot_chan(conn)
    if giay:
        conn.execute("INSERT INTO lottery_results_sua_cho_phep (date, region, station) VALUES (?,?,?)", (date_str, region, station))
    conn.execute("DELETE FROM lottery_results WHERE date = ? AND region = ? AND station = ?", (date_str, region, station))
    if giay:
        conn.execute("DELETE FROM lottery_results_sua_cho_phep WHERE date = ? AND region = ? AND station = ?", (date_str, region, station))
    return True


def xoa_lottery_result(date_str: str, region: str, station: str, nhat_ky: Dict) -> bool:
    """[BẢN VÁ THỬ FU-539 · 17/12] xoá MỘT hàng ghi nhầm (sai đài) — CHỈ đường sửa có chủ ý; nhật ký bắt buộc, cùng giao dịch."""
    if not _fu539_nhat_ky_hop_le(nhat_ky):
        raise ValueError("FU-539: xoá hàng kết quả bắt buộc nhat_ky có «nguoi» và «ly_do» — không xoá")
    conn = get_connection()
    conn.isolation_level = None
    try:
        conn.execute("BEGIN IMMEDIATE")
        ok = _fu539_xoa_trong_gd(conn, date_str, region, station, nhat_ky)
        conn.execute("COMMIT" if ok else "ROLLBACK")
        return ok
    except BaseException:
        try:
            conn.execute("ROLLBACK")
        except Exception:
            pass
        raise
    finally:
        conn.close()


def sua_lottery_result(date_str: str, region: str, station: str, prizes: Dict[str, Any], tail_db: str, tail_g8: str,
                       nhat_ky: Dict, xoa_dai: Optional[str] = None) -> Dict:
    """[BẢN VÁ THỬ FU-539 · 17/12] SỬA CÓ CHỦ Ý trong MỘT giao dịch: (xoá đài ghi nhầm, nếu có) + ghi đè bản đúng, mỗi thao tác một dòng nhật ký.
    Chết giữa chừng / DB khoá ⇒ không có gì đổi (cả hàng lẫn nhật ký)."""
    if not _fu539_nhat_ky_hop_le(nhat_ky):
        raise ValueError("FU-539: sửa kết quả bắt buộc nhat_ky có «nguoi» và «ly_do» — không ghi")
    try:
        from station_identity import canonical_station
        station = canonical_station(station) or station
        xoa_dai = (canonical_station(xoa_dai) or xoa_dai) if xoa_dai else None
    except Exception:
        pass
    conn = get_connection()
    conn.isolation_level = None
    try:
        conn.execute("BEGIN IMMEDIATE")
        da_xoa = _fu539_xoa_trong_gd(conn, date_str, region, xoa_dai, nhat_ky) if xoa_dai else False
        co = conn.execute("SELECT prizes_json, tail_db, tail_g8, created_at FROM lottery_results WHERE date = ? AND region = ? AND station = ?",
                          (date_str, region, station)).fetchone()
        moi = {"prizes_json": json.dumps(prizes), "tail_db": tail_db, "tail_g8": tail_g8}
        _fu539_ghi_nhat_ky(conn, "ghi_de" if co is not None else "them", date_str, region, station, co, moi, nhat_ky)
        giay = _fu539_co_chot_chan(conn)
        if giay:
            conn.execute("INSERT INTO lottery_results_sua_cho_phep (date, region, station) VALUES (?,?,?)", (date_str, region, station))
        conn.execute("""
            INSERT OR REPLACE INTO lottery_results
            (date, region, station, prizes_json, tail_db, tail_g8, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (date_str, region, station, moi["prizes_json"], tail_db, tail_g8, vn_now().isoformat()))
        if giay:
            conn.execute("DELETE FROM lottery_results_sua_cho_phep WHERE date = ? AND region = ? AND station = ?", (date_str, region, station))
        conn.execute("COMMIT")
        return {"da_xoa": da_xoa, "da_ghi": True}
    except BaseException:
        try:
            conn.execute("ROLLBACK")
        except Exception:
            pass
        raise
    finally:
        conn.close()


'''


CHOT_CHAN_SQL = [
    "CREATE TABLE IF NOT EXISTS lottery_results_sua_cho_phep (date TEXT NOT NULL, region TEXT NOT NULL, station TEXT NOT NULL)",
    """CREATE TRIGGER IF NOT EXISTS fu539_chan_them_sau_do BEFORE INSERT ON lottery_results
WHEN (SELECT CASE NEW.region WHEN 'MN' THEN mn_verified WHEN 'MT' THEN mt_verified WHEN 'MB' THEN mb_verified END
      FROM daily_stats WHERE date = NEW.date) = 1
 AND NOT EXISTS (SELECT 1 FROM lottery_results_sua_cho_phep p WHERE p.date = NEW.date AND p.region = NEW.region AND p.station = NEW.station)
 AND NOT EXISTS (SELECT 1 FROM lottery_results r WHERE r.date = NEW.date AND r.region = NEW.region AND r.station = NEW.station
                 AND r.prizes_json = NEW.prizes_json)
BEGIN SELECT RAISE(ABORT, 'FU539_CHOT_CHAN: mien da do - chi sua qua cong cu sua co nhat ky'); END""",
    """CREATE TRIGGER IF NOT EXISTS fu539_chan_sua_sau_do BEFORE UPDATE ON lottery_results
WHEN (SELECT CASE OLD.region WHEN 'MN' THEN mn_verified WHEN 'MT' THEN mt_verified WHEN 'MB' THEN mb_verified END
      FROM daily_stats WHERE date = OLD.date) = 1
 AND NOT EXISTS (SELECT 1 FROM lottery_results_sua_cho_phep p WHERE p.date = OLD.date AND p.region = OLD.region AND p.station = OLD.station)
BEGIN SELECT RAISE(ABORT, 'FU539_CHOT_CHAN: mien da do - chi sua qua cong cu sua co nhat ky'); END""",
    """CREATE TRIGGER IF NOT EXISTS fu539_chan_xoa_sau_do BEFORE DELETE ON lottery_results
WHEN (SELECT CASE OLD.region WHEN 'MN' THEN mn_verified WHEN 'MT' THEN mt_verified WHEN 'MB' THEN mb_verified END
      FROM daily_stats WHERE date = OLD.date) = 1
 AND NOT EXISTS (SELECT 1 FROM lottery_results_sua_cho_phep p WHERE p.date = OLD.date AND p.region = OLD.region AND p.station = OLD.station)
BEGIN SELECT RAISE(ABORT, 'FU539_CHOT_CHAN: mien da do - chi sua qua cong cu sua co nhat ky'); END""",
]
CHOT_CHAN_GO = ["DROP TRIGGER IF EXISTS fu539_chan_them_sau_do", "DROP TRIGGER IF EXISTS fu539_chan_sua_sau_do",
                "DROP TRIGGER IF EXISTS fu539_chan_xoa_sau_do", "DROP TABLE IF EXISTS lottery_results_sua_cho_phep"]


CONG_CU = r'''# -*- coding: utf-8 -*-
"""[BẢN VÁ THỬ FU-539 · 17/12 — CHƯA CÀI] SỬA CÓ CHỦ Ý một đài kết quả xổ, có nhật ký và chấm lại.

    python -B _fu539_sua_ket_qua.py --ngay 2026-12-12 --mien MN --dai "TP. HCM" --tep-giai giai.json --nguoi "<tên>" --ly-do "<vì sao>"
        [--xoa-dai "<tên đài ghi nhầm>"] [--khong-cham-lai]
    python -B _fu539_sua_ket_qua.py --cai-chot-chan | --go-ve-chot-chan [--giu-nhat-ky]

Thứ tự: soát đầu vào (người + lý do bắt buộc · đủ thẻ giải) ⇒ chụp trạng thái chấm TRƯỚC ⇒ sua_lottery_result: (xoá đài ghi nhầm) + ghi đè
bản đúng + nhật ký, TẤT CẢ trong MỘT giao dịch ⇒ chấm lại miền (verify_prediction force + verify_final_bundle) ⇒ ghi trạng thái chấm
trước → sau vào lottery_results_sua_cham_log. Không đụng các ô số FINAL. Mã thoát: 0 xong · 2 đầu vào sai · 3 lỗi ghi (DB khoá…) — không có gì đổi.
"""
import argparse
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")


def _chup_cham(conn, ngay, mien):
    du = {r[0]: [r[1], r[2]] for r in conn.execute(
        "SELECT ai_model, status, hit_numbers FROM predictions WHERE date = ? AND target_region = ? ORDER BY id", (ngay, mien))}
    bd = conn.execute("SELECT bach_thu_status, lo2_status, lo3_status, xien2_status, xien3_status FROM final_bundles "
                      "WHERE date = ? AND region = ? AND status = 'ACTIVE' ORDER BY id DESC LIMIT 1", (ngay, mien)).fetchone()
    return {"du_doan": du, "bundle": list(bd) if bd else None}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ngay")
    ap.add_argument("--mien")
    ap.add_argument("--dai")
    ap.add_argument("--tep-giai")
    ap.add_argument("--nguoi", default="")
    ap.add_argument("--ly-do", default="")
    ap.add_argument("--xoa-dai", default="")
    ap.add_argument("--khong-cham-lai", action="store_true")
    ap.add_argument("--cai-chot-chan", action="store_true")
    ap.add_argument("--go-ve-chot-chan", action="store_true")
    ap.add_argument("--giu-nhat-ky", action="store_true")
    a = ap.parse_args()
    import database as DB
    if a.cai_chot_chan or a.go_ve_chot_chan:
        c = DB.get_connection()
        try:
            for s in (CHOT_CHAN_SQL if a.cai_chot_chan else CHOT_CHAN_GO):
                c.execute(s)
            if a.go_ve_chot_chan and not a.giu_nhat_ky:
                for t in ("lottery_results_sua_log", "lottery_results_sua_cham_log"):
                    if c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (t,)).fetchone():
                        n = c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                        if n == 0:
                            c.execute(f"DROP TABLE {t}")
                        else:
                            print(f"GIU_BANG {t}: còn {n} dòng nhật ký — giữ lại làm bằng chứng")
            c.commit()
        finally:
            c.close()
        print("CHOT_CHAN=" + ("DA_CAI" if a.cai_chot_chan else "DA_GO"))
        return 0
    from scraper import validate_prize_card, get_all_tails_from_results
    try:
        from station_identity import canonical_station
    except Exception:
        def canonical_station(v, **_k):
            return v
    if not (a.ngay and a.mien and a.dai and a.tep_giai):
        print("SUA_KET_QUA=SAI_DAU_VAO thiếu --ngay/--mien/--dai/--tep-giai")
        return 2
    nk = {"nguoi": a.nguoi.strip(), "ly_do": a.ly_do.strip()}
    if not nk["nguoi"] or not nk["ly_do"]:
        print("SUA_KET_QUA=SAI_DAU_VAO bắt buộc --nguoi và --ly-do — không ghi gì")
        return 2
    mien = a.mien.upper()
    r = json.load(open(a.tep_giai, encoding="utf-8"))
    dai = canonical_station(a.dai) or a.dai
    kt = validate_prize_card({"station": dai, "prizes": r["prizes"]}, mien)
    if not kt.get("valid"):
        print("SUA_KET_QUA=SAI_DAU_VAO thẻ giải chưa đủ: " + json.dumps({k: kt.get(k) for k in ("missing_groups", "short_groups", "empty_slots")},
                                                                         ensure_ascii=False))
        return 2
    c = DB.get_connection()
    truoc = _chup_cham(c, a.ngay, mien)
    c.close()
    try:
        kq = DB.sua_lottery_result(a.ngay, mien, dai, r["prizes"], r.get("tail_db", ""), r.get("tail_g8", ""), nhat_ky=nk,
                                   xoa_dai=a.xoa_dai or None)
    except Exception as e:
        print(f"SUA_KET_QUA=LOI_GHI {type(e).__name__}: {str(e)[:160]} — giao dịch đã bỏ, không có gì đổi")
        return 3
    c = DB.get_connection()
    ids = [x[0] for x in c.execute("SELECT id FROM lottery_results_sua_log WHERE date = ? AND region = ? ORDER BY id DESC LIMIT ?",
                                   (a.ngay, mien, 2 if kq.get("da_xoa") else 1))]
    c.close()
    sau = truoc
    if not a.khong_cham_lai:
        rows = DB.get_lottery_results(a.ngay, mien)
        t = get_all_tails_from_results(rows)
        DB.verify_prediction(a.ngay, mien, t["all"], t["db"], t["g8"], force_reverify=True, current_station_count=len(rows))
        DB.verify_final_bundle(a.ngay, mien, t["all"], t["db"], t["g8"], station_results=rows)
        c = DB.get_connection()
        sau = _chup_cham(c, a.ngay, mien)
        c.execute("CREATE TABLE IF NOT EXISTS lottery_results_sua_cham_log (id INTEGER PRIMARY KEY AUTOINCREMENT, luc TEXT NOT NULL, date TEXT, "
                  "region TEXT, sua_log_ids TEXT, truoc_json TEXT, sau_json TEXT, nguoi TEXT, ly_do TEXT)")
        from vn_timezone import vn_now
        c.execute("INSERT INTO lottery_results_sua_cham_log (luc, date, region, sua_log_ids, truoc_json, sau_json, nguoi, ly_do) VALUES (?,?,?,?,?,?,?,?)",
                  (vn_now().isoformat(), a.ngay, mien, json.dumps(ids), json.dumps(truoc, ensure_ascii=False), json.dumps(sau, ensure_ascii=False),
                   nk["nguoi"], nk["ly_do"]))
        c.commit()
        mde = c.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name='model_daily_eval'").fetchone()[0] and c.execute(
            "SELECT COUNT(*) FROM model_daily_eval WHERE date = ? AND region = ?", (a.ngay, mien)).fetchone()[0]
        c.close()
        if mde:
            print(f"CAN_DANH_GIA_LAI model_daily_eval {a.ngay} {mien}: {mde} dòng đã ghi trước lần sửa — chưa tự chạy lại (cần tách hàm theo ngày)")
    print("SUA_KET_QUA=XONG " + json.dumps({"nhat_ky_ids": ids, "truoc": truoc, "sau": sau}, ensure_ascii=False))
    return 0


CHOT_CHAN_SQL = __CHOT_CHAN_SQL__
CHOT_CHAN_GO = __CHOT_CHAN_GO__

if __name__ == "__main__":
    sys.exit(main())
'''.replace("__CHOT_CHAN_SQL__", repr(CHOT_CHAN_SQL)).replace("__CHOT_CHAN_GO__", repr(CHOT_CHAN_GO))
