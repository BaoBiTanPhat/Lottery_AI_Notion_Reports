# V11251 — FU-482 đợt F: rút lại tại chỗ gốc RL-090 — «27 model AI, ~56 lượt gọi/ngày» (02/12/2026)

> Phiên: 02/12/2026 ~15:45 → ~15:58 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu)

## 1. Tóm tắt

Câu đúc kết «đội hình lớn: 27 model AI, ~56 lượt gọi/ngày (01/08–13/09)» sai hai chữ: 27 là model MỌI nhóm (trong đó 19 AI), và ~56/ngày là số DÒNG dự
đoán còn lưu — lượt gọi thật ≥ 60,4/ngày. Phép so «~56 vs ~12» của V11212 cùng thước dòng nên tỉ lệ vẫn đúng. QD-084 không đổi. Kèm: hai đề xuất
(N15-C6 · N16) ghi «không cần rút» vì câu gốc đã tự rào tại chỗ.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-090 | N3 | «đội hình lớn: 27 model AI, ~56 lượt gọi/ngày (01/08–13/09)» (đúc kết 27/11 · V11206) · «… — không phải rút lại» (V11212) | 27 = model MỌI nhóm: 19 AI (9 bỏ phiếu + 10 chỉ chạy bóng) + 4 ML gốc + 3 ML gộp + 1 lai; ~56/ngày là DÒNG dự đoán còn lưu, lượt gọi thật ≥ 60,4/ngày — `docs/phien_20261202/fu482/dem_model_01_08_13_09.py` · `bu/mts_05_luot_goi_ai.py` | QD-084 — không đổi |

1. Đếm lại từ bảng đã commit: 27 model = AI 19 (official 9 · chỉ chạy bóng 10) · ML gốc 4 · ML gộp 3 · lai 1 (`dem_model_01_08_13_09_out.txt`).
2. `mts_05_out.txt`: 01/08–13/09 dòng predictions 56,2/ngày · trace 59,3 · hợp 60,4 (44 ngày).
3. `soat/mtl_05_dem_model_cua_so.py` đọc bản chép thư mục tạm — không tái lập được từ kho; bản này viết lại phép đếm đọc bảng đã commit.
4. N15-C6 · N16 tự rào tại chỗ — không rút thêm.

## 4. Hướng xử lý và vì sao chọn

Rút đúng phần sai (chữ «lượt gọi», «27 model AI»), giữ phần đúng (tỉ lệ «~56 vs ~12» cùng thước) — không rút số vẫn đúng.

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU |
|---|---|---|
| `docs/SO_RUT_LAI.json` | 89 mục | 90 mục (RL-090) |
| kho riêng | — | 4 ghi chú / 2 tệp |
| kho công khai | — | 4 ghi chú / 3 tệp |

## 6. Cổng kiểm

`_v11088 --tep` trước khi sửa: 3 tệp sạch · `_v11085` trên từng bản đã chèn: thoát 0 · sau khi ghi `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH`.

## 7. Vướng vấp

Không áp dụng — không có vướng vấp trong bản này.

## 8. Gỡ về

`git revert` commit V11251 ở kho riêng và kho công khai.

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): N13-V10753 (chưa có số đúng dẫn được) · N15-B3 (câu «28 luật +13,0» không phải nguyên văn — các nhãn «STRONG (BH-pass) +13,02pp» từng luật ở V10667 cần đợt riêng) · N15-B8 (chưa có kết quả đúng 9 ô đã đăng ký) · N5 (bản JSON 30/05 chưa commit; câu «không tái lập» của IV.b phải sửa) · N9 (một phần số chưa có kết quả đã commit) · NOT_READY N10 · câu RM-21 ở 6 tệp luật (owner ký — FU-481 câu 22).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | bảng model đã commit: 27 = 19 AI + 4 + 3 + 1; dòng 56,2 · hợp 60,4/ngày | `evidence/dem_model_01_08_13_09_out.txt` |
| `DOC_SAID` | đúc kết 27/11 «27 model AI, ~56 lượt gọi/ngày»; V11212 «không phải rút lại» | `docs/DUC_KET_HE_DU_DOAN_20261127.md` · `CHANGELOG.md` |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` ở hai chữ — nay mỗi chỗ gốc có ghi chú rút lại.

TanPhatAI cần làm: thêm RL-090 vào sổ rút lại của TanPhatAI (90 mục); theo dõi FU-482 phần còn lại (hạn 06/12).
