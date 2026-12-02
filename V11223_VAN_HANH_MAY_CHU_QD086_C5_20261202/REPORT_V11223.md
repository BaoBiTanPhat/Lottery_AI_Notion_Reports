# V11223 — Việc vận hành máy chủ theo QD-086 C5 (owner duyệt 01/12): một job đêm mới + một phép kiểm độ tươi mới trong bộ sức khoẻ — chi tiết chỉ ở kho riêng

> **Phiên bản:** V11223 (kho riêng `62bdcc8`) · **Ngày:** 02/12/2026 10:04 → ~10:30 ICT · **governance_seq:** 537 ·
> **Tầng (RM-12):** `DEPLOYED` (không khởi động lại dịch vụ) — `RUNTIME_PROVEN` chờ lượt chạy đêm đầu tiên rạng sáng 03/12.
> **Ghi chú kho công khai:** theo luật kho công khai (không ghi hiện trạng vận hành / an toàn máy chủ), bài này chỉ ghi khung; số liệu và cách làm ở kho riêng.

## 1. Tóm tắt

- Owner hỏi 02/12 10:04:05 về các thiếu sót / việc dang dở và có xong hết trong ngày không. Agent kiểm kê đủ **39 mục đang mở** (từ FU-462): 11 chờ lượt
  chạy thật · 5 cần owner quyết · 2 theo lịch · 21 agent tự làm — làm trong ngày phần làm được, phần còn lại có lịch rõ.
- Việc đầu tiên đã xong: một **job vận hành ban đêm** theo QD-086 C5 (owner chọn phương án «c») + một **phép kiểm độ tươi** mới trong bộ sức khoẻ hằng giờ
  (13 → 14 phép, tất cả OK) + phép máy mới trong sổ quyết định cho C5. Chạy thử thật đạt; các phép chặn ngược đều trượt đúng.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU | đang làm theo kế hoạch trong ngày |

Quyết định đang thi hành: QD-086 C5 (owner 01/12 10:02, nguyên văn ở kho riêng).

## 3. Đào bới / phát hiện

1. Kiểm kê 39 mục mở từ FU-462 theo nhãn trạng thái của sổ theo dõi (bản mới nhất mỗi mục), phân nhóm: chờ kiểm lượt thật · cần owner · theo lịch · agent tự làm.
2. Đo trên máy chủ trước khi làm (chỉ đọc): chế độ ghi của DB, chỗ trống ổ đĩa, lịch cron trong đêm — chọn giờ chạy không trùng job nào.
3. Lần chạy thật đầu tiên lộ một lỗi nhỏ của chính job (để lại tệp phụ rỗng) — sửa ngay, lần chạy thứ hai sạch.

## 4. Hướng xử lý và vì sao chọn

Đúng phương án owner đã chọn ở QD-086 C5; không thêm gì ngoài phạm vi đó. Phép độ tươi đặt vào bộ sức khoẻ hằng giờ có sẵn để hiện lên băng-rôn
/monitoring khi job lỡ một đêm — theo đúng khuôn «gác theo crontab thật» các phép khác đang dùng.

## 5. Đã làm gì (CODE_DID)

| phần | TRƯỚC | SAU | KIỂM |
|---|---|---|---|
| job đêm mới (máy chủ) | không có | chạy mỗi đêm, có kiểm toàn vẹn + sổ append-only | 2 lượt chạy tay ĐẠT · phép chặn ngược trượt đúng |
| crontab máy chủ | — | thêm đúng 2 dòng (chú thích + job) | so với bản chụp trước: đúng 2 dòng |
| bộ sức khoẻ `_v10647` | 13 phép | 14 phép | thử 7 ca hai chiều 7/7 · chạy thật 14/14 OK |
| sổ quyết định | QD-086 C5 chưa có phép máy | thêm phép máy kiểm job còn lịch | thử hai chiều · bộ kiểm sổ: không mục nào trôi |

## 6. Cổng kiểm

Phép thử 7 ca của phép độ tươi · thử hai chiều phép máy sổ quyết định · bộ kiểm sổ quyết định · cổng bốn mặt version · cổng commit kho riêng · cổng báo cáo.

## 7. Vướng vấp

1. Lần chạy thật đầu để lại hai tệp phụ rỗng — đã sửa job và dọn; lần chạy sau sạch.

## 8. Gỡ về

Bỏ hai dòng crontab (cài lại bản chụp) và trả bộ sức khoẻ về bản trước — không cần khởi động lại dịch vụ. Chi tiết lệnh ở kho riêng.

## 9. Theo dõi tiếp

- Lượt chạy đêm đầu tiên rạng sáng 03/12 + phép độ tươi lượt kế tiếp — đạt thì đóng mục theo dõi ở kho riêng.
- Kế hoạch trong ngày 02/12 (theo câu hỏi owner 10:04:05): gói sửa `main.py` + giao diện (FU-495 · FU-502 · FU-500 · FU-496) chạy khô ban ngày, cài 19:30
  sau khi kiểm sống Câu D (miền Trung 16:42 · miền Bắc 17:42) xong; FU-503 bộ kiểm xanh giả; FU-488 · FU-479; soát đóng có bằng chứng FU-467 · 470 · 472 · 474.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (nguyên văn mục 2) · QD-086 C5 (01/12 10:02) | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` (kho riêng) |
| `CODE_DID` | job đêm + 2 dòng crontab + phép độ tươi (14 phép) + phép máy C5 | kho riêng `62bdcc8` |
| `DOC_SAID` | CHANGELOG · SSOT · FOLLOW_UP V11223 | kho riêng |

**Lệch giữa các lớp:** không có — QD-086 C5 (owner chọn) và mã đã cài khớp; trước bản này C5 chưa có phép máy nào trong sổ quyết định (nay đã có).

TanPhatAI cần làm: đồng bộ V11223 (QD-086 C5 đã thi hành — chi tiết ở kho riêng) và theo dõi lượt chạy đêm đầu tiên rạng sáng 03/12.
