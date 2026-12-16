# -*- coding: utf-8 -*-
"""Đếm lại mọi con số của NHIEU_TIEN_TRINH_539_20261216.md từ thu_nhieu_tien_trinh_539_out.json (RM-11) — chỉ đọc, in bảng markdown.

    python -B tong_hop_539.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BAN = ("goc", "k1", "k1db", "k1k1db", "k1db_t")


def ma_truot(ly):
    if not ly:
        return ""
    ly = re.sub(r"^mức (NẶNG|NHẸ): ", "", ly)
    out = []
    for phan in ly.split(" · "):
        m = re.match(r"([GSF]\d+[ab]?)\s", phan)
        if m and m.group(1) not in out:
            out.append(m.group(1))
    return ",".join(out)


def nhan(h, b):
    v = h.get(b)
    if v is None:
        return "—"
    if v == "AN_TOAN":
        return "AN_TOAN"
    if v == "KHONG_DUNG_DUOC":
        return "KHONG_DUNG_DUOC"
    ly = h.get(b + "_ly_do", "")
    muc = "NẶNG" if "NẶNG" in ly[:12] else "NHẸ"
    return f"RUI_RO {muc} ({ma_truot(ly)})"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    j = json.load(open(os.path.join(HERE, "thu_nhieu_tien_trinh_539_out.json"), encoding="utf-8"))
    bang, dem = j["bang"], j["dem"]
    print("## Đếm theo nhóm × bản mã")
    print("| nhóm | bản mã | AN_TOAN | RUI_RO (NẶNG) | KHONG_DUNG_DUOC | tổng |")
    print("|---|---|---|---|---|---|")
    for k, d in dem.items():
        nh, b = k.split("|")
        print(f"| {nh} | {b} | {d['AN_TOAN']} | {d['RUI_RO']} ({d['nang']}) | {d['KHONG_DUNG_DUOC']} | {d['tong']} |")
    print(f"\nhồi quy 15 ca thu_bo_sung_dai.py: {j.get('hoi_quy')}")
    print(f"sha kho trước {j['sha_kho_truoc']} · sau {j['sha_kho_sau']} · {'KHÔNG ĐỔI' if j['sha_kho_truoc'] == j['sha_kho_sau'] else 'ĐỔI'}")
    print(f"sha bản mã: {json.dumps(j['sha_ban'], ensure_ascii=False)}")
    for tieu_de, loc in (("ca MỚI QD-105", lambda h: not re.match(r"^C\d", h["ma"])), ("35 ca CŨ V11371", lambda h: bool(re.match(r"^C\d", h["ma"])))):
        print(f"\n## {tieu_de}")
        print("| ca | nhóm | " + " | ".join(BAN) + " |")
        print("|---|---|" + "---|" * len(BAN))
        for h in bang:
            if loc(h):
                print(f"| `{h['ma']}` | {h['nhom']} | " + " | ".join(nhan(h, b) for b in BAN) + " |")
    # thời gian chờ khoá K1 (dấu [FU539_KHOA_MIEN] trong nhật ký) + từ chối K1-DB, ca mới
    print("\n## dấu K1 chờ khoá / K1-DB từ chối (ca mới)")
    for key, k in j["ket_qua"].items():
        b, loai, ma = key.split(":")
        if loai != "con" or "su_kien" not in k:
            continue
        cho = [x for x in k.get("au_log", []) if "[FU539_KHOA_MIEN]" in x or "[BO_SUNG_DAI_SKIP]" in x or "SKIP" in x[:80]]
        tc = [e["chi"][:120] for e in k["su_kien"] if e["loai"] == "ghi_tu_choi"]
        loi = [e["chi"][:120] for e in k["su_kien"] if e["loai"] == "ghi_loi_that"]
        if cho or tc or loi:
            print(f"- {b} {ma}: " + " | ".join([f"nhật ký: {x[:160]}" for x in cho[:3]] + [f"từ chối: {x}" for x in tc[:3]]
                                                + [f"lỗi ghi: {x}" for x in loi[:2]]))


if __name__ == "__main__":
    main()
