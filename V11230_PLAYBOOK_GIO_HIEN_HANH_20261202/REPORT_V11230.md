# V11230 — PLAYBOOK §1: bảng «Nhịp ngày HIỆN HÀNH» đọc từ máy (sau G4) — chỉ tài liệu (02/12/2026)

> Phiên: 02/12/2026 ~12:03 → ~12:10 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOC** — không đụng máy chủ

## 1. Tóm tắt

PLAYBOOK §1 là bảng giờ mà các phiên sau đọc trước khi kiểm tra hệ thống. Bảng hiện tại là truth ngày 15/07. Nó vẫn liệt kê các lane MN/MT/MB, máy đo bóng, tối ưu trọng số, cầu tuần và các khối 19:00–21:20 như đang chạy, trong khi G4 (02/12) đã dừng chúng.

Bản này chèn một bảng «Nhịp ngày HIỆN HÀNH» **đọc từ máy**, gồm 24 job scheduler và 20 dòng crontab. Bảng mới có cột nguồn cho từng dòng, kèm danh sách «không còn chạy». Bảng cũ giữ nguyên làm lịch sử, có thêm ghi chú trỏ lên bảng mới.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

## 3. Đào bới / phát hiện

1. **Scheduler sau G4 còn đúng 24 job.** Danh sách lấy từ bản đăng ký job của G4, và khớp 24 «Added job» ở lượt restart 12:01 hôm nay.
2. **Crontab còn 20 dòng đang chạy**, đọc 02/12 lúc khoảng 12:03, chỉ đọc.
3. **Xếp lại luật MN/MT 04:40 / 20:35 không còn chạy**, dù bảng cũ ghi «v10708». Cả scheduler lẫn crontab đều không có; chỉ còn MB (04:45 · 20:30). Em ghi vào danh sách «không còn chạy» và không suy ngày dừng.

## 4. Hướng xử lý và vì sao chọn

- **Chỉ CHÈN**, không xoá dòng lịch sử nào, vì người đọc cần biết lịch cũ để hiểu các báo cáo cũ.
- **Mỗi dòng có cột nguồn** (scheduler / crontab / luật), để phiên sau tự kiểm lại được thay vì tin bảng.

## 5. Đã làm gì (CODE_DID)

`web/backend/_v11230_playbook_gio.py`: chèn bảng hiện hành và một dòng ghi chú dưới tiêu đề bảng cũ, ghi an toàn (tạm → fsync → replace, từ chối nếu ngắn đi).

## 6. Cổng kiểm

- **Kiểm phần chèn:** bỏ đúng hai khối chèn thì tệp trở về y hệt bản cũ (máy kiểm).
- **Bộ kiểm đầu phiên** đọc PLAYBOOK vẫn như trước: mục [5] có 3 dòng ngày đã qua.

## 7. Vướng vấp

Không có.

## 8. Gỡ về

Chép bản trước-sửa `.pre_v11230` của PLAYBOOK về chỗ cũ.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| Phiên sau đổi giờ / job thì sửa bảng «HIỆN HÀNH», không sửa bảng lịch sử | mọi agent |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 24 job scheduler + 20 dòng crontab (đọc máy) | bản đăng ký job G4 · `crontab -l` |
| `DOC_SAID` | PLAYBOOK §1 trước và sau bản này | kho riêng |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID`. PLAYBOOK §1 tả lịch 15/07, máy chạy lịch sau G4. Bản này đóng chỗ lệch đó bằng bảng đọc từ máy.

TanPhatAI cần làm: đồng bộ V11230 (PLAYBOOK §1 có bảng giờ hiện hành) vào sổ của TanPhatAI; không có việc theo dõi mới.
