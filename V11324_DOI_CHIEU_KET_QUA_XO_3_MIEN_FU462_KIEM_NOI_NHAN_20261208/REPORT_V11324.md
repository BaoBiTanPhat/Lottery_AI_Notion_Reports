# V11324 — Đối chiếu kết quả xổ trong DB với hai trang công khai, 60 ngày × 3 miền: 5/395 đài-ngày DB khác mọi nguồn (trình anh, không tự sửa) · FU-462 công cụ dời thêm kiểm nơi nhận (08/12/2026)

> Phiên: 08/12/2026 trưa · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — chỉ đọc DB máy chủ + trang công khai; không sửa DB, không cài.
> Căn cứ: QD-100 điểm 2 (owner 08/12 ~11:32 «Xem xử lý tiếp đi em» + chỉ thị TanPhatAI: «Chuẩn bị đối chiếu MT nguồn thứ hai chỉ đọc») · RM-07 (lộ lỗi ở MT ⇒ rà cả MN · MB).

## 1. Tóm tắt

> PRJ-SELECTION-WINDOW: bản này không tuyên bố hiệu quả bạch thủ nào — chỉ đếm đài-ngày khớp / lệch và món bị dính.

| việc | kết quả |
|---|---|
| đối chiếu DB với minhngoc + xskt, 60 ngày × 3 miền | **5/395 đài-ngày DB khác MỌI nguồn** (miền Nam 3/189 · miền Trung 2/146 · miền Bắc 0/60) — chi tiết `evidence/KET_QUA_DOI_CHIEU_NGUON.md` |
| tác động các đài-ngày sai | xem mục 3; muốn chắc ảnh hưởng tới miền Bắc cùng ngày phải phát lại |
| nguồn thứ ba (xosodaiphat) | trang LƯU TRỮ phân tích ra 0 đài; lượt cào cùng ngày vẫn chạy (nhật ký) ⇒ không phải nguồn hỏng cho lượt thật |
| FU-462 công cụ dời | thêm `--kiem-dich`: băm lại ở nơi nhận = SHA256SUMS + thử mở chỉ đọc (quick_check); tự chạy cuối lượt dời; thử chặn **12/12** — bắt được một lỗi khoá tệp và đã sửa |
| FU-539 | mở: sửa dữ liệu sai + đối soát D-1 — **chờ anh** |

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* — kèm bài TanPhatAI (QD-100); điểm 2: «Chuẩn bị đối chiếu MT nguồn thứ hai chỉ đọc»; QD-100 điểm 6 hồ sơ FU-462: «kiểm băm SHA256 ở nơi nhận · thử mở» | YÊU_CẦU |

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: mục này không tuyên bố hiệu quả — đếm đài-ngày và món dính.

- 2026-10-11 · miền Trung · Khánh Hòa — Giải Đặc Biệt: DB ['718519'] ≠ nguồn ['158572'] (cả 2 nguồn)
- 2026-11-19 · miền Trung · Bình Định — Giải Đặc Biệt: DB ['690583'] ≠ nguồn ['690593'] (cả 2 nguồn)
- 2026-10-18 · miền Nam · Kiên Giang — Giải ba: DB ['20679', '33429'] ≠ nguồn ['20679', '33439'] (cả 2 nguồn)
- 2026-10-23 · miền Nam · Vĩnh Long — Giải tư: DB ['66901', '71114', '71519', '76311', '83511', '87992', '94932'] ≠ nguồn ['66901', '71114', '71519', '76311', '83511', '87962', '94932'] (cả 2 nguồn)
- 2026-11-21 · miền Nam · Bình Phước — Giải ba: DB ['09268', '89817'] ≠ nguồn ['09269', '89817'] (cả 2 nguồn)

Tác động (DB máy chủ, chỉ đọc):

- **2026-10-11 miền Trung Khánh Hòa:** DB ['718519'] ≠ hai nguồn ['158572'] · tail_db trong DB '19' · dòng ghi lúc 2026-10-11T17:30:00.777381+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái không () · chỉ đổi số nháy 19: 2→1, 72: 1→2 · (3) bundle FINAL MT: bạch thủ ['43'] (LOSE) · lô 2 ['43', '91'] (PARTIAL) · lô 3 ['043'] (LOSE) · xiên 2 ['43', '91'] (LOSE) · xiên 3 ['43', '91', '47'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MT: 0/12 dòng có số đổi trạng thái · model_daily_eval: 0/12 dòng · (5) MB cùng ngày: bạch thủ ['81'] (WIN) · lô 2 ['81', '58'] (PARTIAL) — đuôi ĐB sai ['19'] có trong MB: không · đuôi đúng ['72'] có trong MB: không (lượt 17:30 MB cộng điểm đuôi ĐB MT — FU-494; muốn biết số MB có đổi không phải phát lại)
- **2026-11-19 miền Trung Bình Định:** DB ['690583'] ≠ hai nguồn ['690593'] · tail_db trong DB '83' · dòng ghi lúc 2026-11-19T17:30:01.631243+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['83'] (83: DB 1 nháy → đúng 0) · chỉ đổi số nháy 93: 1→2 · (3) bundle FINAL MT: bạch thủ ['35'] (LOSE) · lô 2 ['35', '45'] (LOSE) · lô 3 ['035'] (LOSE) · xiên 2 ['35', '45'] (LOSE) · xiên 3 ['35', '45', '27'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MT: 0/11 dòng có số đổi trạng thái · model_daily_eval: 0/11 dòng · (5) MB cùng ngày: bạch thủ ['83'] (LOSE) · lô 2 ['83', '45'] (LOSE) — đuôi ĐB sai ['83'] có trong MB: ['83'] · đuôi đúng ['93'] có trong MB: không (lượt 17:30 MB cộng điểm đuôi ĐB MT — FU-494; muốn biết số MB có đổi không phải phát lại)
- **2026-10-18 miền Nam Kiên Giang:** DB ['33429'] ≠ hai nguồn ['33439'] · tail_db trong DB '54' · dòng ghi lúc 2026-10-18T16:35:36.041016+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['29', '39'] (29: DB 1 nháy → đúng 0, 39: DB 0 nháy → đúng 1) · (3) bundle FINAL MN: bạch thủ ['79'] (WIN) · lô 2 ['79', '71'] (WIN) · lô 3 ['879'] (LOSE) · xiên 2 ['79', '71'] (LOSE) · xiên 3 ['79', '71', '18'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MN: 0/12 dòng có số đổi trạng thái · model_daily_eval: 0/12 dòng
- **2026-10-23 miền Nam Vĩnh Long:** DB ['87992'] ≠ hai nguồn ['87962'] · tail_db trong DB '51' · dòng ghi lúc 2026-10-23T16:39:39.023294+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['92'] (92: DB 1 nháy → đúng 0) · chỉ đổi số nháy 62: 1→2 · (3) bundle FINAL MN: bạch thủ ['69'] (LOSE) · lô 2 ['69', '59'] (PARTIAL) · lô 3 ['969'] (LOSE) · xiên 2 ['69', '59'] (LOSE) · xiên 3 [] (N/A) ⇒ món dính số đổi trạng thái: không · predictions MN: 0/12 dòng có số đổi trạng thái · model_daily_eval: 0/12 dòng
- **2026-11-21 miền Nam Bình Phước:** DB ['09268'] ≠ hai nguồn ['09269'] · tail_db trong DB '02' · dòng ghi lúc 2026-11-21T16:40:40.626126+07:00 · cờ dò [1] · (1) lô cả miền-ngày: ĐỔI trạng thái ['69'] (69: DB 0 nháy → đúng 1) · chỉ đổi số nháy 68: 3→2 · (3) bundle FINAL MN: bạch thủ ['16'] (LOSE) · lô 2 ['16', '28'] (PARTIAL) · lô 3 ['016'] (LOSE) · xiên 2 ['16', '28'] (LOSE) · xiên 3 ['16', '28', '47'] (LOSE) ⇒ món dính số đổi trạng thái: không · predictions MN: 0/10 dòng có số đổi trạng thái · model_daily_eval: 0/10 dòng

- Đài-ngày chỉ một nguồn có / một nguồn lệch: xem `evidence/KET_QUA_DOI_CHIEU_NGUON.md` mục 3 (không phải lỗi DB).
- Lịch cào cố định MN 16:30 · MT 17:30 · MB 18:30; bộ cào lấy nguồn đầu tiên đủ giải, không đọc lại ⇒ giả thuyết: trang trực tiếp còn hiện số đang quay / chưa
  đính chính ở Giải Đặc Biệt (quay cuối). CHƯA chứng minh — không có trang gốc lúc cào.
- Trang lưu trữ xskt 05/12 trả kết quả 04/12 gắn nhãn 05/12 (DB không nhiễm).

## 4. Hướng xử lý và vì sao chọn

- Dùng đúng hàm của bộ cào đang phục vụ (trùng sha) để đọc trang ⇒ khác biệt là do DỮ LIỆU, không do bộ phân tích khác.
- Hai nguồn độc lập cùng ra một giá trị khác DB ⇒ đủ để gọi là «DB khác mọi nguồn»; KHÔNG tự sửa vì đây là dữ liệu chính thức (kế hoạch A bước 5).
- Kiểm nhật ký dịch vụ trước khi gọi nguồn thứ ba là «hỏng» (RM-13: nguồn đo phải là nguồn production) — đúng là chỉ hỏng ở trang lưu trữ.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| đối chiếu nguồn | chưa có | `q2/doi_chieu_mt_nguon_2.py` (tham số miền) · đầu ra 3 miền | V11324 | thử chặn 3/3 miền |
| soi tác động | — | `q2/soi_tac_dong_dai_lech.py` | V11324 | — |
| rà nguồn 3 miền + nhật ký | — | `q2/kiem_nguon_3_mien.py` | V11324 | — |
| công cụ dời FU-462 | băm trước khi dời, không kiểm sau | `--kiem-dich` + tự chạy cuối `--doi`; đóng kết nối SQLite trong mọi nhánh | V11324 | thử chặn 12/12 (thêm T4b · T4c · T4d) |

## 6. Cổng kiểm

- Không cài, không sửa DB. `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Thử chặn FU-462 lần đầu: kết nối SQLite tới tệp rác không được đóng khi lỗi ⇒ Windows khoá thư mục ⇒ bước trả lại hỏng — sửa (đóng trong `finally`), chạy lại 12/12.
  Lần hỏng để lại một thư mục tạm của bộ thử ở gốc ổ E (một tệp SQLite giả, ~8 KB); lệnh xoá bị bước kiểm an toàn chặn ⇒ anh tự xoá khi tiện.
- Kế hoạch A ghi «lưu nguyên trang»: chỉ lưu bản phân tích + băm trang (dung lượng); muốn tái lập so sánh thì tải lại và so băm.

## 8. Gỡ về

- Không đổi gì đang chạy — không có gì để gỡ.

## 9. Theo dõi tiếp

- **Chờ anh (FU-539):** (1) sửa 5 dòng sai theo hai nguồn (phiếu cài, sau 18:45) · (2) đối soát D-1 hằng ngày chỉ báo · (3) cào lại lần hai (tuỳ chọn).
- Phát lại lượt chốt 17:30 miền Bắc ngày có đuôi ĐB miền Trung sai (nếu anh cần biết chắc số MB có đổi không).
- FU-462: sáng 09/12 chạy kiểm đêm thứ 7 + hồ sơ phạm vi; không dời khi chưa có mã QD.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~11:32 «Xem xử lý tiếp đi em» + chỉ thị (QD-100 điểm 2 · 6) | `SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | bộ cào lấy nguồn đầu tiên đủ giải lúc 16:30 / 17:30 / 18:30, không đọc lại; DB có 5 đài-ngày khác cả hai nguồn | `evidence/KET_QUA_DOI_CHIEU_NGUON.md` |
| `DOC_SAID` | `scraper.scrape_region`: «Tries all 3 sources simultaneously … Returns the first source that produces valid results» | `web/backend/scraper.py` |

TanPhatAI cần làm: ghi FU-539 — 5/395 đài-ngày kết quả xổ trong DB khác mọi nguồn công khai (60 ngày × 3 miền), đề xuất sửa + đối soát D-1 chờ owner;
FU-462 công cụ dời có kiểm nơi nhận (12/12); không có mã đi trước tài liệu.
