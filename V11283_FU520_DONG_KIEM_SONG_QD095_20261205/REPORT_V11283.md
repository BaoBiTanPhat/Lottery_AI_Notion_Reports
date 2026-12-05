# V11283 — FU-520 ĐÓNG: kiểm sống QD-095 (A) + (C1) ngày 05/12 hai lượt ĐẠT (05/12/2026)

> Phiên: 05/12/2026 07:05 (sáng) + tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **RUNTIME_PROVEN** (đọc journal · crontab · log · DB máy chủ, không đổi mã)

## 1. Tóm tắt

QD-095 cài 21:44 04/12: dừng 5 lịch job luật + bộ canh crontab `_v10648`, tắt luật tay trong combo (PHASE 3c). Kiểm sống trọn ngày 05/12 — sáng 07:05 và tối sau
20:30 — mọi mốc đều đúng: không job luật nào chạy, combo cả ba miền in «luật tay TẮT», `_v10648` không ghi log, các bảng luật đứng yên, không lỗi. Đóng FU-520.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 04/12 19:48:32 | *"Câu cần anh quyết (chưa có trả lời từ hôm qua): ==> đồng ý các khuyên nghị nha em"* | XÁC_NHẬN (QD-095) |
| 05/12 10:08:56 | *"đồng ý khuyến nghị làm tiếp đi em"* | XÁC_NHẬN (QD-096 — khoản 3 của QD-095 + Phase 20) |
| 05/12 12:24:38 | *"có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em."* | YÊU_CẦU (FU-523 — ảnh đề xuất gộp, không thuộc FU-520) |
| 05/12 14:32:04 | *"Xem dùm anh  bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em"* (+ bài phân tích dán kèm) | HỎI (V11281 — không thuộc FU-520) |

Lời owner trực tiếp trong phiên 05/12: ba — 10:08:56 (QD-096: duyệt ảnh FU-521 + FU-522 — phần giao diện của QD-095 — và cho Phase 20 dùng
chung cổng 14b; báo cáo ở bản cài QD-096 tối 05/12, SAU lượt kiểm sống này) · 12:24:38 (FU-523: ảnh đề xuất gộp 5 chỗ ngoài ảnh QD-096 + báo cáo
chi tiết công khai — V11280) · 14:32:04 (rà bài phân tích dán kèm — V11281, mở FU-524 · FU-525). Cả ba ghi ở `docs/SO_TUONG_TAC_OWNER.md`.
Không đổi điều kiện đóng FU-520.

## 3. Đào bới / phát hiện

1. Lượt sáng `docs/phien_20261205/fu520/kiem_song_fu520_0705.txt`: K1–K6 + Traceback đạt; mốc còn lại lúc đó: combo MT 16:38 · MB 17:30 · canh MB 17:00 · chấm luật 20:15 · xếp MB 20:30.
2. Lượt tối `docs/phien_20261205/fu520/kiem_song_fu520_2035.txt` — `DAT · đủ mốc`:

```
    ✓ K1 dịch vụ PID 2536965 (khởi động Fri 2026-12-04 21:44:26 +07) · lần khởi động từ mốc cài: 04/12 21:44:32: Added job 19 · DỪNG QD-095 3 · «Added job» job luật 0
    ✓ K2 lượt chạy job luật từ mốc cài: 0 · đối chứng dương 16:55–21:44 04/12 (mã cũ): 3 lượt ✓
    ✓ K3 combo từ mốc cài: 3 lượt — 05/12 05:15:41 MN @12-05 → 1 dòng TẮT · 05/12 16:40:57 MT @12-05 → 1 dòng TẮT · 05/12 17:33:01 MB @12-05 → 1 dòng TẮT · mốc ngày kiểm đã q
    ✓ K4 G4 crontab thật DAT (K5 QD-095 (A) bộ canh dừng — còn chạy (kể cả trong .sh): không còn dòng nào) · weekly_guard.log giờ sửa 04/12 07:00:01
    ✓ K5 _v10647 máy chủ: 14 phép · không OK không · mined_rules ['OK', 'đóng băng (QD-095 A · job luật dừng 04/12) — mới nhất 2026-11-30; không chấm tuổi']
    ✓ K6 bảng luật so mốc 21:59:23 04/12: 25 bảng · đổi 0
    ✓ Traceback từ mốc cài: 0
```

3. Lịch crontab `_v10648` là `0 7 * * *` (hằng ngày) ⇒ «07:00 không ghi log» là bằng chứng có nghĩa (đọc 05/12 07:05).

## 4. Hướng xử lý và vì sao chọn

Đóng đúng điều kiện ghi khi mở FU-520 (V11272), bằng phép kiểm sống đã thử chặn trước (`--thu-chan` 04/12 22:02: mã cũ trượt K1–K4).

## 5. Đã làm gì (CODE_DID)

`docs/phien_20261205/fu520/dong_fu520.py` — chạy phép kiểm sống (chỉ đọc), kết luận, ghi tài liệu. Không đổi mã.

## 6. Cổng kiểm

    KQ_SONG_FU520=DAT · đủ mốc
    KQ_DONG_FU520=CLOSED_PASS

## 7. Vướng vấp

Không áp dụng.

## 8. Gỡ về

Không áp dụng (chỉ đọc + tài liệu). Gỡ QD-095 xem REPORT V11272 mục 8.

## 9. Theo dõi tiếp

- **FU-521 · FU-522**: owner duyệt ảnh 10:08:56 (QD-096) — cài khung 21:40–23:20 tối nay, kiểm sống sáng 06/12.
- **FU-523**: ảnh đề xuất gộp 5 chỗ đã gửi owner — chờ duyệt (QD-086 C4).
- **FU-454 · FU-233** đọc thứ Hai 07/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 04/12 19:48:32 «đồng ý các khuyên nghị» (QD-095) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | 0 lượt job luật · combo PHASE 3c TẮT · `_v10648` im · bảng luật đứng yên (05/12) | `docs/phien_20261205/fu520/kiem_song_fu520_0705.txt` · `docs/phien_20261205/fu520/kiem_song_fu520_2035.txt` |
| `DOC_SAID` | điều kiện đóng FU-520 (V11272) | `docs/FOLLOW_UP_TRACKER.md` FU-520 |

**Lệch giữa các lớp:** không có.

TanPhatAI cần làm: đánh dấu FU-520 CLOSED_PASS; QD-095 khoản (A) + (C1) đã kiểm sống đạt — còn khoản 3 (giao diện, FU-521) cài tối 05/12 theo QD-096.
