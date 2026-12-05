# V11278 — FU-508 đợt M: rút lại tại chỗ gốc RL-102 — lane AE «edge THẬT» · «MB AE mạnh nhất hệ» (05/12/2026)

> Phiên: 05/12/2026 ~08:30 → ~08:40 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu, không đổi gì trên máy chủ)

## 1. Tóm tắt

Tháng 7 hệ ghi «lane AE có edge THẬT» (z +1,78 trên 59 ngày) và «MB AE +57,5 triệu — mạnh nhất hệ», rồi dùng AE làm số /choi miền Bắc. Đo tiến trọn đời từng lane
(đúc kết 29/11): MB AE thật ra **trúng 19,5% so với nền 23,7%, lỗ 29,6 triệu** — đảo dấu; MT AE có lời (+110 triệu) nhưng là kiểu «may nhất trong 88 chuỗi»
(p 0,274), khối chưa ai nhìn 07/05 → 30/06 cũng không có lợi thế. Rút lại tại 14 chỗ gốc (RL-102). /choi đã dùng số official cố định từ 02/12; lane đã dừng.
Không rút hai câu vẫn đúng chiều (V10773 «+47,7M» đã tự rào · V10795 MT AE / HYBRID). FU-508 còn đợt N (tỉ lệ trúng MN).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 10:02:06 | *"8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết"* (QD-086; C8 miễn trừ hẹp cho ghi chú rút lại) | XÁC_NHẬN |
| 02/12 10:59:44 | *"… LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới từ 04/12 19:48:32 (QD-095) tới lúc ghi bản này. Việc theo FU-508 (hạn 09/12).

## 3. Đào bới / phát hiện

| RL | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|
| RL-102 | «(2) **LANE AE có edge THẬT nhưng khiêm tốn** — MN 50.9% (z=+1.24) · MT 39.7% (z=+0.74) · MB 32.4% (z=+1.18), cùng chiều cả 3 miền → combined z=+1.78 (p≈0.038)» · «**z=+1.78, p≈0.038 — EDGE THẬT**» · «AE/lane đang là mặt có edge thật (z=+1.78)» (V10787 / V10788, 08–09/07/2026) · «LANE: MB AE **+57.5M mạnh nhất hệ**» · «**MB AE +54.9M là dòng mạnh nhất hệ** — củng cố vai /choi MB = echo AE» (V10795 / V10791, 12–14/07) | đo tiến TRỌN ĐỜI từng lane (≤ hạn §55, nền từng ngày): **MB AE 149 ngày 19,5% vs nền 23,7% (z −1,23), tiền −29,6tr** — đảo dấu; MN AE 59 ngày z +1,50; MT AE 170 ngày z +1,52, +110,3tr (z +2,81) nhưng p «may nhất trong 88 chuỗi» = 0,274 ⇒ may rủi; khối chưa ai nhìn 07/05 → 30/06 (V11214 [F]) MT AE z +0,33 — `docs/tong_ket_20261129/lane_choi/s04_tinh.py` · `web/backend/_v11214_so_sanh_phuong_phap.py` | /choi MB khoá số theo lane AE; lane AE / HYBRID từng là thành phần /choi — từ 02/12 /choi dùng số official cố định (QD-086 C1 · FU-468), lane test dừng (G4 · QD-089) |

1. Số trọn đời từng lane lấy từ `lane_choi.md` (đúc kết 29/11, `s04_tinh.py` lọc ≤ hạn §55, nền từng ngày): MB AE 149 ngày bạch thủ 19,5% / 23,7% (z −1,23) · tiền
   −29,6tr (z −0,83) · lô 2 số −24,2tr; MN AE 59 ngày 52,5% / 42,9% (z +1,50) · +33,5tr; MT AE 170 ngày 40,6% / 35,1% (z +1,52) · +110,3tr (z +2,81) — phán quyết
   «MAY RỦI: trong họ K = 88 chuỗi p «may nhất» = 0,274 (tiền) / 0,866 (trúng)»; MT HYBRID 204 ngày +115,3tr (z +2,69, cùng họ); MB HYBRID 175 ngày +23,4tr (z +0,84).
2. V11214 [F] khối chưa ai nhìn 07/05 → 30/06: MT AE bạch thủ 53 ngày +5,5tr (z +0,33) · song thủ −18,4tr.
3. V10791 ghi «củng cố vai /choi MB = echo AE» ⇒ /choi MB từng chọn số theo AE — quyết định đã dựa vào. Từ 02/12 /choi dùng số official cố định (FU-468 đóng),
   lane test dừng (G4).
4. KHÔNG rút: V10773 «+47.7M» (CHANGELOG § V10773 tự rào «21d −11M, đang nguội» + đề xuất «KHÔNG promote»); V10795 «MT AE +35.2M · MT HYBRID +32.3M · MB HYBRID
   +24.6M» — trọn đời cùng dấu, không kèm chữ «mạnh nhất».
5. Dấu hiệu sổ: «LANE AE có edge THẬT» · «LANE-AE có edge THẬT» · «lane AE edge thật z=+1.78» · «mặt có edge thật (z=+1.78)» · «z=+1.78, p≈0.038 — EDGE THẬT» ·
   «+57.5M mạnh nhất hệ» · «+54.9M là dòng mạnh nhất hệ» — chỉ xuất hiện ở các tệp đã gắn ghi chú (không có trong tệp điều hướng sinh lại).
6. V10787 BAO_CAO_TONG: một ghi chú sau bảng (dòng 73) phủ luôn câu kết luận :76 (cách 3 dòng) — bỏ ghi chú thứ hai để khỏi lặp.

## 4. Hướng xử lý và vì sao chọn

Rút đúng hai suy luận sai («edge thật» · «mạnh nhất hệ»), không rút những con số vẫn đúng chiều — theo dặn của FU-508. Số đúng lấy từ đúc kết đã commit, không
dựng phép mới (QD-085 G1).

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261205/fu508/rut_lai_m.py` — RL-102: 6 ghi chú kho riêng + 8 kho công khai, sổ rút lại 101 → 102; kiểm nguyên văn các ô `lane_choi.md` + dòng [F] V11214.
- `docs/phien_20261205/fu508/thu_chan_m.py` (+ `thu_chan_m_out.txt`) — thử hai chiều cổng `_v11085`.
- Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    thu_chan_m.py           THU_CHAN_FU508M=DAT · bản HEAD chưa chèn bị chặn 4 chỗ (thoát 1) · bản đã chèn thoát 0
    _v11085 (quét kho)      PRJ_RETRACTION=SACH
    _v11088 (quét kho)      PRJ_WINDOW=SACH · miễn trừ hẹp FU-511 (a) cho 8 tệp cũ

Cổng báo cáo ① ② và `_v11062 --kiem` chạy sau khi ghi — đầu ra ở `docs/phien_20261205/cong_bao_cao_v11278_*.txt`.

## 7. Vướng vấp

Không áp dụng.

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu).

## 9. Theo dõi tiếp

- **FU-508** (hạn 09/12): đợt N — tỉ lệ trúng MN AE / BUDGET và bảng vốn: V10677 «54% hit-rate … NOT a flop» · 03/06 «ADAPTIVE_EXPLOIT 49% / 61%» · V10701-M5 «MN 14d 64% vs 50%» · V10720 «ADAPTIVE_EXPLOIT/HYBRID 64.5% VƯỢT official 48.4% (CHẮC)» · V10725 / V10726 «watch 64%» · V10757 «MN_ADAPTIVE_BUDGET 58% (vs 45%)» · V10758 → V10759.2 «+69M» · «+72.3M, 88% hit, CHƠI full» + các tài liệu đi kèm (V66 evidence pack · V10720 OOS audit · MONEY_BOARD_TRACKING …).
- **FU-486** 17:45 hôm nay · **FU-520** 20:35 hôm nay · **FU-521 · FU-522** chờ owner duyệt ảnh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 10:02:06 · 02/12 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · QD-086 |
| `CODE_DID` | MB AE trọn đời 19,5% vs nền 23,7%, −29,6tr; MT AE may rủi (p 0,274) | `docs/tong_ket_20261129/lane_choi/lane_choi.md` · V11214 [F] |
| `DOC_SAID` | «LANE AE có edge THẬT» · «MB AE +57,5M mạnh nhất hệ» | CHANGELOG § V10787 / V10795 · kho công khai V10787 / V10788 / V10791 / V10795 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ gốc (RL-102).

TanPhatAI cần làm: thêm RL-102 vào sổ rút lại của TanPhatAI (102 mục); theo dõi FU-508 đợt N (hạn 09/12).
