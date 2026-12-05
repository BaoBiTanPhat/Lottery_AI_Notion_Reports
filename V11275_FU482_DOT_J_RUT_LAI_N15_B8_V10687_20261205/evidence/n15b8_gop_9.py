# -*- coding: utf-8 -*-
"""FU-482 N15-B8 — đo tiến ĐÚNG 9 ô đã nạp forward-audit (V10690 PHASE 3, 03/06/2026) trong 11 ứng viên «STRONG» V10687 (T6/T7/CN).

Nguồn (đều đã commit, chỉ đọc):
  · danh sách 9 ô đã nạp — `web/backend/mb_rule_ranker.py` (khối «V10690 PHASE 3»), KHÔNG lấy từ báo cáo (bảng MD ghi 9 STRONG + 2 MODERATE, JSON ghi
    10 STRONG + 1 MODERATE — lệch nhau; mã là thứ đã nạp thật);
  · kết quả từng ô — `docs/tong_ket_20261129/quy_luat/q08_out.txt` (do `q08_v10687_v10636main.py` tính trên DB 29/11: nền TỪNG NGÀY, tách lịch sử
    ≤ 02/06 / đo tiến ≥ 03/06 — PRJ-SELECTION-WINDOW-001 mục 3).
Gộp: trúng = Σ round(n·trúng%), kỳ vọng = Σ n·nền, phương sai ≈ Σ n·nền·(1−nền) (nền trung bình từng ô — xấp xỉ, hơi bảo thủ). Ô có z lớn nhất: xác suất
«may nhất trong 9» = 1 − Φ(z)^9 (RM-18).
    python docs/phien_20261205/fu482/n15b8_gop_9.py      # in + ghi n15b8_gop_9_out.txt
"""
import math
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
RANKER = os.path.join(REPO, "web", "backend", "mb_rule_ranker.py")
Q08 = os.path.join(REPO, "docs", "tong_ket_20261129", "quy_luat", "q08_out.txt")
RA = []


def p_(s=""):
    print(s)
    RA.append(s)


def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def main() -> int:
    src = open(RANKER, encoding="utf-8").read()
    i = src.index("# V10690 PHASE 3")
    khoi = src[i:i + 1500]
    nap = re.findall(r"\('(T6|T7|CN)', '([A-Z]{2}:[A-Z0-9#]+:[A-Z0-9_]+:D-\d+)'\)", khoi)
    assert len(nap) == 9, nap
    q = open(Q08, encoding="utf-8").read()
    mau = re.compile(r"^\s+(T6|T7|CN) (\S+)\s+\(V10687: [^)]*\) \| lich su: n=(\d+) · trung ([\d.]+)% · nen ([\d.]+)% · chenh ([+-][\d.]+) diem · "
                     r"z ([+-][\d.]+) \| DO TIEN: n=(\d+) · trung ([\d.]+)% · nen ([\d.]+)% · chenh ([+-][\d.]+) diem · z ([+-][\d.]+)", re.M)
    ds = {(m.group(1), m.group(2)): m for m in mau.finditer(q)}
    assert len(ds) == 11, len(ds)
    p_("FU-482 N15-B8 — đo tiến đúng 9 ô đã nạp (V10690 PHASE 3) · nguồn q08_out.txt (29/11) · chỉ đọc")
    p_(f"  9 ô đã nạp (mb_rule_ranker.py): {' · '.join(f'{t} {l}' for t, l in nap)}")
    ngoai = sorted(set(ds) - set(nap))
    p_(f"  2 ô KHÔNG nạp (có trong 11 ứng viên): {' · '.join(f'{t} {l}' for t, l in ngoai)}")
    p_()
    tr = ky = ps = 0.0
    n_tong = 0
    zs = []
    for k in nap:
        m = ds[k]
        n = int(m.group(8))
        hit = round(n * float(m.group(9)) / 100)
        b = float(m.group(10)) / 100
        z = float(m.group(12))
        zs.append((z, k))
        tr += hit
        ky += n * b
        ps += n * b * (1 - b)
        n_tong += n
        p_(f"  {k[0]} {k[1]:<24} lịch sử n {m.group(3)} {m.group(4)}% vs nền {m.group(5)}% (z {m.group(7)}) | ĐO TIẾN n {n} · trúng {hit}/{n} = "
           f"{m.group(9)}% vs nền {m.group(10)}% · z {m.group(12)}")
    zg = (tr - ky) / math.sqrt(ps)
    zmax, kmax = max(zs)
    zmin, kmin = min(zs)
    p_may = 1 - phi(zmax) ** 9
    p_()
    p_(f"GỘP 9 ô ĐO TIẾN: n {n_tong} · trúng {int(tr)} = {100 * tr / n_tong:.1f}% · kỳ vọng {ky:.1f} = {100 * ky / n_tong:.1f}% · chênh "
       f"{100 * (tr - ky) / n_tong:+.1f} điểm · z {zg:+.2f}")
    p_(f"  ô z ≥ +1,96: {sum(1 for z, _ in zs if z >= 1.96)}/9 · ô z ≤ −1,96: {sum(1 for z, _ in zs if z <= -1.96)}/9 · z > 0: "
       f"{sum(1 for z, _ in zs if z > 0)}/9")
    p_(f"  ô cao nhất {kmax[0]} {kmax[1]} z {zmax:+.2f} — xác suất «may nhất trong 9» (1 − Φ(z)^9) = {p_may:.3f} · ô thấp nhất {kmin[0]} {kmin[1]} z {zmin:+.2f}")
    p_(f"KQ_N15B8: 9 ô đã nạp · đo tiến n {n_tong} · {100 * tr / n_tong:.1f}% vs nền {100 * ky / n_tong:.1f}% · z {zg:+.2f} · ô z≥1,96 "
       f"{sum(1 for z, _ in zs if z >= 1.96)}/9 (p may {p_may:.3f}) · từng ô n {n_tong // 9} = CHƯA ĐƯỢC PHÉP KẾT LUẬN (RM-04)")
    with open(os.path.join(HERE, "n15b8_gop_9_out.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(RA) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
