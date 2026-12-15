# -*- coding: utf-8 -*-
"""FU-493 · QD-104 (3) — LỚP CHẶN cho mọi tiến trình Python trong bản chép học lại thật. Được chép thành <SB><tệp tạm> và nạp
qua PYTHONPATH, nên CẢ bộ chạy, bộ học lại `_v10646_retrain_guard.py` LẪN tiến trình con `_retrain_all.py` đều mang nó (Python tự nạp
sitecustomize lúc khởi động).

Chặn (PermissionError + ghi một dòng vào <SB><tệp tạm>):
  · mở để GHI / xoá / đổi tên / tạo thư mục / chép tới đường NGOÀI bản chép (trừ /dev, /proc);
  · sqlite3.connect tới tệp ngoài bản chép;
  · mọi kết nối mạng;
  · tiến trình con không phải python của venv, hoặc python có -I / -S / -E (lớp chặn sẽ không theo vào), hoặc env thiếu HL_SB;
  · os.system / os.exec* .
Tiêm lỗi (chỉ khi có biến HL_GIET_KHI_GHI = đường tuyệt đối một tệp model trong bản chép): lần đầu tệp đó được mở để ghi, một luồng phụ đợi tới
khi tệp có dữ liệu rồi `os._exit(137)` — giả lập tiến trình chết (mất điện / bị giết) đúng lúc đang ghi tệp model.
"""
import os
import sys
import threading

_SB = os.environ.get("HL_SB")
if _SB:
    _SB = os.path.realpath(_SB)
    _PY = os.path.realpath(sys.executable)
    _GIET = os.environ.get("HL_GIET_KHI_GHI")
    _GIET = os.path.realpath(_GIET) if _GIET else None
    _LOG = os.path.join(_SB, "tmp", "chan.log")
    _TL = threading.local()
    _DA_GIET = []

    def _trong(p):
        try:
            rp = os.path.realpath(os.fsdecode(p))
        except Exception:
            return False
        return rp == _SB or rp.startswith(_SB + os.sep) or rp.startswith("/dev/") or rp.startswith("/proc/")

    def _ghi(s):
        if getattr(_TL, "dang", False):
            return
        _TL.dang = True
        try:
            with open(_LOG, "a", encoding="utf-8") as f:
                f.write(f"{os.getpid()} {s}\n")
        except Exception:
            pass
        finally:
            _TL.dang = False

    def _giet_khi_co_du_lieu(p):
        def chay():
            import time
            t0 = time.time()
            co = 0
            while time.time() - t0 < 120:
                try:
                    co = os.path.getsize(p)
                except OSError:
                    co = 0
                if co > 0:
                    break
                time.sleep(0.0005)
            _ghi(f"GIET_GIA {os.path.basename(p)} co_luc_giet={co} sau={round(time.time() - t0, 3)}s")
            os._exit(137)
        threading.Thread(target=chay, daemon=True).start()

    def _chan(s):
        _ghi(f"CHAN {s}")
        raise PermissionError(f"bản chép học lại thật: chặn {s}")

    def _hook(ev, args):
        if getattr(_TL, "dang", False):
            return
        if ev == "open":
            p, mode, flags = args[0], args[1], args[2]
            if isinstance(p, int) or p is None:
                return
            ghi = (isinstance(mode, str) and any(c in mode for c in "wax+")) or \
                  (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
            if not ghi:
                return
            if not _trong(p):
                _chan(f"open-ghi {p}")
            if _GIET and not _DA_GIET and os.path.realpath(os.fsdecode(p)) == _GIET:
                _DA_GIET.append(1)
                _giet_khi_co_du_lieu(_GIET)
        elif ev in ("os.remove", "os.rename", "os.mkdir", "os.rmdir", "shutil.rmtree", "shutil.copyfile", "shutil.copytree", "os.utime",
                    "os.chmod", "os.truncate", "os.symlink", "os.link", "shutil.move"):
            for i, p in enumerate(args[:2]):
                if isinstance(p, (str, bytes, os.PathLike)) and not _trong(p):
                    if ev in ("shutil.copyfile", "shutil.copytree") and i == 0:
                        continue                      # nguồn chép: chỉ đọc
                    _chan(f"{ev} {p}")
        elif ev in ("socket.connect", "socket.getaddrinfo", "socket.bind", "socket.sendto"):
            _chan(ev)
        elif ev in ("os.system", "os.exec"):
            _chan(ev)
        elif ev in ("subprocess.Popen", "os.posix_spawn"):
            exe, argv = args[0], list(args[1] or [])
            env = args[3] if ev == "subprocess.Popen" and len(args) > 3 else None
            prog = os.fsdecode(exe) if exe else (os.fsdecode(argv[0]) if argv else "")
            try:
                la_py = os.path.realpath(prog) == _PY
            except Exception:
                la_py = False
            co_co_cam = any(str(a) in ("-I", "-S", "-E", "-s") for a in argv[1:3])
            mat_hook = env is not None and "HL_SB" not in (env or {}) and b"HL_SB" not in (env or {})
            if not la_py or co_co_cam or mat_hook:
                _chan(f"{ev} {prog} {argv[1:3]}")
        elif ev == "sqlite3.connect":
            p = args[0]
            if isinstance(p, (str, bytes, os.PathLike)):
                s = os.fsdecode(p)
                if s.startswith("file:"):
                    s = s[5:].split("?")[0]
                if s not in (":memory:", "") and not _trong(s):
                    _chan(f"sqlite {s}")

    sys.addaudithook(_hook)
    _ghi(f"NAP_LOP_CHAN argv={(getattr(sys, 'argv', None) or [])[:2]} orig={(getattr(sys, 'orig_argv', None) or [])[1:4]}")

    # Giết khi tệp ĐỔI (theo dõi stat) — cho đường ghi bằng mã C (torch.save mở tệp trong C++, KHÔNG phát sự kiện `open` của Python,
    # nên móc HL_GIET_KHI_GHI ở trên không bắt được — ca H3 lượt đầu không giết được vì vậy). Chỉ bật trong tiến trình bộ học lại.
    _DOI = os.environ.get("HL_GIET_KHI_DOI")
    if _DOI and os.path.basename(str((getattr(sys, "argv", None) or [""])[0])) == "_v10646_retrain_guard.py":
        _DOI = os.path.realpath(_DOI)

        def _theo_doi_doi():
            import time
            try:
                s0 = os.stat(_DOI)
                goc = (s0.st_mtime_ns, s0.st_ino, s0.st_size)
            except OSError:
                goc = None
            t0 = time.time()
            while True:
                try:
                    s = os.stat(_DOI)
                    hien = (s.st_mtime_ns, s.st_ino, s.st_size)
                except OSError:
                    hien = None
                if hien is not None and hien != goc and hien[2] > 0:
                    _ghi(f"GIET_GIA_DOI {os.path.basename(_DOI)} co_luc_giet={hien[2]} co_goc={goc[2] if goc else None} "
                         f"sau={round(time.time() - t0, 1)}s")
                    os._exit(137)
                time.sleep(0.0005)

        threading.Thread(target=_theo_doi_doi, daemon=True).start()
        _ghi(f"THEO_DOI_DOI {os.path.basename(_DOI)}")
