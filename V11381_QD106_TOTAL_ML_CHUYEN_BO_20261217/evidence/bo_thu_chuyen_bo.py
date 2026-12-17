# -*- coding: utf-8 -*-
"""17/12/2026 — BỘ THỬ CHUYỂN BỘ MODEL (chỉ thư viện chuẩn, KHÔNG nạp mã dự án, KHÔNG đụng thư mục model thật).

Chạy trên Linux (cần fork + flock + rename POSIX) trong một thư mục tạm riêng:  python3 bo_thu_chuyen_bo.py <thu_muc_tam> [hạt_giống]
In một dòng @@KQ@@<json>. Tệp model GIẢ (đầu tệp ghi số phiên bản + độ dài), cỡ = cỡ thật / 20.

Bốn cách chuyển bộ được so:
  M0  ghi thẳng (như bộ học lại đang chạy: mở 'wb' từng tệp trong thư mục đang phục vụ, model → scaler → metrics rời nhau)
  A   vùng riêng V11379: chép sang <tên>.vr_tmp (fsync) → nhật ký DOI_TEN → os.replace lần lượt 28 tệp → XONG; phục hồi trả tệp đã đổi
  S   như B nhưng data/models là LIÊN KẾT tượng trưng trỏ vào models_v/<phiên bản>; đổi liên kết bằng một os.replace; lượt dự đoán KHÔNG
      ghim (mở qua liên kết từng tệp như mã hôm nay) — cách sửa ít mã nhất
  B   thư mục phiên bản + tệp con trỏ CURRENT: dựng đủ bộ trong models_v/<phiên bản>/ → kiểm → đổi CURRENT bằng MỘT os.replace (dưới flock,
      soát con trỏ chưa bị ai đổi); lượt dự đoán đọc CURRENT MỘT LẦN đầu lượt rồi đọc mọi tệp trong thư mục đó; dọn giữ 3 phiên bản
  C   như A nhưng bước đổi tên giữ flock LOCK_EX, lượt dự đoán giữ LOCK_SH suốt lượt (C+: lượt dự đoán thấy nhật ký dở thì từ chối, không đọc)
Lượt dự đoán giả đọc đúng thứ tự lượt ML 05:00: MT → MN → MB; mỗi miền smart-ensemble (4 ML) → smart-ml (xgboost + rf) → combo-no-token (4 ML).
"""
import fcntl
import json
import multiprocessing as mp
import os
import random
import shutil
import signal
import sqlite3
import sys
import time

ROOT = sys.argv[1]
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 17122026
random.seed(SEED)
REG = ["MT", "MN", "MB"]
CO_THAT = {"random-forest": 14_400_000, "meta_learner": 1_040_000, "lstm": 920_719, "xgboost": 815_000}


def ten_bo():
    t = []
    for r in REG:
        t += [f"meta_learner_{r}.pkl", f"lstm_{r}.pt", f"lstm_{r}_metrics.json"]
        for m in ("xgboost", "random-forest"):
            t += [f"{m}_{r}.joblib", f"{m}_{r}_scaler.joblib", f"{m}_{r}_metrics.json"]
    t.append("_v10952_ket_qua_huan_luyen.json")
    return sorted(t)


TEN = ten_bo()                                   # 28 tệp, đúng số tệp lượt VR1 thay


def co(ten):
    if ten.endswith(("_metrics.json", "_scaler.joblib")) or ten.startswith("_v10952"):
        return 1300
    for k, v in CO_THAT.items():
        if ten.startswith(k):
            return v // 20
    return 4000


def noi_dung(ten, ver):
    n = co(ten)
    dau = b"VER=%06d;LEN=%09d;" % (ver, n)
    return dau + bytes([ver % 251]) * (n - len(dau))


def doc_ver(p):
    try:
        with open(p, "rb") as f:
            b = f.read()
    except FileNotFoundError:
        return ("MAT", None)
    try:
        v, n = int(b[4:10]), int(b[15:24])
    except Exception:
        return ("HONG", None)
    return ("OK", v) if len(b) == n else ("HONG", v)


# thứ tự đọc của một lượt ML 05:00 (một miền): smart-ensemble · smart-ml · combo-no-token
def thu_tu_doc():
    t = []
    for r in REG:
        bon = [[f"meta_learner_{r}.pkl"], [f"lstm_{r}.pt", f"lstm_{r}_metrics.json"]] + \
              [[f"{m}_{r}.joblib", f"{m}_{r}_scaler.joblib", f"{m}_{r}_metrics.json"] for m in ("xgboost", "random-forest")]
        t += bon + bon[2:] + bon
    return t


DOC = thu_tu_doc()
# thứ tự ghi của bộ học lại đang chạy: _retrain_all (từng miền: meta → xgboost 3 tệp → rf 3 tệp) rồi LSTM từng miền, cuối cùng tệp kết quả
GHI_M0 = []
for _r in ("MN", "MT", "MB"):
    GHI_M0 += [f"meta_learner_{_r}.pkl"] + [f"{m}_{_r}{s}" for m in ("xgboost", "random-forest") for s in (".joblib", "_scaler.joblib", "_metrics.json")]
GHI_M0.append("_v10952_ket_qua_huan_luyen.json")
for _r in ("MN", "MT", "MB"):
    GHI_M0 += [f"lstm_{_r}.pt", f"lstm_{_r}_metrics.json"]
assert sorted(GHI_M0) == TEN


def fsync_dir(d):
    fd = os.open(d, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def ghi_tep(p, b, cham=0.0):
    with open(p, "wb") as f:
        for i in range(0, len(b), 65536):
            f.write(b[i:i + 65536])
            if cham:
                time.sleep(cham)
        f.flush()
        os.fsync(f.fileno())


def canh_bao(loai, muc, cau):
    con = sqlite3.connect(os.path.join(ROOT, "alerts.db"), timeout=30)
    con.execute("CREATE TABLE IF NOT EXISTS system_alerts (id INTEGER PRIMARY KEY, date TEXT, alert_type TEXT, severity TEXT, message TEXT, "
                "UNIQUE(date, alert_type, message))")
    con.execute("INSERT OR IGNORE INTO system_alerts (date, alert_type, severity, message) VALUES ('2026-12-17',?,?,?)", (loai, muc, cau[:500]))
    con.commit()
    con.close()


# ------------------------------------------------------------------ dựng bộ
class CachLam:
    def __init__(self, ma):
        self.ma = ma
        self.g = os.path.join(ROOT, ma)
        self.pv = os.path.join(self.g, "models")            # M0/A/C: thư mục đang phục vụ
        self.vr = os.path.join(self.g, "vung")
        self.pre = os.path.join(self.g, "pre")
        self.nk = os.path.join(self.g, "HOAN_DOI.json")
        self.khoa = os.path.join(self.g, ".khoa")
        self.vdir = os.path.join(self.g, "models_v")         # B
        self.cur = os.path.join(self.g, "CURRENT")

    def khoi_tao(self, ver=1):
        shutil.rmtree(self.g, ignore_errors=True)
        os.makedirs(self.g)
        open(self.khoa, "w").close()
        if self.ma in ("B", "S"):
            d = os.path.join(self.vdir, "%06d" % ver)
            os.makedirs(d)
            for t in TEN:
                ghi_tep(os.path.join(d, t), noi_dung(t, ver))
            if self.ma == "B":
                self._dat_con_tro(ver)
            else:
                self._dat_lien_ket(ver)
        else:
            os.makedirs(self.pv)
            for t in TEN:
                ghi_tep(os.path.join(self.pv, t), noi_dung(t, ver))

    def _dat_con_tro(self, ver):
        tam = self.cur + ".tmp"
        with open(tam, "w") as f:
            f.write("%06d" % ver)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tam, self.cur)
        fsync_dir(self.g)

    def _dat_lien_ket(self, ver):
        tam = self.pv + ".tmp_lk"
        if os.path.lexists(tam):
            os.remove(tam)
        os.symlink(os.path.join("models_v", "%06d" % ver), tam)
        os.replace(tam, self.pv)                             # đổi liên kết bằng MỘT os.replace
        fsync_dir(self.g)

    def con_tro(self):
        if self.ma == "S":
            return int(os.path.basename(os.readlink(self.pv)))
        with open(self.cur) as f:
            return int(f.read().strip())

    # ---- dựng bộ mới trong vùng (A/C) hoặc thư mục phiên bản (B); thieu = tên tệp bỏ ra để thử thiếu tệp
    def dung_moi(self, ver, thieu=None):
        d = os.path.join(self.vdir, "%06d" % ver) if self.ma in ("B", "S") else os.path.join(self.vr, "%06d" % ver)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        for t in TEN:
            if t != thieu:
                ghi_tep(os.path.join(d, t), noi_dung(t, ver))
        fsync_dir(d)
        return d

    def kiem(self, d, ver):
        loi = [t for t in TEN if doc_ver(os.path.join(d, t)) != ("OK", ver)]
        return loi

    # ---- chuyển bộ
    def chuyen(self, ver, thieu=None, cham=0.0, con_tro_dau=None):
        if self.ma == "M0":
            for t in GHI_M0:                                 # mã đang chạy: không vùng riêng, không kiểm
                if t == thieu:
                    continue
                ghi_tep(os.path.join(self.pv, t), noi_dung(t, ver), cham)
            return {"thay": True}
        d = self.dung_moi(ver, thieu)
        loi = self.kiem(d, ver)
        if loi:
            canh_bao("RETRAIN_SET_NOT_SWAPPED", "WARNING", f"{self.ma} ver {ver}: kiem khong dat {loi[:3]} — giu bo dang phuc vu")
            return {"thay": False, "ly_do": "KIEM_KHONG_DAT", "loi": loi}
        if self.ma in ("B", "S"):
            fd = os.open(self.khoa, os.O_RDWR)
            fcntl.flock(fd, fcntl.LOCK_EX)
            try:
                hien = self.con_tro()
                if con_tro_dau is not None and hien != con_tro_dau:
                    canh_bao("RETRAIN_SET_NOT_SWAPPED", "WARNING", f"{self.ma} ver {ver}: XUNG_DOT con tro {hien} != {con_tro_dau}")
                    return {"thay": False, "ly_do": "XUNG_DOT"}
                if self.ma == "B":
                    self._dat_con_tro(ver)
                else:
                    self._dat_lien_ket(ver)
            finally:
                os.close(fd)
            self.don_phien_ban()
            return {"thay": True}
        # A / C
        if not os.path.isdir(self.pre) or True:
            shutil.rmtree(self.pre, ignore_errors=True)
            shutil.copytree(self.pv, self.pre)              # mốc trước học (vai trò checkpoint)
        nk = {"pha": "CHEP", "ver": ver}
        self._ghi_nk(nk)
        for t in TEN:
            tam = os.path.join(self.pv, t + ".vr_tmp")
            shutil.copyfile(os.path.join(d, t), tam)
            with open(tam, "rb+") as f:
                os.fsync(f.fileno())
            if cham:
                time.sleep(cham)
        fd = None
        if self.ma == "C":
            fd = os.open(self.khoa, os.O_RDWR)
            fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            nk["pha"] = "DOI_TEN"
            self._ghi_nk(nk)
            for t in TEN:
                os.replace(os.path.join(self.pv, t + ".vr_tmp"), os.path.join(self.pv, t))
                if cham:
                    time.sleep(cham)
            fsync_dir(self.pv)
            nk["pha"] = "XONG"
            self._ghi_nk(nk)
        finally:
            if fd is not None:
                os.close(fd)
        return {"thay": True}

    def _ghi_nk(self, nk):
        tam = self.nk + ".tmp"
        with open(tam, "w") as f:
            json.dump(nk, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tam, self.nk)

    def don_phien_ban(self, giu=3):
        ds = sorted(os.listdir(self.vdir))
        hien = "%06d" % self.con_tro()
        for x in ds[:-giu]:
            if x != hien:
                shutil.rmtree(os.path.join(self.vdir, x), ignore_errors=True)

    # ---- phục hồi lượt dở (A/C: như --phuc-hoi V11379; B: chỉ dọn thư mục phiên bản dở)
    def phuc_hoi(self):
        if self.ma in ("B", "S"):
            hien = "%06d" % self.con_tro()
            bo = [x for x in os.listdir(self.vdir) if x > hien and self.kiem(os.path.join(self.vdir, x), int(x))]
            for x in bo:
                shutil.rmtree(os.path.join(self.vdir, x), ignore_errors=True)
            if bo:
                canh_bao("RETRAIN_ABANDONED", "WARNING", f"{self.ma}: don {len(bo)} thu muc phien ban do dang; bo dang phuc vu khong doi")
            return {"tra": 0, "don": len(bo)}
        if self.ma == "M0" or not os.path.exists(self.nk):
            return {"tra": 0}
        with open(self.nk) as f:
            nk = json.load(f)
        if nk.get("pha") not in ("CHEP", "DOI_TEN"):
            return {"tra": 0}
        for t in TEN:
            tam = os.path.join(self.pv, t + ".vr_tmp")
            if os.path.exists(tam):
                os.remove(tam)
        tra = 0
        for t in TEN:
            if doc_ver(os.path.join(self.pv, t))[1] == nk["ver"]:
                tam = os.path.join(self.pv, t + ".tra_tmp")
                shutil.copyfile(os.path.join(self.pre, t), tam)
                os.replace(tam, os.path.join(self.pv, t))
                tra += 1
        fsync_dir(self.pv)
        nk["pha"] = "DA_TRA_VE"
        self._ghi_nk(nk)
        canh_bao("RETRAIN_SWAP_INTERRUPTED", "CRITICAL", f"{self.ma}: thay bo dang do ver {nk['ver']} — tra ve {tra} tep")
        return {"tra": tra}

    # ---- trạng thái bộ đang phục vụ
    def trang_thai(self):
        if self.ma == "B":
            d = os.path.join(self.vdir, "%06d" % self.con_tro())
        else:
            d = self.pv                                      # S: đi qua liên kết
        v = [doc_ver(os.path.join(d, t)) for t in TEN]
        vers = sorted({x[1] for x in v if x[0] == "OK"})
        return {"phien_ban": vers, "hong": sum(1 for x in v if x[0] == "HONG"), "mat": sum(1 for x in v if x[0] == "MAT"),
                "tron": len(vers) > 1, "tmp_sot": len([x for x in os.listdir(d) if x.endswith(".vr_tmp")]) if os.path.isdir(d) else 0}


# ------------------------------------------------------------------ lượt dự đoán giả
def mot_luot(cl, cplus=False):
    fd = None
    if cl.ma == "C":
        fd = os.open(cl.khoa, os.O_RDWR)
        fcntl.flock(fd, fcntl.LOCK_SH)
    try:
        if cl.ma == "C" and cplus and os.path.exists(cl.nk):
            try:
                with open(cl.nk) as f:
                    if json.load(f).get("pha") == "DOI_TEN":
                        return {"tu_choi": 1}
            except Exception:
                pass
        if cl.ma == "B":
            d = os.path.join(cl.vdir, "%06d" % cl.con_tro())    # ghim MỘT lần đầu lượt
        else:
            d = cl.pv
        thay, hong, mat, lech_trong_model = set(), 0, 0, 0
        for nhom in DOC:
            vv = []
            for t in nhom:
                tt, v = doc_ver(os.path.join(d, t))
                if tt == "MAT":
                    mat += 1
                elif tt == "HONG":
                    hong += 1
                else:
                    thay.add(v)
                    vv.append(v)
            if len(set(vv)) > 1:
                lech_trong_model += 1
        return {"tron": int(len(thay) > 1), "lech_trong_model": int(lech_trong_model > 0), "hong": int(hong > 0), "mat": int(mat > 0)}
    finally:
        if fd is not None:
            os.close(fd)


def tien_trinh_doc(ma, cplus, dung, q):
    cl = CachLam(ma)
    tk = {"luot": 0, "tron": 0, "lech_trong_model": 0, "hong": 0, "mat": 0, "tu_choi": 0, "loi": 0}
    while not dung.is_set():
        try:
            r = mot_luot(cl, cplus)
        except Exception:
            tk["loi"] += 1
            continue
        tk["luot"] += 1
        for k, v in r.items():
            tk[k] += v
    q.put(tk)


# ------------------------------------------------------------------ các phép thử
def thu_doc_lien_tuc(ma, giay=6.0, n_doc=4, cplus=False):
    """T1: đọc liên tục trong lúc thay bộ liên tục."""
    cl = CachLam(ma)
    cl.khoi_tao(1)
    dung, q = mp.Event(), mp.Queue()
    ps = [mp.Process(target=tien_trinh_doc, args=(ma, cplus, dung, q)) for _ in range(n_doc)]
    for p in ps:
        p.start()
    t0, ver, so_thay = time.time(), 1, 0
    while time.time() - t0 < giay:
        ver += 1
        if cl.chuyen(ver, cham=0.0005 if ma == "M0" else 0.0).get("thay"):
            so_thay += 1
        time.sleep(0.02)
    dung.set()
    tong = {"luot": 0, "tron": 0, "lech_trong_model": 0, "hong": 0, "mat": 0, "tu_choi": 0, "loi": 0}
    for _ in ps:
        for k, v in q.get().items():
            tong[k] += v
    for p in ps:
        p.join()
    tong["so_lan_thay"] = so_thay
    tong["cuoi"] = cl.trang_thai()
    return tong


def _chay_chuyen(ma, ver, cham):
    CachLam(ma).chuyen(ver, cham=cham)
    os._exit(0)


def thu_giet(ma, so_lan=20, cham=0.002):
    """T2: giết tiến trình chuyển bộ ở điểm ngẫu nhiên, đọc trạng thái, chạy phục hồi, đọc lại."""
    cl = CachLam(ma)
    cl.khoi_tao(1)
    # đo một lượt chuyển trọn để biết khoảng giết
    t = time.time()
    p = mp.Process(target=_chay_chuyen, args=(ma, 2, cham))
    p.start()
    p.join()
    dai = time.time() - t
    kq = {"dai_mot_lan_giay": round(dai, 3), "lan": 0, "tron_sau_giet": 0, "hong_sau_giet": 0, "tron_sau_phuc_hoi": 0, "hong_sau_phuc_hoi": 0,
          "doi_moi_hoan_toan": 0, "giu_cu_hoan_toan": 0, "tep_tra": 0}
    ver = 2
    for _ in range(so_lan):
        ver += 1
        p = mp.Process(target=_chay_chuyen, args=(ma, ver, cham))
        p.start()
        time.sleep(random.uniform(0.05, 1.0) * dai)
        if p.is_alive():
            os.kill(p.pid, signal.SIGKILL)
        p.join()
        kq["lan"] += 1
        tt = cl.trang_thai()
        kq["tron_sau_giet"] += int(tt["tron"])
        kq["hong_sau_giet"] += int(tt["hong"] > 0 or tt["mat"] > 0)
        r = cl.phuc_hoi()
        kq["tep_tra"] += r.get("tra", 0)
        tt2 = cl.trang_thai()
        kq["tron_sau_phuc_hoi"] += int(tt2["tron"])
        kq["hong_sau_phuc_hoi"] += int(tt2["hong"] > 0 or tt2["mat"] > 0)
        if not tt2["tron"] and tt2["phien_ban"] == [ver]:
            kq["doi_moi_hoan_toan"] += 1
        elif not tt2["tron"]:
            kq["giu_cu_hoan_toan"] += 1
        if ma in ("M0",) and tt2["tron"]:                    # M0 không có gì tự trả: ghi đè lại bộ cũ nhất cho lần sau
            pass
    return kq


def thu_thieu_tep(ma):
    """T3: bộ mới thiếu một tệp scaler."""
    cl = CachLam(ma)
    cl.khoi_tao(1)
    r = cl.chuyen(2, thieu="xgboost_MB_scaler.joblib")
    tt = cl.trang_thai()
    lech = doc_ver(os.path.join(cl.pv if ma != "B" else os.path.join(cl.vdir, "%06d" % cl.con_tro()), "xgboost_MB.joblib"))[1] != \
        doc_ver(os.path.join(cl.pv if ma != "B" else os.path.join(cl.vdir, "%06d" % cl.con_tro()), "xgboost_MB_scaler.joblib"))[1]
    return {"thay": r.get("thay"), "ly_do": r.get("ly_do"), "bo_phuc_vu": tt["phien_ban"], "tron": tt["tron"], "model_moi_scaler_cu_xgb_MB": lech}


def _chen(ma, ver, cham, q):
    cl = CachLam(ma)
    dau = cl.con_tro() if ma in ("B", "S") else None
    try:
        r = cl.chuyen(ver, cham=cham, con_tro_dau=dau)
    except Exception as e:
        r = {"loi": repr(e)}
    q.put((ver, r))


def thu_hai_luot_chen(ma, khoa_luot=True):
    """T4: hai lượt học chen nhau. khoa_luot=True mô phỏng flock giữa hai lượt bộ học lại (như V11379 _Khoa) — lượt sau bị từ chối;
    khoa_luot=False mô phỏng một nơi ghi KHÔNG qua khoá (route /api/ml-models/train ghi thẳng 3 tệp xgboost_MB) giữa lúc lượt kia đổi tên."""
    cl = CachLam(ma)
    cl.khoi_tao(1)
    if khoa_luot:
        q = mp.Queue()
        if ma == "S":
            ps = [mp.Process(target=_chen, args=(ma, v, 0.002, q)) for v in (2, 3)]
            for p in ps:
                p.start()
            for p in ps:
                p.join()
            return {"ket_qua": [q.get() for _ in ps], "cuoi": cl.trang_thai()}
        if ma == "M0":
            ps = [mp.Process(target=_chen, args=(ma, v, 0.0005, q)) for v in (2, 3)]
        else:
            ps = [mp.Process(target=_chen, args=(ma, v, 0.002, q)) for v in (2, 3)]
        # M0 không có khoá liên tiến trình nào (training_lock là khoá trong một tiến trình) ⇒ hai lượt chạy song song thật
        # A/C: bản thử V11379 có flock cả lượt ⇒ mô phỏng bằng flock trên tệp .khoa_luot
        if ma in ("A", "C"):
            ps = [mp.Process(target=_chen_co_khoa_luot, args=(ma, v, q)) for v in (2, 3)]
        for p in ps:
            p.start()
        for p in ps:
            p.join()
        kq = [q.get() for _ in ps]
        return {"ket_qua": kq, "cuoi": cl.trang_thai()}
    # một nơi ghi ngoài khoá chen vào lúc bộ học lại đang thay bộ: thử ở ba thời điểm (đầu · giữa · gần cuối lượt thay)
    t = time.time()
    p = mp.Process(target=_chay_chuyen, args=(ma, 2, 0.003))
    p.start()
    p.join()
    dai = time.time() - t
    ra = {}
    for phan in (0.1, 0.5, 0.9):
        cl.khoi_tao(1)
        p = mp.Process(target=_chay_chuyen, args=(ma, 2, 0.003))
        p.start()
        time.sleep(phan * dai)
        d = os.path.join(ROOT, ma, "models")   # route ghi vào data/models — M0/A: thư mục đang phục vụ; S: qua liên kết vào bản đang trỏ; B: thư mục cũ không còn được đọc
        if ma == "B":
            os.makedirs(d, exist_ok=True)
        for tn in ("xgboost_MB.joblib", "xgboost_MB_scaler.joblib", "xgboost_MB_metrics.json"):
            ghi_tep(os.path.join(d, tn), noi_dung(tn, 99))
        p.join()
        tt = cl.trang_thai()
        ra[str(phan)] = {"phien_ban": tt["phien_ban"], "tron": tt["tron"],
                         "ban_ghi_ngoai_con": 99 in tt["phien_ban"]}
    return {"dai_giay": round(dai, 3), "theo_thoi_diem": ra}


def _chen_co_khoa_luot(ma, ver, q):
    fd = os.open(os.path.join(ROOT, ma, ".khoa_luot"), os.O_RDWR | os.O_CREAT)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        q.put((ver, {"thay": False, "ly_do": "LUOT_KHAC_DANG_GIU_KHOA"}))
        return
    try:
        q.put((ver, CachLam(ma).chuyen(ver, cham=0.002)))
    finally:
        os.close(fd)


def main():
    os.makedirs(ROOT, exist_ok=True)
    kq = {"seed": SEED, "so_tep_bo": len(TEN), "so_doc_moi_luot": sum(len(x) for x in DOC)}
    kq["T1"] = {ma: thu_doc_lien_tuc(ma) for ma in ("M0", "A", "B", "S", "C")}
    kq["T1"]["C+"] = thu_doc_lien_tuc("C", cplus=True)
    kq["T2"] = {ma: thu_giet(ma) for ma in ("M0", "A", "B", "S", "C")}
    # T2 kèm đọc: sau một lần giết giữa pha đổi tên, lượt dự đoán chạy TRƯỚC phục hồi thấy gì (C+ từ chối)
    kq["T2_doc_truoc_phuc_hoi"] = {}
    for ma, cplus in (("A", False), ("C", False), ("C", True), ("B", False), ("S", False)):
        cl = CachLam(ma)
        cl.khoi_tao(1)
        if ma in ("B", "S"):
            cl.dung_moi(2)                                   # chết sau khi dựng thư mục, trước khi đổi con trỏ / liên kết
        else:
            cl.dung_moi(2)
            shutil.rmtree(cl.pre, ignore_errors=True)
            shutil.copytree(cl.pv, cl.pre)
            cl._ghi_nk({"pha": "DOI_TEN", "ver": 2})
            for t in TEN[:10]:                               # chết sau 10/28 lần đổi tên
                ghi_tep(os.path.join(cl.pv, t), noi_dung(t, 2))
        kq["T2_doc_truoc_phuc_hoi"][ma + ("+" if cplus else "")] = mot_luot(cl, cplus)
    kq["T3"] = {ma: thu_thieu_tep(ma) for ma in ("M0", "A", "B", "S", "C")}
    kq["T4_hai_luot_cung_bo_hoc"] = {ma: thu_hai_luot_chen(ma, True) for ma in ("M0", "A", "B", "S")}
    kq["T4_noi_ghi_ngoai_khoa"] = {ma: thu_hai_luot_chen(ma, False) for ma in ("M0", "A", "B", "S")}
    con = sqlite3.connect(os.path.join(ROOT, "alerts.db"))
    kq["canh_bao"] = [list(r) for r in con.execute("SELECT alert_type, severity, COUNT(*) FROM system_alerts GROUP BY alert_type, severity")]
    con.close()
    print("@@KQ@@" + json.dumps(kq, ensure_ascii=False))


if __name__ == "__main__":
    mp.set_start_method("fork")
    main()
