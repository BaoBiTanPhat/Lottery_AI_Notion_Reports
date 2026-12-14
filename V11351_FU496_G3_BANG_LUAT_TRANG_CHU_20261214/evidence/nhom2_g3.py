# -*- coding: utf-8 -*-
"""FU-496 khung G3 — NHÓM 2 (cần mã QD, KHÔNG làm ở G3): phần luật đã TẮT vẫn được cộng vào «⭐ Điểm tổng hợp» / «Tin cậy» / thẻ «✅ AN TOÀN»
của bảng chất lượng /app. Tính TÁI LẬP từ dữ liệu route thật (du_lieu_g3.json, bản mã đang phục vụ):
  · dựng lại công thức main.py:5015  rec_score = 0,60·WR/100 + 0,25·avg_score_luật/100 + 0,15·thưởng_đa_dạng (1,0 thấp · 0,7 TB · 0,4 cao)
    và KIỂM: công thức dựng lại phải ra ĐÚNG rec_score máy chủ trả cho MỌI model mọi miền (không khớp ⇒ dừng)
  · tách phần luật = 0,25·avg_score/100; «Tin cậy» = CAO ≥ 0,6 · TB ≥ 0,4 · THẤP (main.py:5071); «AN TOÀN» = WR ≥ 55 VÀ luật mạnh/TB (main.py:5064)
Chỉ ĐỌC và TÍNH — không đề xuất con số nào thay; đổi định nghĩa là việc của owner (mã QD mới, QD-101 «CHƯA ĐƯỢC đổi số»).
    python docs/phien_20261206/chi_thi_1412/fu496/nhom2_g3.py   ⇒ nhom2_g3.txt
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
THUONG = {"low": 1.0, "medium": 0.7}           # main.py:5013 — còn lại 0,4


def tin_cay(s):
    return "CAO" if s >= 0.6 else "TB" if s >= 0.4 else "THẤP"


def ghi_an_toan(p, t):
    with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(p + ".tmp", p)


def main():
    with open(os.path.join(HERE, "du_lieu_g3.json"), encoding="utf-8") as fh:
        D = json.load(fh)
    d = D["cu"]["data"]
    dong = [f"FU-496 G3 · nhóm 2 · dữ liệu route thật lúc {D['doc_luc']} (mã đang phục vụ, công tắc luật '{D['cu']['mode']}')", ""]
    so_khop = 0
    giu_thu_tu = 0
    giu_top3 = 0
    dich = []
    for rg in ("MN", "MT", "MB"):
        rs, dv, al = d["rule_support"][rg], d["diversity"][rg], d["alignment"][rg]
        thuong = THUONG.get(dv.get("risk"), 0.4)
        luat = rs.get("avg_score", 0) / 100
        for m, a in al.items():                 # kiểm công thức dựng lại trên MỌI model
            tinh = round(a["wr"] / 100 * 0.60 + luat * 0.25 + thuong * 0.15, 3)
            assert abs(tinh - a["rec_score"]) < 1e-9, (rg, m, tinh, a["rec_score"])
            so_khop += 1
        # thứ tự khuyến nghị: dựng như main.py:5040-5051 (danh sách rankings, sort ổn định theo rec_score) — có vs bỏ phần luật
        xh = d["rankings"][rg]
        def thu_tu(bo_luat):
            sc = [(round(m["wr"] / 100 * 0.60 + (0 if bo_luat else luat * 0.25) + thuong * 0.15, 3)
                   if m["model"] in al else m["wr"] / 100, m["model"]) for m in xh]
            return [x[1] for x in sorted(sc, key=lambda x: x[0], reverse=True)]
        assert thu_tu(False)[:3] == [d["recommended"][rg]["primary"]["model"]] + [a["model"] for a in d["recommended"][rg]["alternates"]], rg
        giu_thu_tu += thu_tu(False) == thu_tu(True)
        giu_top3 += thu_tu(False)[:3] == thu_tu(True)[:3]
        if thu_tu(False) != thu_tu(True):
            ngoai = [m["model"] for m in xh if m["model"] not in al]
            dich.append(f"{rg}: {', '.join(ngoai)} (không có dòng alignment ⇒ main.py:5048 chấm bằng WR trần, không cộng luật)"
                        f" hạng {thu_tu(False).index(ngoai[0]) + 1} ⇒ {thu_tu(True).index(ngoai[0]) + 1}")
        p = d["recommended"][rg]["primary"]
        co = p["rec_score"]
        khong = round(p["wr"] / 100 * 0.60 + thuong * 0.15, 3)
        an_toan = "SAFE_MODEL" in d["recommended"][rg]["risk_tags"]
        dong.append(f"{rg}: khuyến nghị {p['model']} WR {p['wr']}% · đa dạng {dv.get('risk')} · điểm luật TB {rs.get('avg_score')}"
                    f" (= +{luat * 0.25 * 100:.1f} điểm, trần danh nghĩa 25 — điểm luật > 100 nên vượt trần)")
        dong.append(f"    «⭐ Điểm tổng hợp» {co * 100:.0f}/100 · bỏ phần luật ⇒ {khong * 100:.0f}/75"
                    f" · «Tin cậy» {tin_cay(co)} ⇒ bỏ phần luật {tin_cay(khong)}"
                    f" · thẻ «✅ AN TOÀN» {'có' if an_toan else 'không'} (điều kiện có vế «luật mạnh/TB» — luật đã dừng)")
    dong += ["", f"KIỂM công thức dựng lại = rec_score máy chủ: {so_khop}/{so_khop} model (3 miền)",
             f"Bỏ phần luật (kiểm bằng sort như main.py:5051, đối chiếu khuyến nghị + 2 thay thế máy chủ trả): khuyến nghị + 2 thay thế"
             f" (thứ trang hiện) giữ nguyên {giu_top3}/3 miền · thứ tự ĐẦY ĐỦ giữ nguyên {giu_thu_tu}/3 miền —"
             " phần luật bằng nhau cho mọi model CÓ dòng alignment, nhưng model không có dòng đó không được cộng luật nên dịch chỗ:",
             *["    " + x for x in dich],
             "⇒ việc cần QD: bỏ phần luật khỏi «Điểm tổng hợp»/«Tin cậy» và bỏ vế luật khỏi «AN TOÀN» khi công tắc 'off' — hay giữ nguyên.",
             "NHOM2_G3=XONG"]
    t = "\n".join(dong) + "\n"
    ghi_an_toan(os.path.join(HERE, "nhom2_g3.txt"), t)
    print(t, end="")


if __name__ == "__main__":
    main()
