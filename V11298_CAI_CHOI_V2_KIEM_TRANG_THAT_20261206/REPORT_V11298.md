# V11298 — /choi v2 ĐÃ CÀI + đã kiểm trên trang thật · FU-521 đủ 3 miền · Q7 tối · lời anh 16:45 (06/12/2026)

> Phiên: 06/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): /choi v2 **DEPLOYED** (một tệp tĩnh, không khởi động lại) + **đã kiểm trên trang
> thật** (tệp ĐANG PHỤC VỤ + dữ liệu thật phát lại) — **CHƯA nghiệm thu** (nghiệm thu = anh mở /choi đăng nhập admin, phiếu cài mục 6) · FU-521
> **RUNTIME_PROVEN** 3/3 miền · Q7 **REPORT_PROVEN** (bản chép). Không chấm trúng/trượt để chọn gì (QD-085 G1).

## 1. Tóm tắt

- **Lời anh ~16:45** (ảnh /choi khoanh khối cược phụ MN — chữ trên ảnh «trạng thái trúng , trượt ở đây chưa có em»): đúng. Bản đang chạy lúc đó (sha `71814e72…`) chỉ hiện SỐ cược
  phụ, **không bao giờ** hiện trạng thái dò dù bộ dò đã ghi WIN/LOSE vào bundle. Đọc máy chủ (chỉ đọc) — bộ dò MN 06/12 ghi 16:38:38: bạch thủ 81 WIN · lô 2
  81-50 WIN · xiên 2 81-50 **LOSE** (hai số về hai đài khác nhau) · 3 càng 781 **LOSE** · xiên 3 N/A (MN không có); dò độc lập trên prizes_json 3 đài khớp.
  Em dựng v2 với dữ liệu thật 16:45 và gửi ảnh anh lúc đó.
- **/choi v2 — ĐÃ CÀI 06/12 18:46:45** (sau khi lượt đánh giá model 18:45 ghi xong): sha tệp phục vụ **`9788240ac71f83f6`** = bản đề xuất · khách chưa đăng
  nhập: /choi **401** · bảng vốn **401** · lịch sử bundle **401** · 4 bảng khoá
  (số dòng · id lớn nhất) {'predictions': ['17883', '37985'], 'final_bundles': ['846', '1386'], 'lottery_results': ['16029', '16133'], 'model_daily_eval': ['17747', '26322']} — không đổi trong lúc cài. **[ĐÍNH CHÍNH PHẠM VI V11299: «số dòng · id lớn nhất» chỉ chứng minh KHÔNG THÊM/BỚT dòng, CHƯA so nội dung — TanPhatAI chỉ ra 06/12 tối. Bổ sung V11299: so NỘI DUNG từng dòng có trước giờ cài (ảnh chụp 06/12 18:40:21 ↔ máy chủ 06/12 ~22:30): predictions 17.883 · final_bundles 846 · lottery_results 16.029 · model_daily_eval 17.736 khoá — mất 0 · đổi 0 (`docs/phien_20261206/choi/kiem_noi_dung_4_bang.py`; thử chặn hai sửa giả ⇒ báo CAN_XEM)]** Không khởi động lại
  (route /choi đọc đĩa mỗi lần gọi). Gỡ về: `cai_choi.py --go-ve` (< 1 phút).
- **/choi v2 — ĐÃ KIỂM TRÊN TRANG THẬT 06/12/2026 18:47:36** (`choi/kiem_trang_that_choi.py --sau-cai`): T1 DAT · T2 DAT · T3 DAT · T4 DAT · T5 DAT · T6 DAT · thử chặn 5/5.
  Dấu trên tệp đang phục vụ với dữ liệu thật (khớp bộ dò độc lập + trạng thái bundle): MN (2026-12-06): 81✓ Xiên 2 81-50✗ Xiên 3 — 3 càng 781✗ · MT (2026-12-06): 64✗ 65✓×2 Xiên 2 64-65✗ Xiên 3 64-65-09✗ 3 càng 064✗ · MB (2026-12-06): 33✗ 09✗ Xiên 2 33-09✗ Xiên 3 33-09-37✗ 3 càng 633✗. Ảnh nguyên trang: anh_trang_that_choi_bang_the_20261206_1840.png · anh_trang_that_choi_dien_thoai_20261206_1840.png · anh_trang_that_choi_may_tinh_20261206_1840.png.
- **Nghiệm thu: CHỜ ANH** mở /choi trên điện thoại + máy tính.
- **FU-521 đủ 3 miền ⇒ ĐÓNG (CLOSED_PASS):** MT dòng lý giải combo 16:39:29 · MB 17:31:15 — trạng thái luật TẮT, sau mốc cài 21:41:55 05/12; ô «TẮT» trên
  trang Cài đặt đang phục vụ; nhật ký 3 lượt «PHASE 3c luật tay TẮT». MN đạt 07:05 (V11292).
- **Q7 tối** (`q7/q7_tom_tat_2026-12-06.txt`, khung p2 V11291 trên bản chép — n = 1 ngày ⇒ **chưa được phép kết luận**, RM-04): thêm 3 lượt vào c3 bổ sung · có hệ số PHASE 6: ['MN', 'MT', 'MB'] ·
  MN: tắt KW ⇒ combo ['49', '57'], FINAL không đổi · tắt PHASE 6 ⇒ combo ['49', '57'], FINAL không đổi · tắt nóng/lạnh ⇒ combo ['49', '81'], FINAL không đổi · MT: tắt KW ⇒ combo ['64', '79'], FINAL không đổi · tắt PHASE 6 ⇒ combo ['64', '79'], FINAL không đổi · tắt nóng/lạnh ⇒ combo ['09', '64'], FINAL ĐỔI lo2, xien2 — {"lo2": ["64", "09"], "xien2": ["64", "09"]} · MB: tắt KW ⇒ combo ['33', '09'], FINAL không đổi · tắt PHASE 6 ⇒ combo ['33', '09'], FINAL không đổi · tắt nóng/lạnh ⇒ combo ['33', '09'], FINAL không đổi.
- **Lỗi cũ em thấy thêm (FU-532):** bảng «Lịch sử /choi» hiện ✗ cho số của ngày CHƯA XỔ (vd MT 06/12 lúc 16:45 «64 ✗ · 65 ✗» trong khi cột kết quả
  «CHƯA XỔ») — có ở bản cũ (`choi.html` cũ dòng 951) lẫn v2 (dòng 1082); ngoài phạm vi ảnh đã duyệt ⇒ sửa cần ảnh duyệt riêng (QD-086 C4).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~16:45 | *"xem thêm chỗ này , hệ thống mới chạy cho MN D đó em"* + ảnh chụp /choi khoanh khối cược phụ MN, chữ trên ảnh: *"trạng thái trúng , trượt ở đây chưa có em"* | CHIA_SẺ · YÊU_CẦU |
| 06/12 ~15:55 | *"Xem và xử lý tiếp nha em."* + bài TanPhatAI (chỉ thị 1: /choi v2 trong phạm vi ảnh, đã cài ≠ đã nghiệm thu · chỉ thị 7: FU-521/Q7 chỉ báo đạt khi có kết quả thật) | căn cứ (V11297) |

## 3. Đào bới / phát hiện

| việc | kết quả |
|---|---|
| trạng thái dò MN 06/12 trên máy chủ (chỉ đọc) + dò độc lập 3 đài | BT 81 WIN · lô 2 WIN · xiên 2 LOSE · 3 càng LOSE · xiên 3 N/A — khớp |
| dựng v2 với dữ liệu thật 16:45 (`kiem_trang_that_choi.py --luu-anh`, chạy thử) | ĐẠT T1–T6 + thử chặn 5/5; ảnh gửi anh |
| lượt đánh giá model 18:45 (`kiem_mde_truoc_cai.py`) | KQ_MDE_1845=XONG (đủ 3 miền mang created_at 2026-12-06 18:45:00) |
| cài + kiểm sau cài | mục 1 |
| FU-521 MT/MB | ĐẠT (S1 lý giải TẮT · S2 tệp phục vụ · S3 DOM «TẮT» · S4 nhật ký) |
| ảnh kiểm sống MT/MB lần đầu (17:45) ghi tiêu đề «/api/reasoning MN» | tiêu đề viết cứng «MN» sót ở bản theo miền (dữ liệu trong ảnh đúng miền — MB 37% / 22% khớp lý giải MB); sửa, chạy lại 17:46 |
| bảng lịch sử /choi | FU-532 (mục 1) |
| Q7 tối | mục 1 |

## 4. Hướng xử lý và vì sao chọn

- Cài đúng phạm vi ảnh đã duyệt (chỉ `web/frontend/choi.html`), ngoài giờ cấm (QD-086 C7), sau lượt đánh giá 18:45 (tránh phép đếm 4 bảng báo lệch giả).
- Kiểm thứ ĐANG PHỤC VỤ (sha tệp trên máy chủ + dựng chính tệp đó với dữ liệu thật), không kiểm bản trong kho (PRJ_INSTALL_REPO_CHECK_ONLY).
- Lỗi bảng lịch sử: không sửa khi chưa có ảnh duyệt — mở FU-532.

## 5. Đã làm gì

`choi/cai_choi.py --cai` (⇒ `choi/cai_choi_out.txt`; bộ cài nay in cả giá trị SAU cài) · `choi/kiem_trang_that_choi.py --sau-cai` (⇒ `kiem_trang_that_choi_out.txt`
+ ảnh) · phiếu cài bổ sung (`choi/phieu_cai.md`: phép kiểm trang thật · đợi lượt 18:45 · mục gỡ về) · `kiem_song/kiem_song_fu521_mien.py` (sửa tiêu đề) MT · MB ·
`q7/trich_lw.py` + `q7/p2_q7.py` 2026-12-06 (đè bản sáng — bản sáng còn ở commit V11293).

## 6. Cổng kiểm

`CAI_CHOI=DAT` · `KIEM_TRANG_THAT_CHOI=DAT` (sau cài) · `KQ_SONG_FU521=DAT` MT · MB · `TRICH_LW=DAT` · `P2_Q7=DAT` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` ·
`_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Ảnh kiểm sống theo miền ghi tiêu đề «MN» cứng (mục 3) — sửa.
- 16:31 (lúc chuẩn bị V11297) em chạy nhầm `_v11088_cuu_ban_sao.py` (không phải cổng) — nó ghi đè 2 tệp danh mục bản sao cứu (`artifacts/v11087_ban_va/`); em
  trả về bản đã commit trước khi commit V11297 (không lọt vào commit).

## 8. Gỡ về

/choi: `python docs/phien_20261206/choi/cai_choi.py --go-ve` (chép bản cũ, so sha `71814e72…`, < 1 phút, không khởi động lại) · kho: `git revert`.

## 9. Theo dõi tiếp

- FU-526 · /choi v2 — `DEPLOYED_PENDING_OWNER_VERIFY`: chờ anh nghiệm thu; kiểm sống thêm sau lượt xổ 07/12 (⏳ → ✓/✗).
- FU-532 · UI1312-1 · bảng lịch sử /choi ✗ cho ngày chưa xổ — chờ ảnh duyệt.
- FU-528 · nhãn khuyến nghị đổi sau giờ xổ — kiểm riêng.
- FU-524 · Q7 — đo lại mỗi sáng 07–10/12.
- FU-530 · Q3 · FU-531 · Q12 bản 2 · Q2 (quyền học bản chép) · Q10 · Q11 · «P2-H1 Owner SSOT có G5» — chờ anh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | ~16:45 *"xem thêm chỗ này , hệ thống mới chạy cho MN D đó em"* + ảnh «trạng thái trúng , trượt ở đây chưa có em» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | bản cũ không có mã hiện trạng thái dò cược phụ; bộ dò ghi MN 06/12 16:38:38 (xiên 2 LOSE · 3 càng LOSE); tệp phục vụ nay sha `9788240ac71f83f6` | `final_bundles` id 1382 · `cai_choi_out.txt` · `kiem_trang_that_choi_out.txt` |
| `DOC_SAID` | phiếu cài mục 6: báo riêng đã cài / đã kiểm trên trang thật / nghiệm thu | `choi/phieu_cai.md` |

**Lệch:** không — trang cũ thiếu đúng thứ anh chỉ, đã có trong v2 (ảnh duyệt).

TanPhatAI cần làm: ghi /choi v2 ĐÃ CÀI 06/12 18:46:45 (sha phục vụ 9788240ac71f83f6) + đã kiểm trên trang thật (T1–T6, thử chặn 5/5) — CHƯA nghiệm thu, chờ anh mở trang; ghi FU-521 đóng (đủ 3 miền); ghi FU-532 (bảng lịch sử /choi ✗ ngày chưa xổ — chờ ảnh duyệt); ghi lời anh ~16:45 (cược phụ MN chưa có trạng thái — nay v2 hiện); không có mã đi trước tài liệu.
