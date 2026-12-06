# HỒ SƠ Q3 · FU-530 — smart-* chọn 2 số theo thứ tự băm: hai cách sửa để anh chọn (06/12/2026)

> Theo 4 yêu cầu bài TanPhatAI (owner chuyển 06/12 chiều): (1) vì sao «tổng hạng», so với cách phá hoà khác · (2) kiểm biên · (3) đúng bản đang phục vụ,
> gỡ về, không đổi FINAL đã chốt, chỉ áp từ lượt mới · (4) báo riêng «đã cài» và «đã chạy tự nhiên». **CHƯA CÀI.** Không chấm trúng/trượt (QD-085 G1) —
> mọi so sánh dưới đây chỉ đếm số lượt các cách CHỌN KHÁC NHAU, không nói cách nào trúng hơn.

## 0. Lỗi đang có (đã đo)

Khi 2 model ML có ≥ 2 số chung, mã lấy 2 số theo thứ tự của tập Python (`scheduler.py:2978` · `:3311`) — thứ tự này đổi theo khoá băm mỗi lần dịch vụ
khởi động lại. Thử trên đúng hai hàm thật, 5 khoá × 90 miền-ngày: **phiếu đổi theo khoá ở 99/180 lượt** (BT đổi 98); số FINAL tự nó đổi theo lần khởi
động lại ở ≥ 1 thẻ 51/90 · BT 27/90 (V11291, phản thực tế). Có ca số được cả hai model xếp cao nhất bị bỏ hẳn (kiểm biên «tong_khac_nhau»).

## 1. Vì sao «tổng hạng», và cách phá hoà (yêu cầu 1)

Vùng giao = các số **cả hai** model cùng chọn. «Tổng hạng» (hạng ở model A + hạng ở model B; hạng 0 = model xếp cao nhất) xếp số được cả hai model đặt
cao lên trước — dùng **ý kiến của cả hai model như nhau**, không ưu ái model nào, không thêm thông tin ngoài. Đây là một **quy ước xếp hạng mới** (đúng như
TanPhatAI nói), không phải bằng chứng số đó tốt hơn.

Hoà tổng hạng **xảy ra nhiều**: 94/330 lượt có vùng giao ≥ 2 (90 ngày; hoà ở vị trí BT 58) — nên cách phá hoà là một lựa chọn thật (`so_khoa_xep.py`):

| khoá | phá hoà | khác K1 (phiếu · BT) trên 330 lượt | FINAL so đã công bố (90 miền-ngày, phản thực tế) |
|---|---|---|---|
| **K1** | số nhỏ trước | — | BT 15 · lô 2 19 · xiên 3 23 · ≥ 1 thẻ 31 (V11291) |
| **K1b** | hạng TỐT NHẤT của hai model, rồi số | 30 · 20 | BT 15 · lô 2 18 · xiên 3 21 · ≥ 1 thẻ 30 (`p3_k1b.py`) |
| K1c | hạng ở model A, rồi số | 39 · 23 | chưa đo |
| KA / KB | chỉ theo thứ tự một model | 113 · 79 / 153 · 98 | chưa đo — bỏ ý kiến model kia |

**Em khuyến nghị K1b:** dùng thứ hạng của chính hai model thêm một bước trước khi rơi về quy ước «số nhỏ trước» (K1 để «số nhỏ» quyết BT ở 58 lượt hoà);
số nhỏ chỉ còn quyết khi hai model xếp **đối xứng hoàn toàn** (vd A xếp x nhất y nhì, B xếp y nhất x nhì) — lúc đó mọi lựa chọn đều là quy ước. Ở mức
FINAL hai khoá gần như như nhau (BT 15/90 cả hai). Không chọn khoá theo kết quả xổ.

## 2. Kiểm biên (yêu cầu 2) — `thu_bien.py`: ĐẠT

Hai hàm thật, 3 biến thể × 3 khoá băm, 8 ca dựng sẵn (đáp án tính độc lập): đồng hạng cùng hạng tốt nhất · đồng hạng khác hạng tốt nhất · số `00` · số trùng
trong một danh sách · giao trọn 5 số · giao 1 số · danh sách B rỗng · tổng hạng khác nhau. **K1 và K1b: cùng phiếu ở mọi khoá, đúng đáp án 16/16** (2 hàm ×
8 ca). Mã đang chạy: đổi theo khoá ở 6/8 ca.

## 3. Đúng bản đang phục vụ · gỡ về · không đổi FINAL đã chốt · chỉ áp lượt mới (yêu cầu 3)

- `scheduler.py` trên máy chủ (đọc 06/12 15:2x, bỏ CR): **`9dbf20941b62bb94`** = bản gốc mà cả hai bản sửa dựng lên (dịch vụ PID 2670665).
- Bản sửa: K1 `ea5c83ac4e22193a` (`staging/`) · K1b `520352c9c1fc068f` (`staging_k1b/`) — mỗi bản đổi đúng 2 dòng (`scheduler.diff`).
- Phiếu smart-* 30 ngày qua chỉ được ghi ở lượt sáng (MN · MT) và lượt `rerun_post_mt` (MB) — **0 dòng ghi sau hạn chốt của chính ngày đó** ⇒ cài sau 18:45
  không chạm phiếu/FINAL đã chốt; hiệu lực từ lượt 05:00 hôm sau. Phiếu cài thêm: kiểm đủ dòng smart-* ngày D trước cài (để lượt chạy bù khi khởi động lại
  không chạy smart-* bằng mã mới cho ngày đã chốt) + băm `final_bundles` ngày D trước/sau cài phải giữ nguyên.
- Gỡ về: chép lại tệp cũ (sha `9dbf…`) + khởi động lại + so PID (~2 phút) — phiếu cài mục 5.

## 4. «Đã cài» khác «đã chạy tự nhiên» (yêu cầu 4)

- **ĐÃ CÀI (DEPLOYED):** sha tệp đang phục vụ = bản sửa · PID mới · `/api/health` 200 · băm `final_bundles` ngày D không đổi.
- **ĐÃ CHẠY TỰ NHIÊN (RUNTIME_PROVEN):** lượt 05:00 hôm sau — `analysis_text.overlap` của smart-ml / smart-ensemble xếp đúng khoá đã chọn (kiểm trên dòng thật);
  MB kiểm ở lượt `rerun_post_mt` ~17:30 cùng ngày. Hai tầng báo riêng, không gộp.

## 5. Anh cần quyết

Chọn **K1b** (khuyến nghị) hoặc **K1**, hoặc giữ nguyên (chấp nhận số đổi theo lần khởi động lại) — bằng mã QD. Duyệt Q3 **không** kéo theo duyệt Q12, bảng
Q1–Q7 hay ảnh /choi.
