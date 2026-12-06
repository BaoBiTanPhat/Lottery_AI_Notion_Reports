# V11295 — Q3 bản sửa thứ tự xác định đã thử trên hai hàm thật · Q2 điều kiện 1 đạt 90/90 · bảng Q1–Q7 giữ / sửa / cách ly (06/12/2026)

> Phiên: 06/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — thử trên bản chép (DB đồng bộ 13:49, không ghi DB thật, không mạng,
> không gọi AI); **không cài**. Không chấm trúng/trượt (QD-085 G1).

## 1. Tóm tắt

- **Q3 · FU-530 (ưu tiên 1 trong bài phân tích anh chuyển):** bản sửa đổi **đúng 2 dòng** `scheduler.py` — vùng giao smart-ensemble / smart-ml xếp theo
  **tổng hạng trong hai danh sách nguồn, hoà theo số** thay vì thứ tự tập Python. Thử trên **đúng hai hàm thật** (`_run_smart_ensemble_inner` ·
  `_run_smart_ml_ensemble_inner`), đầu vào = danh sách gốc đã lưu của từng ngày, 5 khoá băm × 90 miền-ngày (06/11–05/12), mỗi khoá một tiến trình:
  mã đang chạy: phiếu đổi theo khoá băm **99/180** lượt (BT đổi 98 · tập 2 số đổi 65) · bản sửa: **0/180**. Số «bản sửa khác phiếu đã lưu 117/180» KHÔNG phải tác động của bản sửa: phép thử tính phần xen kẽ theo WR 14 ngày và chọn model theo BT 30 ngày ở GIỜ CHẠY phép thử, nên ngày cũ lệch cả khi vùng giao rỗng (mã đang chạy cũng chỉ tái tạo được 101/180 phiếu đã lưu dưới một khoá nào đó); tác động thật của khoá K1 là số V11291 đo với WR từng lượt dựng lại từ nhật ký.
- Tác động lên FINAL của đúng khoá này đã đo ở V11291: so FINAL đã công bố **BT 15/90 · lô 2 19/90 · ≥ 1 thẻ 31/90**; mã hiện tại tự nó đã làm FINAL đổi theo
  lần khởi động lại ở ≥ 1 thẻ 51/90 (BT 27/90). **Phiếu cài 6 mục soạn sẵn** (`evidence/phieu_cai.md`) — chỉ cài khi anh duyệt bằng mã QD, sau 18:45.
- **Q2 · điều kiện 1 (giờ MT về hệ thống) — ĐẠT 90/90 ngày (07/09–05/12):** lượt ML MB `rerun_post_mt` luôn chạy **sau** khi kết quả MT ghi xong (trung bình
  20 giây, tối đa 42 giây) và xong trước hạn 17:58; MT ghi xong muộn nhất 17:35. Ba điều kiện còn lại cần lượt học lại trên bản chép.
- **Bảng Q1–Q7 giữ / sửa / cách ly** (`evidence/BANG_Q1_Q7.md`) theo đúng chuẩn đo bài phân tích: phương án · đổi gì · FINAL đã đo · đường ngoài combo ·
  giới hạn mẫu · gỡ về · ai quyết. Không mặc định gỡ; chỗ chưa đo ghi «chưa đo».

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~13:35 | *"Có vẻ gián đoạn do hết quota em xem tiếp phân tích bên dưới và tiến hành xử lý tiếp dùm anh nhé"* — kèm bài TanPhatAI (chỉ thị 2: ưu tiên Q3; chỉ thị 4: bảng Q1–Q7 giữ / sửa / cách ly; ý Q2: 4 điều kiện) | YÊU_CẦU (đã ghi sổ ở V11294) |
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* — QD-097 khoản 4 (đo tác động thật, không mặc định gỡ, không mở thử nghiệm) | XÁC_NHẬN (căn cứ) |

## 3. Đào bới / phát hiện

- Hai chỗ gốc (`scheduler.py:2978` · `:3311`) đúng như bản đồ 1.26: `overlap = list(set & set)`; phần xen kẽ phía sau giữ thứ tự danh sách nên chỉ hai dòng này
  phụ thuộc khoá băm.
- smart-ensemble chọn 2 model theo tỉ lệ BT 30 ngày tính theo **giờ chạy** ⇒ phép thử ép đúng cặp model của từng ngày (`models_used` đã lưu); phần xen kẽ
  theo WR 14 ngày cũng tính theo giờ chạy ⇒ số thứ 2 của ngày cũ có thể khác phiếu đã lưu (không ảnh hưởng phép so giữa các khoá).
- Lượt thử đầu (14:11) dừng 180/180 vì một mô-đun trong đường smart-* đòi `SESSION_SECRET` ≥ 32 ký tự; bộ điều phối đã cố ý bỏ mọi biến chứa SECRET ⇒ đặt
  chuỗi GIẢ trong bản chép rồi chạy lại.
- Q2: lượt `rerun_post_mt` kích hoạt theo sự kiện «MT đã ghi» (cách 5–42 giây), không theo giờ cố định.

## 4. Hướng xử lý và vì sao chọn

- Thử bằng **hàm thật** thay vì chép lại logic (bài phân tích: «tái lập rủi ro thứ tự/hash seed») — chỉ thay bước suy luận ML bằng danh sách đã lưu (đầu vào
  giống lượt thật) và chặn ghi.
- Không cài: đổi số official cần mã QD; phiếu cài soạn sẵn để cài được ngay khung sau 18:45 khi anh duyệt.
- Bảng Q1–Q7 chỉ dùng số đã đo và đã công bố; không thêm số mới chưa kiểm.

## 5. Đã làm gì

- `docs/phien_20261206/q3/dung_ban_sua.py` ⇒ `staging/scheduler.py` + `staging/scheduler.diff` (2 dòng) · `q3_driver.py` + `thu_xac_dinh.py` ⇒ `thu_xac_dinh_out.*`
  · `phieu_cai.md`.
- `docs/phien_20261206/q2/gio_mt_ve.py` ⇒ `gio_mt_ve_out.txt`.
- `docs/phien_20261206/q1q7/BANG_Q1_Q7.md`. Bản đồ: dòng cập nhật (riêng + công khai). Sổ theo dõi: FU-530.

## 6. Cổng kiểm

`Q3_XAC_DINH=DAT` · `DUNG_BAN_SUA=DAT` · `GIO_MT_VE=DAT` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông
điệp commit.

## 7. Vướng vấp

- Lượt thử Q3 đầu không chạy được (thiếu biến phiên trong môi trường con) — sửa bộ điều phối, chạy lại.

## 8. Gỡ về

Tài liệu + phép đo trên bản chép ⇒ `git revert`. Bản sửa chưa cài.

## 9. Theo dõi tiếp

- FU-530 · SC1312-7 — **Q3**: chờ anh duyệt bản sửa (mã QD) ⇒ cài sau 18:45 theo phiếu cài 6 mục.
- Q2 — học lại 3 model MB trên bản chép (MT ≤ D) ⇒ suy luận lại + kiểm 3 điều kiện còn lại.
- FU-521 · MT · MB — kiểm sống ~17:45 hôm nay. FU-524 · Q7 — đo tiếp mỗi sáng tới 10/12.
- Chờ anh: bảng Q1–Q7 · Q12 (FU-531) · ảnh /choi v2 · Q10 · Q11.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | ~13:35 «… tiến hành xử lý tiếp dùm anh nhé» + bài phân tích (ưu tiên Q3; bảng Q1–Q7; điều kiện Q2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | `overlap = list(set & set)` ở `scheduler.py:2978 · 3311`; phép thử 5 khoá trên hai hàm thật; MT ghi trước lượt ML MB 90/90 | `thu_xac_dinh_out.txt` · `gio_mt_ve_out.txt` |
| `DOC_SAID` | bản đồ 1.26 · 1.04; TAC_DONG_FINAL (V11291) Q3 15/90 · 51/90 | `BAN_DO_DAU_CUOI.md` · `TAC_DONG_FINAL.md` |

**Lệch:** không có lệch mới — phép thử xác nhận đúng cơ chế bản đồ 1.26 mô tả.

TanPhatAI cần làm: ghi FU-530 sẵn bản sửa 2 dòng + phép thử hai hàm thật (mã đang chạy: phiếu đổi theo khoá băm 99/180 lượt (BT đổi 98 · tập 2 số đổi 65) · bản sửa: 0/180) + phiếu cài — chờ owner duyệt mã QD, chưa cài; ghi Q2 điều kiện 1 đạt 90/90 (3 điều kiện còn lại chờ học lại trên bản chép); ghi bảng Q1–Q7 giữ / sửa / cách ly làm tài liệu quyết định; không có mã đi trước tài liệu.
