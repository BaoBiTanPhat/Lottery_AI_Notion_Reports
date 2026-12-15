# -*- coding: utf-8 -*-
"""FU-493 · QD-104 (3) — HỌC LẠI THẬT trên bản chép + học hỏng giữa chừng + phục hồi. Phần CHẠY TRONG BẢN CHÉP: `dien_tap_hoc_that.py` gửi
tệp này qua stdin, chạy bằng python venv dự án, thư mục làm việc <SB>/web/backend, biến HL_SB = bản chép, PYTHONPATH = <SB><tệp tạm> (lớp chặn
`sitecustomize` nạp vào MỌI tiến trình python, kể cả bộ học lại và `_retrain_all.py`). KHÔNG chạy trên cây đang phục vụ.

Bộ học lại chạy là bản thử D3 (`_v10646_retrain_guard.py` staging, đã đè vào bản chép) với `--force`, học THẬT trên bản chép DB đầy đủ.

  H0  nguyên trạng: kiểm vân tay (mong CHUA_CO_MOC · nạp 18/18).
  H1  học lại thật ⇒ mong rc 0 · có pre_retrain + post_retrain · bản chụp sau học khớp 18/18 tệp hiện tại · model đổi so với lúc đầu ·
      kiểm vân tay KHOP · nạp 18/18 · training_history thêm 12 dòng OK.
  H2  học hỏng giữa chừng: `_retrain_all.py` bị giết đúng lúc đang ghi `xgboost_MT.joblib` ⇒ ghi lại thấy gì (mã · nhãn bản chụp sau học ·
      training_history · tệp đang ghi dở) ⇒ PHỤC HỒI: trả checkpoint pre_retrain của chính lượt hỏng + chụp mốc post_manual ⇒ mong 18/18 =
      model của H1 · nạp 18/18 · kiểm vân tay KHOP.
  H3  bộ học lại bị giết đúng lúc đang ghi `lstm_MB.pt` (giả lập mất điện giữa lúc học) ⇒ không có bản chụp sau học · tệp ghi dở ⇒ PHỤC HỒI
      như H2 ⇒ mong 18/18 = model của H1 · nạp 18/18 · KHOP.
  H4  thiếu tệp: xoá `xgboost_MN_scaler.joblib` ⇒ kiểm vân tay báo · PHỤC HỒI một tệp từ bản chụp mốc ⇒ KHOP.
In một dòng RA=<json> cuối cùng.
"""
import glob
import json
import os
import resource
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

SB = os.path.realpath(os.environ["HL_SB"])
assert "sitecustomize" in sys.modules and os.environ.get("PYTHONPATH", "").startswith(SB), "lớp chặn chưa nạp — dừng"
BE = os.path.join(SB, "web", "backend")
MD = os.path.join(SB, "data", "models")
KHO = os.path.join(SB, "data", "model_checkpoints")
DB = os.path.join(SB, "data", "lottery_ai.db")
sys.path.insert(0, BE)

import _v11184_retrain_an_toan as AT          # noqa: E402
import _v20261215_van_tay_model as VT          # noqa: E402

assert os.path.realpath(AT.MODEL_DIR) == os.path.realpath(MD), AT.MODEL_DIR
assert os.path.realpath(AT.KHO_CHECKPOINT) == os.path.realpath(KHO), AT.KHO_CHECKPOINT
RA = {"ca": {}}
DS = VT.tep_quan_trong()


def sha_md():
    return {t: (AT.bam(os.path.join(MD, t)) if os.path.exists(os.path.join(MD, t)) else None) for t in DS}


def ds_cp():
    return sorted(os.path.basename(d) for d in glob.glob(KHO + "/*") if os.path.isdir(d))


def kiem():
    t0 = time.time()
    kq = VT.phan_xet(Path(SB))
    return {"giay": round(time.time() - t0, 2), "trang_thai": kq["trang_thai"], "moc": kq["moc"], "lech": kq["lech"],
            "nap_loi": kq["nap_loi"], "khop_checkpoint": kq["khop_checkpoint"], "cau_bao": VT.cau_bao(kq)[:500]}


def db_dem():
    c = sqlite3.connect(DB, timeout=30)
    th = c.execute("SELECT COUNT(*) FROM training_history").fetchone()[0]
    gl = c.execute("SELECT run_at, action, detail FROM ml_retrain_guard_log ORDER BY rowid DESC LIMIT 1").fetchone()
    c.close()
    return th, gl


def th_moi(n):
    c = sqlite3.connect(DB, timeout=30)
    rows = c.execute("SELECT region, model_type, status, nguon, substr(COALESCE(ghi_chu,''),1,80) FROM training_history ORDER BY id DESC LIMIT ?",
                     (max(n, 0),)).fetchall()
    c.close()
    return [list(r) for r in reversed(rows)]


def guard(giet=None, doi=None):
    env = dict(os.environ)
    env.pop("HL_GIET_KHI_GHI", None)
    env.pop("HL_GIET_KHI_DOI", None)
    if giet:
        env["HL_GIET_KHI_GHI"] = os.path.join(MD, giet)
    if doi:
        env["HL_GIET_KHI_DOI"] = os.path.join(MD, doi)
    cp0, (th0, gl0) = ds_cp(), db_dem()
    t0 = time.time()
    r = subprocess.run([sys.executable, "-B", "_v10646_retrain_guard.py", "--force"], cwd=BE, env=env, capture_output=True, timeout=2400)
    giay = round(time.time() - t0, 1)
    th1, gl1 = db_dem()
    moi = [d for d in ds_cp() if d not in cp0]
    return {"rc": r.returncode, "giay": giay, "rss_lon_nhat_mb": resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss // 1024,
            "checkpoint_moi": moi, "training_history_them": th1 - th0, "training_history_dong": th_moi(th1 - th0),
            "guard_log_moi": (list(gl1) if gl1 != gl0 else None), "stdout_cuoi": r.stdout.decode("utf-8", "replace")[-900:],
            "stderr_cuoi": r.stderr.decode("utf-8", "replace")[-600:]}


def doc_log():
    try:
        return open(os.path.join(SB, "tmp", "chan.log"), encoding="utf-8").read().splitlines()
    except OSError:
        return []


def ca(ten, fn):
    try:
        RA["ca"][ten] = fn()
    except Exception as e:  # noqa: BLE001
        import traceback
        RA["ca"][ten] = {"LOI": f"{type(e).__name__}: {e}"[:400], "tb": traceback.format_exc()[-800:]}


def phuc_hoi(pre):
    """Đường phục hồi đề xuất: trả checkpoint pre_retrain của chính lượt hỏng (go_ve có soát băm từng tệp) rồi chụp mốc post_manual để kiểm
    sáng có mốc đúng (không chụp thì sáng nào cũng báo LECH so với bản chụp của lượt hỏng)."""
    bc = AT.go_ve(os.path.join(KHO, pre))
    cp = AT.chup_checkpoint("post_manual")
    return {"go_ve_da_go": len(bc["da_go"]), "go_ve_khong_khop": bc["khong_khop"], "go_ve_bo_qua": len(bc["bo_qua"]),
            "moc_post_manual": os.path.basename(cp)}


SHA = {}


def h0():
    SHA["goc"] = sha_md()
    return {"kiem": kiem(), "so_tep": sum(1 for v in SHA["goc"].values() if v)}


def h1():
    g = guard()
    SHA["h1"] = sha_md()
    post = [d for d in g["checkpoint_moi"] if d.endswith("__post_retrain")]
    pre = [d for d in g["checkpoint_moi"] if d.endswith("__pre_retrain")]
    man = AT.doc_manifest(os.path.join(KHO, post[0])) if post else {"tep": {}}
    k = kiem()
    g.update({
        "kiem": k,
        "post_khop_hien_tai": sum(1 for t in DS if man["tep"].get(t, {}).get("sha256") == SHA["h1"][t]),
        "doi_so_voi_goc": sum(1 for t in DS if SHA["h1"][t] != SHA["goc"][t]),
        "PHEP": {"rc_0": g["rc"] == 0, "co_pre_va_post": len(pre) == 1 and len(post) == 1,
                 "post_khop_18": sum(1 for t in DS if man["tep"].get(t, {}).get("sha256") == SHA["h1"][t]) == len(DS),
                 "model_doi": any(SHA["h1"][t] != SHA["goc"][t] for t in DS), "kiem_KHOP": k["trang_thai"] == "KHOP",
                 "nap_18": not k["nap_loi"], "th_12_OK": g["training_history_them"] == 12 and all(r[2] == "OK" for r in g["training_history_dong"])}})
    RA["H1_PRE"], RA["H1_POST"] = (pre[0] if pre else None), (post[0] if post else None)
    return g


def hong(giet, doi=False):
    def f():
        n_log = len(doc_log())
        g = guard(giet=None if doi else giet, doi=giet if doi else None)
        g["giet_xay_ra"] = [x for x in doc_log()[n_log:] if "GIET_GIA" in x]
        pre = [d for d in g["checkpoint_moi"] if d.endswith("__pre_retrain")]
        post = [d for d in g["checkpoint_moi"] if "__post_" in d]
        sau_hong = sha_md()
        g["kiem_sau_hong"] = kiem()
        g["tep_doi_so_voi_h1"] = sorted(t for t in DS if sau_hong[t] != SHA["h1"][t])
        g["tep_giet"] = {"co_byte": (os.path.getsize(os.path.join(MD, giet)) if os.path.exists(os.path.join(MD, giet)) else None),
                         "nap": VT.thu_nap(os.path.join(MD, giet), giet) if os.path.exists(os.path.join(MD, giet)) else "không có tệp"}
        if not pre:
            g["PHEP"] = {"co_pre_retrain": False}
            return g
        g["phuc_hoi"] = phuc_hoi(pre[0])
        sau = sha_md()
        k = kiem()
        g["kiem_sau_phuc_hoi"] = k
        g["PHEP"] = {"giet_xay_ra": bool(g["giet_xay_ra"]), "co_pre_retrain": True, "phuc_hoi_18_bang_h1": all(sau[t] == SHA["h1"][t] for t in DS),
                     "go_ve_khong_lech_bam": not g["phuc_hoi"]["go_ve_khong_khop"], "nap_18_sau_phuc_hoi": not k["nap_loi"],
                     "kiem_KHOP_sau_phuc_hoi": k["trang_thai"] == "KHOP"}
        g["post_cua_luot_hong"] = post
        return g
    return f


def h4():
    t = "xgboost_MN_scaler.joblib"
    os.remove(os.path.join(MD, t))
    k1 = kiem()
    moc = k1["moc"]
    bc = AT.go_ve(os.path.join(KHO, moc), chi_cac_tep=[t]) if moc else {"da_go": [], "khong_khop": ["không có mốc"]}
    k2 = kiem()
    sau = sha_md()
    return {"kiem_khi_thieu": k1, "go_ve_mot_tep": {"da_go": bc["da_go"], "khong_khop": bc["khong_khop"]}, "kiem_sau": k2,
            "PHEP": {"bao_thieu": k1["trang_thai"] == "NAP_LOI" and t in k1["nap_loi"], "tra_dung_1_tep": bc["da_go"] == [t],
                     "kiem_KHOP_sau": k2["trang_thai"] == "KHOP", "bang_h1": all(sau[x] == SHA["h1"][x] for x in DS)}}


if os.environ.get("HL_CHI_CA") == "H3b":
    # Chạy lại riêng H3 với cách giết theo dõi tệp đổi (lượt đầu H3 không giết được vì torch.save ghi bằng mã C++). Bản chép lúc này
    # = model của H1 (H4 đã phục hồi và kiểm KHOP) ⇒ lấy băm hiện tại làm mốc H1, kiểm KHOP trước khi chạy.
    k0 = kiem()
    assert k0["trang_thai"] == "KHOP" and not k0["nap_loi"], k0
    SHA["h1"] = sha_md()
    RA["kiem_truoc_H3b"] = k0
    ca("H3b", hong("lstm_MB.pt", doi=True))
else:
  ca("H0", h0)
  ca("H1", h1)
if os.environ.get("HL_CHI_CA") == "H3b":
    pass
elif RA["ca"].get("H1", {}).get("PHEP", {}).get("rc_0"):
    ca("H2", hong("xgboost_MT.joblib"))
    ca("H3", hong("lstm_MB.pt"))
    ca("H4", h4)
else:
    RA["dung_sau_H1"] = "H1 không đạt rc 0 — không chạy H2–H4"
RA["checkpoint_cuoi"] = ds_cp()
try:
    _log = open(os.path.join(SB, "tmp", "chan.log"), encoding="utf-8").read().splitlines()
except OSError:
    _log = []
RA["chan_log"] = _log[-60:]
RA["chan_tong"] = {"so_dong": len(_log), "CHAN": sum(1 for x in _log if x.split(" ", 2)[1:2] == ["CHAN"] or " CHAN " in x),
                   "GIET_GIA": sum(1 for x in _log if "GIET_GIA" in x), "NAP_LOP_CHAN": sum(1 for x in _log if "NAP_LOP_CHAN" in x),
                   "chan_khac_nhau": sorted({x.split(" CHAN ", 1)[1][:160] for x in _log if " CHAN " in x})[:40]}
print("RA=" + json.dumps(RA, ensure_ascii=False))
