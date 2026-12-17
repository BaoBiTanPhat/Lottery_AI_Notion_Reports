> **ĐÍNH CHÍNH H0116-HERMES (17/12/2026 14:45):** theo owner, đã tắt job Telegram, xoá 6 tin backup khỏi chat, khôi phục nhắc 25 ngày (10/01/2027) và trở lại backup LOCAL VPS. Báo cáo này chỉ là lịch sử.

# H0115-HERMES — BACKUP NGOÀI VPS THỰC TẾ (TELEGRAM OWNER) + TỰ ĐỘNG HOÁ HẰNG TUẦN

**Ngày:** 17/12/2026 14:32–14:45 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0115-HERMES
**Vấn đề:** trước đó chỉ có backup local 03:20 + job nhắc 10/01/2027, chưa có bản ngoài VPS.

## 1. Đã làm ngay — đẩy bản sao ngoài VPS lên chat Telegram của owner
Bot Telegram riêng của Hermes gửi trực tiếp vào chat owner `5005499003` (kênh đã dùng cho chat/cảnh báo), kiểm API trả `ok: true`:

| Thông điệp | Tệp | Dung lượng | SHA256 |
|---|---|---|---|
| 197 | `hermes_platform_20261217_142620.sqlite.gz` | 1.730.396 B | `73b75417ae8c1d728c2aa0559d93d63be57e2af0fa7348e0c7fa2697204334f8` |
| 198 | `hermes_state_20261217_142620.tar.gz` (7,0 MB, restore 8/8 True) | 7.272.824 B | `90a6803713f7a9c773f626536ca5d1cfc147e17c84edc6cbc30aa982522ed6a1` |
| 199 | `prediction_trace_20261217_0320.jsonl.gz` | 5.460.925 B | `f8787267292ef965dda53ea02f3828350a83f1c8dcb60d098ce0a0628db85eec` |
| 200 | `lottery_ai_20261217_0320.db.gz.part_00` | 36.700.160 B | phần 1/3; gốc sha256 `2b337a4f2851f1537b6f80cca84de1874de7b0ccdb84fbde681f7bd46a49f340` |
| 201 | `...part_01` | 36.700.160 B | phần 2/3 |
| 202 | `...part_02` | 34.881.924 B | phần 3/3; ghép theo thứ tự part_00+part_01+part_02 rồi giải nén |

- Manifest lưu local: `/root/Lottery_AI_Test/backups_db/sao_luu_ngoai_VPS_telegram.jsonl`
- Bản `hermes_state` **không gồm `.env`/credentials** (đã kiểm tra danh sách tệp/không có khoá thật; chỉ có chuỗi mẫu trong tài liệu).
- Đây là bản sao **ngoài VPS thực tế** (Telegram cloud, chat riêng owner); owner có thể tải về máy và xoá tin nếu muốn.

## 2. Tự động hoá hằng tuần (thay job nhắc cũ)
- **Job mới:** `e2c0730ffffb` — **“Hermes backup ngoài VPS Telegram CN 04:15”** (Chủ nhật 04:15 hằng tuần); script `hermes_backup_offsite_telegram.py` gửi lại 4 nhóm bản mới nhất (state, Hermes Platform DB, trace, copy DB chia phần 35 MB) + ghi manifest.
- **Đã pause job nhắc cũ** `fe37223405ca` (“Nhắc backup ngoài VPS 25 ngày”, 10/01/2027) — không còn chỉ nhắc.
- Backup local vẫn chạy: copy webapp 03:20 (`_v11223_sao_luu_dem.py`, GIU=3), Hermes Platform DB 03:25 (`fc69901b010e`), state Hermes CN 03:35 (`62f3a1ac976f`).

## 3. Ghi chú & đề xuất tiếp
- Telegram là kho ngoài **tạm thời, miễn phí, đã hoạt động ngay**; phù hợp state/DB nhỏ và DB bản sao chia phần.
- Nếu owner muốn kho chuẩn lâu dài (R2/B2/S3/Drive): cấp bucket/key (không dán chat) → em chuyển script sang rclone + mã hoá, giữ Telegram làm bản phụ.
- Cần **thử restore từ bản ngoài** định kỳ (ví dụ tháng/lần): tải 1 bản từ Telegram, ghép part (nếu DB lớn), giải nén, `PRAGMA integrity_check`, so sha256 — em sẽ làm khi owner yêu cầu/đến kỳ.

## 4. Nguồn kiểm
- API Telegram `sendDocument` trả `ok: true`, message_id 197–202.
- `/root/Lottery_AI_Test/backups_db/sao_luu_ngoai_VPS_telegram.jsonl` (6 dòng).
- Cron jobs: `e2c0730ffffb` enabled, next `2026-12-20T04:15:00+07:00`; `fe37223405ca` paused.
