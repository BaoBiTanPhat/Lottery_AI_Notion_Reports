# V11282 — FU-486 CLOSED_PASS: LSTM hết «đứng yên» sau Câu D-3 (đọc đúng mốc đăng ký 05/12)

> Phiên: 05/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **RUNTIME_PROVEN** (đọc dòng dự đoán thật trên DB máy chủ, không đổi mã)

## 1. Tóm tắt

Trước Câu D-3 (cài 02/12 09:31), LSTM gần như ra cùng một top-10 mỗi ngày (trùng 7/10 trở lên với hôm trước). Ngưỡng đăng ký trước sáng 03/12: ba ngày 03–05/12,
trung bình trùng ≤ 5/10 ở cả ba miền thì đóng. Đọc đúng mốc (sau dòng MB 17:31 ngày 05/12): MN 3.33 · MT 3.67 · MB 2.67 ⇒ ĐẠT — đóng FU-486.
Chỉ chấm cơ chế «đầu ra đổi theo đầu vào mới», không chấm chất lượng dự đoán (QD-085).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:59:44 | *"… LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* (gói Câu D — QD-089) | YÊU_CẦU |
| 05/12 10:08:56 | *"đồng ý khuyến nghị làm tiếp đi em"* | XÁC_NHẬN (QD-096 — không thuộc FU-486) |
| 05/12 12:24:38 | *"có làm đi em, báo cáo chi tiết đầu đủ lên github report luôn nha em."* | YÊU_CẦU (FU-523 — không thuộc FU-486) |
| 05/12 14:32:04 | *"Xem dùm anh  bài phân tích này có đáng giá giá trị và em cần phải xem lại kỹ hơn không nha em"* (+ bài phân tích dán kèm) | HỎI (V11281 — không thuộc FU-486) |

Lời owner trực tiếp trong phiên 05/12: ba — 10:08:56 (QD-096: duyệt ảnh FU-521 + FU-522, Phase 20 sau cổng 14b; báo cáo ở bản cài QD-096 tối 05/12) ·
12:24:38 (FU-523: ảnh đề xuất gộp 5 chỗ ngoài ảnh QD-096 + báo cáo chi tiết công khai — V11280) · 14:32:04 (rà bài phân tích dán kèm — V11281, mở
FU-524 · FU-525). Cả ba ghi ở `docs/SO_TUONG_TAC_OWNER.md`. Không lời nào nhắc FU-486.

## 3. Đào bới / phát hiện

| miền | 10 ngày TRƯỚC mốc (TB) | 03 · 04 · 05/12 | TB 3 ngày | ngưỡng ≤ 5 |
|---|---|---|---|---|
| MN | 7.2 | 03/12: 2 · 04/12: 3 · 05/12: 5 | **3.33** | ĐẠT |
| MT | 7.4 | 03/12: 1 · 04/12: 4 · 05/12: 6 | **3.67** | ĐẠT |
| MB | 5.8 | 03/12: 3 · 04/12: 2 · 05/12: 3 | **2.67** | ĐẠT |

1. Phép đo cũ chạy NGUYÊN VĂN (không sửa một dòng) — ngưỡng đặt 03/12 ~05:55 trước khi có số 04–05/12.
2. Dòng MB 05/12 dùng là dòng chốt `rerun_post_mt` 17:3x (dòng 05:00 tạm bị thay theo cơ chế có sẵn): 2026-12-05 17:31:37 rerun_post_mt  SAU  #1=42 p[0.5176–0.5506] val_loss=0.2650 t.
3. Đọc thử sớm 08:2x (dòng MB tạm 05:00) cho cùng kết luận — với MB 03 · 04/12 = 3 · 2, mọi giá trị 05/12 ≤ 10 đều giữ TB ≤ 5; vẫn đọc đúng mốc đã đăng ký.

## 4. Hướng xử lý và vì sao chọn

Đọc đúng mốc và đúng phép đã đăng ký trước — không đổi ngưỡng, không đổi phép (RM-03).

## 5. Đã làm gì (CODE_DID)

`docs/phien_20261205/fu486/dong_fu486.py` — chạy phép đo cũ qua stdin (chỉ đọc), lưu `docs/phien_20261205/fu486/do_lstm_phan_tan_1745_out.txt`, kết luận theo ngưỡng; FU-486 → `CLOSED_PASS`. Không đổi mã.

## 6. Cổng kiểm

      TB trùng top-10 — trước mốc (10 ngày): 5.8 · sau mốc: [('2026-12-02', 0), ('2026-12-03', 3), ('2026-12-04', 2), ('2026-12-05', 3)]
    KQ_DONG_FU486=CLOSED_PASS

## 7. Vướng vấp

Không áp dụng.

## 8. Gỡ về

Không áp dụng (chỉ đọc + tài liệu) — `git revert` commit tài liệu nếu cần.

## 9. Theo dõi tiếp

- **FU-520** lượt tối 20:35 hôm nay · **FU-521 · FU-522** owner duyệt ảnh 10:08:56 (QD-096) — cài 21:41 tối nay · **FU-523** ảnh đề xuất
  gộp 5 chỗ chờ owner duyệt · **FU-454 · FU-233** đọc thứ Hai 07/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | TB trùng top-10 03–05/12 MN 3.33 · MT 3.67 · MB 2.67 | `docs/phien_20261205/fu486/do_lstm_phan_tan_1745_out.txt` |
| `DOC_SAID` | ngưỡng đăng ký trước 03/12 ≤ 5/10 cả ba miền | `docs/phien_20261203/fu486/do_lstm_phan_tan.py` · FU-486 |

**Lệch giữa các lớp:** không có.

TanPhatAI cần làm: đánh dấu FU-486 CLOSED_PASS trong sổ theo dõi của TanPhatAI.
