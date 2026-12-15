"""FU-493 D4 + D1 (BẢN THỬ — CHƯA CÀI, chờ owner duyệt) — KIỂM SÁNG MODEL ML: DẤU VÂN TAY + THỬ NẠP. CHỈ BÁO, KHÔNG CHẶN.

Vì sao (bản trình `docs/phien_20261206/chi_thi_1512/hoc_lai/TRINH_HOC_LAI_F1F2_D1D5_20261215.md` §2–§5, thử F05 trên bản chép 15/12):
  · F2: thay 6 tệp model MN bằng bản cũ 4 tuần ⇒ bước kiểm trước lượt sáng (`scheduler._preflight_check_model_artifacts`) báo xanh, lượt chạy
    đủ, 7 số MN đổi — không phép kiểm nào bắt được vì không có bảng mã băm chụp ngay sau lượt học để so.
  · F1a: tệp model rác (không rỗng) lọt bước kiểm (chỉ xem «có và khác rỗng») ⇒ mất im lặng một phiếu.
Bảng mã băm = manifest của checkpoint `*__post_retrain*` mới nhất (D3 — bộ học lại chụp SAU lượt học). Tệp này không giữ bảng riêng: thay tay
model rồi chụp lại bằng `_v11184_retrain_an_toan.chup_checkpoint("post_manual")` là có mốc mới; trả về một checkpoint cũ thì tệp này
tự nói khớp checkpoint nào (không cần nhớ cập nhật bảng).

Vì sao đứng riêng, chạy bằng cron (không đặt trong `scheduler.py`): không cần khởi động lại dịch vụ, và KHÔNG đổi nguyên tắc «model hỏng thì làm
gì» (D2 — câu nguyên tắc chờ owner). Lệch / nạp lỗi chỉ GHI CẢNH BÁO; lượt sáng vẫn chạy y như hiện nay.

Phán (18 tệp model + scaler mà lượt sáng nạp — cùng danh sách CRITICAL_FILES của `_preflight_check_model_artifacts`):
  KHOP        18/18 tệp trùng mã băm mốc sau học gần nhất, và thử nạp đạt 18/18                    ⇒ không báo
  LECH        có tệp khác mã băm mốc sau học (nói rõ tệp nào; khớp checkpoint nào nếu có)          ⇒ WARNING MODEL_FINGERPRINT_MISMATCH
  NAP_LOI     có tệp nạp không được (rác · rỗng · thiếu khoá) — dù mã băm khớp hay không            ⇒ CRITICAL MODEL_LOAD_FAIL
  CHUA_CO_MOC chưa có checkpoint `post_retrain` nào (trước lượt học đầu tiên sau khi cài D3)        ⇒ chỉ in, không báo
Thử nạp đi đúng đường lượt sáng: joblib.load (xgboost · random-forest + scaler) · pickle.load + khoá model/scaler/model_type
(meta_learner.load) · torch.load(weights_only=False, map_location='cpu') + dựng TailLSTM + load_state_dict (lstm_predict).

Dùng:
  python _v20261215_van_tay_model.py                 # in phán, KHÔNG ghi
  python _v20261215_van_tay_model.py --ghi           # cron: phán + ghi system_alerts khi LECH / NAP_LOI (INSERT OR IGNORE, chống trùng)
  python _v20261215_van_tay_model.py --goc <thư mục gốc bản chép>   # thử trên bản chép: data/models · data/model_checkpoints · data/lottery_ai.db của bản chép
"""

from __future__ import annotations

import argparse
import datetime as dt
import glob
import hashlib
import io
import json
import os
import pickle
import sqlite3
import sys
from pathlib import Path

GOC_MAC_DINH = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
VN = dt.timezone(dt.timedelta(hours=7))
MAU_TEP = ("meta_learner_{m}.pkl", "lstm_{m}.pt", "xgboost_{m}.joblib", "xgboost_{m}_scaler.joblib",
           "random-forest_{m}.joblib", "random-forest_{m}_scaler.joblib")
MIEN = ("MN", "MT", "MB")


def tep_quan_trong() -> list:
    return [p.format(m=m) for p in MAU_TEP for m in MIEN]


def bam(p: str) -> str:
    h = hashlib.sha256()
    with io.open(p, "rb") as f:
        for k in iter(lambda: f.read(1 << 20), b""):
            h.update(k)
    return h.hexdigest()


def cac_checkpoint(kho: str) -> list:
    """[(tên thư mục, manifest)] theo thứ tự thời gian (tên bắt đầu bằng mốc YYYYMMDD_HHMMSS)."""
    ra = []
    for d in sorted(glob.glob(os.path.join(kho, "*"))):
        mp = os.path.join(d, "_MANIFEST.json")
        if os.path.isdir(d) and os.path.exists(mp):
            try:
                ra.append((os.path.basename(d), json.load(io.open(mp, encoding="utf-8"))))
            except Exception:
                continue
    return ra


def thu_nap(duong: str, ten: str) -> str | None:
    """None = nạp được theo đúng đường lượt sáng; chuỗi = lý do lỗi."""
    try:
        if os.path.getsize(duong) == 0:
            return "tệp rỗng"
        if ten.endswith(".joblib"):
            import joblib
            obj = joblib.load(duong)
            if ten.endswith("_scaler.joblib"):
                if not hasattr(obj, "transform"):
                    return "scaler không có transform"
            elif not hasattr(obj, "predict_proba"):
                return "model không có predict_proba"
            return None
        if ten.endswith(".pkl"):
            with io.open(duong, "rb") as f:
                d = pickle.load(f)
            thieu = [k for k in ("model", "scaler", "model_type") if k not in d]
            return f"thiếu khoá {thieu}" if thieu else None
        if ten.endswith(".pt"):
            import torch
            from lstm_model import TailLSTM
            ck = torch.load(duong, weights_only=False, map_location="cpu")
            m = TailLSTM(input_size=100, hidden_size=ck["hidden_size"], num_layers=ck["num_layers"], meta_size=ck["meta_size"],
                         dropout=0, bidirectional=ck.get("bidirectional", False))
            m.load_state_dict(ck["model_state"])
            for k in ("meta_mean", "meta_std"):
                if k not in ck:
                    return f"thiếu khoá {k}"
            return None
        return "đuôi tệp lạ"
    except Exception as e:  # noqa: BLE001 — mọi lỗi nạp đều là phán NAP_LOI
        return f"{type(e).__name__}: {str(e)[:120]}"


def phan_xet(goc: Path) -> dict:
    md, kho = str(goc / "data" / "models"), str(goc / "data" / "model_checkpoints")
    ds = tep_quan_trong()
    hien = {t: (bam(os.path.join(md, t)) if os.path.exists(os.path.join(md, t)) else None) for t in ds}
    nap = {t: (thu_nap(os.path.join(md, t), t) if hien[t] else "không có tệp") for t in ds}
    cps = cac_checkpoint(kho)
    sau = [c for c in cps if "__post_" in c[0]]
    kq = {"luc": dt.datetime.now(VN).strftime("%Y-%m-%d %H:%M"), "n": len(ds),
          "nap_loi": {t: v for t, v in nap.items() if v}, "moc": None, "lech": [], "khop_checkpoint": None}
    # Tập hiện tại khớp TRỌN checkpoint nào (mới nhất trước) — để câu báo nói được «đang chạy model của mốc nào».
    for ten, man in reversed(cps):
        tep = man.get("tep", {})
        if all(hien[t] and tep.get(t, {}).get("sha256") == hien[t] for t in ds):
            kq["khop_checkpoint"] = ten
            break
    if not sau:
        kq["trang_thai"] = "NAP_LOI" if kq["nap_loi"] else "CHUA_CO_MOC"
        return kq
    ten_moc, man = sau[-1]
    kq["moc"] = ten_moc
    tep = man.get("tep", {})
    kq["lech"] = [t for t in ds if not hien[t] or tep.get(t, {}).get("sha256") != hien[t]]
    kq["trang_thai"] = "NAP_LOI" if kq["nap_loi"] else ("LECH" if kq["lech"] else "KHOP")
    return kq


def cau_bao(kq: dict) -> str:
    st = kq["trang_thai"]
    moc = kq.get("moc") or "chưa có mốc sau học"
    khop = f" · tập model hiện tại khớp trọn checkpoint {kq['khop_checkpoint']}" if kq.get("khop_checkpoint") else \
        " · tập model hiện tại không khớp trọn checkpoint nào"
    if st == "NAP_LOI":
        ds = "; ".join(f"{t}: {v}" for t, v in list(kq["nap_loi"].items())[:6])
        return (f"MODEL ML NẠP LỖI {len(kq['nap_loi'])}/{kq['n']} tệp — {ds}. Lượt sáng sẽ mất phiếu model đó (hoặc huỷ cả lượt nếu tệp "
                f"rỗng / thiếu). Mốc so: {moc}{khop}.")[:500]
    if st == "LECH":
        return (f"MODEL ML KHÁC BẢN CHỤP SAU HỌC {len(kq['lech'])}/{kq['n']} tệp — {kq['lech'][:8]} · mốc {moc}{khop}. Model vẫn nạp "
                f"được nên lượt sáng vẫn chạy; nếu không ai thay tay thì model đang dùng KHÔNG phải model vừa học.")[:500]
    return f"model ML {st} · mốc {moc}{khop}"


def ghi(con_rw: sqlite3.Connection, kq: dict, ngay: str) -> str:
    st = kq["trang_thai"]
    if st not in ("LECH", "NAP_LOI"):
        return "không có gì để ghi"
    loai, muc = ("MODEL_LOAD_FAIL", "CRITICAL") if st == "NAP_LOI" else ("MODEL_FINGERPRINT_MISMATCH", "WARNING")
    # Chống trùng theo SỰ CỐ: cùng ngày, cùng loại, cùng tập tệp ⇒ một cảnh báo.
    khoa = ",".join(sorted(kq["nap_loi"] if st == "NAP_LOI" else kq["lech"]))
    dau = hashlib.sha256(khoa.encode()).hexdigest()[:10]
    if con_rw.execute("SELECT 1 FROM system_alerts WHERE date=? AND alert_type=? AND message LIKE ? LIMIT 1",
                      (ngay, loai, f"%[{dau}]%")).fetchone():
        return f"{loai} đã có cho sự cố này (bỏ qua)"
    cur = con_rw.execute("INSERT OR IGNORE INTO system_alerts (date, alert_type, severity, message) VALUES (?, ?, ?, ?)",
                         (ngay, loai, muc, (cau_bao(kq)[:480] + f" [{dau}]")))
    return f"ghi {loai} {muc}" if cur.rowcount else f"{loai} đã có (trùng câu, bỏ qua)"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="FU-493 D4 + D1 — kiểm sáng model ML: dấu vân tay + thử nạp (chỉ báo)")
    ap.add_argument("--goc", default=str(GOC_MAC_DINH))
    ap.add_argument("--ghi", action="store_true", help="ghi system_alerts khi LECH / NAP_LOI")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    goc = Path(a.goc).resolve()
    kq = phan_xet(goc)
    print(f"=== D4 van tay model · {kq['luc']} gio VN · {'GHI' if a.ghi else 'CHI DOC'} ===")
    print(cau_bao(kq))
    if a.ghi and kq["trang_thai"] in ("LECH", "NAP_LOI"):
        con_rw = sqlite3.connect(str(goc / "data" / "lottery_ai.db"), timeout=30)
        try:
            print("  " + ghi(con_rw, kq, kq["luc"][:10]))
            con_rw.commit()
        finally:
            con_rw.close()
    print(f"VAN_TAY_MODEL={kq['trang_thai']} · moc={kq.get('moc')} · lech={len(kq['lech'])} · nap_loi={len(kq['nap_loi'])} · "
          f"khop_checkpoint={kq.get('khop_checkpoint')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
