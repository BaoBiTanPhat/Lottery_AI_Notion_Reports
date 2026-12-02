# V11234 — RÚT LẠI tại chỗ gốc RL-071 · RL-072 · RL-073: đếm theo nháy và theo số khoá sạch — không quyết định nào đảo chiều (02/12/2026)

> Phiên: 02/12/2026 ~12:55 → ~13:20 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DOCS** — chỉ tài liệu; phép đo chỉ đọc DB máy chủ

## 1. Tóm tắt

Ba họ số đã công bố được đo lại và rút lại đúng chỗ đã công bố (PRJ-RETRACTION-001), đủ bốn phần:

- **RL-071**: lớp ghi đè MN, cộng dồn 01/08 → 25/11 (căn cứ QD-081 6c): «+14,7tr» thật ra là **+4,9tr** theo nháy (7 cứu / 6 phá).
- **RL-072**: V10917 (01/08), đo tiến 60 ngày: lớp MN «+14,7tr» thật ra là **+24,5tr**; «tắt 5 lớp, giữ MN» lợi **+102,9tr** chứ không phải +73,5tr.
- **RL-073**: «/choi theo khuyến nghị» tháng 7: verdict ghi sau giờ xổ, nên số thay thế là số khoá sạch luôn đánh đủ (tuần 06–13/07 **+29,6tr**).

Không quyết định nào đảo chiều. Số tới 23/08 và 31/08 (V11108 · V11109 · V11190) vẫn đúng nên không rút.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"… CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. **Chuỗi cộng dồn theo từng ngày ghi đè (01/08 → 01/12):** hai cách đếm trùng nhau tới hết 31/08, rồi tách ở 26/10 (số phiếu về 2 nháy) và 14/11
   (số phiếu về 2 nháy ở một đài ⇒ hoà thành phá). Vì vậy «+14,7» đúng ở cửa sổ 23/08 và 31/08, sai ở cửa sổ 25/11.
2. **Mô phỏng V10916 chạy lại đúng mã, đúng cửa sổ:** cách cũ ra lại ĐÚNG mọi số V10917 đã công bố (3 kịch bản chính, 5 kịch bản phụ, McNemar,
   bootstrap, tháng, phép thử dấu từng lớp) ⇒ dữ liệu không đổi; riêng hàng V10767 không tái lập bằng cách tách lớp tuần tự — để nguyên.
3. **Số khoá /choi:** bảng khoá bắt đầu 04/07 ⇒ «30 ngày từ 14/06» của V10795 chỉ có 29 miền-ngày đo được sạch.
4. **Cổng rút lại:** chặn đúng bản gốc V10795; hai dấu hiệu nằm trong chữ đậm / cạnh chữ «không phải» được cổng coi là trích — giới hạn sẵn có.

## 4. Hướng xử lý và vì sao chọn

- Rút ĐÚNG CỬA SỔ: mỗi chỗ «+14,7» được xếp vào cửa sổ của nó trước khi rút — ba cửa sổ có ba kết luận khác nhau.
- Chỉ dùng số mới khi phép đo lại ra lại đúng số cũ bằng cách đếm cũ (cùng dữ liệu, cùng mã) — số nào không tái lập (hàng V10767) thì không rút.
- Chỉ CHÈN ghi chú, không sửa chữ cũ; bản máy đọc HISTORY không sửa.

## 5. Đã làm gì (CODE_DID)

| | đã công bố (đếm cũ / theo verdict) | đúng (theo nháy / số khoá sạch) | quyết định đã dựa vào |
|---|---|---|---|
| **RL-071** lớp ghi đè MN · 01/08 → 25/11 (QD-081 6c) | +14,7tr · 7 cứu / 5 phá / 7 hoà | **+4,9tr · 7 / 6 / 6** (p 1,0) | QD-081 6c GIỮ — luật vẫn ra GIỮ, không đảo |
| RL-071 · từ 01/09 · 30 ngày · từ 15/09 (cùng bảng / V11190) | 0,0tr · −9,8tr · «1 cứu · 3 phá» | −9,8tr · −14,7tr · 1 cứu · 4 phá | — |
| (không rút) tới 23/08 · tới 31/08 (V11108 · V11109 · V11190) | +14,7tr | +14,7tr — ĐÚNG | — |
| **RL-072** V10917 · 60 ngày 02/06–31/07 · lớp MN | +14,7tr (6/4, p 0,754) | **+24,5tr** (7/4, p 0,549) | OD-20260801-A — cùng chiều, mạnh hơn |
| RL-072 · kịch bản «tắt 5 lớp, giữ MN» | −23,0tr (lợi +73,5) | **+30,9tr** (lợi **+102,9**, bootstrap 100%) | như trên |
| RL-072 · lớp MT nt_consensus / MB prior_region | −24,5 / −29,4tr | −39,2 / −49,0tr | như trên |
| **RL-073** /choi tuần 06–13/07 (V10794) | +23,4M theo verdict | **+29,6tr** số khoá, đánh đủ (z +1,67) | không có quyết định owner |
| RL-073 · «30 ngày từ 14/06» (V10795) | +68,1M theo verdict | +26,6tr trên 29 miền-ngày có số khoá (04/07→14/07); trước 04/07 không đo được | kết luận agent «guard E5 đúng» — hết hiệu lực |
| RL-073 · 13/07 · 14/07 (V10796) | +3,5M · −5,9M | +0,8tr · −9,0tr | — |

46 ghi chú tại chỗ gốc (kho riêng 23 · kho công khai 23 trong 15 tệp), sổ rút lại +3 mục, sổ quyết định 2 ghi chú. Bộ chèn `web/backend/_v11234_rut_lai.py`.

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| cách cũ ra lại số đã công bố (4 phép đo) | ĐẠT (trừ hàng V10767 — không rút) |
| neo đúng 1 dòng · chỉ chèn (bản cũ = bản mới bỏ dòng chèn) | ĐẠT — diff công khai 0 dòng xoá |
| `_v11085` rút lại (sổ mới) · thử chặn | SẠCH · 10/10 · bản gốc V10795 bị chặn đúng |
| `_v11088` cửa sổ chọn trên 15 tệp công khai | SẠCH |
| cổng báo cáo ① + ② | chạy sau commit |

## 7. Vướng vấp

Lượt chạy khô đầu thử cổng khi sổ rút lại CHƯA có RL-071…073 (cổng chưa biết dấu hiệu mới) — tách bước: ghi sổ trước, chạy khô lại, rồi mới ghi.

## 8. Gỡ về

`git revert` commit V11234 ở hai kho.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| FU-494 (3) phần mã: override-watch + `/monitoring` đếm theo nháy (đổi số hiển thị) | agent · cài SAU chu kỳ xổ tối 02/12, chạy khô trước |
| FU-473 rút lại HYBRID/ADAPTIVE (~400 chỗ) | agent · hạn 05/12, làm theo họ |
| FU-304 · FU-377 · FU-436 · FU-437 (chèn rút lại tồn) · FU-482 (17 đề xuất) | agent · hạn 03/12 · 06/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 4 phép đo chỉ đọc + 46 ghi chú + sổ rút lại | `evidence/` · `docs/SO_RUT_LAI.json` (kho riêng) |
| `DOC_SAID` | QD-081 6c · OD-20260801-A dựa trên số cũ | `docs/OWNER_DECISION_LEDGER.json` (đã nối ghi chú) |

**Lệch giữa các lớp:** `DOC_SAID` (số cũ trong báo cáo / sổ) ≠ `CODE_DID` (đo lại theo nháy) — đã rút lại tại chỗ; không lệch với `OWNER_SAID`.

TanPhatAI cần làm: đồng bộ RL-071 · RL-072 · RL-073 vào sổ của TanPhatAI (số mới ở bảng mục 5); FU-466 đóng; theo dõi FU-494 (3) phần mã cài tối 02/12 và FU-473 hạn 05/12.
