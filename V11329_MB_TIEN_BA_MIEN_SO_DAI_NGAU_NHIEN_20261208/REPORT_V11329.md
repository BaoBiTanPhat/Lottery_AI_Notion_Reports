# V11329 — Owner «MB vẫn tệ quá tệ»: tiền ba miền 01/08 → 08/12 so với dải chọn số ngẫu nhiên — MB trong dải may rủi; vì sao MB TRÔNG tệ hơn (08/12/2026)

> Phiên: 08/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — chỉ đọc DB máy chủ (mode=ro) bằng đúng hàm công cụ G6
> `web/backend/_v11212_tong_ket.py` (sha kho = máy chủ `6181f996e4d00ac0`). Không cài, không đổi cách chọn số (QD-085 G1), không chấm model.

## 1. Tóm tắt

> PRJ-SELECTION-WINDOW: mọi lượt cược tính SAU lúc chọn số (bundle trước hạn §55 · số khoá /choi trước giờ xổ) — đo ngoài cửa sổ chọn; bản này không tuyên bố
> bạch thủ hay cách chọn nào hơn — chỉ đặt tiền thật cạnh dải tiền của chọn số ngẫu nhiên.

> ⚠ **ĐÍNH CHÍNH RL-115 — chữ «tiền thật» ở đây và cột «thật» các bảng dưới (V11331, 09/12/2026):** đó là tiền TÍNH LẠI từ số đã chọn (bundle chốt trước hạn · số khoá /choi trước giờ xổ) và kết quả xổ trong DB, theo mức cược GIẢ ĐỊNH của thước G6 (50 điểm/số/đài · MN/MT 18.000đ · MB 27.000đ một điểm · nháy trả 98.000đ) — **không phải** lời/lỗ thực tế của anh (phép này không đọc sổ /pnl-tracker anh tự nhập). «Thật» ở đây chỉ có nghĩa là kết quả đã xảy ra, đối lại với dải chọn số ngẫu nhiên. Chi tiết: sổ rút lại (kho riêng) RL-115.

- **MB 7 ngày (02 → 08/12) đúng là tệ:** bạch thủ trắng cả 7 ngày (ngẫu nhiên ~1,7 ngày có trúng) — **chuỗi trắng 8 ngày** tính
  tới 08/12; tiền bạch thủ -9,4tr (z -1,38); /choi -4,2tr
  (z -0,41). MN · MT cùng tuần dương (+13,2tr · +13,5tr ở /choi).
- **Nhưng vẫn trong dải may rủi:** chuỗi trắng ≥ 8 ngày của bạch thủ MB xảy ra 11,4% thời gian với chọn số ngẫu nhiên; và vì anh nhìn miền TỆ NHẤT
  sau khi thấy số, câu đúng là «có miền nào tệ cỡ này» ⇒ 23% (7 ngày) · 45% (từ 25/11).
- **Vì sao MB luôn TRÔNG tệ hơn — do cấu trúc vé, không do tay chọn:** MB 27 giải/ngày (MN 54–72 · MT 36–54) ⇒ chọn số ngẫu nhiên MB trắng
  **76%** số ngày (MN 57% · MT 65%); 7 ngày liền trắng MB 15,0% (MN 1,9%). Cùng kỳ vọng −2%, MB thua nhiều ngày hơn
  nhưng ngày trúng trả đậm hơn.
- **Cùng một cách chọn, MB lên xuống theo tháng:** tháng 10 bạch thủ MB +31,6tr (z +2,30 —
  miền tốt nhất); cả 130 ngày bạch thủ MB **+20,5tr** — vẫn là miền tốt nhất ba miền (MN -15,3tr ·
  MT -24,7tr); /choi MB -28,9tr (z -0,61). Cả 6 khung (3 miền ×
  bạch thủ · /choi) nằm trong dải 90% của chọn ngẫu nhiên — `evidence/bieu_do_tien_ba_mien.png`.
- **MN · MT «còn được» cũng là may:** từ 25/11, /choi MN +1,9tr — bỏ 1 ngày lời đậm nhất còn -5,2tr; MT +22,1tr — bỏ 2 ngày
  còn +6,6tr.
- **Chốt:** không có lỗi riêng ở đường MB (kết quả xổ MB 0/60 lệch — V11324; lượt MB 08/12 chạy đúng mã đã cài — V11326); không có cách chọn số nào đổi được kỳ vọng
  −2% (V11212 — 90 phép trên 7 năm). Đòn bẩy tiền duy nhất là MỨC cược — việc anh tự quyết (QD-085 G5).

> ⚠ **ĐÍNH CHÍNH RL-115 — câu «Chốt» ngay trên nói rộng hơn phép đo (V11331, 09/12/2026):** ① «không có lỗi riêng ở đường MB» SAI — hai bằng chứng dẫn (kết quả xổ MB 0/60 lệch · lượt MB 08/12 chạy đúng mã đã cài) không kiểm logic đường MB, và FU-494 (MB) đang mở, chưa sửa: lượt chốt 17:30 MB — LSTM cộng tay +0,05 cho 2–3 đuôi ĐB MT cùng ngày; 3 ML học MT tới D-1, lượt chốt nạp MT(D); bạch thủ MB trùng đuôi ĐB MT cùng ngày 23/130 ngày (17,7%; chọn ngẫu nhiên 2,4%) (`tac_dong_rong_fu539_out.txt` §3, V11325); 19/11 đuôi ĐB Bình Định ghi sai 83 (đúng 93) lúc 17:30:01 ⇒ bundle MB 17:31:21 bạch thủ 83 — chưa phát lại nên chưa chứng minh nhân quả. Câu đúng: chưa kiểm đường MB; đường MB có cơ chế riêng chưa xử lý (FU-494). ② «không có cách chọn số nào đổi được kỳ vọng −2%» THIẾU ĐIỀU KIỆN — đúng là NẾU kết quả xổ ngẫu nhiên đều và độc lập thì mọi cách chọn có cùng kỳ vọng; −2,0% là theo bảng giá G6 (giá / tỉ lệ trả nơi chơi khác thì mức thiệt khác); V11212 (90 phép đăng ký trước, 305.667 giải 2020–2026: 0/42 chiến thuật khai thác được, 16 loại trừ ở mức hoà vốn) không bác được giả định đó — chưa thấy cách nào thoát −2%, không chứng minh tuyệt đối là không có. «Đòn bẩy tiền duy nhất là mức cược» chỉ đúng trong cùng điều kiện đó. Chuỗi trắng 8 ngày P 11,4% chỉ cho biết dao động ngẫu nhiên sinh ra được chuỗi này, không chứng minh nguyên nhân là may. Chi tiết: sổ rút lại (kho riêng) RL-115.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~19:16 | *"Tới tời điểm hieenh tại có phát hiện , chốt được gì không em? xử lý cho xong đi em, mấy ngày nay MT và MN thì còn được được MB vẫn tệ quá tệ"* | HỎI · YÊU_CẦU |

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: các bảng dưới đếm tiền / ngày trúng của số ĐÃ chọn trước giờ xổ; không so cách chọn nào hơn.

**7 ngày gần nhất (02/12 → 08/12):**

| sản phẩm | miền | ngày | thật | kỳ vọng ngẫu nhiên ± 1 độ lệch | z | ngày có trúng (ngẫu nhiên) |
|---|---|---|---|---|---|---|
| bạch thủ | MN | 7 | +14,5tr | -0,4tr ± 9,7tr | +1,54 | 5 (~3,0) |
| bạch thủ | MT | 7 | +9,2tr | -0,3tr ± 8,5tr | +1,11 | 5 (~2,5) |
| bạch thủ | MB | 7 | -9,4tr | -0,2tr ± 6,7tr | -1,38 | 0 (~1,7) |
| lô 2 số | MN | 7 | +14,3tr | -0,8tr ± 13,7tr | +1,11 | 7 (~4,8) |
| lô 2 số | MT | 7 | +13,5tr | -0,6tr ± 12,0tr | +1,18 | 6 (~4,1) |
| lô 2 số | MB | 7 | -4,2tr | -0,4tr ± 9,4tr | -0,41 | 3 (~2,9) |
| /choi | MN | 6 | +13,2tr | -0,3tr ± 8,8tr | +1,54 | 4 (~2,5) |
| /choi | MT | 7 | +13,5tr | -0,6tr ± 12,0tr | +1,18 | 6 (~4,1) |
| /choi | MB | 7 | -4,2tr | -0,4tr ± 9,4tr | -0,41 | 3 (~2,9) |

**Từ khi nạp tiền (25/11 → 08/12):**

| sản phẩm | miền | ngày | thật | kỳ vọng ngẫu nhiên ± 1 độ lệch | z | ngày có trúng (ngẫu nhiên) |
|---|---|---|---|---|---|---|
| bạch thủ | MN | 14 | -0,4tr | -0,8tr ± 13,7tr | +0,03 | 6 (~6,1) |
| bạch thủ | MT | 14 | +18,4tr | -0,6tr ± 12,1tr | +1,58 | 9 (~4,9) |
| bạch thủ | MB | 14 | -9,1tr | -0,4tr ± 9,5tr | -0,92 | 2 (~3,3) |
| lô 2 số | MN | 14 | -10,6tr | -1,6tr ± 19,3tr | -0,47 | 9 (~9,5) |
| lô 2 số | MT | 14 | +12,3tr | -1,2tr ± 17,0tr | +0,80 | 10 (~8,1) |
| lô 2 số | MB | 14 | -13,3tr | -0,8tr ± 13,3tr | -0,94 | 5 (~5,9) |
| /choi | MN | 12 | +1,9tr | -0,6tr ± 12,4tr | +0,21 | 5 (~5,0) |
| /choi | MT | 14 | +22,1tr | -1,2tr ± 17,0tr | +1,37 | 11 (~8,1) |
| /choi | MB | 14 | -5,7tr | -0,7tr ± 12,9tr | -0,39 | 6 (~5,5) |

**Cả 01/08 → 08/12 (130 ngày):**

| sản phẩm | miền | ngày | thật | kỳ vọng ngẫu nhiên ± 1 độ lệch | z | ngày có trúng (ngẫu nhiên) |
|---|---|---|---|---|---|---|
| bạch thủ | MN | 130 | -15,3tr | -7,4tr ± 41,8tr | -0,19 | 60 (~56,3) |
| bạch thủ | MT | 130 | -24,7tr | -5,7tr ± 36,8tr | -0,52 | 45 (~45,9) |
| bạch thủ | MB | 130 | +20,5tr | -3,5tr ± 28,9tr | +0,83 | 37 (~30,9) |
| lô 2 số | MN | 130 | -1,2tr | -14,7tr ± 58,9tr | +0,23 | 98 (~88,3) |
| lô 2 số | MT | 130 | -15,1tr | -11,4tr ± 51,7tr | -0,07 | 77 (~75,4) |
| lô 2 số | MB | 130 | -12,9tr | -7,0tr ± 40,6tr | -0,14 | 56 (~54,7) |
| /choi | MN | 111 | -5,7tr | -6,0tr ± 37,7tr | +0,01 | 48 (~46,5) |
| /choi | MT | 117 | +45,2tr | -9,3tr ± 46,8tr | +1,16 | 68 (~62,8) |
| /choi | MB | 118 | -28,9tr | -6,0tr ± 37,5tr | -0,61 | 48 (~46,9) |

> ⚠ **ĐÍNH CHÍNH RL-115 — cột «ngày» của /choi (111/117/118) khác bạch thủ · lô 2 (130), chưa nêu lý do (V11331, 09/12/2026):** đã tra (`choi_thieu_ngay_out.txt`, V11331, DB máy chủ chỉ đọc): MN thiếu 19 ngày = 19 thứ Bảy, luật nghỉ T7 MN (V10781 E5 — /choi không khoá vốn ngày đó); MT 13 · MB 12 ngày = khoá sau giờ xổ (MT 4 · MB 7, riêng MB tuần 24–30/08 khoá ~18:31) bị thước loại theo PRJ-SELECTION-WINDOW + không có dòng khoá (MT 9 · MB 5) — tất cả trong 01/08 → 10/10, thời kỳ đổi phương pháp; từ 11/10 MT · MB đủ ngày. Mỗi z vẫn đúng trên chính tập ngày của nó; so /choi với bạch thủ cùng miền là so hai tập ngày khác nhau. Chi tiết: sổ rút lại (kho riêng) RL-115.

- Ô tháng 8 · 9 · 10 · 11 × 3 miền × 3 sản phẩm = 36 ô; có 3 ô |z| > 2 (tháng 9 MT bạch thủ z -2,22 · tháng 10 MB bạch thủ z +2,30 · tháng 10 MT /choi z +2,11) — cả âm lẫn dương; chọn ngẫu nhiên thuần cũng sinh ra khoảng
  1–2 ô (các ô không độc lập — đọc như ước lượng). Không miền nào lệch bền một phía.
- Giải phẫu từ 25/11 (bỏ ngày lời đậm nhất): /choi MN +1,9tr → -5,2tr → -12,3tr · MT +22,1tr → +12,8tr →
  +6,6tr · MB -5,7tr → -7,9tr → -10,1tr; ngày lời MN 5/12 · MT 9/14 · MB 6/14.
- Cấu trúc (chọn số ngẫu nhiên, bạch thủ): MN P(trúng ≥1 nháy) 43,3% · MT 35,3% · MB 23,8%; P(≥4/7 ngày trắng) MN 64% · MT 79% ·
  MB 94%.

## 4. Hướng xử lý và vì sao chọn

- Không mở thử nghiệm / model / luật mới cho MB: mục tiêu «nâng tỉ lệ trúng» đã đóng (QD-085 G1; V11212); đổi cách chọn không đổi kỳ vọng −2%.
- Trả lời bằng TIỀN, cạnh dải tiền của chọn ngẫu nhiên + biểu đồ cộng dồn ngay lần đầu (cách owner xét — 01/12); tính cả hiệu ứng «chọn miền tệ nhất sau khi thấy số».
- Theo dõi tiếp bằng G6 (cron 20:30 ngày 1 hằng tháng), không mở phiên đo sâu hằng ngày.

> ⚠ **ĐÍNH CHÍNH RL-115 — mục 4 (V11331, 09/12/2026):** «đổi cách chọn không đổi kỳ vọng −2%» cùng điều kiện như câu «Chốt» (đúng nếu xổ ngẫu nhiên đều; V11212 không bác được giả định đó, không chứng minh tuyệt đối). «Không mở thử nghiệm / model / luật mới cho MB» GIỮ — căn cứ QD-085 G1, không dựa câu sai. «Không mở phiên đo sâu» BỎ cho MB: mở audit đường MB đầu-cuối chỉ đọc (MT → model / prompt → guard / strength → combo → FINAL) + phát lại 19/11 trên bản chép, nhãn phản thực tế (V11331). Chi tiết: sổ rút lại (kho riêng) RL-115.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| đo tiền ba miền | G6 01/12 (tới 30/11) | `mb_0812/tien_ba_mien.py` (01/08 → 08/12, hàm G6 trên DB máy chủ) | V11329 | `tien_ba_mien_out.txt` TIEN_BA_MIEN=XONG |
| biểu đồ | — | `mb_0812/bieu_do_tien.py` ⇒ `bieu_do_tien_ba_mien.png` | V11329 | xem ảnh trước khi gửi |

## 6. Cổng kiểm

- Không cài (không áp dụng phiếu cài). `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Không áp dụng — phép đo chạy một lần, số khớp soát tay từng ngày MB 25/11 → 08/12.

## 8. Gỡ về

- Không đổi gì đang chạy. Gỡ = revert commit.

## 9. Theo dõi tiếp

- G6 lượt 20:30 ngày 01/01/2027 (tháng 12) — theo dõi như thường lệ.
- Các mục chờ anh quyết (không đổi): FU-539 (hạn 10/12) · FU-538 · FU-540 · Q12 từng mục (hạn 13/12) · FU-524 · FU-523 · FU-533 · FU-462 (sáng 09/12).
- 05:00 · 18:05 ngày 09/12: lượt chạy thật đầu tiên của đợt cài tối (V11328).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~19:16 «Tới tời điểm hieenh tại có phát hiện , chốt được gì không em? xử lý cho xong đi em, mấy ngày nay MT và MN thì còn được được MB vẫn tệ quá tệ» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | tiền tính bằng hàm `_v11212_tong_ket.py` (sha khớp máy chủ) trên DB máy chủ chỉ đọc; 130 ngày × 3 miền | `evidence/tien_ba_mien_out.txt` · `evidence/bieu_do_tien_ba_mien.png` |
| `DOC_SAID` | V11212 «không có cách chọn đổi được −2%» · G6 01/12 «trong ±1 độ lệch» — khớp số mới (6/6 khung trong dải 90%) | `docs/CURRENT_TRUTH_SSOT.md` (V11212) |

> ⚠ **ĐÍNH CHÍNH RL-115 — dòng `DOC_SAID` trên và dòng «TanPhatAI cần làm» dưới (V11331, 09/12/2026):** «không lỗi riêng ở đường MB» rút lại (FU-494 đang mở — xem đính chính ở mục 1); câu V11212 về −2% đúng khi kèm điều kiện xổ ngẫu nhiên đều (V11212 không bác được, không chứng minh tuyệt đối); tiền trong báo cáo này là tiền tính theo mức cược giả định G6, không phải lời/lỗ thực tế. Chi tiết: sổ rút lại (kho riêng) RL-115.

TanPhatAI cần làm: ghi V11329 — owner hỏi «MB vẫn tệ»: MB 7 ngày bạch thủ trắng (8 ngày liền, P 11,4% dưới chọn ngẫu nhiên; có miền tệ cỡ này 23%),
130 ngày MB bạch thủ vẫn tốt nhất ba miền (+20,5tr); cả 6 khung trong dải 90% ngẫu nhiên; MB trông tệ hơn vì 27 giải/ngày (trắng 76% số ngày);
không lỗi riêng ở đường MB; không mở thử nghiệm (QD-085 G1); không có mã đi trước tài liệu.
