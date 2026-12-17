"""FU-496 · 17/12/2026 — dựng bản chạy CỤC BỘ máy dev để chụp 7 khung: mã kho (đã khớp sha đang phục vụ) + bản chép DB cục bộ.

Bốn lớp chặn, mỗi lớp có phép kiểm in ra (không có phép thì không chạy):
  L1  scheduler TẮT bằng cờ có thật trong mã: scheduler.py:8550 `is_enabled = get_setting('system','auto_scheduler') == '1'`;
      mọi add_job + _scheduler.start() nằm trong `if is_enabled:` (8560 → 9818); nhánh else 9831–9832 chỉ ghi log «Scheduler TẮT».
      ⇒ đặt app_settings(system, auto_scheduler) = '0' TRONG BẢN CHÉP.
  L2  bản chép DB: xoá trắng giá trị nhóm ai_keys (6 khoá) + telegram_bot_token/telegram_chat_id, telegram_enabled = '0'.
  L3  môi trường tiến trình: bỏ mọi biến có KEY/TOKEN/SECRET/PASS trong tên; .env của bản chép chỉ có SESSION_SECRET giả (ngẫu nhiên, không in).
  L4  chặn mạng: sitecustomize trong thư mục riêng chặn mọi kết nối socket tới địa chỉ KHÔNG phải vòng lặp nội bộ (kể cả tên miền).

Chạy:  python docs/phien_20261206/chi_thi_1712/fu496/dung_ban_chep_cuc_bo.py <thư_mục_làm_việc>
Ra:    dung_ban_chep_cuc_bo_out.txt — dòng cuối DUNG_BAN_CHEP=DAT|DUNG
"""
import hashlib
import os
import secrets
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
OUT = HERE / "dung_ban_chep_cuc_bo_out.txt"
SHA_PHUC_VU = {  # đo 17/12/2026 trên máy chủ — do_sha_dang_phuc_vu_out.txt (14/14 KHỚP)
    "web/frontend/settings.html": "af614917371dc7d3", "web/frontend/settings.js": "22389285505888f3",
    "web/backend/_v20261205_kiem_qd096.py": "7a875ce6eff0ad64", "web/frontend/monitoring.html": "bcb0dd625f64bb5d",
    "web/backend/_v87_master_board.py": "709863242a1ac593", "web/backend/_v98_command_center.py": "5f51b3f56de68b3c",
    "web/frontend/search.html": "4668bab57f02194e", "web/frontend/accuracy.js": "da3b1cfa4c2662da",
    "web/frontend/pnl-tracker.html": "87fb0442a983dd55", "web/backend/main.py": "5e0b7050eb0fbd58",
    "web/frontend/app.js": "782454265cdca0a1", "web/frontend/du-doan-test.html": "46e63e8a748bbfe0",
    "web/frontend/index.html": "9f84b2f8ba32b384", "web/frontend/accuracy.html": "32583b490e3fc0b3",
}
CHAN_MANG = r'''
import ipaddress, socket
_goc_connect = socket.socket.connect
_goc_cc = socket.create_connection
def _la_noi_bo(host):
    try:
        return ipaddress.ip_address(host).is_loopback
    except Exception:
        return host in ("localhost",)
def _connect(self, addr):
    host = addr[0] if isinstance(addr, tuple) else addr
    if isinstance(host, str) and not _la_noi_bo(host):
        raise ConnectionRefusedError("CHAN_MANG: chi cho phep vong lap noi bo, chan " + str(host))
    return _goc_connect(self, addr)
def _cc(address, *a, **k):
    if not _la_noi_bo(address[0]):
        raise ConnectionRefusedError("CHAN_MANG: chi cho phep vong lap noi bo, chan " + str(address[0]))
    return _goc_cc(address, *a, **k)
socket.socket.connect = _connect
socket.create_connection = _cc
_goc_gai = socket.getaddrinfo
def _gai(host, *a, **k):
    if host not in (None, "localhost") and not _la_noi_bo(str(host)):
        raise socket.gaierror("CHAN_MANG: khong phan giai ten ngoai " + str(host))
    return _goc_gai(host, *a, **k)
socket.getaddrinfo = _gai
'''


def sha(b: bytes) -> str:
    return hashlib.sha256(b.replace(b"\r", b"")).hexdigest()[:16]


def ghi_an_toan(p: Path, s: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p) + ".tmp", "w", encoding="utf-8", newline="") as fh:
        fh.write(s)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(str(p) + ".tmp", p)


def moi_truong_sach(chan: Path, goc: Path) -> dict:
    env = {k: v for k, v in os.environ.items() if not any(x in k.upper() for x in ("KEY", "TOKEN", "SECRET", "PASS"))}
    env["PYTHONPATH"] = os.pathsep.join([str(chan), str(goc / "web" / "backend")])
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def main() -> int:
    lam = Path(sys.argv[1]).resolve()
    goc, chan = lam / "goc", lam / "chan_mang"
    dong, dat = [f"FU-496 · dựng bản chạy cục bộ — thư mục làm việc: <scratch phiên>/{lam.name}"], True
    if goc.exists():
        shutil.rmtree(goc)
    shutil.copytree(REPO / "web", goc / "web", ignore=shutil.ignore_patterns("node_modules", "__pycache__", "_tmp_*"))
    lech = [t for t, s in SHA_PHUC_VU.items() if sha((goc / t).read_bytes()) != s]
    dong.append(f"[mã] 14 tệp FU-496 trong bản chép khớp sha đang phục vụ: {14 - len(lech)}/14 {lech if lech else ''}")
    dat &= not lech
    (goc / "data").mkdir(parents=True, exist_ok=True)
    db = goc / "data" / "lottery_ai.db"
    nguon = sqlite3.connect(f"file:{(REPO / 'data' / 'lottery_ai.db').as_posix()}?mode=ro", uri=True)
    moc = nguon.execute("select max(date) from lottery_results").fetchone()[0], nguon.execute("select max(created_at) from predictions").fetchone()[0]
    nguon.execute(f"VACUUM INTO '{db.as_posix()}'")
    nguon.close()
    dong.append(f"[dữ liệu] bản chép DB cục bộ — kết quả xổ tới {moc[0]} · dòng dự đoán mới nhất {moc[1]} (KHÔNG phải dữ liệu 17/12)")
    c = sqlite3.connect(str(db))
    n_key = c.execute("update app_settings set setting_value='' where category='ai_keys'").rowcount
    n_tg = c.execute("update app_settings set setting_value='' where category='notifications' and setting_key in ('telegram_bot_token','telegram_chat_id')").rowcount
    c.execute("update app_settings set setting_value='0' where category='notifications' and setting_key='telegram_enabled'")
    n_sch = c.execute("update app_settings set setting_value='0' where category='system' and setting_key='auto_scheduler'").rowcount
    c.commit()
    con_key = c.execute("select count(*) from app_settings where category='ai_keys' and coalesce(setting_value,'')<>''").fetchone()[0]
    con_tg = c.execute("select count(*) from app_settings where setting_key in ('telegram_bot_token','telegram_chat_id') and coalesce(setting_value,'')<>''").fetchone()[0]
    sch = c.execute("select setting_value from app_settings where category='system' and setting_key='auto_scheduler'").fetchone()[0]
    c.close()
    dong.append(f"[L1] auto_scheduler bản chép = '{sch}' (sửa {n_sch} dòng) — scheduler.py:8550/8560/9831")
    dong.append(f"[L2] khoá AI đã trắng {n_key} dòng · còn giá trị {con_key} · telegram trắng {n_tg} dòng · còn {con_tg}")
    dat &= sch == "0" and con_key == 0 and con_tg == 0
    ghi_an_toan(goc / ".env", f"SESSION_SECRET={secrets.token_hex(32)}\n")
    ghi_an_toan(chan / "sitecustomize.py", CHAN_MANG)
    env = moi_truong_sach(chan, goc)
    con_env = [k for k in env if any(x in k.upper() for x in ("KEY", "TOKEN", "SECRET", "PASS"))]
    dong.append(f"[L3] biến môi trường tiến trình có KEY/TOKEN/SECRET/PASS: {len(con_env)} · .env bản chép chỉ 1 dòng SESSION_SECRET giả")
    dat &= not con_env
    thu = ("import socket,urllib.request\n"
           "r=[]\n"
           "for h,p in (('<máy chủ>',443),('<máy chủ>',53)):\n"
           "    try: socket.create_connection((h,p),timeout=3); r.append('MO')\n"
           "    except Exception as e: r.append('CHAN' if 'CHAN_MANG' in str(e) else 'LOI:'+type(e).__name__)\n"
           "for u in ('https://api.anthropic.com','https://openrouter.ai','https://generativelanguage.googleapis.com'):\n"
           "    try: urllib.request.urlopen(u,timeout=3); r.append('MO')\n"
           "    except Exception as e: r.append('CHAN' if 'CHAN_MANG' in str(e) else 'LOI:'+type(e).__name__+str(e)[:40])\n"
           "s=socket.socket(); s.bind(('<máy chủ>',0)); s.listen(1); p=s.getsockname()[1]\n"
           "try: socket.create_connection(('<máy chủ>',p),timeout=3); r.append('NOI_BO_MO')\n"
           "except Exception as e: r.append('NOI_BO_LOI')\n"
           "print(' '.join(r))\n")
    r = subprocess.run([sys.executable, "-c", thu], env=env, capture_output=True, text=True, cwd=str(goc / "web" / "backend"))
    kq = r.stdout.strip()
    dong.append(f"[L4] thử chặn mạng (2 IP ngoài · 3 tên miền hãng AI · 1 vòng lặp nội bộ): {kq}")
    dat &= kq == "CHAN CHAN CHAN CHAN CHAN NOI_BO_MO"
    dong.append(f"DUNG_BAN_CHEP={'DAT' if dat else 'DUNG'}")
    s = "\n".join(dong) + "\n"
    print(s)
    ghi_an_toan(OUT, s)
    return 0 if dat else 1


if __name__ == "__main__":
    sys.exit(main())
