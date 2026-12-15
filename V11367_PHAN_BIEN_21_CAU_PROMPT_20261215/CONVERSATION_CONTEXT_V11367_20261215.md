# CONVERSATION_CONTEXT V11367 — chiều 15/12/2026 (14:4x → 15:xx)

## Lời owner (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 ~13:3x (giờ ước — tin IDE không mang giờ) | «Xem xử lý tiếp nha em» | YÊU_CẦU |

Vẫn là tin của V11366, kèm hai bài phân tích anh dán vào (không phải lời anh gõ). Bản này làm **chỉ thị 3** của bài 1, nguyên văn: *«Prompt: giữ
nguyên runtime trong lúc trình. Phản biện file 21 điểm: đặc biệt ví dụ mới, nhãn `CHOT_HA`, thang Strength, trần MB, giải nguồn và lịch sử cùng
thứ/gần nhất. Trình từng nhóm trước–sau và tác động; không xem "không vào máy trực tiếp" là không ảnh hưởng AI.»*

Mục 1 của bài 1 có năm điểm phản biện cụ thể:
1. ví dụ mới «dùng dữ kiện miền khác cần kiểm có phù hợp nguồn và thời điểm của từng miền không»;
2. đổi chữ «CHỐT HẠ» mà giữ nhãn máy thì «chưa thể mặc định đã hết mâu thuẫn: AI vẫn thấy nhãn CHOT_HA… Phải thử cả prompt, parser, guard và ngưỡng»;
3. thang Strength bản nháp «vẫn thưởng điểm cho dấu hiệu từ nhiều đài/ngày; khác nguồn không tự chứng minh là bằng chứng dự đoán độc lập» — và nó vào trọng số phiếu;
4. trần MB 52% / 60% đổi sang nhãn «trung bình» «không đơn thuần là đổi chữ» — kiểm quyết định gốc, trình riêng;
5. lọc lịch sử cùng thứ làm mất các kỳ gần nhất khác thứ — nên trình hai khối «gần nhất» + «cùng thứ» có giới hạn độ dài, để anh chọn.

Không có lời anh mới kể từ V11366.

## Agent đã làm gì

1. **Đọc đường máy của nhãn và strength trong mã** (không suy từ tài liệu):
   - phiếu FINAL `main.py:10146-10159`;
   - guard `prediction_guard.py:203 · :297 · :330`;
   - hệ số động `strength_calibrator.py:96-140` (gọi ở `scheduler.py:4881` · `:6235`);
   - trần MB 6,0 ở `database.save_prediction`.
2. **Đo nền 05 → 14/12** trên DB máy chủ (chỉ đọc): 90 câu trả lời chính thức của 3 model AI. Đếm nhãn trả về và nhãn lưu; strength điểm chấm → lưu theo
   miền; số phụ có / biến thể; confidence. Chỉ mô tả, n = 30 mỗi model ⇒ chưa được phép kết luận về khác biệt giữa model.
3. **Thử hợp đồng nhãn trên mã thật:** guard gọi thẳng (các hàm đọc DB thay bằng giá trị đặt sẵn), khối trọng số cắt nguyên văn từ `main.py`. 10 nhãn × 2
   strength × 2 WR = 40 tổ hợp. Băm hai tệp (bỏ CR) khớp bản đang phục vụ.
4. **Tra gốc trần MB** trong sổ quyết định: bảng QD-094 («BỎ phần thành tích; GIỮ kỷ luật chung (trần confidence · không nói quá)»), anh duyệt 03/12 14:52.
5. **Đo độ dài khối lịch sử đài** trên prompt 14/12: 161 / 168 / 133 ký tự.
6. **Viết bản phản biện theo sáu nhóm** `prompt/PHAN_BIEN_21_CAU_THEO_NHOM_20261215.md`, mỗi nhóm có trước / sau nguyên văn, tác động và phản biện:
   - rút đề xuất M1 và số phụ 27 của tệp cũ;
   - thay cột «vào máy?» bằng hai cột;
   - phương án mới P0–P3 · T1–T3 · L1–L3, N2 chưa trình.
7. **Ghi chú đầu tệp 21 chỗ** (V11363): trỏ sang bản phản biện; nói rõ hai đề xuất đã rút và cột «vào máy?» chỉ có nghĩa hẹp.
8. Không sửa prompt, không cài gì, không gọi AI.

## Vấp ở đâu

- **Đề xuất của chính em ở V11363 có lỗ hổng:** đổi chữ «CHỐT HẠ» nhưng không khoá danh sách nhãn. Thử mã thật mới thấy: nhãn AI tự đặt
  (`CHOT_1_SO` — claude trả ở 21/30 câu) đi qua guard không bị soát và tính ×1,0. Đổi chữ «CHỐT HẠ» → «CHỌN» có thể đẻ thêm nhãn tự đặt ⇒ đã rút.
- **Suýt so strength giữa các model như nhau.** Strength lưu đã nhân hệ số riêng từng model × miền, nên bảng phải ghi cả điểm AI chấm lẫn điểm lưu.
- **Ví dụ mẫu đọc khác nhau theo miền:** phần system giống hệt cả ba miền. Đề xuất số phụ 27 («hai đài MT») vì thế sai thời điểm ở prompt MN / MT ⇒ đã rút, thay bằng
  NGUỒN 1 / NGUỒN 2 không gắn miền.

## Kết quả cổng

| cổng | kết quả |
|---|---|
| `prompt/do_nen_nhan_strength_1512.py` | `NEN_NHAN_STRENGTH=XONG · n=90` |
| `prompt/thu_hop_dong_nhan_1512.py` | `THU_HOP_DONG_NHAN=XONG · 40 tổ hợp · băm khớp máy chủ` |
| `_v11085 --tep` · `_v11088 --tep` (bản phản biện + 2 tệp đầu ra, trước khi ghi) | `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` cả 3 |
| ghi tài liệu `ghi_tai_lieu_v11367.py` (chạy khô rồi `--ghi`; giữ khoá ghi kho có chủ ý từ 15:04:27 tới sau commit bổ sung) | `GHI_TAI_LIEU_V11367=XONG` · bốn mặt · governance_seq 679 · sổ theo dõi không đổi · mục treo 6 · quá hạn 0 · bảng việc mở: dòng prompt trỏ bản phản biện |
| `_v11062_nang_version.py --kiem` | `NANG_VERSION_V11062=ĐẠT` |
| `_v11027_so_muc_quan_tri.py` | không mục nào biến mất · không điều mới nào thiếu mặt |
| `_v20261214_kiem_qd101.py` · `_v10920_decision_ledger.py` | `KIEM_QD101=DAT` · không quyết định nào trôi (1 phép QD-056 không kết luận được — DB máy dev cũ, RM-01) |
| stage sổ tương tác | chỉ mục git = bản HEAD + 1 dòng «(… kết quả · V11367)»; 4 dòng của phiên Hermes (14:3x → 14:57) đang chờ trong tệp làm việc — **không** stage |
| bộ lọc công khai (so bản riêng ↔ công khai, bỏ CR) | 6 tệp khác 0 dòng (báo cáo · ngữ cảnh · bản phản biện · 2 tệp đầu ra · tệp 21 chỗ); hai tệp đo `.py` mở kết nối máy chủ nên chỉ để kho riêng |
| rút lại đúng chỗ gốc (PRJ-RETRACTION-001) | bản công khai `V11363_FU496_DOT2_CAI_3_KHUNG_20261215/evidence/21_CAU_LECH_PROMPT_20261215.md` thay bằng bản đã qua bộ lọc có ghi chú rút — khác bản cũ đúng 2 dòng thêm |
| `_v11085_cong_rut_lai.py --tep` · `_v11088_cong_cua_so_chon.py --tep` (6 tệp công khai V11367 + bản V11363 vừa sửa) | `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` cả 7 |
| đẩy công khai | `DAY_CONG_KHAI=SACH` · 6 tệp · `DIEU_HUONG_KHOP_THU_MUC=DAT` (sinh lại lần nữa sau khi sửa bản V11363) |
| cổng báo cáo ① toàn dải · ② `V11367` | ① 402/441 đạt + 39 bản nợ di sản miễn trừ · ② 1/1 |
| commit | riêng `0e2826b` · công khai `8a54dc6` (+ commit bổ sung bảng này) |
