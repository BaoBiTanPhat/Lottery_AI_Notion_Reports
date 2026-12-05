# -*- coding: utf-8 -*-
"""FU-482 N5 — phép đo TÁI LẬP cho hai việc rút lại (05/12/2026):
  (1) «Edge thật duy nhất có ý nghĩa thống kê: MB "số nóng" (frequency)» · «p≈0.004 / 0,0034 / 0.0089» · «+15.7pp» (V106.38-R8 / R8D / R8E / R8F, 29–31/05)
  (2) câu của chính tổng kết V11218: «MB freq_hot KHÔNG TÁI LẬP được» — sai: 0,0034 và 0,0044 có thật trong tệp 29/05 đã công bố.
CHỈ ĐỌC tệp đã commit (kho công khai) + bản chép tệp chạy lại 30/05 08:04 (`evidence/ban_30_05_0804/`, chép byte-nguyên từ `artifacts/…` — nơi đó bị
`.gitignore` nên bản gốc chưa từng commit). Không chạy DB, không gọi máy chủ.
    python docs/phien_20261205/fu482/n5_mb_freq.py          # in + ghi n5_mb_freq_out.txt
"""
import hashlib
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PUB = os.path.abspath(os.path.join(REPO, "..", "Lottery_AI_Notion_Reports"))
R8 = os.path.join(PUB, "V106_38R8_TOTAL_TRUTH_STANDARDIZATION_FLOW_PUBLIC_SAFE", "machine_readable")
F29 = os.path.join(R8, "V10638R8_MB_FREQ_PROTOTYPE_20260529.json")
FDAN = os.path.join(R8, "V10638R8_PROTOTYPE_DAN_20260529.json")
F30 = os.path.join(HERE, "evidence", "ban_30_05_0804", "V10638R8_MB_FREQ_PROTOTYPE_20260529.json")
F30_GOC = os.path.join(REPO, "artifacts", "v105_55_safe_quality", "v10638_root_wide_historical_requirement_excavation", "machine_readable",
                       "V10638R8_MB_FREQ_PROTOTYPE_20260529.json")
FR8E = os.path.join(PUB, "V106_38R8E_NIGHT_RUN_AND_DOT1_PUBLIC_SAFE", "machine_readable", "V10638R8E_SUMMARY.json")
F641 = os.path.join(PUB, "V10641_RECHECK_BY_CODE", "V10641_OWNER_REPORT_VN_PUBLIC.md")
F212 = os.path.join(PUB, "V11212_TONG_KET_5_THANG_KIEM_NGUON_XO_20261129", "evidence", "kiem_nguon_xo_THAT_V11212.txt")
# Băm NỘI DUNG đã bỏ CR: hai kho bật core.autocrlf=true — kho lưu LF, bản làm việc Windows là CRLF ⇒ băm tệp thô đổi theo máy. Bỏ CR thì cùng một số
# trên mọi máy (bản CRLF máy dev: 29/05 129db8bd… · 30/05 eb15a95d…).
SHA29 = "07a057f6ed83715164421fc6c35b4d6c91b669897d831e0b9f169aab10086835"
SHA30 = "24b0b44f281d473a5aaf6aed0b9034f8e537cd719b5d4ee3cbade42854b94d42"
RA = []


def p_(s=""):
    print(s)
    RA.append(s)


def sha(p):
    return hashlib.sha256(open(p, "rb").read().replace(b"\r", b"")).hexdigest()


def cong_bo(p):
    """Tệp ở kho công khai: commit đầu tiên chứa nó (ngày công bố)."""
    rel = os.path.relpath(p, PUB).replace("\\", "/")
    r = subprocess.run(["git", "-C", PUB, "log", "--diff-filter=A", "--format=%h %ad", "--date=format:%d/%m/%Y %H:%M", "--", rel],
                       capture_output=True, text=True, encoding="utf-8")
    return (r.stdout.strip().splitlines() or ["CHƯA COMMIT"])[-1]


def quet(ten, p):
    d = json.load(open(p, encoding="utf-8"))
    sw = d["param_sweep"]
    n = len(sw)
    nguong = 0.05 / n
    xep = sorted(sw, key=lambda x: x["p"])
    c05 = sum(1 for x in sw if x["p"] < 0.05)
    cb = sum(1 for x in sw if x["p"] < nguong)
    c3010 = [x for x in sw if x["window"] == 30 and x["K"] == 10]
    assert len(c3010) == 1
    c = c3010[0]
    p_(f"  {ten}: tạo {d['generated_at']} · {n} cấu hình (cửa sổ {sorted({x['window'] for x in sw})} × cỡ dàn {sorted({x['K'] for x in sw})}) · "
       f"{sorted({x['days'] for x in sw})} ngày")
    p_(f"    ngưỡng hiệu chỉnh 0,05/{n} = {nguong:.4f} · p < 0,05: {c05}/{n} · p < {nguong:.4f}: {cb}/{n}")
    p_(f"    cấu hình 30 ngày · 10 số: hít/ngày {c['avg_hits']} vs ngẫu nhiên {c['random']} · lift {c['lift']} · z {c['z']} · p {c['p']}")
    p_("    5 cấu hình p nhỏ nhất: " + " · ".join(f"{x['window']}·{x['K']} p {x['p']} (lift {x['lift']})" for x in xep[:5]))
    return {"tao": d["generated_at"], "n": n, "nguong": nguong, "p_min": xep[0]["p"], "cau_hinh_min": f"{xep[0]['window']}·{xep[0]['K']}",
            "c05": c05, "dat": cb, "p_3010": c["p"]}


def main() -> int:
    p_("FU-482 N5 — MB «số nóng» (freq_hot): tái lập từ tệp đã công bố · chỉ đọc")
    p_()
    assert sha(F29) == SHA29, "bản 29/05 ở kho công khai đã đổi"
    assert sha(F30) == SHA30, "bản chép 30/05 không khớp băm"
    if os.path.exists(F30_GOC):
        assert sha(F30_GOC) == SHA30, "bản chép 30/05 khác bản gốc trong artifacts/"
    p_(f"[nguồn] bản 29/05 {os.path.relpath(F29, PUB)} · sha nội dung (bỏ CR) {SHA29[:12]} · công bố {cong_bo(F29)}")
    p_(f"[nguồn] tệp dàn {os.path.relpath(FDAN, PUB)} · sha nội dung (bỏ CR) {sha(FDAN)[:12]} · công bố {cong_bo(FDAN)}")
    p_(f"[nguồn] bản chạy lại 30/05 08:04 (tệp CÙNG TÊN, chưa từng commit — bản chép nguyên nội dung) {os.path.relpath(F30, REPO)} · "
       f"sha nội dung (bỏ CR) {SHA30[:12]}")
    p_()
    p_("[1] Quét 20 cấu hình (cửa sổ × cỡ dàn) — HAI bản cùng tên tệp")
    a = quet("bản 29/05 (đã công bố)", F29)
    b = quet("bản chạy lại 30/05", F30)
    p_()
    p_("[2] Tệp dàn 29/05 — 3 cách chọn × 3 miền")
    dan = json.load(open(FDAN, encoding="utf-8"))
    ds = [(r, v, x["p_value"], x["lift"], x["z_score"]) for r, rr in dan["regions"].items() for v, x in rr["variants"].items()]
    for r, v, pv, lf, z in ds:
        p_(f"    {r} {v:<14} lift {lf:+.2f} · z {z:+.2f} · p {pv}")
    nd = len(ds)
    mn = min(ds, key=lambda t: t[2])
    p_(f"    tạo {dan['generated_at']} · {nd} phép · p nhỏ nhất {mn[2]} ({mn[0]} {mn[1]}) · p < 0,05: {sum(1 for t in ds if t[2] < 0.05)}/{nd} · "
       f"ngưỡng hiệu chỉnh RIÊNG tệp này 0,05/{nd} = {0.05 / nd:.4f}")
    p_()
    # Họ phép cùng tối 29/05 trên cùng 91 ngày: 9 phép dàn + 20 cấu hình quét. «MB freq_hot dàn 10» của tệp dàn ≈ cấu hình 30·10 của bản quét
    # (hít/ngày 2.79 vs 2.78, cùng nền 2.38) ⇒ tính MỘT lần.
    sw29 = json.load(open(F29, encoding="utf-8"))["param_sweep"]
    ho = [t[2] for t in ds] + [x["p"] for x in sw29 if not (x["window"] == 30 and x["K"] == 10)]
    ng_ho = 0.05 / len(ho)
    dat_ho = sum(1 for x in ho if x < ng_ho)
    p_(f"[2b] Họ phép CÙNG TỐI 29/05 (tệp dàn + bản quét 29/05, trùng 1): {len(ho)} phép · ngưỡng hiệu chỉnh 0,05/{len(ho)} = {ng_ho:.4f} · "
       f"đạt: {dat_ho}/{len(ho)} · p nhỏ nhất {min(ho)}")
    p_()
    p_("[3] Bản đêm R8E (30/05) — lần tính thứ ba của cùng cấu hình")
    r8e = json.load(open(FR8E, encoding="utf-8"))["kpi_findings"]
    p_(f"    MB_freq_lift_per_day {r8e['MB_freq_lift_per_day']} · MB_freq_pvalue {r8e['MB_freq_pvalue']}")
    p_()
    p_("[4] V10641 (30/05, kho công khai) — số «+15.7pp»")
    l641 = [l.strip() for l in open(F641, encoding="utf-8") if "MB freq_hot" in l and "ARTIFACT" in l]
    assert len(l641) == 1, l641
    p_("    " + l641[0][:400])
    p_()
    p_("[5] Đo dài hạn ĐĂNG KÝ TRƯỚC — V11212 phép T5 (10 số NÓNG nhất 30 ngày trước, 2020 → 11/2026)")
    l212 = [l.strip() for l in open(F212, encoding="utf-8") if "| T5 |" in l and "NÓNG" in l]
    assert any("| MB |" in l for l in l212), l212
    for l in l212:
        p_("    " + l)
    p_()
    tai_lap = (a["p_3010"] == 0.0044) and (mn[2] == 0.0034 and mn[0] == "MB" and mn[1] == "freq_hot")
    p_(f"TAI_LAP_SO_CHAT: p 0,0044 = bản 29/05 cấu hình 30·10 → {'CÓ' if a['p_3010'] == 0.0044 else 'KHÔNG'} · p 0,0034 = tệp dàn MB freq_hot → "
       f"{'CÓ' if mn[2] == 0.0034 else 'KHÔNG'}")
    kq = (f"KQ_N5: bản 29/05 p nhỏ nhất {a['p_min']} ({a['cau_hinh_min']}) · đạt ngưỡng {a['nguong']:.4f}: {a['dat']}/{a['n']} · p<0,05: {a['c05']}/{a['n']} | "
          f"bản 30/05 p nhỏ nhất {b['p_min']} ({b['cau_hinh_min']}) · đạt: {b['dat']}/{b['n']} · p<0,05: {b['c05']}/{b['n']} | dàn {nd} phép p nhỏ nhất "
          f"{mn[2]} | họ cùng tối {len(ho)} phép ngưỡng {ng_ho:.4f} đạt {dat_ho}/{len(ho)} | cùng cấu hình 30·10 ba lần tính: {a['p_3010']} · "
          f"{r8e['MB_freq_pvalue']} · {b['p_3010']} | chat «không tái lập» = {'SAI' if tai_lap else 'ĐÚNG'}")
    p_(kq)
    assert a["dat"] == 0 and b["dat"] == 0 and dat_ho == 0
    with open(os.path.join(HERE, "n5_mb_freq_out.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(RA) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
