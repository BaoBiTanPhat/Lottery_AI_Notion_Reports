# V11316 — F05 (FU-527, P0 thiết kế FINAL): hướng dẫn vận hành một trang — có trong kho riêng; hai cửa vượt roster đang TẮT (08/12/2026)

> Phiên: 08/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (tài liệu + phép đo chỉ đọc) — không cài gì.
> Căn cứ: thiết kế FINAL `docs/THIET_KE_HE_FINAL_20261130.md` dòng 220 (F05, P0, hẹn 30/11 — trễ); owner 06/12 ~23:55 «mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn.».
> Lý do làm hôm nay: nhật ký mới của Q11 mục 15 (cài tối 08/12) trỏ «F05 · FU-527» — tài liệu phải có TRƯỚC khi chỗ trỏ lên máy chủ.

## 1. Tóm tắt

- **F05 đã có — `docs/F05_HUONG_DAN_VAN_HANH.md` (KHO RIÊNG):** 6 mục — (1) 5 bước khi một model AI rơi · (2) lối tắt CẤM dùng làm gỡ về · (3) bảng cờ / khoá nguy hiểm
  (giá trị hiện tại · đổi / xoá thì sao · ai được đổi — tắt bằng đặt giá trị, cấm xoá khoá) · (4) khi cổng đủ đài không đạt (Q11 mục 15: H2 đã nghỉ, dò tay) ·
  (5) gỡ về từng gói (thứ tự ngược thứ tự cài) · (6) rủi ro đã biết chưa có lệnh chuẩn. **Không chép F05 lên kho công khai** — tài liệu nêu cách mở các cửa vượt
  đội model (thông tin vận hành nhạy cảm).
- **Hiện trạng đo 2026-12-08 06:58:46** (`docs/phien_20261206/f05/do_hien_trang_f05.py`, chỉ đọc): hai cửa vượt đội model **TẮT** và chưa từng bật · khoá tối ưu trọng số = 0 (tắt
  02/12) · giờ AI MN = 05:15 · 2 model AI đang cách ly do hết tiền từ 13/09 (gpt-5-mini · gpt-5.4) · mã trên máy chủ = kho (3 tệp).
- **Phát hiện khi soạn (ghi vào F05):** 2 khoá cài đặt có mặc định ẩn — XOÁ khoá tối ưu ⇒ mã coi là BẬT; XOÁ giờ AI MN ⇒ AI MN chạy 04:15 ⇒ quy tắc «tắt bằng đặt giá trị,
  cấm xoá khoá». Lệnh dò tay khi cổng đủ đài không đạt **chưa từng chạy thử trên máy chủ** — ghi rõ trong F05.
- FU-527 ⇒ DELIVERED_DOCS_ONLY.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn."* | YÊU_CẦU |
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Không có lời mới của owner trong phiên sáng 08/12.

## 3. Đào bới / phát hiện

- Đọc lại mã cho từng dòng F05 (RM-10): cửa khẩn cấp đội model (trả toàn bộ danh sách model trả tiền trong 24 giờ, đồng hồ ghi ra tệp) · cửa bảo trì (cho gọi TRƯỚC
  bước cách ly) · bộ cách ly nhà cung cấp (lỗi hết tiền / khoá hỏng không mở theo thời gian, chỉ mở bằng bằng chứng một lượt gọi thành công, về hàng dự bị) ·
  7 cờ dừng theo QD (luật đào · job luật · lane thử nghiệm · lane MB-manual · khối luật MB) · 2 khoá có mặc định ẩn.
- Đường dò khi cổng đủ đài không đạt: H2 đã nghỉ; không có lượt cào lại theo lịch; trang trạng thái vẫn có thể tự dò mà không qua cổng (bản đồ 1.30); ba hàm của đường
  dò tay không dùng bộ lịch (soát 08/12) — chưa chạy thử thật.
- Gỡ về: 9 bộ cài 06–08/12 có lệnh tự gỡ (gồm bộ cài đợt tối 08/12 — chưa cài lúc viết); các gói 02–05/12 gỡ theo trường «gỡ về» của QD trong sổ quyết định.
- Hai rủi ro chưa có lệnh chuẩn: khởi động lại trong 05:00–05:16 (lượt sáng không chạy bù — bản đồ 1.31) · tệp model hỏng huỷ lượt 05:00 (bản đồ 1.12); trả model về
  checkpoint chưa kiểm có cần khởi động lại không (thiết kế FINAL §10 câu 14) ⇒ không viết lệnh.

## 4. Hướng xử lý và vì sao chọn

- Viết đúng đặc tả F05 (4 phần) + 2 phần phát sinh (mục 4 Q11-15 · mục 6 rủi ro mở); mọi giá trị «hiện tại» lấy từ một phép đo chạy lại được, không chép báo cáo cũ (RM-11).
- Chỗ chưa kiểm ghi thẳng «chưa thử / chưa có lệnh» thay vì tự chế lệnh.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| `docs/F05_HUONG_DAN_VAN_HANH.md` | không có (FU-527 hẹn 30/11) | 6 mục, kho riêng | V11316 | đủ 6 tiêu đề mục (bộ ghi kiểm) |
| `docs/phien_20261206/f05/do_hien_trang_f05.py` | — | phép đo chỉ đọc cờ / khoá / cửa + neo sha | V11316 | `do_hien_trang_f05_out.txt` DO_HIEN_TRANG_F05=DAT |
| FU-527 | MEASURED_BUT_NOT_FIXED | **DELIVERED_DOCS_ONLY** | V11316 | khối FU-527 |

## 6. Cổng kiểm

- Phép đo hiện trạng: 4/4 biến môi trường cửa vượt đội model không đặt (cả tệp cấu hình lẫn tiến trình dịch vụ) · tệp đồng hồ cửa khẩn cấp không có · 3 tệp mã máy chủ = kho.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.
- Phiếu cài: **không áp dụng** — không cài gì.

## 7. Vướng vấp

- Phép đo bản đầu báo cảnh báo giả: hai khoá có mặc định ẩn được đọc ở 2 chỗ trong mã (cùng giá trị) — luật kiểm «đúng 1 chỗ» quá chặt ⇒ sửa thành «nhiều chỗ được,
  miễn cùng giá trị».

## 8. Gỡ về

- Không cài gì. Bỏ F05: xoá tệp + trả FU-527 về MEASURED_BUT_NOT_FIXED (git revert commit này).

## 9. Theo dõi tiếp

- Hai rủi ro F05 mục 6 (khởi động lại 05:00–05:16 · tệp model hỏng huỷ lượt sáng) — chưa có lệnh chuẩn; cần kiểm «nạp lại checkpoint có cần khởi động lại» trước khi viết.
- Lệnh dò tay (F05 mục 4) chạy thử lần đầu phải có người theo dõi nhật ký.
- Đợt cài tối 08/12 (Q11 mục 9 · 15 · Q12 C2 · C3a) — nhật ký mới trỏ F05.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 06/12 ~23:55 «mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn.» · 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | hai cửa vượt đội model tắt; khoá tối ưu 0; giờ AI MN 05:15; 2 model cách ly từ 13/09; 2 khoá có mặc định ẩn | `evidence/` (tóm tắt — tệp đo nằm kho riêng) |
| `DOC_SAID` | thiết kế FINAL «F05 P0 hẹn 30/11» ≠ thực tế (chưa có tới 08/12) ⇒ nay có | `docs/THIET_KE_HE_FINAL_20261130.md:220` |

TanPhatAI cần làm: ghi FU-527 (F05 hướng dẫn vận hành một trang) — đã có trong kho riêng `docs/F05_HUONG_DAN_VAN_HANH.md`, KHÔNG chép lên kho công khai; hai cửa vượt
đội model đang tắt; 2 rủi ro chưa có lệnh chuẩn (mục 6); không có mã đi trước tài liệu.
