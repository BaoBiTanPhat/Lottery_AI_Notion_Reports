# V11275 — FU-482 đợt J: rút lại tại chỗ gốc RL-099 — V10687 «Tín hiệu CÓ thật … STRONG (p<.01)» (05/12/2026)

> Phiên: 05/12/2026 ~07:49 → ~08:00 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu, không đổi gì trên máy chủ)

## 1. Tóm tắt

Ngày 03/06 hệ đào 1.809 ô luật thứ 6/7/CN, không ô nào qua ngưỡng hiệu chỉnh nhưng vẫn ghi «Tín hiệu CÓ thật nhưng ở mức STRONG (p<.01)» và nạp 9 ô
vào theo dõi tiến (V10690). Đo tiến đúng 9 ô đã nạp, từ 03/06 tới 28/11: **107/234 = 45,7% so với nền 46,6%** (z −0,28) — không khác ngẫu nhiên; ô duy
nhất có z ≥ +1,96 (T6 MN:G7#1) là kiểu «may nhất trong 9» (xác suất 0,095), mỗi ô chỉ 26 lượt — chưa được phép kết luận. Rút lại tại 4 chỗ
gốc (RL-099). Các ô này chỉ từng ở dạng «chỉ xác nhận» (không lái số); dây chuyền luật nay đã dừng (QD-095).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 10:02:06 | *"8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết"* (QD-086; C8 duyệt miễn trừ hẹp cho ghi chú rút lại) | XÁC_NHẬN |
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"… LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới từ 04/12 19:48:32 (QD-095) tới lúc ghi bản này. Việc theo FU-482 (hạn 06/12).

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-099 | N15-B8 | «Tín hiệu CÓ thật nhưng ở mức **STRONG (p<.01)**, chưa đủ ngưỡng gold.» · «STRONG (p<.01) candidates CÓ: T6 `MN:G1#1:FIRST2:D-4`(+10.9pp), T7 `MB:G6#3:LAST2:D-7`(+7.27pp), CN `MN:G2#1:HEAD_TAIL:D-2`(+9.45pp)» (V10687, 03/06/2026) | lift là số trong mẫu (chọn từ 1.809 ô). Đo tiến ĐÚNG 9 ô đã nạp forward-audit (V10690 PHASE 3) 03/06 → 28/11, nền từng ngày: **gộp 107/234 = 45,7% vs nền 46,6% (−0,9 điểm, z −0,28)**; 5/9 ô z > 0; 1/9 ô z ≥ +1,96 (xác suất «may nhất trong 9» 0,095); từng ô n 26 — chưa được phép kết luận — `docs/phien_20261205/fu482/n15b8_gop_9.py` | V10690 PHASE 3 (03/06) nạp 9 ô vào pool MANUAL dạng chỉ xác nhận (drive_weight=0, không lái số); dây chuyền luật đã dừng (QD-091 14b · QD-095) |

1. Bản rà ghi «chưa có kết quả đúng 9 ô đã đăng ký» — 9 ô xác định từ MÃ đã nạp (`mb_rule_ranker.py` khối «V10690 PHASE 3», CHANGELOG § V10690 «nạp 9 STRONG
   candidate … T2 77→86»), vì bảng MD (9 STRONG + 2 MODERATE) và JSON (10 STRONG + 1 MODERATE) của V10687 lệch nhau. Hai ô không nạp: T6 `MB:DB#1:LAST2:D-4` ·
   CN `MB:G2#1:LAST2:D-4`.
2. `n15b8_gop_9.py` đọc kết quả từng ô của `q08_out.txt` (29/11): 9 ô đã nạp · đo tiến n 234 · 45.7% vs nền 46.6% · z -0.28 · ô z≥1,96 1/9 (p may 0.095) · từng ô n 26 = CHƯA ĐƯỢC PHÉP KẾT LUẬN (RM-04).
3. Nền lạ «CN MT:G7#1:HEAD_TAIL đo tiến 55,2% vs lịch sử 43,1%» — kiểm DB (đồng bộ 07:32): MT ngày CN có 2 đài 2020–2024 · 2,19 năm 2025 · 3 đài năm 2026 ⇒
   nền từng ngày phản ánh đúng số đài, không phải lỗi phép đo.
4. Cổng `_v11085`: câu gốc V10687 :13 KHÔNG bị chặn trên bản cũ — cùng dòng có «không phải thiếu nỗ lực», chữ khoá «KHÔNG PHẢI» của cổng ⇒ tha. Dấu hiệu
   RL-099 vẫn bắt được câu MỚI trích lậu (thử 4/4). Điểm yếu sẵn có của cổng (chữ khoá quá rộng) — ghi nhận, không sửa cổng trong đợt này (sửa chữ khoá
   phải đo báo động giả trên toàn kho trước — phép T7 của cổng).

## 4. Hướng xử lý và vì sao chọn

Đo đúng tập đã nạp, lấy từ mã — không lấy 11 ô (đã có kết quả gộp 11 ô từ 29/11) và không tự đoán 9 ô từ hạng trong báo cáo. Dùng kết quả từng ô đã
commit, không chạy phép mới (QD-085 G1). Ghi rõ xác suất «may nhất trong 9» cho ô z cao nhất để không ai đọc nó thành «điểm sáng».

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261205/fu482/n15b8_gop_9.py` (+ `n15b8_gop_9_out.txt`) — gộp 9 ô đã nạp, chỉ đọc.
- `docs/phien_20261205/fu482/rut_lai_n15b8.py` — RL-099: 1 ghi chú kho riêng + 3 kho công khai, sổ rút lại 98 → 99.
- `docs/phien_20261205/fu482/thu_chan_n15b8.py` (+ `thu_chan_n15b8_out.txt`) — thử hai chiều dấu hiệu RL-099.
- Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    n15b8_gop_9.py          KQ_N15B8: 9 ô đã nạp · đo tiến n 234 · 45.7% vs nền 46.6% · z -0.28 · ô z≥1,96 1/9 (p may 0.095) · từng ô n 26 = CHƯA ĐƯỢC PHÉP KẾT LUẬN (RM-04)
    thu_chan_n15b8.py       THU_CHAN_N15B8=DAT · 4/4 phép
    _v11085 (quét kho)      PRJ_RETRACTION=SACH
    _v11088 (quét kho)      PRJ_WINDOW=SACH · miễn trừ hẹp FU-511 (a) cho 1 tệp cũ

Cổng báo cáo ① ② và `_v11062 --kiem` chạy sau khi ghi — đầu ra ở `docs/phien_20261205/cong_bao_cao_v11275_*.txt`.

## 7. Vướng vấp

- Thử ngược trên bản cũ không chặn được (chữ khoá «KHÔNG PHẢI» quá rộng) — đổi sang thử trên câu dựng sẵn, ghi thẳng điểm yếu.
- Bảng MD và JSON V10687 lệch hạng ô — lấy danh sách từ mã đã nạp.

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu).

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): N9 (số «27 bảng · 131,1 MB · 13 bảng sót · 8,17 MB» của bản 26/11 chưa có kết quả đã commit; thước «ngừng ghi >90 ngày» của bản 21/08 chưa có phép đo tái lập) · NOT_READY N10 («next-day MN→MT +24,29 / +21,61pp» chưa đo lại đúng định nghĩa V94).
- Cổng `_v11085`: chữ khoá «KHÔNG PHẢI» quá rộng — cân nhắc thu hẹp sau khi đo báo động giả toàn kho (chưa mở mục, ghi nhận).
- **FU-486** 17:45 hôm nay · **FU-520** lượt tối 20:35 hôm nay · **FU-521** chờ owner duyệt ảnh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 10:02:06 · 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · QD-086 |
| `CODE_DID` | 9 ô đã nạp (`mb_rule_ranker.py`); đo tiến 45,7% vs nền 46,6%, z −0,28 | `evidence/n15b8_gop_9_out.txt` |
| `DOC_SAID` | «Tín hiệu CÓ thật nhưng ở mức STRONG (p<.01)» | kho công khai V10687_DIG_T6T7CN_STRONG_CANDIDATES_VN.md · CHANGELOG § V10687 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ gốc (RL-099). Bảng MD ≠ JSON V10687 về hạng ô — lấy mã làm chuẩn.

TanPhatAI cần làm: thêm RL-099 vào sổ rút lại của TanPhatAI (99 mục); theo dõi FU-482 phần còn lại N9 · N10 (hạn 06/12).
