# V11250 — FU-482 đợt E: rút lại tại chỗ gốc RL-089 — DEHERD «+7.9pp trên 267 ngày» là hồi cứu (02/12/2026)

> Phiên: 02/12/2026 ~15:20 → ~15:35 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu; không chạm mã / máy chủ)

## 1. Tóm tắt

Tiêu đề V10872 «lane chống bầy đàn thắng official +7.9pp trên 267 ngày» là phép so hồi cứu trên dữ liệu dựng bù. Đo tiến 29/07 → 29/11 không khác ngẫu
nhiên — MN và MT dương nhưng chưa đủ (z +1,85 · +1,50, chọn trong 88 lane là nhiễu), MB dưới nền (z −0,81). De-herd chưa từng vào đường chính thức.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-089 | N13 | «LANE CHỐNG BẦY ĐÀN THẮNG OFFICIAL +7.9pp TRÊN 267 NGÀY · McNemar p ≈ 0.0035» (V10872, 29/07) | phép so HỒI CỨU trên dữ liệu dựng bù, chọn sau khi thấy dữ liệu; ĐO TIẾN 29/07 → 29/11: MN z +1,85 · MT z +1,50 · MB z −0,81 (dưới nền); tiền MN +24,1 · MT +26,7 · MB −36,0 tr ⇒ không khác ngẫu nhiên — `docs/tong_ket_20261129/lane_choi/lane_choi.md` hàng #11 Bảng A | chọn de-herd cho luồng thứ 5 «nghiệm thu 19/08» (V10882, song song, KHÔNG thay official) · chữ trang /nghiem-thu · lane bóng tới G4; không vào đường chính thức |

1. Hai nguồn số lệch nhau vì đo khác thứ: `out_pp04.txt` [7] là bảng TỰ CHẤM (phát lại) — MB z −1,06; lane_choi Bảng A là ĐO TIẾN — MB z −0,81. Bảng
   IV.b trộn hai nguồn; bản này chỉ dùng lane_choi (ghi ở `docs/phien_20261202/fu482/deherd_nguon_so.md`).
2. De-herd không vào đường chính thức (assert: `scheduler.py` · `combo_super.py` không nhắc; `main.py` chỉ route admin).
3. V10882 «OFFICIAL NEW» là luồng thứ 5 «nghiệm thu 19/08» chạy song song — không thay official (CHANGELOG § V10882).
4. Báo cáo công khai V10882 bị cổng `_v11088` chặn ở 5 dòng cũ — không gắn, gộp FU-511.

## 4. Hướng xử lý và vì sao chọn

Một nguồn số duy nhất (đo tiến) — trộn bảng tự chấm với bảng đo tiến là đúng lỗi RL-018 / PRJ-SELECTION-WINDOW. Không sửa chữ trang /nghiem-thu (mã
đang chạy, sửa là deploy) — để khung cài.

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU |
|---|---|---|
| `docs/SO_RUT_LAI.json` | 88 mục | 89 mục (RL-089) |
| kho riêng | — | 9 ghi chú / 5 tệp |
| kho công khai | — | 5 ghi chú / 5 tệp |
| FOLLOW_UP | FU-482 · FU-511 (3 tệp) | FU-482 đợt A → E · FU-511 (4 tệp) |

## 6. Cổng kiểm

- `_v11088 --tep` trước khi sửa: 5/6 tệp công khai sạch; V10882 chặn 5 dòng cũ ⇒ bỏ khỏi đợt.
- `_v11085` trên từng bản đã chèn: thoát 0; sau khi ghi `PRJ_RETRACTION=SACH` · `_v11088` `PRJ_WINDOW=SACH`.

## 7. Vướng vấp

1. Bảng IV.b trộn hai nguồn số — phải đọc tiêu đề mục [7] của `out_pp04.txt` mới thấy đó là bảng tự chấm.
2. V10882 bị cổng chặn dòng cũ ⇒ FU-511 (không nới cổng — bài học V11217).

## 8. Gỡ về

`git revert` commit V11250 ở kho riêng và kho công khai.

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): N13-V10753 (chưa có số đúng) · N15-B3 (câu «28 luật +13,0» không phải nguyên văn) · N15-B8 · N15-C6 (đã tự rào) · N3 · N5 · N9 · N16 (gộp RL-064) · NOT_READY N10 · câu RM-21 ở 6 tệp luật (owner ký — FU-481 câu 22).
- **FU-511** (owner, hạn 09/12): 4 tệp công khai cũ bị cổng chặn dòng cũ.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | lane_choi Bảng A đo tiến; de-herd không trong mã chính thức | `web/backend/_v11250_rut_lai.py` (assert) |
| `DOC_SAID` | V10872 «+7.9pp trên 267 ngày» · V10874 «stands» · V10879 bảng · PLAYBOOK mốc 19/08 | `CHANGELOG.md` · kho công khai |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — nay mỗi chỗ gốc (trừ V10882 ở FU-511) có ghi chú rút lại đủ bốn phần.

TanPhatAI cần làm: thêm RL-089 vào sổ rút lại của TanPhatAI (89 mục); theo dõi FU-482 phần còn lại (hạn 06/12) và FU-511 (owner, hạn 09/12).
