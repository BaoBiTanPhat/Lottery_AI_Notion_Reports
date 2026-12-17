# H0116-HERMES — HOÀN NGUYÊN: TẮT BACKUP TELEGRAM, TRỞ LẠI BACKUP LOCAL VPS, KHÔI PHỤC NHẮC 25 NGÀY

**Ngày:** 17/12/2026 14:45 · **Người viết:** Hermes · **Mã:** H0116-HERMES
**Lý do:** owner phản hồi «tào lao nha bữa đặt lịch backup là sau 25 ngày rồi mà giờ chạy trên hạ tầng vps local đi em» — bữa đặt lịch backup ngoài VPS là sau 25 ngày (10/01/2027); không tự ý đẩy Telegram bây giờ.

## 1. Đã hoàn nguyên
| Việc | Trạng thái sau |
|---|---|
| Job offsite Telegram CN 04:15 `e2c0730ffffb` | **paused** (không tự gửi nữa) |
| Tin Telegram đã gửi msg 197–202 | **đã xoá** qua API (`deleteMessage ok` 6/6) |
| Job nhắc cũ `fe37223405ca` | **resumed** — kế tiếp **10/01/2027 09:00** (đúng lịch 25 ngày) |
| Backup local VPS | vẫn chạy: copy 03:20 (GIU=3); Hermes Platform DB 03:25 (`fc69901b010e`); state Hermes CN 03:35 (`62f3a1ac976f`) |
| Manifest Telegram local | `backups_db/sao_luu_ngoai_VPS_telegram.jsonl` giữ làm lịch sử (đã ghi 6 tệp đã xoá) |

## 2. Chính sách từ nay
- **Backup hiện tại: LOCAL trên VPS** (3 lớp như trên); **không** đẩy ra ngoài cho tới khi owner chọn nơi/đến lịch 25 ngày.
- Khi đến lịch: owner chọn nơi cất ngoài VPS (Drive/kho khác); không đưa sessions lên Notion; không đưa khoá vào backup.
- H0115 bị **đính chính bởi H0116**: không còn job Telegram hằng tuần.

## 3. Nguồn kiểm
- `hermes cron pause e2c0730ffffb` → Paused; `hermes cron resume fe37223405ca` → next 2027-01-10T09:00+07:00.
- API Telegram `deleteMessage` msg 197–202 → `ok: true` 6/6.
- Cron active list: còn 7 job (không còn job Telegram offsite).
