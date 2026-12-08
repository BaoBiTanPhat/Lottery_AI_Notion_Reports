# V11321 — Chỉ thị owner chuyển 08/12 ~11:32 (QD-100): ghi chỉ thị · RL-113 thu hẹp câu Q2 · FU-462 không dời khi chưa duyệt phạm vi · FU-523 kiểm điều kiện ①–④ · Q11 mục 6 không trigger (08/12/2026)

> Phiên: 08/12/2026 trưa · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — chỉ đọc máy chủ; không cài, không đổi cổng, không dời tệp.
> Theo tiền lệ QD-099: owner kèm lời «Xem xử lý tiếp đi em» ⇒ 7 điểm «Chỉ thị đề xuất gửi agent code» của TanPhatAI là chỉ thị owner chuyển (QD-100). KHÔNG hiểu là owner duyệt
> khung FU-523 nào, hay duyệt Q12 / FU-537 / FU-462.

## 1. Tóm tắt

> PRJ-SELECTION-WINDOW: bản này KHÔNG tuyên bố hiệu quả bạch thủ nào — số ở đây là đếm phiếu / lượt / dòng, không phải tỉ lệ trúng.

| điểm | việc | kết quả |
|---|---|---|
| — | ghi chỉ thị | QD-100 vào sổ quyết định; phép máy `kiem_qd100.py` K1 FU-462 · K2 FU-537 · K3 FU-523 — ĐẠT, thử chặn 6/6; sổ 0 TRÔI |
| 2 | Q2 nói rộng hơn phép kiểm | **RL-113** rút lại 3 câu trong tin trả lời owner 08/12 («không có rò dữ liệu tương lai» · «không cách nào tốt hơn cách nào» · «số ra phụ thuộc cách học nhiều hơn phụ thuộc dữ liệu»); V11315 tự ghi đúng phạm vi — thêm ghi chú cạnh «chống rò ĐẠT» · «AUC hai nhánh như nhau»; thử chặn 7/7 |
| 6 | FU-462 | công cụ dời nay ĐÒI mã QD owner duyệt phạm vi mới (thử chặn 9/9); sáng 09/12 chỉ kiểm điều kiện + trình hồ sơ — KHÔNG dời |
| 4 | FU-523 điều kiện ① | 3/3 ngày ghi đè MN: số bạch thủ có dòng phiếu riêng (hạng 2 · 4 · 2) ⇒ nhãn mới đọc đúng phiếu của BT (nhãn admin cũ đếm phiếu HẠNG 1); thiếu dòng phiếu ⇒ «Chưa xác định» |
| 4 | FU-523 điều kiện ② | 49/49 số «DĐ Trước KQ» MB 01–07/12 đến từ lượt 16:34–16:41 (sau dò MN, TRƯỚC KQ MT · MB); chú thích nay chỉ nói GIỜ, không nói model dùng dữ liệu MN |
| 4 | FU-523 điều kiện ③ | yếu tố lý giải chỉ được đọc theo KHOÁ (`pattern_tracker.py` · `daily_evaluation.py`: type + weight); cảnh báo combo chỉ hiển thị ⇒ đổi chữ không đổi điểm / phiếu / chấm / quyền |
| 4 | FU-523 điều kiện ④ | ô Fix 7 đọc giá trị ĐANG hiệu lực từ API (khoá miền → khoá chung → 2,5), không ghi cứng; chỉ xem trên trang ≠ khoá API (FU-500 riêng) |
| — | Q11 mục 6 (TanPhatAI hỏi) | DB máy chủ: 0 trigger · 0 view nhắc `prediction_policies`; mã: chỉ `main.py` Step 5 + `_backfill_bundles.py` đọc (4 cột, không mô tả); migration `INSERT OR IGNORE` (không ghi đè) |

Ảnh đề xuất bản 2 (chỉ đổi chữ chú thích khung ②): [`evidence/anh_phan1_ban2.png`](evidence/anh_phan1_ban2.png). Vẫn **chờ anh duyệt từng khung**.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* — kèm bài TanPhatAI (nguyên văn: `chi_thi_0812/BAI_TANPHATAI_0812_NGUYEN_VAN.md`) | YÊU_CẦU |

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: bản này KHÔNG tuyên bố hiệu quả bạch thủ nào — số ở đây là đếm phiếu / lượt / dòng, không phải tỉ lệ trúng.

- **② lượt MB «trước KQ»** (nhật ký lập lịch, `log_time` UTC naive ⇒ +7 theo §55): mỗi ngày MB có lượt «Re-predict MB …» ngay sau khi dò MN (16:34:42 → 16:40:56,
  01–07/12) cho 4 ML · smart-ml · smart-ensemble · combo-no-token; `database.py` cuốn chiếu «DĐ Trước» theo mốc cào MT (17:30) ⇒ số cột này = lượt 16:3x–16:4x.
  Model nào dùng dữ liệu gì ở lượt đó KHÔNG suy từ nhãn (LSTM MB có bằng chứng riêng ở audit V11306: cộng đuôi ĐB MN; ba cây — chưa đo).
- **① ghi đè MN** (07/11 BT 52 · 11/11 BT 04 · 14/11 BT 19): hạng 1 lần lượt 65 (2 phiếu) · 92 (2) · 85 (4); dòng phiếu của bạch thủ: 4 · 3 · 5 phiếu.
- **③** `pattern_tracker.py` đọc `factor.get("type")` + `weight`; `daily_evaluation._collect_method_coverage_snapshot` đọc `type`; không nơi nào đọc `detail` hay
  `warnings` của combo để tính điểm / phiếu / chấm / quyền (`warnings` chỉ vào API hiển thị /app).
- **Q2 (RL-113):** các câu nói rộng chỉ nằm trong tin chat 08/12 (~07:30 · ~09:50); báo cáo V11315 ghi đúng «22 ngày mẫu · chạy sau lượt · 3/111».

## 4. Hướng xử lý và vì sao chọn

- FU-462: chốt bằng MÁY (công cụ đòi mã QD) thay vì nhắc — đúng điểm 6 «không dời chỉ vì hết hạn hoặc anh chưa phản đối».
- FU-523: kiểm điều kiện TRƯỚC khi anh duyệt để lúc duyệt là cài được ngay; khung nào anh sửa thì sửa bản đề xuất + dựng lại ảnh.
- Q2: rút lại đúng chỗ đã nói (tin chat — đính chính trong tin gửi anh) + sổ rút lại có dấu hiệu chặn trích lại.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| sổ quyết định | 118 mục | + QD-100 (7 điểm) | V11321 | `kiem_qd100.py` DAT · thử chặn 6/6 |
| sổ rút lại | 112 mục | + RL-113 (7 dấu hiệu) · ghi chú V11315 (kho riêng 4 · công khai 2) | V11321 | `thu_chan_rl113_out.txt` 7/7 |
| `doi_anh_chup_f19.py` | `--doi` cần tệp kiểm ĐẠT | + `--qd` mã QD duyệt phạm vi · mục lục ghi mã QD | V11321 | `thu_chan_doi_f19_out.txt` 9/9 · ảnh chụp thật nguyên 594 mốc |
| bản đề xuất FU-523 | nhãn «Chưa đọc được phiếu» · chú thích MB «~16:35, đã có KQ MN» | «Chưa xác định …» · «16:34–16:41 … nhãn chỉ nói GIỜ» | V11321 | áp 10/10 · cú pháp 0 lỗi |
| kiểm điều kiện | — | `kiem_dieu_kien_phan1.py` · `kiem_trigger_muc6.py` (DB máy chủ, chỉ đọc) | V11321 | ① 3/3 · ② 49/49 · trigger 0 |

## 6. Cổng kiểm

- Không cài. `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` (QD-100 🟢 1/1) · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Phép kiểm trigger bản đầu đếm cứng 5 dòng — bảng có 6 (thêm `shell_arch`, ngoài mục 6) ⇒ báo CAN_XEM giả; sửa chỉ xét 5 khoá sản phẩm.

## 8. Gỡ về

- Không đổi gì đang chạy. Gỡ = revert commit (QD-100 · RL-113 · chốt --qd · bản đề xuất).

## 9. Theo dõi tiếp

- **Còn làm theo QD-100:**
  - điểm 3 — bảng 21 ô `NO_VERIFIED_WINDOW` + hồ sơ Q12 rút gọn theo nhóm (quyết từng mục, A1 · D1–D6 trước);
  - điểm 5 — FU-537 phương án e chạy CHẾ ĐỘ CẢNH BÁO song song cổng thật;
  - điểm 2 — kế hoạch đối chiếu MT nguồn thứ hai (chỉ đọc) + kế hoạch seed / cutoff trên bản sao;
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  - TanPhatAI mục 1 — đối chiếu bạch thủ · xiên 2 · ghi đè MN với quyết định nghiệp vụ; ca kiểm FU-532 (kết quả sửa sau xác minh · cờ xác minh cũ).
- **Điểm 1:** chiều nay kiểm MB Q3 (FU-530) · Q11 (FU-535) — báo riêng từng miền; chưa đủ MB thì không đóng.
- **Điểm 6:** sáng 09/12 phép kiểm điều kiện FU-462 (7 đêm) + hồ sơ phạm vi FU-462 (danh sách giữ / dời · kiểm băm nơi nhận · thử mở trên bản sao · tham chiếu còn chạy
  · rủi ro cùng một máy) ⇒ chờ mã QD.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~11:32 «Xem xử lý tiếp đi em» + bài TanPhatAI | `SO_TUONG_TAC_OWNER.md` · `chi_thi_0812/BAI_TANPHATAI_0812_NGUYEN_VAN.md` |
| `CODE_DID` | số «DĐ Trước KQ» MB = lượt 16:34–16:41 · nhãn bạch thủ admin cũ đếm phiếu hạng 1 · combo chỉ đọc khoá yếu tố · 0 trigger | `evidence/kiem_dieu_kien_phan1_out.txt` · `kiem_trigger_muc6_out.txt` |
| `DOC_SAID` | chú thích /app «lúc 05:00 — chưa có KQ cùng ngày» sai với MB; tin chat Q2 nói rộng hơn V11315 | mục 3 · RL-113 |

TanPhatAI cần làm: ghi QD-100 (7 điểm, owner chuyển 08/12 ~11:32) · RL-113 (câu Q2 nói rộng — đã rút) · FU-462 nay CHỜ mã QD duyệt phạm vi (không dời 09/12) · FU-523
điều kiện ①–④ đã kiểm (ảnh bản 2), vẫn chờ owner duyệt từng khung; không có mã đi trước tài liệu.
