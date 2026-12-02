# V11247 — FU-482 đợt D: rút lại tại chỗ gốc RL-086 · RL-087 · RL-088 (02/12/2026)

> Phiên: 02/12/2026 ~15:05 → ~15:15 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu; không chạm mã / máy chủ)

## 1. Tóm tắt

Ba phần đã đủ bằng chứng trong nhóm PARTIAL của bảng IV.b: **RL-086** sửa chữ «không mất gì đo được» thành «không phân biệt được» (khoảng tin cậy còn
tới +3,7 điểm); **RL-087** nhãn «MB_PERPOS V2 PASS» là chấm hồi cứu — đo tiến 178 ngày không khác ngẫu nhiên; **RL-088** luật V10636-MAIN «thứ Bảy
+12,11pp» dùng nền trung bình — nền từng ngày chỉ +2,7 điểm, z +1,06. Không quyết định nào bị đảo chiều.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-086 | N14 | «cắt một nửa LLM không mất gì đo được» (V11184) · «chất lượng không đổi» (DUC_KET 27/11) · «ngưng nạp thêm — không mất gì đo được» (G3) | chữ đúng «không phân biệt được»: phép gần nhất có khoảng tin cậy (LLM − ML, 817 ngày-miền) +0,86 ± 1,47 điểm, z +0,59 ⇒ khoảng 95% ≈ −2,0 … +3,7 — `docs/tong_ket_20261129/model/m11_phan_tich.py` | căn cứ G3b — kết luận giữ, chữ phải đúng |
| RL-087 | N13 | «MB_PERPOS V2 PASS: 60d top1=26.7% … 90d 24.4%» (V10694, 04/06) | chấm hồi cứu; đo tiến (dòng tạo trước giờ xổ) 178 ngày: 23,6% vs nền 23,7%, z −0,05; tiền −10,0 tr (ngẫu nhiên −4,8 ± 33,8 tr) — `docs/tong_ket_20261129/lane_choi/lane_choi.md` | lane chạy bóng tới G4 (cron dừng 02/12); không quyết định chơi tiền |
| RL-088 | N15 | «T7 Saturday broad signal (74.23% EITHER, +12.11pp, n=326, p<0.001)» (V10636-MAIN) | nền từng ngày (71,6%) thay nền trung bình (62,2%): +2,7 điểm, z +1,06 — `docs/tong_ket_20261129/quy_luat/q08_v10687_v10636main.py` | các sổ luật cũ; không quyết định chơi tiền |

1. Điều đúng kiểm tại nguồn (assert trong `web/backend/_v11247_rut_lai.py`): dòng «NHÓM toàn bộ» của `m11_out.txt`; hàng `MB_PERPOS_RULEDRIVEN_V2`
   của `lane_choi.md`; dòng «thu T7» của `q08_out.txt`.
2. MB_PERPOS: cron đã dừng ở G4 — đọc máy chủ (chỉ đọc) 02/12 ~15:08: dòng crontab bị chú thích «V11221 G4 DỪNG 02/12», 0 dòng chạy; ghi cuối 01/12 18:10.
3. «Không mất gì đo được» còn ở V11012:86 và FOLLOW_UP lịch sử — là phép cắt THEO TỐC ĐỘ (07/08), không thuộc N14; không gắn ở bản này.
4. Chưa làm (lý do ghi trong FU-482): N13-DEHERD — hai bảng số lệch nhau (MB z −1,06 ở pp04 · −0,81 ở lane_choi) và chữ trên trang /nghiem-thu là
   mã đang chạy; N15-B3 — câu «28 luật +13,0» không phải nguyên văn đã công bố; N13-V10753 · N15-B8 chưa có số đúng.

## 4. Hướng xử lý và vì sao chọn

Chỉ làm phần nào có điều đúng in sẵn trong tệp đã commit; phần còn thiếu phép đo hoặc chạm mã đang chạy thì để lại, ghi rõ lý do. Dấu hiệu chọn đúng
cụm chữ của tuyên bố (không dùng «không mất gì đo được» trần — sẽ bắt nhầm phép đo khác của V11012).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU |
|---|---|---|
| `docs/SO_RUT_LAI.json` | 85 mục | 88 mục (RL-086 · RL-087 · RL-088) |
| kho riêng | — | 7 ghi chú / 5 tệp |
| kho công khai | — | 3 ghi chú / 3 tệp |

## 6. Cổng kiểm

- `_v11088 --tep` trên 3 tệp công khai trước khi sửa: sạch.
- `_v11085` trên từng bản đã chèn: thoát 0; sau khi ghi `PRJ_RETRACTION=SACH` · `_v11088` `PRJ_WINDOW=SACH`.

## 7. Vướng vấp

Không áp dụng — lần chạy khô đầu có 5 chỗ ghi chú cách câu gốc quá 5 dòng; đổi sang chèn trên bảng / ngay dưới dòng trước khi ghi (chưa ghi gì sai).

## 8. Gỡ về

`git revert` commit V11247 ở kho riêng và kho công khai.

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): N13-DEHERD (hai bảng số lệch nhau: pp04 MB z −1,06 · lane_choi MB z −0,81 — phải chọn một nguồn; chữ trên trang /nghiem-thu là mã đang chạy) · N13-V10753 (chưa có số đúng) · N15-B3 (câu «28 luật +13,0» không phải nguyên văn đã công bố) · N15-B8 · N15-C6 (đã tự rào) · N3 · N5 · N9 · N16 (gộp RL-064) · NOT_READY N10 · câu RM-21 ở 6 tệp luật (owner ký — FU-481 câu 22).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | `m11` · `lane_choi` · `q08` in sẵn số đúng; cron MB_PERPOS đã dừng (máy chủ) | `web/backend/_v11247_rut_lai.py` (assert) |
| `DOC_SAID` | «không mất gì đo được» · «V2 PASS» · «T7 +12,11pp» | `CHANGELOG.md` · `docs/DECISION_LOG.md` · kho công khai |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` ở cả ba mục — nay mỗi chỗ gốc có ghi chú rút lại đủ bốn phần.

TanPhatAI cần làm: thêm RL-086 → RL-088 vào sổ rút lại của TanPhatAI (88 mục); theo dõi FU-482 phần còn lại (hạn 06/12).
