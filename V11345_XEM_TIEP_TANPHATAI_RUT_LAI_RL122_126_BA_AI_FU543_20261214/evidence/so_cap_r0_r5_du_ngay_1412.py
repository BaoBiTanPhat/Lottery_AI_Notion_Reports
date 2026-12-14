# -*- coding: utf-8 -*-
"""FU-543 hệ quả (V11345, 14/12/2026 tối): phép so cặp V11342 lấy tập chung của CẢ 8 cách ⇒ bỏ 19 miền-ngày «bước 0» trượt (R6 · R7 không tính
được), trong đó 13/16 ngày ghi đè V10640 ở MN (fu543_giai_thich_1412_out.txt). Các ngày bị bỏ KHÔNG ngẫu nhiên với R0: đó là ngày FINAL khác số
đầu bảng điểm ⇒ ở MN, «so với R0» của V11342 gần như là so với «FINAL không có V10640».

Phép này đọc lại CÙNG chuỗi đã lưu (`chi_thi_1212/so_cach_total_1212_out.json`, không gọi máy chủ, không tính lại phiếu) và so R1 … R5 với R0 trên
tập chung của R0 … R5 (R6 · R7 bỏ ra ngoài vì chúng cần bước 0) ⇒ giữ đủ ngày ghi đè. Cùng thước tiền GIẢ ĐỊNH G6 bạch thủ, cùng bootstrap (hạt
20261212, 20.000 lần) và z cặp như V11342. Bonferroni cho 15 phép (5 cách × 3 miền): |z| > 2,94. Không phải thử cách mới (QD-085 G1) — chỉ đo lại
đúng các cách đã đo, đổi tập ngày.

    python docs/phien_20261206/chi_thi_1412/so_cap_r0_r5_du_ngay_1412.py   ⇒ so_cap_r0_r5_du_ngay_1412_out.txt
"""
import json
import math
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C1212 = os.path.abspath(os.path.join(HERE, "..", "chi_thi_1212"))
sys.path.insert(0, C1212)
import so_cap_cach_total_1212 as SC  # noqa: E402  (bootstrap · TEN · NHAY — cùng hàm V11342)

CACH = ("R0", "R1", "R2", "R3", "R4", "R5")


def ghi_an_toan(p, t):
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def main() -> int:
    D = json.load(open(os.path.join(C1212, "so_cach_total_1212_out.json"), encoding="utf-8"))
    ch = {k: {x[0]: (x[1], x[2]) for x in v} for k, v in D["chuoi"].items()}
    F = json.load(open(os.path.join(HERE, "fu543_giai_thich_1412_out.json"), encoding="utf-8"))
    ghi_de = {c["ngay"] for c in F["ca"] if c["mien"] == "MN" and c["hang1"] != c["bt"]}
    L = ["SO CẶP R1 … R5 với R0 trên tập chung của R0 … R5 (giữ ngày ghi đè V10640) — đọc lại chuỗi đã lưu V11340, không tính lại phiếu",
         "Thước: G6 bạch thủ trên phiếu ĐÃ LƯU — tiền GIẢ ĐỊNH theo thước, KHÔNG phải tiền đã chơi.", ""]
    zs = []
    for mien in ("MN", "MT", "MB"):
        tap = None
        for c in CACH:
            s = set(ch.get(f"{mien}|{c}", {}))
            tap = s if tap is None else tap & s
        tap = sorted(tap)
        tap8 = set.intersection(*[set(ch.get(f"{mien}|R{i}", {})) for i in range(8)])
        them = sorted(set(tap) - tap8)
        L.append(f"[{mien}] so với tập chung 8 cách của V11342 ({len(tap8)} ngày): thêm {len(them)} ngày {them}")
        if mien == "MN":
            L.append(f"     ngày ghi đè V10640 cả cửa sổ: {len(ghi_de)} · trong tập R0 … R5: {len(ghi_de & set(tap))} · trong tập 8 cách V11342: "
                     f"{len(ghi_de & tap8)} {sorted(ghi_de & tap8)} · ngoài tập R0 … R5 (thiếu R4/R5 hoặc trước 11/08): {sorted(ghi_de - set(tap))}")
        r0 = ch[f"{mien}|R0"]
        gd = [n for n in tap if n in ghi_de] if mien == "MN" else []
        L.append(f"[{mien}] TẬP CHUNG R0 … R5: {len(tap)} ngày ({tap[0]} → {tap[-1]})" + (f" · trong đó ngày ghi đè V10640: {len(gd)}" if mien == "MN" else ""))
        for c in CACH[1:]:
            cc = ch[f"{mien}|{c}"]
            ds = [(cc[n][0] - r0[n][0]) / SC.NHAY for n in tap]
            n = len(ds)
            tb = sum(ds) / n
            sd = math.sqrt(sum((x - tb) ** 2 for x in ds) / (n - 1)) if n > 1 else 0
            z = tb / (sd / math.sqrt(n)) if sd else 0.0
            lo, hi = SC.bootstrap(ds)
            zs.append((mien, c, z))
            L.append(f"   {c} {SC.TEN[c]:<28} chênh với R0 {sum(ds) * SC.NHAY / 1e6:+7.1f}tr ({sum(ds):+.0f} nháy / {n} ngày) · chênh TB {tb:+.3f} nháy/ngày, "
                     f"KTC95 [{lo:+.3f}; {hi:+.3f}] · z cặp {z:+.2f}")
            if gd:
                dg = [(cc[x][0] - r0[x][0]) / SC.NHAY for x in gd]
                L.append(f"      riêng {len(gd)} ngày ghi đè: chênh {sum(dg):+.0f} nháy ({sum(dg) * SC.NHAY / 1e6:+.1f}tr)")
        L.append("")
    v2 = [(m, c, round(z, 2)) for m, c, z in zs if abs(z) > 1.96]
    v3 = [(m, c, round(z, 2)) for m, c, z in zs if abs(z) > 2.94]
    L.append(f"ĐỌC: {len(zs)} phép · |z| > 1,96 (chưa hiệu chỉnh): {len(v2)} {v2} · |z| > 2,94 (Bonferroni 15 phép): {len(v3)} {v3}.")
    L.append("     KTC95 chứa 0 ⇒ CHƯA PHÂN BIỆT được với FINAL, không phải «bằng». So sánh với V11342 (tập chung 8 cách) để biết việc bỏ 19 ngày có")
    L.append("     đổi kết luận hay không.")
    L.append("SO_CAP_R0_R5=XONG")
    txt = "\n".join(L) + "\n"
    print(txt)
    ghi_an_toan(os.path.join(HERE, "so_cap_r0_r5_du_ngay_1412_out.txt"), txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
