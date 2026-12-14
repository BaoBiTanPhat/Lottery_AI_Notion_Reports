# -*- coding: utf-8 -*-
"""FU-493 (QD-100 điểm 7 · QD-101) — tóm tắt biên bản F4 từ các tệp `ket_qua_f05_<CA>.json` (chỉ đọc tệp trong thư mục này, không mạng).
In bảng mỗi ca: giờ bắt đầu · giây · kết cục lượt · số dòng predictions mới (theo miền) · cảnh báo mới · thao tác bị lớp chặn từ chối.
    python docs/phien_20261206/chi_thi_1412/fu493/tom_tat_f05.py           → TOM_TAT_F05=XONG · <n> ca
    python docs/phien_20261206/chi_thi_1412/fu493/tom_tat_f05.py --chi-f3  → chỉ phép thử chặn + bảy ca F3 · TOM_TAT_F3=XONG
"""
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CAC_CA = ["THU_CHAN", "S0", "F1a", "F1b", "F1c", "F1d", "F1e", "F1f", "F2", "F3a", "F3b", "F3c", "F3d", "F3e", "F3f", "F3g"]


def doc(ca):
    with open(os.path.join(HERE, f"ket_qua_f05_{ca}.json"), encoding="utf-8") as fh:
        return json.load(fh)


def dem_mien(p):
    p = p or {}
    cot = p.get("cot") or []
    if "target_region" not in cot:
        return "—"
    i = cot.index("target_region")
    c = collections.Counter(r[i] for r in p.get("dong") or [])
    return " · ".join(f"{k} {v}" for k, v in sorted(c.items())) or "0"


def canh(p):
    p = p or {}
    cot = p.get("cot") or []
    if "alert_type" not in cot:
        return "—"
    a, s = cot.index("alert_type"), cot.index("severity")
    return " · ".join(f"{r[s]} {r[a]}" for r in p.get("dong") or []) or "không"


def chi_f3():
    """Chỉ phép thử chặn + bảy ca F3 (tiến trình chết giữa lượt AI MB) — bản này đủ cho báo cáo công khai."""
    L = ["| ca | kết cục lượt | phép chặn trong ngày TRƯỚC | phép chặn trong ngày SAU | dòng AI MB hôm nay (sau) | bundle MB (sau) | nhật ký chặn / lưới đỡ |",
         "|---|---|---|---|---|---|---|"]
    t = doc("THU_CHAN")["thu_chan"]
    for ca in [c for c in CAC_CA if c.startswith("F3")]:
        k = doc(ca)
        truoc, sau = k.get("truoc") or {}, k.get("sau") or {}
        ai = [r[0] for r in sau.get("dong_ai_chain") or []]
        bd = sau.get("bundle") or []
        bd_s = f"BT {bd[0][0]} · {bd[0][1]} phiếu · {bd[0][3]}" if bd else "không"
        nk = [r[5] for r in (k.get("log_moi") or {}).get("dong") or [] if "AI_ONCE_DAILY_BLOCK" in r[5] or "MB_WATCHDOG" in r[5]]
        def _gon(x):
            m = re.search(r"attempted today \(([^)]*)\)", x)
            if "AI_ONCE_DAILY_BLOCK" in x and m:
                return "AI_ONCE_DAILY_BLOCK: " + m.group(1)
            m = re.search(r"\[MB_WATCHDOG\] [0-9-]+: (.*)", x)
            return "MB_WATCHDOG: " + (m.group(1) if m else x)[:60]

        nk_s = " / ".join(_gon(x) for x in nk) or "—"
        L.append(f"| {ca} | {(k.get('luot') or '?')[:60]} | {' '.join(map(str, truoc.get('chan_lan_sau') or []))} | "
                 f"{' '.join(map(str, sau.get('chan_lan_sau') or []))} | {', '.join(ai) or '0'} | {bd_s} | {nk_s.replace('|', '/')} |")
    L.append(f"\nLớp chặn bản chép (RM-15): {sum(1 for x in t['ca'] if x['dat'])}/{len(t['ca'])} phép đạt · tệp ngoài còn sót {len(t['tep_ngoai_con_sot'])}.")
    print("\n".join(L))
    print("TOM_TAT_F3=XONG · 7 ca")
    return 0


def main():
    if "--chi-f3" in sys.argv:
        return chi_f3()
    L = ["| ca | bắt đầu | giây | kết cục lượt | dòng predictions mới | cảnh báo mới | lớp chặn từ chối |", "|---|---|---|---|---|---|---|"]
    for ca in CAC_CA:
        k = doc(ca)
        if ca == "THU_CHAN":
            t = k["thu_chan"]
            dat = sum(1 for x in t["ca"] if x["dat"])
            L.append(f"| THU_CHAN | {k['bat_dau']} | — | {dat}/{len(t['ca'])} phép đạt · tệp ngoài còn sót {len(t['tep_ngoai_con_sot'])} | — | — | "
                     f"{len(k.get('chan') or [])} |")
            continue
        luot = (k.get("luot") or k.get("loi_ngoai") or "?").replace("|", "/")[:70]
        chan = collections.Counter(r[0] for r in k.get("chan") or [])
        L.append(f"| {ca} | {k['bat_dau']} | {k.get('giay', '—')} | {luot} | {dem_mien(k.get('predictions_moi'))} | {canh(k.get('canh_bao_moi'))} | "
                 f"{' · '.join(f'{a} ×{b}' for a, b in chan.items()) or '0'} |")
    print("\n".join(L))
    print(f"TOM_TAT_F05=XONG · {len(CAC_CA)} ca")
    return 0


if __name__ == "__main__":
    sys.exit(main())
