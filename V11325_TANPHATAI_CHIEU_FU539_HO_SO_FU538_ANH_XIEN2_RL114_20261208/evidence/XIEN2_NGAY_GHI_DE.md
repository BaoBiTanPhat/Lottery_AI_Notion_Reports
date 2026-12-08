# Xiên 2 ngày ghi đè bạch thủ MN — ví dụ trước / sau (chỉ đọc DB máy chủ · 2026-12-08 14:29 giờ VN)

> Ngày ghi đè = bạch thủ MN ≠ số đầu xiên 2 (xiên 2 = hạng 1 + hạng 2; đã kiểm 30/30 bundle 06/11 → 05/12, trước đó chưa kiểm) · từ 01/08.
> Phép dò xiên 2 (đủ hai số trong CÙNG một đài) khớp trạng thái đang lưu 129/129 bundle MN đã dò — dùng được để dò phương án.
> PRJ-SELECTION-WINDOW: bảng không đo hiệu quả của bạch thủ hay của xiên 2 — chỉ liệt kê ví dụ để anh chọn cách trình bày; số ngày rất nhỏ ⇒ CHƯA ĐƯỢC PHÉP KẾT LUẬN cách nào hơn (RM-04). Không phải thử nghiệm nâng trúng (QD-085 G1).

| ngày | bạch thủ (đã ghi đè) | hạng 1 → hạng 2 | xiên 2 HIỆN NAY | trạng thái | xiên 2 PHƯƠNG ÁN (bạch thủ + hạng 1) | trạng thái (dò lại) |
|---|---|---|---|---|---|---|
| 06/08 | 95 (WIN) | 60 → 95 | 60-95 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 07/08 | 13 (WIN) | 60 → 93 | 60-93 | LOSE | **13-60** | LOSE |
| 09/08 | 54 (LOSE) | 22 → 36 | 22-36 | LOSE | **54-22** | LOSE |
| 14/08 | 41 (WIN) | 14 → 41 | 14-41 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 16/08 | 71 (LOSE) | 32 → 80 | 32-80 | LOSE | **71-32** | LOSE |
| 17/08 | 89 (WIN) | 96 → 71 | 96-71 | LOSE | **89-96** | LOSE |
| 19/08 | 56 (LOSE) | 02 → 82 | 02-82 | LOSE | **56-02** | LOSE |
| 23/08 | 73 (LOSE) | 46 → 73 | 46-73 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 24/08 | 45 (LOSE) | 50 → 45 | 50-45 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 02/09 | 39 (WIN) | 92 → 39 | 92-39 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 06/09 | 73 (WIN) | 04 → 73 | 04-73 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 09/09 | 39 (LOSE) | 77 → 39 | 77-39 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 12/09 | 72 (WIN) | 99 → 56 | 99-56 | WIN | **72-99** | WIN |
| 10/10 | 70 (LOSE) | 10 → 70 | 10-70 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 17/10 | 69 (WIN) | 73 → 42 | 73-42 | LOSE | **69-73** | LOSE |
| 26/10 | 35 (LOSE) | 28 → 35 | 28-35 | LOSE | giống (bạch thủ là hạng 2) | LOSE |
| 07/11 | 52 (WIN) | 65 → 52 | 65-52 | WIN | giống (bạch thủ là hạng 2) | WIN |
| 11/11 | 04 (LOSE) | 92 → 90 | 92-90 | LOSE | **04-92** | LOSE |
| 14/11 | 19 (WIN) | 85 → 19 | 85-19 | LOSE | giống (bạch thủ là hạng 2) | LOSE |

- Ngày ghi đè từ 01/08: **19** · trong đó xiên 2 hiện nay ĐÃ chứa bạch thủ (bạch thủ là hạng 2): 11 · phương án ĐỔI cặp: **8** ngày · đổi cặp mà đổi trạng thái dò: 0 ngày.
- Từ 15/11 chưa có ngày ghi đè nào (0/21 tới 05/12 — bản đồ 4.20) ⇒ câu hỏi chỉ chạm các ngày hiếm.
- Tác động riêng nếu đổi: (1) số xiên 2 chính thức đổi ở đúng các ngày «đổi cặp» — cần mã QD + phiếu cài, cài sau 18:45; (2) thẻ hiển thị luôn có bạch thủ trong xiên 2 (nhất quán với lô 2 / lô 3 đã theo số mới); (3) phép đo FU-183 KHÔNG bị ảnh hưởng — nó chỉ đọc bạch thủ (`_v10918_override_watch.compute_view`), không đọc xiên 2 (RL-114); (4) không đổi số đã công bố của ngày cũ.

XIEN2_NGAY_GHI_DE=XONG · 19 ngày ghi đè · đổi cặp 8 · đổi trạng thái 0 · phép dò khớp 129/129
