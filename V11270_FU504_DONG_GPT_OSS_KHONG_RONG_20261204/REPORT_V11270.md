# V11270 — FU-504 ĐÓNG: gpt-oss-120b không trả rỗng lại trong 3 ngày theo dõi (02/12–04/12)

> Phiên: 04/12/2026 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **RUNTIME_PROVEN** — dòng `predictions` + `scheduler_logs` của DB dịch vụ
> và journal, chỉ đọc. Không đổi mã production, không ghi DB.

## 1. Tóm tắt

FU-504 ĐÓNG — gpt-oss-120b không trả rỗng lại trong 3 ngày theo dõi 02/12–04/12: 0/9 lượt rỗng (đối chứng dương 4/4 ca cũ thấy đủ).

- 9/9 lượt chính thức (3 miền × 02/12 · 03/12 · 04/12) có số, trước hạn chốt từng miền — `_v11221_kiem_song_doi_ai.py`, đúng phép ghi khi mở mục.
- Phép đếm dòng rỗng hai nguồn (dòng chẩn đoán rỗng trong `predictions` + `scheduler_logs`): từ 02/12 không có lượt rỗng nào, của gpt-oss-120b lẫn
  mọi model khác; phép dò thấy đủ 4 ca cũ nên «0» là số đo được, không phải phép mù.
- Đóng sớm một ngày so với hạn 05/12: cửa sổ 3 ngày trọn lúc lượt AI MB cuối 17:31 ngày 04/12.

## 2. Owner yêu cầu gì (nguyên văn)

Không có lời owner mới về việc này. Mục do agent mở khi đổi đội AI (V11221, 02/12) để theo dõi model vừa thành đội chính ở cả ba miền (QD-087);
luật đi kèm là G3a của QD-085 (29/11/2026) — «ngưng nạp thêm tiền API từ nay» — nên trả rỗng lặp lại thì báo owner, không tự nạp / thay model.

## 3. Đào bới / phát hiện

1. **9 lượt kiểm sống** (`docs/phien_20261204/fu504/kiem_song_<miền>_<ngày>.txt`): 02/12 MN 05:16 ["93", "52"] · 02/12 MT 16:35 ["59", "39"] · 02/12 MB 17:32 ["39", "59"] · 03/12 MN 05:15 ["07", "70"] · 03/12 MT 16:36 ["72", "07"] · 03/12 MB 17:30 ["57", "54"] · 04/12 MN 05:15 ["54"] · 04/12 MT 16:39 ["64"] · 04/12 MB 17:31 ["57", "27"]. Mọi lượt K1–K4 đạt; MN là `DAT_K1_K4` vì K5 (ảnh
   chụp sức khoẻ lượt 05:xx) đã bị lượt sau ghi đè — K5 không dùng cho mục này.
2. **Phép đếm dòng rỗng** (`kiem_rong_gpt_oss.py`, đo lúc 2026-12-04 17:58:56): khi hãng trả rỗng, scheduler ghi HAI dấu cùng lúc — dòng `predictions`
   `phase_type='official_diagnostic'`, `main_numbers=[]` (kèm `outcome_status`) và dòng `scheduler_logs` «[MODEL_CALL_END] … status=EMPTY_PROVIDER_OUTPUT»
   (`scheduler.py` ~4613–4630). Đếm cả hai từ 24/11: gpt-oss-120b có 4 dòng rỗng, đều TRƯỚC 02/12:
   - #36987 2026-11-25 MN · ERROR · 1.382 s · run_source auto_daily · tạo 2026-11-25T05:16:13
   - #37009 2026-11-25 MT · ERROR · 1.514 s · run_source ai_chain · tạo 2026-11-25T16:37:16
   - #37030 2026-11-25 MB · ERROR · 1.265 s · run_source ai_chain · tạo 2026-11-25T17:32:02
   - #37536 2026-12-01 MT · EMPTY_PROVIDER_OUTPUT · 156.859 s · run_source ai_chain · tạo 2026-12-01T16:41:02
   Từ 02/12: 0. Mọi model khác từ 02/12: không có dòng rỗng.
3. **Đối chứng dương 4/4** — phép dò thấy đủ 4 ca đã ghi khi mở mục (25/11 × 3 miền · 01/12 MT) ⇒ «0 từ 02/12» là số đo được.
4. **Hai loại rỗng khác nhau:** 25/11 là `ERROR` — lỗi nhanh 1,3–1,5 s ở cả ba miền cùng ngày (lỗi phía hãng / kết nối); 01/12 MT là
   `EMPTY_PROVIDER_OUTPUT` — hãng trả lời sau 156,9 s nhưng không có số. Cả hai đều thành dòng chẩn đoán rỗng, không vào phiếu.
5. Soát phụ: `scheduler_logs.date_str` rỗng ở dòng «FAILED MODELS» ⇒ phép đếm lấy ngày theo giờ VN của chính dòng log (log_time là UTC naive,
   cộng 7 — CLAUDE.md §55).

## 4. Hướng xử lý và vì sao chọn

Đóng theo đúng điều kiện ghi khi mở («theo dõi 3 ngày; lặp lại thì báo owner»): đủ 3 ngày, không lặp lại. Thêm phép đếm dòng rỗng có đối chứng
dương vì K1 của phép kiểm sống chỉ đòi CÓ ÍT NHẤT một dòng có số (`_v11221_kiem_song_doi_ai.py` ~95–100: trượt khi `not tot`) — một lượt rỗng rồi được gọi lại thành công vẫn đạt K1; phép đếm hai nguồn bắt được cả ca đó (và 9 lượt ở đây đều đúng 1 dòng).
Không đổi gì ở mã hay roster (G3a).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| FU-504 | `MEASURED_BUT_NOT_FIXED` · hạn 05/12 (theo dõi 3 ngày) | `CLOSED_PASS` | V11270 · 04/12 | 9 lượt `_v11221_kiem_song_doi_ai.py` · `kiem_rong_gpt_oss.py` |
| phép đếm rỗng | — | `docs/phien_20261204/fu504/kiem_rong_gpt_oss.py` (chỉ đọc, đối chứng dương, `KQ_FU504=`) | V11270 | chạy 2026-12-04 17:58:56 ⇒ `KHONG_LAP_LAI` |

## 6. Cổng kiểm

9/9 `KIEM_SONG_<miền>_V11221` đạt (`DAT` / `DAT_K1_K4`) · `kiem_rong_gpt_oss.py` ⇒ `KQ_FU504=KHONG_LAP_LAI`, đối chứng dương 4/4. Cổng báo cáo
① ② chạy sau khi đẩy báo cáo này.

## 7. Vướng vấp

- Lần chạy đầu phép đếm rỗng lỗi `TypeError` vì `scheduler_logs.date_str` rỗng ở dòng «FAILED MODELS» — sửa lấy ngày theo giờ VN của dòng log,
  chạy lại.
- Dòng journal K4 trong tệp kiểm sống chứa từ khoá cấm của kho công khai ⇒ kho công khai nhận bản tóm tắt 9 lượt, tệp đầy đủ ở kho riêng.

## 8. Gỡ về

Không áp dụng vì bản này không đổi mã production, không ghi DB — chỉ cập nhật sổ theo dõi + tài liệu. Mở lại mục: thêm khối FU-504 trạng thái mở.

## 9. Theo dõi tiếp

- gpt-oss-120b trả rỗng lặp lại (bất kỳ ngày nào): `kiem_rong_gpt_oss.py <ngày>` ⇒ `LAP_LAI` ⇒ mở mục mới, báo owner (G3a: không tự nạp / thay model).
- FU-300 (hạn 04/12): cài 3 nhánh dự phòng 'off' khung 18:46–19:55 tối nay rồi đóng.
- FU-520 (hạn 10/12) chờ owner: (A)/(B) dừng 4 job luật · (C) khoá PHASE 3c luật tay · (D) nhãn «Manual Rules».
- QD-044 · QD-046: owner xác nhận hai phép kiểm đã đổi theo giai đoạn (gói thuần · ứng viên theo pool).
- FU-486 (hạn 06/12) · FU-454 (07/12) · FU-462 (09/12) · FU-516 (13/12) — theo lịch của từng mục.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | không có lời mới; G3a của QD-085 (29/11/2026): «ngưng nạp thêm tiền API từ nay» | `docs/OWNER_DECISION_LEDGER.json` QD-085 |
| `CODE_DID` | 9/9 lượt có số 02/12–04/12; 0 dòng rỗng từ 02/12 (đối chứng 4/4 ca cũ) | `docs/phien_20261204/fu504/kiem_song_*.txt` · `kiem_rong_gpt_oss_20261204_out.txt` |
| `DOC_SAID` | FU-504 (V11221): «theo dõi bằng `_v11221_kiem_song_doi_ai.py` 3 ngày; lặp lại thì báo owner» | `docs/FOLLOW_UP_TRACKER.md` |

Lệch: không — đo khớp điều kiện ghi trong sổ.

TanPhatAI cần làm: cập nhật sổ theo dõi — FU-504 `CLOSED_PASS` (gpt-oss-120b 0/9 lượt rỗng 02/12–04/12); không có code đi trước tài liệu.
