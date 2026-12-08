# Đối chiếu kết quả xổ trong DB với trang công khai — 60 ngày × 3 miền (08/12/2026 · QD-100 điểm 2 · kế hoạch A + RM-07)

> Chỉ ĐỌC: DB máy chủ mode=ro · trang kết quả công khai (minhngoc · xskt · xosodaiphat) tải bằng ĐÚNG hàm tải + phân tích của `scraper.py` đang phục vụ (trùng
> sha máy chủ, chạy trên bản chép), nghỉ 2 giây giữa hai yêu cầu, tiêu đề yêu cầu của chính bộ cào. So TỪNG giải (bỏ thứ tự trong cùng giải). Không sửa DB.
> Thước: «không lệch ở N/N đài-ngày trong 60 ngày» chỉ nói về 60 ngày đó, không suy ra toàn lịch sử.
> Phép: `q2/doi_chieu_mt_nguon_2.py --mien <MN|MT|MB>` · tác động: `q2/soi_tac_dong_dai_lech.py --mien <…>` · nguồn: `q2/kiem_nguon_3_mien.py`.

## 1. Kết quả từng miền (đài-ngày)

| miền | đài-ngày | khớp ≥ 2 nguồn | khớp 1 nguồn | lệch 1 nguồn | **DB khác MỌI nguồn** | không nguồn nào có |
|---|---|---|---|---|---|---|
| miền Nam | 189 | 182 | 4 | 0 | **3** | 0 |
| miền Trung | 146 | 141 | 3 | 0 | **2** | 0 |
| miền Bắc | 60 | 59 | 0 | 1 | **0** | 0 |

**DB khác mọi nguồn (5/395 đài-ngày):**

- 2026-10-11 · miền Trung · Khánh Hòa — Giải Đặc Biệt: DB ['718519'] ≠ nguồn ['158572'] (cả 2 nguồn)
- 2026-11-19 · miền Trung · Bình Định — Giải Đặc Biệt: DB ['690583'] ≠ nguồn ['690593'] (cả 2 nguồn)
- 2026-10-18 · miền Nam · Kiên Giang — Giải ba: DB ['20679', '33429'] ≠ nguồn ['20679', '33439'] (cả 2 nguồn)
- 2026-10-23 · miền Nam · Vĩnh Long — Giải tư: DB ['66901', '71114', '71519', '76311', '83511', '87992', '94932'] ≠ nguồn ['66901', '71114', '71519', '76311', '83511', '87962', '94932'] (cả 2 nguồn)
- 2026-11-21 · miền Nam · Bình Phước — Giải ba: DB ['09268', '89817'] ≠ nguồn ['09269', '89817'] (cả 2 nguồn)

Thử chặn (RM-15) mỗi miền: đổi một giải của một đài trong bản DB đem so ⇒ phép ra LỆCH đúng đài đó (ĐẠT cả 3 miền).

## 2. Tác động của các đài-ngày DB sai (chỉ đọc — đếm, không sửa)

- **2026-10-11 miền Trung Khánh Hòa:** DB ['718519'] ≠ hai nguồn ['158572'] · tail_db trong DB '19' · dòng ghi lúc 2026-10-11T17:30:00.777381+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái không () · chỉ đổi số nháy 19: 2→1, 72: 1→2 · (3) bundle FINAL MT: bạch thủ ['43'] (LOSE) · lô 2 ['43', '91'] (PARTIAL) · lô 3 ['043'] (LOSE) · xiên 2 ['43', '91'] (LOSE) · xiên 3 ['43', '91', '47'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MT: 0/12 dòng có số đổi trạng thái · model_daily_eval: 0/12 dòng · (5) MB cùng ngày: bạch thủ ['81'] (WIN) · lô 2 ['81', '58'] (PARTIAL) — đuôi ĐB sai ['19'] có trong MB: không · đuôi đúng ['72'] có trong MB: không (lượt 17:30 MB cộng điểm đuôi ĐB MT — FU-494; muốn biết số MB có đổi không phải phát lại)
- **2026-11-19 miền Trung Bình Định:** DB ['690583'] ≠ hai nguồn ['690593'] · tail_db trong DB '83' · dòng ghi lúc 2026-11-19T17:30:01.631243+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['83'] (83: DB 1 nháy → đúng 0) · chỉ đổi số nháy 93: 1→2 · (3) bundle FINAL MT: bạch thủ ['35'] (LOSE) · lô 2 ['35', '45'] (LOSE) · lô 3 ['035'] (LOSE) · xiên 2 ['35', '45'] (LOSE) · xiên 3 ['35', '45', '27'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MT: 0/11 dòng có số đổi trạng thái · model_daily_eval: 0/11 dòng · (5) MB cùng ngày: bạch thủ ['83'] (LOSE) · lô 2 ['83', '45'] (LOSE) — đuôi ĐB sai ['83'] có trong MB: ['83'] · đuôi đúng ['93'] có trong MB: không (lượt 17:30 MB cộng điểm đuôi ĐB MT — FU-494; muốn biết số MB có đổi không phải phát lại)
- **2026-10-18 miền Nam Kiên Giang:** DB ['33429'] ≠ hai nguồn ['33439'] · tail_db trong DB '54' · dòng ghi lúc 2026-10-18T16:35:36.041016+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['29', '39'] (29: DB 1 nháy → đúng 0, 39: DB 0 nháy → đúng 1) · (3) bundle FINAL MN: bạch thủ ['79'] (WIN) · lô 2 ['79', '71'] (WIN) · lô 3 ['879'] (LOSE) · xiên 2 ['79', '71'] (LOSE) · xiên 3 ['79', '71', '18'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MN: 0/12 dòng có số đổi trạng thái · model_daily_eval: 0/12 dòng
- **2026-10-23 miền Nam Vĩnh Long:** DB ['87992'] ≠ hai nguồn ['87962'] · tail_db trong DB '51' · dòng ghi lúc 2026-10-23T16:39:39.023294+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['92'] (92: DB 1 nháy → đúng 0) · chỉ đổi số nháy 62: 1→2 · (3) bundle FINAL MN: bạch thủ ['69'] (LOSE) · lô 2 ['69', '59'] (PARTIAL) · lô 3 ['969'] (LOSE) · xiên 2 ['69', '59'] (LOSE) · xiên 3 [] (N/A) ⇒ món dính số đổi trạng thái: không · predictions MN: 0/12 dòng có số đổi trạng thái · model_daily_eval: 0/12 dòng
- **2026-11-21 miền Nam Bình Phước:** DB ['09268'] ≠ hai nguồn ['09269'] · tail_db trong DB '02' · dòng ghi lúc 2026-11-21T16:40:40.626126+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['69'] (69: DB 0 nháy → đúng 1) · chỉ đổi số nháy 68: 3→2 · (3) bundle FINAL MN: bạch thủ ['16'] (LOSE) · lô 2 ['16', '28'] (PARTIAL) · lô 3 ['016'] (LOSE) · xiên 2 ['16', '28'] (LOSE) · xiên 3 ['16', '28', '47'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MN: 0/10 dòng có số đổi trạng thái · model_daily_eval: 0/10 dòng

Ghi chú: muốn biết chắc số miền Bắc cùng ngày có đổi hay không khi đuôi ĐB miền Trung đúng, phải PHÁT LẠI lượt chốt 17:30 MB của ngày đó — chưa làm.

## 3. Các đài-ngày chỉ một nguồn có / một nguồn lệch (không phải lỗi DB)

- 2026-12-05 miền Trung Quảng Ngãi: KHOP_MOT (trùng ['minhngoc'])
- 2026-12-05 miền Trung Đà Nẵng: KHOP_MOT (trùng ['minhngoc'])
- 2026-12-05 miền Trung Đắk Nông: KHOP_MOT (trùng ['minhngoc'])
- 2026-12-05 miền Nam Bình Phước: KHOP_MOT (trùng ['minhngoc'])
- 2026-12-05 miền Nam Hậu Giang: KHOP_MOT (trùng ['minhngoc'])
- 2026-12-05 miền Nam Long An: KHOP_MOT (trùng ['minhngoc'])
- 2026-12-05 miền Nam TP. HCM: KHOP_MOT (trùng ['minhngoc'])
- 2026-12-05 miền Bắc Nam Định: LECH_MOT_NGUON (trùng ['minhngoc'])

## 4. Nguồn — trang lưu trữ và lượt cào cùng ngày

| miền | ngày | đài DB | minhngoc | xskt | xosodaiphat |
|---|---|---|---|---|---|
| MN | 2026-12-07 | 3 | 3 | 3 | 0 ✗ |
| MN | 2026-12-06 | 3 | 3 | 3 | 0 ✗ |
| MN | 2026-12-05 | 4 | 4 | 3 ✗ | 0 ✗ |
| MT | 2026-12-07 | 2 | 2 | 2 | 0 ✗ |
| MT | 2026-12-06 | 3 | 3 | 3 | 0 ✗ |
| MT | 2026-12-05 | 3 | 3 | 2 ✗ | 0 ✗ |
| MB | 2026-12-07 | 1 | 1 | 1 | 0 ✗ |
| MB | 2026-12-06 | 1 | 1 | 1 | 0 ✗ |
| MB | 2026-12-05 | 1 | 1 | 1 | 0 ✗ |

MN: minhngoc 3/3 ngày đủ đài · xskt 2/3 ngày đủ đài · xosodaiphat 0/3 ngày đủ đài
MT: minhngoc 3/3 ngày đủ đài · xskt 2/3 ngày đủ đài · xosodaiphat 0/3 ngày đủ đài
MB: minhngoc 3/3 ngày đủ đài · xskt 3/3 ngày đủ đài · xosodaiphat 0/3 ngày đủ đài
trang LƯU TRỮ (ngày đã qua) — nguồn không phân tích được đủ đài ở cả 3 ngày: xosodaiphat MB, xosodaiphat MN, xosodaiphat MT
nhật ký dịch vụ (giữ từ 2026-12-01) — nguồn THẮNG lượt cào CÙNG NGÀY, số ngày:
  MN: xsdp 1 ngày · xskt 5 ngày
  MT: minhngoc 2 ngày · xsdp 3 ngày · xskt 4 ngày
  MB: xsdp 2 ngày · xskt 4 ngày

KIEM_NGUON_3_MIEN=XONG · xosodaiphat thắng lượt cùng ngày: MN 1 ngày · MT 3 ngày · MB 2 ngày ⇒ lỗi 0 đài chỉ ở trang LƯU TRỮ, không phải trang cùng ngày production dùng

- Trang LƯU TRỮ (ngày đã qua) của xosodaiphat tải được nhưng bộ phân tích ra 0 đài; nhật ký dịch vụ cho thấy ở lượt cào CÙNG NGÀY (production) nguồn này vẫn thắng
  một số ngày ⇒ không phải «nguồn hỏng» cho lượt chạy thật; chỉ ảnh hưởng việc cào bù ngày cũ (còn hai nguồn kia).
- Trang lưu trữ xskt ngày 05/12 (thứ Bảy) trả kết quả thứ Sáu 04/12 (Gia Lai · Ninh Thuận) nhưng bộ phân tích gắn nhãn 05/12. DB không bị nhiễm (bảng 21 ô: 8 tuần
  không có đài lạ), nhưng đây là rủi ro cần phép canh khi thiết kế đối soát.

## 5. Vì sao có thể sai (giả thuyết — CHƯA chứng minh)

Lịch cào cố định MN 16:30 · MT 17:30 · MB 18:30; bộ cào lấy nguồn ĐẦU TIÊN trả về đủ giải và không đọc lại lần hai. Các dòng sai được ghi ngay lúc lịch chạy
(xem giờ ghi ở mục 2). Giải Đặc Biệt quay CUỐI — trang trực tiếp có thể còn hiện số đang quay / chưa đính chính. Muốn chứng minh phải có trang gốc lúc cào (không lưu).

## 6. Đề xuất — chờ anh (dữ liệu chính thức: agent không tự sửa)

1. **Sửa 5 dòng sai** theo giá trị hai nguồn công khai trùng nhau: phiếu cài 6 mục, ghi lại giá trị cũ trong báo cáo, sửa qua đúng hàm ghi kết quả, kiểm lại
   các bảng dùng đuôi (mục 2 cho thấy không món FINAL / /choi / dòng chấm nào đổi trạng thái), cài sau 18:45.
2. **Đối soát D-1 tự động (chỉ báo, không tự sửa):** mỗi sáng so kết quả hôm qua với hai nguồn công khai (đúng phép này, kèm canh tên đài theo lịch thứ); lệch ⇒ cảnh
   báo trên /monitoring. Đây là việc mới chạy hằng ngày ⇒ cần anh duyệt.
3. **Cào lại lần hai (tuỳ chọn):** sau lần cào đầu ~10 phút đọc lại một nguồn KHÁC; khác ⇒ chưa đặt cờ dò, cào lại. Đổi luồng cào ⇒ cần anh duyệt + phiếu cài.
