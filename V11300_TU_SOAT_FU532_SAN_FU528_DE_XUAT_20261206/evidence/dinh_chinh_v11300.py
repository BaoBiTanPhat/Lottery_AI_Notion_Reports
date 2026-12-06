# -*- coding: utf-8 -*-
"""V11300 — ĐÍNH CHÍNH TẠI CHỖ sau khi tự soát tin V11299 (owner 06/12 ~23:10 «Xem và xử lý tiếp nha em») + hai dòng tài liệu cũ lệch mã (§62):

(1) V11299 «trang học thuyết … ghi MT-set 5 góc G8/G7/G2/G1/ĐB (không G5)» — NÓI QUÁ: trong trang Notion «🎯 Hệ Thống Quy Luật Cross-Region» (soạn 12/02/2026,
    «TanPhatERP Team»), tập 5 góc là tập cho phép ĐỐI CHIẾU liên miền cùng ngày (match_check), không phải tập giải nguồn dự đoán; cùng trang có luật dự đoán MN-02
    dùng G5 đài Đắk Lắk → MN D+1; trang không phải nguyên văn owner. Kết luận «chưa xác minh nguồn» giữ nguyên.
(2) V11299 «kết quả về dở dang: 0 lần / 128 ngày (RESCRAPE_INSERTED 0)» — BẰNG CHỨNG SAI CHỖ: đường bổ sung đài bị đóng băng sau khi dò xong mỗi ngày
    (`REGION_FROZEN_H2_ONLY` 384 dòng từ 01/08) nên «0 lần» không chứng minh gì. Bằng chứng đúng: lượt cào chính chỉ ghi khi đủ n/n đài (307 dòng
    `[SCRAPE_COMPLETE] … stations OK`, không dòng nào thiếu đài) + mọi đài cùng ngày ghi trong cùng một giây; nhật ký giữ từ 27/03. Kết luận đổi chữ: «chưa thấy dấu vết».
(3) CHANGELOG V11150 «`include_same_day_cross` … production không truyền» ≠ mã `scheduler.py:6320-6333` (truyền True).
(4) SSOT «làm lại 17:30 `rerun_post_mt` với MN+MT cùng ngày» ≠ mã (MB chỉ đọc MT ngày D).
Mỗi mốc khớp đúng 1 lần ở từng tệp; chạy lại không chèn lặp; ghi an toàn (.tmp → fsync → replace → đọc lại).
    python docs/phien_20261206/v11300/dinh_chinh_v11300.py [--ghi]
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P6 = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PUB = os.path.abspath(os.path.join(REPO, "..", "Lottery_AI_Notion_Reports"))
CONG = os.path.join(PUB, "V11299_ML_AI_THEO_GIAI_DOAN_FU532_20261206")
GHI = "--ghi" in sys.argv

DC_G5 = ("**[ĐÍNH CHÍNH V11300 — câu này NÓI QUÁ: trong trang đó tập 5 góc G8/G7/G2/G1/ĐB là tập dùng cho phép ĐỐI CHIẾU liên miền cùng ngày "
         "(match_check), không phải tập giải nguồn dự đoán; cùng trang có luật dự đoán MN-02 dùng **G5 đài Đắk Lắk** → MN D+1; trang do «TanPhatERP Team» "
         "soạn 12/02/2026, không phải nguyên văn owner. Kết luận giữ nguyên: chưa có nguyên văn owner yêu cầu G5 trong tập giải nguồn chung MN/MT ⇒ chưa xác "
         "minh nguồn]**")
DC_DD = ("**[ĐÍNH CHÍNH V11300 — bằng chứng «RESCRAPE_INSERTED 0» SAI CHỖ: đường bổ sung đài bị đóng băng sau khi dò xong mỗi ngày (`REGION_FROZEN_H2_ONLY` "
         "384 dòng từ 01/08) nên không thể ghi. Bằng chứng đúng: lượt cào chính chỉ ghi khi đủ n/n đài (`[SCRAPE_COMPLETE] … stations OK` 307 dòng từ 01/08, "
         "không dòng nào thiếu đài) + mọi đài cùng ngày ghi trong cùng một giây; nhật ký giữ từ 27/03 (`docs/phien_20261206/ml_giai_doan/"
         "do_nhat_ky_rescrape_out.txt` · `do_nhat_ky_incomplete_out.txt`). Kết luận đúng chữ: chưa thấy dấu vết kết quả dở dang]**")
DC_DD_NGAN = ("**[ĐÍNH CHÍNH V11300: đúng chữ là «chưa thấy dấu vết» — bằng chứng là lượt cào chính chỉ ghi khi đủ đài (307 lần) + các đài ghi cùng giây; "
              "«RESCRAPE 0» không chứng minh gì vì đường đó đóng băng]**")
DC_V11150 = (" **[ĐÍNH CHÍNH V11300 (§62 tài liệu ≠ mã): `scheduler.py:6320-6333` truyền `include_same_day_cross=True` ở mọi lượt chạy lại ML sau kết quả "
             "miền trước (MB sau MT; MT sau MN tới 01/07) — chính CHANGELOG (hàng «Samday»: «`include_same_day_cross=True` đang chạy thật») đã ghi đúng "
             "từ trước; xem "
             "`docs/phien_20261206/ml_giai_doan/DONG_THOI_GIAN_PHUONG_PHAP_ML.md`]**")
DC_SSOT = (" **[ĐÍNH CHÍNH V11300: lượt 17:30 của MB chỉ có MT ngày D (`_ADJACENT_REGIONS['MB'] = ['MT']`, `meta_data_collector.py:133-137`; LSTM cộng "
           "+0,05 đuôi giải ĐB MT) — không có MN ngày D]**")

A_G5_R = "ghi MT-set 5 góc **G8/G7/G2/G1/ĐB** (không G5) ⇒ **chưa xác"
A_G5_D = "mô tả MT-set theo **5 góc G8/G7/G2/G1/ĐB** (không có G5)."
A_DD_1 = "Kết quả về dở dang (thiếu đài) có thể làm ✗ sớm — 128 ngày gần nhất **0 lần** xảy ra."
A_DD_2 = "chỉ panel lịch sử sai; dở dang 0 lần / 128 ngày"
A_DD_3 = "**cùng một giây** ⇒ chưa từng xảy ra trong 128 ngày gần nhất; đường mã thì vẫn có."
A_V11150 = "`include_same_day_cross` mặc định `False` và\nproduction không truyền."
A_SSOT = "làm lại 17:30 `rerun_post_mt` với MN+MT cùng ngày."

VIEC = [
    ([os.path.join(P6, "bao_cao", "REPORT_V11299.md"), os.path.join(CONG, "REPORT_V11299.md")],
     [(A_G5_R, A_G5_R.replace("⇒ **chưa xác", DC_G5 + " ⇒ **chưa xác")), (A_DD_1, A_DD_1 + " " + DC_DD_NGAN), (A_DD_2, A_DD_2 + " " + DC_DD_NGAN)]),
    ([os.path.join(P6, "ml_giai_doan", "DONG_THOI_GIAN_PROMPT.md"), os.path.join(CONG, "evidence", "DONG_THOI_GIAN_PROMPT.md")],
     [(A_G5_D, A_G5_D + " " + DC_G5)]),
    ([os.path.join(P6, "fu532", "DE_XUAT_FU532.md"), os.path.join(CONG, "evidence", "DE_XUAT_FU532.md")],
     [(A_DD_3, A_DD_3 + " " + DC_DD)]),
    ([os.path.join(REPO, "CHANGELOG.md")], [(A_V11150, A_V11150 + DC_V11150)]),
    ([os.path.join(REPO, "docs", "CURRENT_TRUTH_SSOT.md")], [(A_SSOT, A_SSOT + DC_SSOT)]),
]


def ghi_an_toan(p: str, s: str) -> None:
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as fh:
        fh.write(s)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, p)
    with open(p, encoding="utf-8", newline="") as fh:
        assert fh.read() == s, p


def main() -> int:
    n = 0
    for teps, cap in VIEC:
        for p in teps:
            with open(p, encoding="utf-8", newline="") as fh:
                s = fh.read()
            # tệp kho riêng có thể là CRLF (git autocrlf) — so mốc theo dạng xuống dòng của chính tệp
            nl = "\r\n" if "\r\n" in s else "\n"
            for cu, moi in cap:
                cu_t, moi_t = cu.replace("\n", nl), moi.replace("\n", nl)
                if s.count(moi_t) == 1:
                    print(f"  đã có · {os.path.relpath(p, os.path.dirname(REPO))} · {cu[:50]!r}")
                    continue
                if s.count(cu_t) != 1:
                    print(f"DỪNG — mốc khớp {s.count(cu_t)} lần (phải 1): {os.path.relpath(p, os.path.dirname(REPO))} · {cu[:60]!r}")
                    return 1
                s = s.replace(cu_t, moi_t)
                n += 1
                print(f"  chèn · {os.path.relpath(p, os.path.dirname(REPO))} · {cu[:50]!r}")
            if GHI:
                ghi_an_toan(p, s)
    print(f"DINH_CHINH_V11300={'DA_GHI' if GHI else 'CHAY_KHO'} · {n} chỗ chèn mới")
    return 0


if __name__ == "__main__":
    sys.exit(main())
