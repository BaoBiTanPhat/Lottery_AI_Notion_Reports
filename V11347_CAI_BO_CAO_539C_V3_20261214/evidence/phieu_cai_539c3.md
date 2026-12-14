# Phiếu cài — FU-539c v3 + lượt cài gộp (FU-434 · FU-488 · FU-542 (i) · chữ prediction_guard) — 4 tệp, một lần khởi động lại · 14/12/2026 tối

> PRJ-INSTALL-CHECKLIST-001 (QD-097): đủ 6 mục TRƯỚC khi cài. Bộ cài: `cai_539c3.py` (kiểm trước · `--cai` · `--sau-cai` · `--go-ve`).
> Căn cứ: QD-101 (owner 14/12/2026 ~18:40 «không đề xuất để clear cho gọn 1 là quá lỗi thời hoặc là phù hợp tương thích kiểm tra để clear cho gọn đi chứ»)
> phạm vi «ĐƯỢC LÀM: … agent tự làm phần mục mẹ (539c v3 + lượt cài gộp kèm phiếu 6 mục …)»; «CHƯA ĐƯỢC: đổi số / prompt / roster / cấu hình máy chủ».
> Owner 14/12 ~19:43 «Xem tiếp xử lý dùm anh».

## Thay đổi

| mục | tệp | trước → sau | đổi số / chấm / quyền? |
|---|---|---|---|
| 539c v2 (đã thử 32/32 ở V11341) | scraper.py | ba nguồn chỉ nhận trang có NGÀY KHỚP ngày đích; không đọc được ngày ⇒ bỏ nguồn | không — trang đúng ngày cho kết quả y hệt |
| 539c v3 (a)–(d) | scraper.py | cuộc đua: nguồn về TRƯỚC thắng ⇒ gom đủ ba nguồn (≤ 12 giây, khối `with` vốn đã chờ) rồi chọn: bỏ đài có ô sai số chữ số · bỏ nguồn trùng đài / ngoài lịch theo thứ (trừ khi nguồn khác cùng thấy và khớp số) · nguồn bị đa số phản bác thì bỏ, hoà thì không nhận nguồn nào · còn lại nhiều đài nhất | không đổi luật chọn số; đổi **dữ liệu nào được ghi** khi các nguồn mâu thuẫn |
| 539c v3 (e) | scheduler.py | vòng chờ job cào: thêm trần 1.800 giây theo giờ; hết giờ không ghi đài thẻ giải thiếu (trước: ghi cả đài thiếu ô, không lượt nào sửa được); lượt bổ sung V5.3 chỉ thêm đài đủ thẻ giải | không đổi giờ chạy |
| FU-434 | scheduler.py | model AI hết giờ ⇒ thêm một dòng TIMEOUT vào bảng chẩn đoán `runtime_reliability_model_daily`; KHÔNG ghi dòng rỗng vào `predictions` | không |
| FU-488 | scheduler.py | 4 chú thích cũ (MT chạy lại sau MN · combo-super «thủ công») ⇒ nói đúng | chỉ chữ |
| FU-542 (i) | _v11185_roster_goi_token.py | `_doc_cach_ly()` lấy MỌI khoá ⇒ chỉ mục DETERMINISTIC hoặc còn trong cooldown (cùng luật `kiem()`) | roster: model hết cooldown TRANSIENT được gọi lại như thiết kế. Soát 14/12 20:05 (chỉ đọc): tệp cách ly máy chủ có đúng 2 mục, cả hai DETERMINISTIC (gpt-5-mini · gpt-5.4, hết tiền từ 13/09, `het_luc` rỗng) ⇒ bản vá **không đổi roster hôm nay** |
| chữ | prediction_guard.py | docstring «Default 5.0» ⇒ hằng thật 2.5 | chỉ chữ |

sha (bỏ CR): scraper.py `dd6b3c448b420d32` → `a054707384a43678` · scheduler.py `d22966be1484e0ba` → `6f7097a987b891c8` · _v11185_roster_goi_token.py
`dcd25647bb132d6f` → `25f01539213f6964` · prediction_guard.py `7314b4416675cf52` → `e232171f59ff9660` (gốc = bản đang phục vụ, kho = máy chủ 4/4 lúc 20:05).
Phụ thuộc (không đổi): `_v11180_lich_dai.py` `9521725d04dc9c25` · `station_identity.py` `cb79a48eeadc403f` — máy chủ = kho.

## 1. Quyền

Đổi đúng 4 tệp mã; không đổi route, không đổi quyền, không thêm bảng. Lệnh ghi mới duy nhất: một dòng TIMEOUT vào bảng chẩn đoán đã có
(`runtime_reliability_model_daily`, khoá duy nhất cũ). Khách chưa đăng nhập vẫn 401 ở `/choi` và bảng vốn — bộ cài kiểm trước và sau.

## 2. Giờ cấm (QD-086 C7 · QD-097 mục 2)

Không cài 05:00–06:30 · 15:00–18:45 · phút :04–:06 + tránh 19:58–20:30 (job chấm 20:00 · 20:20). Lượt đánh giá model 18:45 phải xong trước
(`kiem_mde_truoc_cai_1412_out.txt` — KQ_MDE_1845=XONG lúc 20:02). Bộ cài tự từ chối trong khung cấm.

## 3. Phép kiểm riêng từng thay đổi (RM-15)

`va_539c3.py --thu` ⇒ `va_539c3_thu_out.txt` THU_539C3=DAT 32/32 — mỗi ca bắt lỗi chạy trên **bản đang phục vụ** (phải ra lỗi) và **bản mới** (phải chặn):

- T1 cuộc đua (cũ 3 đài · mới 4) · T2 đồng thuận 2 chọi 1 (cũ ghi số sai 99999 · mới ghi 91766) · T3 1 chọi 1 (cũ ghi số sai · mới không nhận, chờ cào lại) ·
  T4 số chữ số (cũ ghi «123» cho G8 · mới «07») · T5 đài ngoài lịch (cũ ghi đài thứ Sáu cho ngày thứ Bảy · mới không nhận) · T7 trùng đài · T11 nhánh tuần tự.
- Giữ nguyên hành vi: T6 lịch đổi thật (hai nguồn cùng thấy ⇒ vẫn nhận) · T8 ngày thường ba miền (y hệt bản cũ) · T9 bộ chọn lỗi ⇒ không sập, chọn nhiều đài
  nhất · T10 không đọc được lịch ⇒ cào như cũ · T12 thời gian thực không thêm (cũ 2,00 s · mới 2,25 s khi một nguồn chậm 2 giây).
- (e) trích đúng đoạn mã vòng chờ, đồng hồ giả: E2 (cũ chờ 4.440 s · mới 1.890 s) · E3/E4 (cũ ghi đài thiếu ô · mới không) · E6 (V5.3 cũ thêm đài thiếu ô · mới không) ·
  E1/E5 giữ nguyên.
- FU-434: E7 (cũ 0 dòng chẩn đoán · mới 1 dòng TIMEOUT · dòng rỗng vào predictions 0/0) · FU-542 (i): bộ thử có sẵn 7/7 · FU-488 / docstring: E8 · E9.
- Dữ liệu thật: ba nguồn trang 12/12 khớp nhau 100% (tên đài sau quy chuẩn = lịch theo thứ, 0 ô lệch, 0 ô sai số chữ số) ở cả ba miền — đo nháp trước khi viết.

## 4. Điểm dừng

Bộ cài DỪNG và gỡ về nếu: sha tệp máy chủ lạ trước cài · phụ thuộc khác kho · tải lên / py_compile lỗi · dịch vụ không lên trong 3 phút · Traceback trong 3 phút
đầu · PID không đổi · «Added job» khác lần khởi động trước (19) · khách không còn 401 · có dòng predictions / final_bundles / lottery_results mới sau khởi động
lại · bộ chọn v3 trên máy chủ không đọc được lịch hoặc KHÔNG nhận kết quả DB hôm nay · nội dung dòng cũ 4 bảng khoá lệch.
Sau cài (chạy tự nhiên 15/12): job cào MN 16:30 / MT 17:30 / MB 18:30 có Traceback, `[SCRAPE_V3_ERR]`, `[SCRAPE_V3_LICH]`, hoặc `[SCRAPE_V3_REJECT]` mà trang
các nguồn khớp nhau · DB thiếu đài sau 18:45 ⇒ gỡ về ngay.

## 5. Gỡ về

Bộ cài giữ bản cũ của từng tệp trên máy chủ (đuôi `.pre_539c3_1412_<giờ>`). Lệnh trả lại 4 tệp + khởi động lại + so sha/PID — dòng dưới (kho riêng). ~1 phút.

`python docs/phien_20261206/chi_thi_1412/fu539c3/cai_539c3.py --go-ve`

## 6. Kiểm sau cài (trên thứ đang phục vụ)

Ngay sau cài (bộ cài): sha 4 tệp máy chủ = bản sửa · PID đổi · 19 job · 0 Traceback · health 200 · khách 401 · 0 dòng mới ở predictions / final_bundles /
lottery_results · dòng cũ 4 bảng khoá giữ nguyên · nạp `scraper` trên máy chủ: `_v3_lich` đọc được lịch ba miền và `_chon_ket_qua_v3` NHẬN kết quả DB hôm
nay của từng miền (đưa vào như hai nguồn giống hệt). Chạy tự nhiên 15/12: nhật ký `[SCRAPE_OK] … (concurrent v3) candidates=[…]` ở cả ba miền, DB đủ đài,
giờ DB đủ không muộn hơn thường lệ (`do_gio_db_du.py`). Báo riêng «đã cài» / «đã chạy tự nhiên».
