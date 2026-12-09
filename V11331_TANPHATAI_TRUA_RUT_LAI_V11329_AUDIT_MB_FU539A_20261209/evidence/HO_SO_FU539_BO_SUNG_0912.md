# FU-539a — BỔ SUNG hồ sơ 5 dòng kết quả xổ lệch (09/12/2026, V11331): công bố gốc công ty XSKT 5/5 · chứng cứ từng giải · sửa tại chỗ giữ id + giờ ghi · phiếu sửa bản 2

> Theo bài TanPhatAI owner chuyển 09/12 ~12:00 (chia 539a · 539b · 539c). Đây vẫn là phần CHUẨN BỊ: **chưa sửa DB máy chủ, chưa cài gì, chưa đổi luồng cào.**
> Hồ sơ gốc: `q2/HO_SO_FU539.md` (V11325) — bản này bổ sung, không thay.

## 0. Hai điều kiện TanPhatAI nêu trước khi duyệt sửa — trạng thái

| điều kiện | V11325 (08/12) | nay (09/12) |
|---|---|---|
| ① nguồn độc lập, lưu chứng cứ từng ngày–đài–giải | 3 trang tổng hợp (có thể chung nguồn gốc); chưa đối chiếu công bố gốc | **5/5 dòng đối chiếu được công bố gốc của CHÍNH công ty XSKT tỉnh: cả 5 khớp giá trị đúng, 0/5 khớp giá trị DB**; 4/5 là ảnh quét tờ kết quả có dấu đỏ. 15 trang tổng hợp tải lại + lưu nguyên trang + sha256 |
| ② cách ghi đổi id + giờ ghi | hàm ghi đang phục vụ «INSERT OR REPLACE» ⇒ id mới + giờ ghi = lúc sửa | **UPDATE tại chỗ giữ id + giờ ghi: chạy thử trên bản chép 16/16 đạt**; tra điểm đọc nhạy với id / giờ ghi; 0 trigger · 0 khoá ngoại |

## 1. Công bố gốc của công ty XSKT từng tỉnh

| # | ngày · đài · giải | trang công ty (đọc 09/12) | căn cứ là trang của công ty | công bố gốc ghi | khớp | tệp lưu (kho riêng `q2/cong_bo_goc_fu539/`) · sha256 (16) | mức chứng cứ |
|---|---|---|---|---|---|---|---|
| 1 | 11/10 · MT · Khánh Hòa · ĐB | xosokhanhhoa.com.vn — `ketqua-ngay.php?date=11-10-2026` | chân trang tên công ty + địa chỉ 03 Pasteur Nha Trang; dấu đỏ công ty trên tờ | **158572** (ký hiệu 26KH81, «công bố theo biên bản của Hội đồng giám sát xổ số») | giá trị đúng | `2026-10-11_MT_KhanhHoa_cong_ty.jpg` · 0dd187d42772688c | ảnh quét có dấu |
| 2 | 19/11 · MT · Bình Định · ĐB | xosobinhdinh.com.vn — trang kết quả ngày 19/11 (PDF tờ kết quả nhúng) | chân trang tên công ty; mã số doanh nghiệp 4100259500 trên dấu | **690593** (bộ vé 26BK3T11) | giá trị đúng | `2026-11-19_MT_BinhDinh_cong_ty.pdf` · af36817b5e4ee255 (+ ảnh cắt giải ĐB d4967fdf2e33df60) | ảnh quét có dấu |
| 3 | 18/10 · MN · Kiên Giang · G3 | xosokiengiang.vn — `searchtracuu.php?year=2026&month=10&day=18` | chân trang tên công ty + mã số thuế 1700110137, thư điện tử tên miền tỉnh | **20679 · 33439** (kỳ 10K3) | giá trị đúng | `2026-10-18_MN_KienGiang_cong_ty.html` · fc1b561af79234ae | bảng chữ trên trang công ty — yếu hơn ảnh có dấu một bậc |
| 4 | 23/10 · MN · Vĩnh Long · G4 | xosovinhlong.com.vn — PDF loại 47VL43 (thư mục tải kết quả trang chủ công ty liên kết) | mã số thuế 1500171982 ở chân trang = trên dấu | **87962** kèm chữ «TÁM BẢY CHÍN SÁU HAI» | giá trị đúng | `2026-10-23_MN_VinhLong_cong_ty.pdf` · 6e957a89c4cc927e | ảnh quét có dấu |
| 5 | 21/11 · MN · Bình Phước · G3 | xosobinhphuoc.vn — ảnh tờ kết quả ký hiệu 11K3-N26 | mã số thuế 3800100513 = trên dấu; có chữ ký Hội đồng giám sát xổ số | **89817 · 09269** | giá trị đúng | `2026-11-21_MN_BinhPhuoc_cong_ty.jpg` · 2819ceaf7552b8b3 | ảnh quét có dấu |

- Cách làm: một tác tử con chỉ đọc web tìm trang công ty và đọc giá trị; agent chính **tự kiểm lại**: xem trực tiếp 4 ảnh có dấu (Khánh Hòa ĐB 158572 · Bình Định ĐB
  690593 · Vĩnh Long 87962 · Bình Phước G3 09269), tìm chuỗi trong trang Kiên Giang đã lưu (33439 có, 33429 không), băm từng tệp.
- Đuôi G8 / ĐB trên tờ trùng `tail_g8` / `tail_db` đang lưu (Khánh Hòa G8 52 · Bình Phước G8 71 · Vĩnh Long ĐB 138051 ⇒ 51); phép so từng giải V11324 với hai trang
  tổng hợp chỉ lệch đúng một giải mỗi dòng ⇒ mỗi dòng chỉ một giải sai.
- Tờ kết quả có chữ ký và tên người thật ⇒ tệp chỉ để ở kho riêng; bản công khai chỉ ghi trang, giá trị, băm.

## 2. Chứng cứ từng giải — 15 trang tổng hợp tải lại 09/12 (`chung_cu_tung_giai_fu539_out.md`)

- 15/15 trang có giá trị đúng, **0** trang còn giá trị DB. minhngoc + xskt phân tích bằng ĐÚNG hàm của bộ cào đang phục vụ (sha trùng máy chủ) ra đúng số của đúng
  giải của đúng đài; xoso.com.vn: tiêu đề đúng đài + ngày + đoạn chữ quanh giá trị.
- Trang lưu nguyên ở máy dev `artifacts/fu539_trang/` (không vào git — dung lượng) + sha256 trong bảng. Sha các trang miền-ngày KHÁC lần tải 08/12 (trang có phần
  động) — số của giải giống hệt.
- **Giới hạn:** minhngoc + xskt chính là hai nguồn bộ cào đọc lúc ghi DB ⇒ KHÔNG độc lập với lỗi cào (chỉ cho biết trang đã đổi giá trị sau lúc cào). Nguồn độc lập
  là công bố gốc ở mục 1.

## 3. Cách ghi — sửa TẠI CHỖ giữ id + giờ ghi

| | hàm ghi đang phục vụ «INSERT OR REPLACE» (thử V11325) | UPDATE tại chỗ (thử 09/12 — `thu_update_tai_cho_fu539_out.txt`) |
|---|---|---|
| id | mới (bộ đếm nhảy 5) | **giữ** |
| giờ ghi `created_at` | = lúc sửa | **giữ giờ kết quả về gốc** |
| chỗ đọc nhạy trong mã đang chạy | bộ đo G6 (`_v11212_tong_ket` · `_v11212_kiem_nguon_xo`) khử trùng (ngày, đài) theo THỨ TỰ id ⇒ dòng sửa xuống cuối; hai chốt lookahead (`_v10984_ghep_lane_official` · `_v11089_cham_lane_tb`) lấy giờ ghi SỚM NHẤT của miền-ngày làm giờ kết quả về | không đổi gì với cả hai nhóm |
| trigger · khoá ngoại | toàn DB 0 · 0 | 0 · 0 |
| view đọc bảng | `v_lottery_results` · `v_wr_station` | như cũ |
| gỡ về | trả id + giờ ghi gốc từ ảnh trước (đã thử) | UPDATE ngược, chốt = giá trị mới ⇒ băm ĐỦ cột trùng trước sửa (đã thử) |

- Điểm đọc (`chi_thi_0912/diem_doc_id_gio_ghi_out.txt`): 461 dòng nhắc bảng trong mã đang chạy, phân loại theo câu SQL rồi đọc tay (RM-09) — nhạy thật: 2 tệp G6 (thứ
  tự id) + 2 chốt lookahead (giờ ghi sớm nhất) + chính hàm ghi; còn lại là cột của bảng khác trong cùng câu hoặc chỉ đọc theo ngày · miền · đài.
- Không dòng trùng (ngày, miền, đài chuẩn hoá) ở 5 miền-ngày ⇒ hôm nay G6 chưa đọc sai vì thứ tự id — nhưng nhánh đó có thật.
- **Thử 16/16:** mã trùng máy chủ · lược đồ máy chủ = bản chép · 5 dòng = máy chủ = ảnh trước 08/12 · MỘT giao dịch, chốt lạc quan (id + khoá + giá trị cũ) ·
  id + giờ ghi + `tail_g8` giữ · chỉ đổi đúng giải lệch (+ `tail_db` 2 dòng ĐB) · 16.036 dòng khác + 3 bảng khoá còn lại băm y nguyên · số dòng + bộ đếm id không
  đổi · /choi + FINAL y nguyên · nháy G6 đổi ĐÚNG bảng S/N · gỡ về trùng băm đủ cột · thử chặn: 1 dòng đổi trước ⇒ ROLLBACK cả lô (4 dòng hợp lệ đi trước cũng không
  ghi) · giá trị cũ xuất hiện 2 lần ⇒ dừng trước khi ghi · ảnh trước hỏng ⇒ không ghi được / gỡ về bằng ảnh hỏng thì phép so băm báo lệch.
- Lệnh dự kiến: `q2/thu_update_tai_cho_fu539_lenh.sql` (giá trị lấy từ ảnh trước, không gõ tay).
- **Đổi khuyến nghị so với V11325** («đúng hàm ghi + chốt + ảnh trước»): nay khuyến nghị **UPDATE tại chỗ** — vì hai nhóm điểm đọc nhạy ở trên; hàm ghi đang phục vụ
  vẫn dùng cho kết quả mới hằng ngày (không đổi).

## 4. Phạm vi ảnh hưởng — «FINAL và /choi không đổi» KHÔNG có nghĩa «toàn hệ thống không bị ảnh hưởng»

| | điều gì | xử lý |
|---|---|---|
| sẽ đổi khi sửa | 5 giá trị + 2 `tail_db`; nháy G6 của 5 miền-ngày đổi ±1 đúng bảng S/N ⇒ chạy lại phép đo / tổng kết dùng G6 ra số khác chút ít | ghi trong sổ đính chính |
| không đổi khi sửa | FINAL · /choi · predictions · model_daily_eval (thử U5c–U5e) | — |
| ĐÃ bị ảnh hưởng (quá khứ — sửa không đảo được) | 6 bảng chẩn đoán / shadow giữ bản chép đuôi cũ (27 ô); 11 dòng shadow có số thuộc S / N; dữ liệu học + prompt các lượt sau mỗi ngày sai đã đọc số sai; **MB 19/11: bạch thủ FINAL 83 thay vì 87** (phản thực tế — `chi_thi_0912/AUDIT_MB_0912.md` §2) | để nguyên làm lịch sử, ghi trong sổ; KHÔNG hồi tố FINAL, KHÔNG backfill |

## 5. Sổ đính chính — thiết kế (chọn cùng FU-538)

- Mỗi dòng: ngày · miền · đài · giải · giá trị cũ → mới · id dòng · giờ ghi gốc (giữ) · **giờ SỬA THẬT** · nguồn (công bố gốc công ty + trang tổng hợp: đường dẫn + băm)
  · lý do · mã QD · băm dòng trước / sau · ai thực hiện.
- **(A) tệp JSON chỉ-thêm trong kho riêng** `docs/SO_DINH_CHINH_KET_QUA.json` — đủ cho FU-539, không đổi lược đồ DB. **Khuyến nghị cho 539a.**
- **(B) bảng DB chỉ-thêm** (trigger chặn UPDATE / DELETE, ghi CÙNG giao dịch với lệnh sửa) — CHỈ cần khi /choi phải hiện vết đính chính (FU-538, ảnh chờ anh
  duyệt). Đổi lược đồ ⇒ phiếu cài riêng + kiểm quyền + kiểm giao dịch + đường gỡ về (điều kiện TanPhatAI nêu).

## 6. Phiếu sửa — BẢN 2 (chờ anh duyệt; chưa cài)

| mục | nội dung |
|---|---|
| 1 Quyền | chỉ UPDATE 5 dòng `lottery_results` theo id + khoá + giá trị cũ đã duyệt; không đổi mã; không đụng FINAL / predictions / model_daily_eval / bảng chẩn đoán |
| 2 Giờ cấm (QD-086 C7) | sau 18:45 và sau khi lượt chấm 18:45 xong; tránh phút :04–:06 và 19:58–20:30 |
| 3 Phép kiểm riêng | chạy lại U5a–U5f trên DB máy chủ (chỉ đọc) ngay sau sửa; đối chiếu lại công bố gốc mục 1 |
| 4 Điểm dừng | lệnh nào đổi ≠ 1 dòng ⇒ ROLLBACK cả lô; sau sửa băm các dòng khác đổi ⇒ gỡ ngay |
| 5 Gỡ về | UPDATE ngược từ ảnh trước `q2/thu_sua_go_fu539_anh_truoc.json` (đã thử U6); dưới 1 giây |
| 6 Kiểm sau cài | đọc DB máy chủ: 5 dòng đúng giá trị, id + giờ ghi giữ; route /choi 5 miền-ngày không đổi; 3 bảng khoá còn lại băm y nguyên; dòng sổ đính chính đã ghi |

Anh trả lời «**FU-539a duyệt sửa**» (sổ A) ⇒ em ghi mã QD rồi cài tối cùng ngày theo phiếu này.

## 7. 539b — đối soát D-1 chỉ cảnh báo · 539c — cào lần hai

- **539b:** thiết kế giữ như V11325 §4(b), thêm: nguồn ưu tiên là công bố gốc công ty khi đọc được; thiếu nguồn hoặc nguồn bất đồng ⇒ nhãn «CHƯA XÁC MINH», **không tự
  sửa**. Là việc chạy hằng ngày mới ⇒ chờ anh duyệt hướng («FU-539b dựng») rồi em dựng + thử chặn trên máy dev, cài theo phiếu riêng.
- **539c:** việc riêng, chưa đề xuất — chờ 539b chạy một thời gian để biết lần cào đầu sai thường tới đâu.
