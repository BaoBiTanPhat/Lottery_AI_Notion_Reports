"""FU-496 · 17/12/2026 — mở / kiểm / dừng webapp bản chép cục bộ (<máy chủ>:8765) dựng bởi dung_ban_chep_cuc_bo.py.

  python chay_ban_chep_cuc_bo.py <thư_mục_làm_việc> --mo      mở tiến trình (môi trường sạch + chặn mạng), ghi PID
  python chay_ban_chep_cuc_bo.py <thư_mục_làm_việc> --kiem    soát: scheduler không chạy, không job, khoá AI vẫn trắng, log khởi động
  python chay_ban_chep_cuc_bo.py <thư_mục_làm_việc> --dung    dừng ĐÚNG PID đã ghi (cây tiến trình của chính nó)
"""
import os
import sqlite3
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dung_ban_chep_cuc_bo import moi_truong_sach, ghi_an_toan  # noqa: E402

CONG = 8765


def main() -> int:
    lam, lenh = Path(sys.argv[1]).resolve(), sys.argv[2]
    goc, chan = lam / "goc", lam / "chan_mang"
    pidf, logf = lam / "uvicorn.pid", lam / "uvicorn.log"
    if lenh == "--mo":
        env = moi_truong_sach(chan, goc)
        fh = open(logf, "wb")
        p = subprocess.Popen([sys.executable, "-m", "uvicorn", "main:app", "--host", "<máy chủ>", "--port", str(CONG)],
                             cwd=str(goc / "web" / "backend"), env=env, stdout=fh, stderr=subprocess.STDOUT,
                             creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0))
        ghi_an_toan(pidf, str(p.pid))
        for _ in range(180):
            time.sleep(2)
            try:
                with urllib.request.urlopen(f"http://<máy chủ>:{CONG}/api/health", timeout=3) as r:
                    print(f"MO=DAT PID {p.pid} · /api/health {r.status}")
                    return 0
            except Exception:
                if p.poll() is not None:
                    print(f"MO=LOI tiến trình thoát mã {p.returncode} — xem uvicorn.log")
                    return 1
        print("MO=QUA_HAN")
        return 1
    if lenh == "--kiem":
        log = logf.read_text(encoding="utf-8", errors="replace")
        c = sqlite3.connect(f"file:{(goc / 'data' / 'lottery_ai.db').as_posix()}?mode=ro", uri=True)
        sch = c.execute("select setting_value from app_settings where category='system' and setting_key='auto_scheduler'").fetchone()[0]
        key = c.execute("select count(*) from app_settings where category='ai_keys' and coalesce(setting_value,'')<>''").fetchone()[0]
        try:
            tat = c.execute("select count(*) from scheduler_logs where message like '%Scheduler TẮT%' and log_time >= datetime('now','-30 minutes')").fetchone()[0]
            bat = c.execute("select count(*) from scheduler_logs where message like '%Scheduler đã khởi động: MN=%' and log_time >= datetime('now','-30 minutes')").fetchone()[0]
        except Exception as e:
            tat = bat = f"không đọc được ({e})"
        c.close()
        dong = [f"auto_scheduler sau khởi động = '{sch}' · khoá AI còn giá trị {key}",
                f"scheduler_logs 30 phút gần (giờ UTC, §55): 'Scheduler TẮT' {tat} · 'Scheduler đã khởi động: MN=' {bat}",
                "ghi chú: main.py:3077 in «[SCHEDULER] Scheduler đã khởi động thành công!» VÔ ĐIỀU KIỆN sau init_scheduler() — không phải dấu hiệu scheduler chạy",
                f"log tiến trình: 'Added job' {log.count('Added job')} · 'Scheduler đã khởi động: MN=' (scheduler.py:9819) {log.count('Scheduler đã khởi động: MN=')} · "
                f"'CHAN_MANG' {log.count('CHAN_MANG')} · 'Traceback' {log.count('Traceback')}",
                f"dòng [SCHEDULER] trong log: {[l for l in log.splitlines() if '[SCHEDULER]' in l or 'V10772B' in l][:4]}"]
        ok = sch == "0" and key == 0 and log.count("Added job") == 0 and log.count("Scheduler đã khởi động: MN=") == 0 and isinstance(tat, int) and tat >= 1 and bat == 0
        dong.append(f"KIEM_BAN_CHEP={'DAT' if ok else 'DUNG'}")
        print("\n".join(dong))
        return 0 if ok else 1
    if lenh == "--dung":
        pid = pidf.read_text().strip()
        r = subprocess.run(["taskkill", "/PID", pid, "/T", "/F"], capture_output=True, text=True)
        print(f"DUNG PID {pid}: {r.returncode} {r.stdout.strip()[:200]}")
        return r.returncode
    return 2


if __name__ == "__main__":
    sys.exit(main())
