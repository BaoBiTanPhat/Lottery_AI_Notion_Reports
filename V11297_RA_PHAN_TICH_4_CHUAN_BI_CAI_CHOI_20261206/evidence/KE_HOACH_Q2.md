# Q2 — KẾ HOẠCH HỌC LẠI 3 MODEL MB TRÊN BẢN CHÉP (chờ anh xác nhận quyền) · 06/12/2026

> Theo chỉ thị 3 bài TanPhatAI (owner chuyển 06/12 ~15:55): «chuẩn bị kế hoạch học ba model trên bản sao, chờ Owner xác nhận quyền; làm rõ đúng tên đài/giải,
> thời điểm model đọc và chống rò dữ liệu; không chạm model hoặc output production». **CHƯA CHẠY GÌ.** Mục tiêu: kiểm cách học và cách chốt có cùng nghĩa
> không (Q2 · lớp 1.04) — **không** phải thử nghiệm nâng tỉ lệ trúng (QD-085 G1), **không** thay model đang chạy.

## 1. Đã kiểm xong (chỉ đọc, 90 ngày 07/09 → 05/12)

| điều kiện | kết quả | phép đo |
|---|---|---|
| MT ngày D về hệ thống TRƯỚC lượt ML MB `rerun_post_mt` | 90/90 (trung bình 20 giây, tối đa 42); lượt MB xong trước 17:58 90/90 | `gio_mt_ve.py` |
| đủ đài + đủ 18 giải mỗi đài, ghi trước lượt MB | MN 283 · MT 218 dòng đài — 0 lệch | `du_dai_mt.py` |
| **đúng TÊN đài theo lịch đài chuẩn có phiên bản** (`_v11180_lich_dai.py`, MN/MT đọc bằng AST từ scheduler.py) | MN 90/90 · MT 90/90 (sau chuẩn hoá tên như production; 13 ngày Thứ Ba lịch ghi «Bà Rịa - Vũng Tàu» = tên DB «Vũng Tàu» — cùng đài) | `ten_dai_theo_lich.py` |
| model MB đọc gì | TOÀN BỘ giải (`prizes_json`) của mọi đài MN và MT ngày D (`meta_data_collector.py:205-260`); **[ĐÍNH CHÍNH V11299 — câu trên SAI: ba model cây của MB chỉ đọc giải **MT** ngày D (`_ADJACENT_REGIONS['MB'] = ['MT']`, `meta_data_collector.py:133-137`) qua MỘT đặc trưng `cross_region_momentum` trên 28 (lượt chạy lại MB truyền `include_same_day_cross=True`, `scheduler.py:6320-6333`); LSTM MB cộng +0,05 cho đuôi giải ĐB MT (`lstm_predict.py:188-203`) — cả hai số LSTM MB trùng đuôi ĐB MT 26–30/30 ngày mỗi tháng từ 04/2026 (`docs/phien_20261206/ml_giai_doan/do_lstm_vong_db_out.txt`); MN ngày D KHÔNG vào lượt cuối của MB. Quyết định đã dựa vào: không có (Q2 còn chờ anh) — phạm vi Q2 thu lại chỉ còn MT(D)]** chốt thứ tự xổ V10667: miền xổ sau (MB) không bao giờ lấy ngày D | đọc mã |
| giờ ghi có tin được không | bảng chỉ ghi bằng `INSERT OR REPLACE … created_at = vn_now()` (`database.py:2370`), không có UPDATE ⇒ created_at là giờ ghi cuối; ghi lại sau lượt MB sẽ lộ ra (0 lần) | đọc mã |
| MT thiếu / về muộn | MT không về ⇒ không có lượt `rerun_post_mt`, MB giữ phiếu lượt `rerun_post_mn` (có MN ngày D); MT về sau 17:58 ⇒ FINAL đã khoá — 0 lần trong 90 ngày | `scheduler.py:6110` |

## 2. Còn hở (nêu thẳng)

- **Nội dung từng giải chưa đối chiếu chéo nguồn:** bộ cào chạy 3 nguồn song song, **nguồn về trước thắng, không so giá trị** (bản đồ lớp 1.29 · `scraper.py:924-1045`).
  Muốn kiểm phải đọc lại kết quả của nguồn thứ hai cho các ngày cũ (truy cập trang ngoài) — **đề xuất làm riêng nếu anh cho phép**, không gộp vào Q2.
- Cách học hiện tại dùng MT < D (đặc trưng chéo `include_same_day=False` lúc học) trong khi lúc chốt dùng MT ≤ D — đây chính là chỗ Q2 hỏi.

## 3. Kế hoạch khi anh cho phép (bản chép, không chạm production)

1. **Nơi chạy:** bản chép trên máy chủ trong thư mục tạm riêng (máy dev không có thư viện ML), ưu tiên thấp (`nice -n 19`), **ngoài giờ cấm** (sau 18:45 hoặc trước
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
2. **Hai nhánh, cùng hạt giống cố định, cùng mốc dữ liệu:** (G) học như hiện nay (MT < D) · (S) học MB với MT ≤ D (bộ thu dữ liệu học đặt `include_same_day_cross`
   cho MB). Khác biệt giữa G và S chỉ do cách học — không do ngẫu nhiên (bản đồ lớp 1.09: học lại hiện không cố định hạt giống).
3. **Chống rò:** phép máy kiểm mọi mẫu học ngày d chỉ dùng dòng MN/MT ngày ≤ d và MB ngày < d (chốt V10667), nhãn = kết quả MB ngày d.
4. **So theo thời gian:** tập so = các ngày SAU mốc dữ liệu học (chưa dùng để chọn gì). Đo: (a) đặc trưng lúc chốt có cùng nghĩa/phân bố với lúc học không;
   (b) số MB đổi bao nhiêu (đếm 2 số · 5 thẻ FINAL khi dựng lại bundle). **Không chấm trúng/trượt để chọn** (QD-085 G1); nếu anh muốn xem tỉ lệ trúng thì chỉ báo
   kèm nền đúng thước, độ bất định, n cần (RM-03 · RM-18) và ghi rõ không phải căn cứ chọn.
5. **Lưu riêng** (`docs/phien_YYYYMMDD/q2/`), không ghi DB/model production, không phát số chính thức; báo cả khi kết quả xấu hoặc chưa đủ mẫu; **không tự triển khai**
   model mới — muốn dùng phải có mã QD riêng + phiếu cài.

**Câu hỏi:** anh cho phép chạy bước 1–5 trên bản chép? (có / không / để sau). Và có muốn làm riêng phép kiểm chéo nội dung giải với nguồn thứ hai không?
