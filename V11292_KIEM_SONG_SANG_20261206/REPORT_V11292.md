# V11292 — Kiểm sống sáng 06/12: FU-521 (MN) ĐẠT · FU-233 ĐẠT (đóng) · Knowledge Weights MN TỰ BẬT lại từ lượt 05:15 ⇒ Q7 nay có thể đổi số (06/12/2026)

> Phiên: 06/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **RUNTIME_PROVEN** cho FU-521 (MN) và FU-233 — kiểm trên máy chủ đang chạy (chỉ đọc:
> route thật · sha tệp phục vụ · DB mode=ro · journal · crontab). Không đổi mã, không cài.

## 1. Tóm tắt

- **FU-521 (QD-096) — MN: `KQ_SONG_FU521=DAT`** (phép viết sẵn `docs/phien_20261205/qd096/kiem_song_fu521.py 2026-12-06`, chạy 07:05): S1 lý giải combo MN lượt 05:15:40 có
  `trang_thai_luat` = TẮT (tạo sau mốc cài 21:41:55 05/12) · S2 `/settings.js?v=20261205-qd096` và `/settings` đang phục vụ trùng sha bản mới · S3 ô «TẮT / Luật» dựng bằng
  chính hàm đang phục vụ (ảnh `kiem_song_fu521_0705.png`) · S4 nhật ký «PHASE 3c luật tay TẮT» 1 · «[Phase 20] ⏸️ luật tay TẮT» 0. **MT · MB:** kiểm tối nay sau lượt
  combo (~17:45) bằng bản theo miền `docs/phien_20261206/kiem_song/kiem_song_fu521_mien.py` (thay đúng 3 chỗ viết cứng «MN»; đối chứng: chạy MN ra ĐẠT như bản gốc, chạy MT
  lúc 07:08 ra «chưa đủ dữ liệu» đúng).
- **FU-233 — job tối ưu trọng số Chủ nhật 03:00 KHÔNG chạy: `FU233_SONG=DAT`** (`kiem_0705.py`): scheduler_logs 01:00–05:00 VN 06/12 0 dòng tối ưu · nhật ký 02:30–04:30 0 dòng
  · tệp đánh dấu `.last_optimizer_run` đứng từ 29/11 03:19:50 · `weight_optimizer_enabled = '0'` (sửa 02/12 07:22:29 — G4) · crontab 0 dòng ⇒ **đóng FU-233**.
- **⚠ Knowledge Weights MN tự bật lại từ hôm nay:** dòng combo MN 05:15 ghi `knowledge_weights` = prompt 0,25 · ai 0,45 · rule 0,30 (tuần 42, «ai_slightly_penalized»); nhật
  ký: «⚖️ Knowledge Weights (W42): PROMPT=25% · AI=45% · RULE=30%». Với luật MAX theo loại nguồn (combo_super.py:2236–2249) ⇒ **số chỉ có ML ×0,75 · số có AI ×1,35** —
  cả hai vượt ngưỡng 0,05 nên **có áp và đổi thứ hạng**. Số đo Q7 «0/11» (V11291) là trước ngày này; câu RL-107 «KW hiện gần như không có tác dụng» đúng tới 05/12 — nay
  đã đổi trạng thái. Q7 cần đo lại (phát lại lượt MN 06/12 với KW tắt) trước khi anh quyết.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* — QD-097 (6): FU-521 báo riêng từng miền | XÁC_NHẬN (căn cứ) |

Không có lời owner mới sau 01:05:58.

## 3. Đào bới / phát hiện

- Bản kiểm FU-521 gốc chỉ kiểm MN (kiểm ngược K6c.1) ⇒ dựng bản theo miền bằng thay chữ có kiểm (`dung_fu521_mien.py` — mỗi mốc khớp đúng 1 lần).
- Phép FU-233 bản đầu báo «CẦN TRA» vì bắt cả khoá lịch `weight_optimizer_day='sun'` / `weight_optimizer_time='03:00'` (không phải công tắc) — sửa điều kiện chỉ xét
  `weight_optimizer_enabled`; số liệu không đổi.
- KW MN: hệ số tuần (MIN(last_updated) — lỗi đã ghi V11281) cùng «độ chính xác AI 7 ngày 28,6%» cho lịch trọng số mới ⇒ lớp đang «ngủ» tự bật mà không ai đổi mã.

## 4. Hướng xử lý và vì sao chọn

- FU-233 đủ điều kiện đóng (đã đăng ký: Chủ nhật 06/12 03:00 không chạy).
- FU-521 giữ mở tới khi MT · MB đạt (QD-097 (6) — báo riêng từng miền; phép MN không thay chứng minh MT/MB).
- Q7: không quyết trên số cũ — đo lại tác động KW MN 06/12 (phát lại trên bản chép, như V11291) rồi trình anh.

## 5. Đã làm gì

- Chạy `kiem_song_fu521.py 2026-12-06` (MN) · `kiem_0705.py` (FU-233 · KW MN) · dựng + đối chứng `kiem_song_fu521_mien.py`; hẹn giờ 17:45 kiểm MT · MB.
- Dòng cập nhật Q7 trong bản đồ (riêng + công khai); khối FU-233 (đóng) · FU-521 · FU-524.

## 6. Cổng kiểm

`KQ_SONG_FU521=DAT` (MN) · `FU233_SONG=DAT` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Điều kiện FU-233 bản đầu quá rộng (bắt cả khoá lịch) — đã sửa trước khi kết luận.

## 8. Gỡ về

Chỉ tài liệu + phép kiểm chỉ đọc ⇒ `git revert`.

## 9. Theo dõi tiếp

- FU-521 · UI1012-1 — MT · MB tối nay ~17:45 (hẹn giờ máy) ⇒ đóng khi cả ba miền đạt.
- FU-524 · QD1312-4 — đo lại Q7 với KW MN đã tự bật (phát lại lượt MN 06/12); bảng quyết định Q1–Q7 chờ anh.
- FU-526 · /choi v2 — chờ anh duyệt ảnh. FU-529 · Q10 · Q11 — chờ anh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | QD-097 (6) «FU-521 báo riêng từng miền» | sổ quyết định |
| `CODE_DID` | FU-521 MN đạt 4/4 phép · FU-233 không chạy · KW MN bật (×0,75 / ×1,35) | `kiem_song_fu521_0705.txt` · `kiem_0705_out.txt` · nhật ký 05:15 |
| `DOC_SAID` | RL-107 «KW hiện gần như không có tác dụng» (đúng tới 05/12) · V11291 Q7 «0/11» | REPORT_V11290 · V11291 |

**Lệch:** `DOC_SAID` (KW không tác dụng) ≠ `CODE_DID` từ 06/12 (KW MN bật) — do trạng thái đổi, không phải đo sai ⇒ dòng cập nhật Q7 + đo lại.

TanPhatAI cần làm: đóng FU-233 (CLOSED_PASS); ghi FU-521 MN RUNTIME_PROVEN, MT/MB chờ tối nay; ghi KW MN tự bật từ 06/12 (Q7 phải đo lại); không có mã đi trước tài liệu.
