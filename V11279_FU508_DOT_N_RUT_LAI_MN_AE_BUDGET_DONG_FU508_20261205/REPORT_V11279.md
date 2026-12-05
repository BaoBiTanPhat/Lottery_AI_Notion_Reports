# V11279 — FU-508 đợt N: rút lại tại chỗ gốc RL-103 — lane MN ADAPTIVE_EXPLOIT / ADAPTIVE_BUDGET; FU-508 ĐÓNG (05/12/2026)

> Phiên: 05/12/2026 ~08:38 → ~08:48 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu, không đổi gì trên máy chủ)

## 1. Tóm tắt

Tháng 6–7 hệ nhiều lần ghi lane MN «đánh lại số thua» (ADAPTIVE_EXPLOIT) «không phải thất bại», «64% so với 50%», «64,5% VƯỢT official 48,4% (CHẮC)», rồi «song thủ
+69,3 triệu ỔN ĐỊNH → CHƠI» và «gộp với BUDGET +72,3 triệu, 88% — CHƠI full». Các số đó đo 14–60 ngày, so với official thay vì nền, và cặp «tốt nhất» được chọn ngay
trên cửa sổ đo. Đo tiến trọn đời: MN AE **52,5% so với nền 42,9% (z +1,50, 59 ngày)** — không khác ngẫu nhiên; lô 2 số có lời +59,1 triệu nhưng z +1,68 — chưa đủ
để gọi ổn định; MN BUDGET **45,2% so với nền 42,9%, lỗ 39,8 triệu**. Rút lại tại 32 chỗ gốc (RL-103). Cùng đợt M ⇒ **FU-508 ĐÓNG**.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 10:02:06 | *"8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết"* (QD-086; C8 miễn trừ hẹp cho ghi chú rút lại) | XÁC_NHẬN |
| 02/12 10:59:44 | *"… LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới từ 04/12 19:48:32 (QD-095) tới lúc ghi bản này. Việc theo FU-508 (hạn 09/12).

## 3. Đào bới / phát hiện

| RL | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|
| RL-103 | V10677 «MN_ADAPTIVE_EXPLOIT_V1: … **54% hit-rate**» · «ADAPTIVE_EXPLOIT_V1 was NOT a flop» · «CP-66.7 evidence final: MN … 26 closed / 58%» · 03/06 «ADAPTIVE_EXPLOIT 49% / 61%» · V10701-M5 «MN 14d 64% vs 50% (+14pp) … MEASURED+» · V10720 «MN ADAPTIVE_EXPLOIT/HYBRID 64.5% [52-75] VƯỢT official 48.4% (CHẮC)» · «KHÔNG phải bịa: lane THẬT SỰ vượt official ở MN» · V10725 «watch ADAPTIVE 64%» · V10757 «MN_ADAPTIVE_BUDGET 58% (vs 45%, +13pp)» · V10758 / V10759 «ADAPTIVE_EXPLOIT song-thủ +69.3M (… ỔN ĐỊNH) 75% → CHƠI» · V10759.2 «MN gộp ADAPTIVE_EXPLOIT + ADAPTIVE_BUDGET = +72.3M, 88% hit, CHƠI full» | đo tiến TRỌN ĐỜI (≤ hạn §55, nền từng ngày): **MN AE 59 ngày bạch thủ 52,5% vs nền 42,9% (z +1,50)** — không khác ngẫu nhiên, n < 120; official cùng ngày 44,1%; lô 2 số +59,1tr (z +1,68) — dương nhưng không đủ để gọi «ổn định»; **MN BUDGET 208 ngày 45,2% vs nền 42,9% (z +0,67), −39,8tr** (lô 2 số −64,9tr). So với official / control thay vì nền là sai thước (RM-18); cặp «tốt nhất» chọn trên chính cửa sổ đo (PRJ-SELECTION-WINDOW-001) — `docs/tong_ket_20261129/lane_choi/s04_tinh.py` | hồ sơ CP-66.7 / CP-66.8 (ứng viên thăng hạng AE MN — owner đóng CP-66.9 05/07, không thăng); /choi MN khoá AE rồi cặp AE + BUDGET (28/06 → 05/07); bộ chọn từng vị trí M2 «MN BT←ADAPTIVE_EXPLOIT» |

1. Số trọn đời từ `lane_choi.md` (đúc kết 29/11): MN AE 59 ngày sạch (lane MN AE ngừng đầu tháng 7 khi owner đóng CP-66.9 ngày 05/07) — bạch thủ 52,5% / 42,9%
   (z +1,50), tiền +33,5tr (z +1,31), official cùng ngày 44,1% (z +0,18); lô 2 số 72,9% / 65,8% (z +1,16), +59,1tr (z +1,68); MN BUDGET 208 ngày bạch thủ 45,2% / 42,9%
   (z +0,67), −39,8tr; lô 2 số 69,7% / 67,5%, −64,9tr. Phán quyết của chính đúc kết: «KHÔNG KHÁC NGẪU NHIÊN · n < 120: chỉ loại được chênh lớn».
2. Các so sánh cũ đặt cạnh official / control (48,4% · 50% · 45%) — official MN ngày đó dưới nền, nên «vượt official» không có nghĩa «vượt ngẫu nhiên» (RM-18).
3. «+72.3M / 88%» là cặp tốt nhất sau khi quét MỌI cặp top-8 trên chính 60 ngày đo (V10759.2) — đúng mẫu PRJ-SELECTION-WINDOW-001; thành phần BUDGET trọn đời lỗ.
4. Đối chiếu danh sách gốc sau lượt gắn: § V10725.1 bị coi là đã phủ (ghi chú § V10726 cách 18 dòng, khác mục) ⇒ gắn riêng biến thể «— § V10725.1»; SSOT hàng
   «Watch MN ADAPTIVE 64%» cùng bảng với «Khuyến cáo chơi» (đã gắn); `ROADMAP_POST_LIVE_T4_20260603.md` chỉ đếm «26 closed» — không có tuyên bố.
5. Dấu hiệu sổ chỉ xuất hiện ở đúng các tệp đã gắn (kho công khai: V10677 «NOT a flop» · V10680 «26 closed / 58%» · V10720 «ADAPTIVE_EXPLOIT / HYBRID 64.5%»); các
   cụm còn lại chỉ ở kho riêng hoặc nằm trong ngoặc « » ở báo cáo V11278.

**FU-508 đóng — tổng hai đợt:** RL-102 (đợt M · V11278 · 6 + 8 ghi chú) · RL-103 (đợt N · V11279 · 28 + 4 ghi chú); giữ nguyên V10773 «+47.7M» (tự rào) · V10795 MT
AE / MT HYBRID / MB HYBRID (trọn đời cùng dấu); § V10730 · V10734 · V10989 đã tự ghi chú từ trước.

## 4. Hướng xử lý và vì sao chọn

Rút suy luận «edge / ổn định / CHẮC / vượt», nêu thẳng con số trọn đời kể cả khi nó dương (lô 2 số AE +59,1tr) — không nói quá theo chiều ngược lại. Số lấy từ
đúc kết đã commit, không dựng phép mới (QD-085 G1).

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261205/fu508/rut_lai_n.py` — RL-103: 28 ghi chú kho riêng + 4 kho công khai, sổ rút lại 102 → 103.
- `docs/phien_20261205/fu508/thu_chan_n.py` (+ `thu_chan_n_out.txt`) — thử hai chiều cổng `_v11085`.
- FU-508 → `CLOSED_PASS`. Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    thu_chan_n.py           THU_CHAN_FU508N=DAT · bản HEAD chưa chèn bị chặn 2 chỗ (thoát 1) · bản đã chèn thoát 0
    _v11085 (quét kho)      PRJ_RETRACTION=SACH
    _v11088 (quét kho)      PRJ_WINDOW=SACH · miễn trừ hẹp FU-511 (a) cho 4 tệp cũ

Cổng báo cáo ① ② và `_v11062 --kiem` chạy sau khi ghi — đầu ra ở `docs/phien_20261205/cong_bao_cao_v11279_*.txt`.

## 7. Vướng vấp

- Công cụ chèn coi một ghi chú cùng loại trong 40 dòng là đã phủ — § V10725.1 nằm ở mục khác ⇒ gắn biến thể riêng.

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu).

## 9. Theo dõi tiếp

- **FU-486** 17:45 hôm nay · **FU-520** 20:35 hôm nay · **FU-521 · FU-522** chờ owner duyệt ảnh · **FU-454 · FU-233** đọc thứ Hai 07/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 10:02:06 · 02/12 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · QD-086 |
| `CODE_DID` | MN AE trọn đời 52,5% vs nền 42,9% (z +1,50); BUDGET 45,2% vs 42,9%, −39,8tr | `docs/tong_ket_20261129/lane_choi/lane_choi.md` |
| `DOC_SAID` | «54% … NOT a flop» · «64,5% VƯỢT official (CHẮC)» · «+72,3M 88% CHƠI full» | CHANGELOG § V10677 → V10759.2 · kho công khai V10677 / V10680 / V10691 / V10720 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ gốc (RL-103).

TanPhatAI cần làm: thêm RL-103 vào sổ rút lại của TanPhatAI (103 mục); đánh dấu FU-508 ĐÓNG.
