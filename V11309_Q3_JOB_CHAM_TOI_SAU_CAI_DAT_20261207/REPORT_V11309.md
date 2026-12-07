# V11309 — Q3 (FU-530) sau cài: hai job chấm tối 20:00 · 20:20 ngày 07/12 chạy trọn trên tiến trình mới — kiểm sau cài mở rộng ĐẠT (07/12/2026)

> Phiên: 07/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **RUNTIME_PROVEN** cho phần «tiến trình mới chạy job tối sạch» (nhật ký dịch vụ + DB máy chủ, chỉ đọc).
> Q3 K1b vẫn **DEPLOYED — chưa chạy tự nhiên** (mã K1b chỉ chạy ở bước smart-* của lượt dự đoán; lượt đầu 08/12 05:00). Căn cứ: QD-099 (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh»).

## 1. Tóm tắt

- Sau khi cài Q3 lúc 19:07:23 (V11308), em kiểm lúc 20:26:18 (chỉ đọc) xem tiến trình mới có chạy trọn **hai job chấm đầu tiên** sau khởi động lại không:
  - tiến trình: PID 2962472, active — **không khởi động lại thêm lần nào** từ lúc cài;
  - nhật ký dịch vụ từ 19:07:23 (157 dòng): **0 Traceback · 0 job ném ngoại lệ · 0 job bị lỡ**;
  - «📊 Auto Daily Eval (20:00)» và «📈 Per-Model Eval (20:20)» đều «executed successfully»;
  - `model_daily_eval` ngày 07/12 được ghi lại đủ 3 miền lúc 20:20:00 (MN · MT · MB, mỗi miền 11 dòng — đúng nhịp như 06/12);
  - nhịp watchdog 15 phút báo «mọi milestone đúng nhịp» ở mọi lượt từ 19:09.
- Phép này **không** chứng minh K1b đúng (mã K1b không chạy ở hai job này). Nó đóng điểm dừng của phiếu cài (Traceback · PID · job không chạy) cho khoảng sau cài.
- **Đã cài ≠ đã chạy tự nhiên:** lượt đầu dùng mã K1b là MN · MT 05:00 ngày 08/12, MB ở lượt rerun_post_mt chiều 08/12 — kiểm riêng từng miền.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị liên quan (nguyên văn, trích):

- «Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.»

Không có lời mới của owner trong phiên tối.

## 3. Đào bới / phát hiện

- `docs/phien_20261206/q3/kiem_job_cham_sau_cai.py 2026-12-07 2962472` (mới, chỉ đọc): đọc PID dịch vụ · đếm Traceback / «raised an exception» / «was missed» trong nhật ký
  dịch vụ từ mốc cài · trích dòng của hai job chấm · đọc `model_daily_eval` 06/12 và 07/12 (DB máy chủ, `mode=ro`) · đọc `scheduler_logs` từ mốc cài (cột `log_time` naive
  **UTC** ⇒ đã cộng 7 khi in, theo §55).
- Kết quả đọc thẳng: «[MDE] Done: 33 model-region evals synced» = 3 miền × 11 dòng — cùng số dòng mỗi miền như 06/12 (trước cài). Dòng «Daily Eval: 1/3 wins»
  là thước riêng của job 20:00 (2 số `picks` mỗi miền, theo nhật ký) — ghi lại cho đủ, không dùng làm kết luận gì về K1b.
- Ngày 06/12 (trước cài) và 07/12 (sau cài) cùng dạng: 11 dòng/miền, `created_at` 20:20:00 ⇒ job 20:20 trên tiến trình mới ghi đúng như tiến trình cũ.

## 4. Hướng xử lý và vì sao chọn

- Chọn kiểm **ngay sau lượt 20:20** vì đây là hai job theo lịch đầu tiên của tiến trình mới (19:07 → 20:00 chỉ có watchdog); lỗi khởi động muộn (nạp lười, job hỏng
  sau khởi động lại) sẽ lộ ở đây trước lượt dự đoán sáng 08/12.
- Chỉ đọc — không gọi API dự đoán, không ghi DB, không khởi động lại.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| Q3 kiểm sau cài | nhật ký 3 phút sau khởi động lại (V11308) | + hai job chấm 20:00 · 20:20 trên tiến trình mới | V11309 | `q3/kiem_job_cham_sau_cai_2026-12-07_out.txt` KIEM_JOB_CHAM_SAU_CAI=DAT |
| `q3/kiem_job_cham_sau_cai.py` | — | công cụ chỉ đọc (gọi thẳng máy chủ ⇒ chỉ ở kho riêng) | V11309 | chạy 20:26:18 |
| FU-530 | DEPLOYED_PENDING_LIVE_VERIFY | DEPLOYED_PENDING_LIVE_VERIFY (thêm bằng chứng job tối) | V11309 | khối FU-530 |

## 6. Cổng kiểm

- Điểm dừng của phiếu cài Q3 (PRJ-INSTALL-CHECKLIST-001 mục 4) áp cho khoảng 19:07 → 20:26: Traceback 0 · PID không đổi (2962472) · hai job chấm chạy trọn ·
  `model_daily_eval` ghi đủ 3 miền ⇒ **không chạm điểm dừng nào**, không cần gỡ về.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Không áp dụng vì phép chỉ đọc chạy một lần, ra kết quả ngay; không có bước nào phải sửa.

## 8. Gỡ về

- Không áp dụng cho phiên này vì không đổi gì trên máy chủ. Gỡ Q3 (nếu sáng 08/12 chạm điểm dừng): `python docs/phien_20261206/q3/cai_fu530.py --go-ve`.

## 9. Theo dõi tiếp

- **FU-530 (Q3):** MN · MT sau lượt 05:00 ngày 08/12 (`kiem_tu_nhien_fu530.py 2026-12-08 MN MT` ~05:05, đã hẹn giờ nền), MB sau lượt rerun_post_mt (~17:35) — báo riêng
  từng miền. Q11 đợt 2 (mục 9 · 15 cùng `scheduler.py`) chỉ làm sau khi Q3 chạy tự nhiên đủ 3 miền.
- **FU-524 (Q7):** đo tiếp sáng 08–10/12; chờ owner quyết. **FU-536 (Q2):** 08/12. **FU-535 (Q11 đợt 1):** dựng + thử. **FU-531 (Q12):** sửa bảng bản 2 theo 14 điểm.
- **FU-534:** lượt cron phép 10 thứ Hai 14/12 08:10.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị «Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.» | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | tiến trình 2962472 chạy trọn job 20:00 · 20:20; 0 Traceback; `model_daily_eval` 07/12 ghi lại 20:20:00 đủ 3 miền | `evidence/kiem_job_cham_sau_cai_2026-12-07_cong_khai.txt` (bản đủ: kho riêng `q3/kiem_job_cham_sau_cai_2026-12-07_out.txt`) |
| `DOC_SAID` | FU-530 DEPLOYED_PENDING_LIVE_VERIFY (V11308) — khớp: phép này không đổi trạng thái, chỉ thêm bằng chứng sau cài | `docs/FOLLOW_UP_TRACKER.md` |

TanPhatAI cần làm: ghi FU-530 (Q3) — tiến trình mới sau cài chạy trọn hai job chấm tối 07/12 (0 Traceback, `model_daily_eval` đủ 3 miền 20:20); K1b VẪN CHƯA chạy tự nhiên,
chờ kiểm MN · MT sáng 08/12 và MB chiều 08/12; không có mã đi trước tài liệu.
