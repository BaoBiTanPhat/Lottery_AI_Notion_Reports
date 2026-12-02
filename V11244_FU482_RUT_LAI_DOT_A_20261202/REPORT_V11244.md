# V11244 — FU-482 đợt A: rút lại tại chỗ gốc RL-079 · RL-080 · RL-081 · RL-082 (02/12/2026)

> Phiên: 02/12/2026 ~14:30 → ~14:55 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu; không chạm mã / máy chủ)

## 1. Tóm tắt

Bảng IV.b của tổng kết V11218 nêu 17 đề xuất rút lại mới (N1–N17). Agent rà (chỉ đọc) chỗ gốc từng mục, xếp READY / PARTIAL / NOT_READY. Đợt A rút
lại bốn mục READY không cần owner ký: **RL-079** (V10945 «lỗ −133,3 tr» → −98,95 tr theo nháy), **RL-080** (V11184 «tự động gỡ về» — mã không có),
**RL-081** (V10.4 «Does NOT swap numbers» — bị V10.5 thay), **RL-082** (OD-20260726-A «1 đài = 50 × 98.000» → mỗi nháy). Không quyết định nào bị
đảo chiều: QD-013 dừng tiền thật vẫn đứng.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-079 | N1 | «vốn 579,2 / thu 445,9 / lỗ −133,3 tr (−23% vốn)» (V10945, 01/08) | đếm theo NHÁY (RL-053): 7 ngày −8,10 tr · 30 ngày −31,85 tr · 90 ngày −98,95 tr trên vòng quay 579,15 tr, ngẫu nhiên −11,58 ± 52,5 tr, z −1,67 — `docs/tong_ket_20261129/pb_lane_tien/out/p03_tinh.txt` [5] | QD-013 dừng tiền thật — VẪN ĐỨNG (căn cứ 15/15 tổ hợp không khác ngẫu nhiên) |
| RL-080 | N7 | «ĐÃ NỐI … cổng thăng hạng … không đạt thì tự động gỡ về» (V11184) | `_retrain()` chỉ chụp checkpoint, không gọi `cong_thang_hang` / `go_ve` — grep 0 dòng · `tkf_01_out.txt` B15 | hiểu nhầm học lại có lưới tự gỡ về (không quyết định owner nào) |
| RL-081 | N8 | «Does NOT swap numbers» (V10.4, 29/03) | đúng lúc viết; V10.5 thay mà không báo — BT SWAP đổi số #1 của model 124 lần 24/04 → 07/09 — `co_che_bt_swap_v105.md` §1 | bảng chấm model ghi sai người dẫn đầu (110/110 lần đổi) |
| RL-082 | N17 | «trúng 1 đài = 50 × 98.000» (OD-20260726-A ghi chú) | mỗi NHÁY = 50 × 98.000 (RL-053) | cách tính tiền trong script (cùng họ RL-079) |

1. Rà chỗ gốc N1–N10 · N13–N17 (agent chỉ đọc, `docs/phien_20261202/fu482/ra_soat_IVb_N1_N17.md`): READY N1 · N2 · N4 · N6 · N7 · N8 · N17; PARTIAL N3 · N5 · N9 · N13 · N14 · N15 · N16;
   NOT_READY N10. Số dòng trong danh sách đã trôi do các bản sau prepend — bản này kiểm lại từng chỗ bằng **neo chữ**, không theo số dòng.
2. Điều đúng kiểm tại nguồn trước khi ghi (assert trong `web/backend/_v11244_rut_lai.py`): ba dòng 7 / 30 / 90 ngày của `p03_tinh.txt`; mã
   `_v10646_retrain_guard.py` không có `cong_thang_hang` / `go_ve` (hai hàm chỉ gọi bằng tay / trong bài thử); `scheduler.py` còn nhãn
   `[DIVERSITY-V10.5-SWAP]`; `_v11207_thiet_cai_san.py` câu «lô trả THEO NHÁY».
3. Câu «7 ngày / 30 ngày» cùng bảng V10945 cũng đếm theo đài — đúng: −8,10 / −31,85 tr (cũ −13,0 / −51,5 tr).
4. RL-081: câu «Does NOT swap numbers» ĐÚNG lúc viết (V10.4) — ghi là «bị thay, không báo», không ghi «sai từ đầu».
5. Bản công khai V10954 chưa từng có ghi chú RL-053 ở câu «thiệt cài sẵn ~10%» (bản kho riêng có) — thấy khi thử gắn RL-079.

## 4. Hướng xử lý và vì sao chọn

Chỉ làm bốn mục READY không cần owner ký (N2 cần owner ký câu chữ luật — để đợt B). Ghi sổ rút lại TRƯỚC rồi chạy khô — để cổng `_v11085` thử với
chính dấu hiệu mới. Dấu hiệu RL-079 chọn đúng các dạng gắn được trong vùng 6 dòng của cổng («−133,3» · «lỗ 133,3» · «lỗ 133,25» · «lỗ 133 triệu» ·
«lo 133 trieu»); hai hàng bảng dài dạng «lỗ 133tr/90d» vẫn có ghi chú trong cùng khối (cách 9 và 11 dòng). Tệp cũ bị cổng chặn dòng cũ ⇒ KHÔNG nới
cổng, mở FU-511 cho owner (bài học V11217).

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU |
|---|---|---|
| `docs/SO_RUT_LAI.json` | 78 mục | 82 mục (RL-079 → RL-082, đủ bốn phần + dấu hiệu) |
| kho riêng | — | 9 ghi chú / 5 tệp |
| kho công khai | — | 15 ghi chú / 9 tệp (V10973 REPORT lẫn LF/CRLF — chèn bằng `chen_tron`, giữ kiểu xuống dòng từng dòng) |
| sổ quyết định | — | `ghi_chu` QD-013 · QD-014 · OD-20260726-A nối câu rút lại; `.md` sinh lại |
| FOLLOW_UP | FU-482 06/12 | FU-482 đợt A xong (giữ mở, hạn 06/12) · FU-511 mở (owner, hạn 09/12) |

## 6. Cổng kiểm

- `_v11085_cong_rut_lai.py` (kho công khai, 9 tệp sửa): `PRJ_RETRACTION=SACH` · chạy trên từng bản đã chèn trước khi ghi: thoát 0.
- `_v11088_cong_cua_so_chon.py` (9 tệp sửa): `PRJ_WINDOW=SACH`.
- Chạy thử V10954 + hai bản chép V52 với `_v11088 --tep`: TRƯỢT ở dòng cũ ⇒ không gắn (mục 7).

## 7. Vướng vấp

1. **Bản công khai V10954 bị cổng `_v11088` chặn ở dòng cũ :215** (dòng lịch đo «Đo 14 ngày bạch thủ + win rate», báo động giả TW-001) — không gắn,
   FU-511. Lần chạy khô đầu còn lộ câu RL-053 chưa gắn ở cùng tệp.
2. **Hai bản chép CHANGELOG trong V52_TO_CURRENT_FULL_CHAIN** — cổng `_v11088` chặn hàng chục câu TW-002 lịch sử ⇒ không gắn, FU-511.
3. **V10973 REPORT lẫn LF/CRLF** — bộ chèn chung từ chối (đúng thiết kế); viết `chen_tron` giữ nguyên kiểu xuống dòng từng dòng + chạy cổng trên bản
   đã chèn.
4. **Lấy lại `docs/SO_RUT_LAI.json` bằng `git checkout` ra CRLF** (autocrlf) ⇒ phép so khớp JSON của bộ ghi từ chối; lấy lại bằng
   `git show HEAD:…` (LF) rồi ghi sổ lại — cần vì phần `cho_goc` RL-079 / RL-081 đổi sau lần ghi sổ đầu.
5. Hai chỗ trong danh sách chỗ gốc dài quá 6 dòng so với ghi chú (bảng dài V10970:294 · V10971:129) — giữ ghi chú trong cùng khối; dấu hiệu không
   gồm dạng «lỗ 133tr».

## 8. Gỡ về

`git revert` commit V11244 ở kho riêng và kho công khai (mọi thay đổi chỉ là dòng chèn thêm + 4 mục sổ + 3 câu `ghi_chu`).

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): đợt B — N2 (câu chữ RM-21 ở 6 tệp luật: owner ký) · N4 (kèm ghi chú tại bản rút lại V11101) · N6; PARTIAL / NOT_READY
  theo danh sách.
- **FU-511** (owner, hạn 09/12): chọn cách cho ba tệp công khai cũ bị cổng chặn dòng cũ.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | `_v10646_retrain_guard.py` chỉ chụp checkpoint; `scheduler.py` còn nhánh BT SWAP; `p03_tinh.txt` đếm theo nháy −98,95 tr | `web/backend/_v11244_rut_lai.py` (assert) |
| `DOC_SAID` | V10945 «lỗ −133,3 tr» · V11184 «tự động gỡ về» · V10.4 «Does NOT swap numbers» · OD-20260726-A «1 đài» | `CHANGELOG.md` · `docs/OWNER_DECISION_LEDGER.json` |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` ở cả bốn mục — nay mỗi chỗ gốc có ghi chú rút lại đủ bốn phần (trừ ba tệp công khai ở FU-511).

TanPhatAI cần làm: cập nhật sổ rút lại của TanPhatAI thêm RL-079 → RL-082 (82 mục); mọi trang Notion còn trích «lỗ −133,3 tr» / «tự động gỡ về» / «Does NOT swap numbers» đọc kèm ghi chú; theo dõi FU-482 đợt B (hạn 06/12) và FU-511 (owner, hạn 09/12).
