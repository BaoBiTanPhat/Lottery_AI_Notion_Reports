# -*- coding: utf-8 -*-
"""QD-105 tiếp · 17/12/2026 — dựng BẢNG TỪNG NGÀY cho lớp cộng đuôi MT vào LSTM MB, từ `doc_may_chu_ml_out.json` (không mở kết nối nào).

Đầu vào: doc_may_chu_ml_out.json (mục `chuoi_mb`, `kq_ve`, `t10`) — do doc_may_chu_ml.py đọc chỉ-đọc trên DB máy chủ 17/12/2026 ~19:35.
Đầu ra:  bang_chuoi_mb_out.md (đẩy công khai được: không có chuỗi máy chủ).

Cột:
  LSTM 05:00     = số LSTM MB của lượt sáng (ảnh chụp trong nhật ký lượt chạy lại pha MN)
  sau MN         = số LSTM MB sau lượt chạy lại khi MN có kết quả (ảnh chụp pha MT)
  sau MT (main)  = số LSTM MB đang lưu (lượt `rerun_post_mt`) — đây là số được chấm và bỏ phiếu
  ĐB MT          = đuôi hai số giải ĐB các đài MT cùng ngày (lottery_results)
  ⊂ĐB MT         = cả hai số `main` đều là đuôi ĐB MT?
  phần LSTM      = tỉ lệ điểm của LSTM trong score_breakdown của FINAL MB
  đổi lô2 / đổi BT = bỏ phần điểm LSTM khỏi score_breakdown (KHÔNG chuẩn hoá lại trọng số) thì bộ hai số đầu / số đầu có đổi không
"""
import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent


def ghi_an_toan(p: Path, s: str) -> None:
    tmp = str(p) + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(s)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def j(x):
    return " ".join(x) if x else "—"


def main() -> int:
    d = json.loads((HERE / "doc_may_chu_ml_out.json").read_text(encoding="utf-8"))
    t10 = {(r[0], r[1]): r[2] for r in d["t10"]}
    kv = d["kq_ve"]
    dong = ["| ngày | LSTM 05:00 | sau MN | đuôi ĐB MN | sau MT (main) | đuôi ĐB MT | ⊂ĐB MT | smart-ensemble | combo-super | FINAL BT · lô2 "
            "| LSTM có phiếu ở lô2 | phần LSTM | đổi lô2 | đổi BT | MT về → LSTM MB tạo → chốt |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    dem = {"n": 0, "main_sub_mt": 0, "pre_sub_mn": 0, "sang_con": 0, "pre_khop": 0, "mde_khop": 0, "doi_lo2": 0, "doi_bt": 0,
           "doi_lo2_tu_0412": 0, "doi_bt_tu_0412": 0, "n_tu_0412": 0, "fb_lo2_co_mt": 0, "fb_bt_mt": 0, "thu_tu_dung": 0}
    for r in d["chuoi_mb"]:
        D = r["D"]
        dem["n"] += 1
        mt = set(r["db_MT"] or [])
        mn = set(r["db_MN"] or [])
        main_ = r["main"] or []
        sub = bool(main_) and set(main_) <= mt
        dem["main_sub_mt"] += sub
        dem["pre_sub_mn"] += bool(r["pre"]) and set(r["pre"]) <= mn
        dem["sang_con"] += bool(set(r["l_0500"] or []) & set(main_))
        dem["pre_khop"] += r["pre_khop_snap_mt"][0] == r["pre_khop_snap_mt"][1] and r["pre_khop_snap_mt"][1] > 0
        dem["mde_khop"] += r["mde"] == main_
        a, b = r.get("top2_diem") or [], r.get("top2_bo_lstm") or []
        doi_lo2 = set(a) != set(b)
        doi_bt = (a[:1] != b[:1])
        dem["doi_lo2"] += doi_lo2
        dem["doi_bt"] += doi_bt
        if D >= "2026-12-04":
            dem["n_tu_0412"] += 1
            dem["doi_lo2_tu_0412"] += doi_lo2
            dem["doi_bt_tu_0412"] += doi_bt
        fl = r.get("fb_lo2") or []
        dem["fb_lo2_co_mt"] += bool(set(fl) & mt)
        dem["fb_bt_mt"] += (r.get("fb_bt") in mt)
        mtv = (kv.get(D + "|MT") or [None])[0]
        tao = r["tao"]
        ch = t10.get((D, "MB"))
        tt = "—"
        if mtv and tao and ch:
            hm = lambda s: s[11:19]
            ok = mtv[:19].replace("T", " ") < tao[:19].replace("T", " ") < ch
            dem["thu_tu_dung"] += ok
            tt = f"{hm(mtv)} → {hm(tao)} → {ch[11:16]}" + ("" if ok else " ⚠")
        ph = "·".join("có" if x else "không" for x in (r.get("lstm_phieu_lo2") or []))
        dong.append(f"| {D[5:]} | {j(r['l_0500'])} | {j(r['l_sau_mn_snap'])} | {j(sorted(mn))} | **{j(main_)}** | {j(sorted(mt))} | "
                    f"{'có' if sub else 'KHÔNG'} | {j(r.get('smart-ensemble'))} | {j(r.get('combo-super'))} | {r.get('fb_bt') or '—'} · {j(fl)} | "
                    f"{ph or '—'} | {r.get('phan_lstm')} | {'CÓ' if doi_lo2 else 'không'} | {'CÓ' if doi_bt else 'không'} | {tt} |")
    n = dem["n"]
    tom = [
        f"- `main` (sau MT) ⊂ đuôi ĐB MT: **{dem['main_sub_mt']}/{n}** ngày",
        f"- `pre_result_numbers` ⊂ đuôi ĐB MN: **{dem['pre_sub_mn']}/{n}**; `pre` của 7/7 model MB = ảnh chụp số sau MN: **{dem['pre_khop']}/{n}** ngày",
        f"- còn ít nhất một số của lượt 05:00 trong `main`: **{dem['sang_con']}/{n}**",
        f"- `model_daily_eval` LSTM MB chấm đúng `main` (số đã cộng): **{dem['mde_khop']}/{n}**",
        f"- bỏ phần điểm LSTM thì bộ lô2 FINAL đổi: **{dem['doi_lo2']}/{n}** (từ 04/12: {dem['doi_lo2_tu_0412']}/{dem['n_tu_0412']}); "
        f"số BT đổi: **{dem['doi_bt']}/{n}** (từ 04/12: {dem['doi_bt_tu_0412']}/{dem['n_tu_0412']})",
        f"- FINAL lô2 chứa ít nhất một đuôi ĐB MT: {dem['fb_lo2_co_mt']}/{n}; FINAL BT là đuôi ĐB MT: {dem['fb_bt_mt']}/{n} "
        f"(không tách được phần do đường AI / model khác)",
        f"- thứ tự thời gian «MT về < LSTM MB tạo < chốt MB 17:55»: **{dem['thu_tu_dung']}/{n}**",
    ]
    out = ("# Bảng từng ngày — LSTM MB: 05:00 → sau MN → sau MT → FINAL MB (17/11 → 17/12/2026)\n\n"
           "Nguồn: `doc_may_chu_ml_out.json` (đọc chỉ-đọc DB máy chủ 17/12/2026 ~19:35, mã máy chủ = HEAD 3677134). "
           "Dựng lại: `python docs/phien_20261206/chi_thi_1712/ml_kiem_dinh/bang_chuoi_mb.py`.\n\n"
           + "\n".join(tom) + "\n\n" + "\n".join(dong) + "\n")
    ghi_an_toan(HERE / "bang_chuoi_mb_out.md", out)
    print("\n".join(tom))
    print("BANG_CHUOI_MB=XONG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
