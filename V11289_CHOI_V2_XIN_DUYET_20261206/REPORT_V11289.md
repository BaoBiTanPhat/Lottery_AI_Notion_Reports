# V11289 — /choi v2 xin duyệt: hiện số cược phụ + dấu ✓/✗ trúng/trật (chỉ đổi hiển thị, phiếu cài sẵn) · mẫu «hai lựa chọn» + luật chấm 3 càng · lỗi sẵn có: nhãn khuyến nghị tính lại sau giờ xổ (06/12/2026)

> Phiên: 06/12/2026 rạng sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — đề xuất + ảnh dựng bằng mã thật của trang + số thật; phép
> máy chạy được; kiểm trước trên máy chủ (chỉ đọc). **CHƯA cài** — chờ owner duyệt ảnh (QD-086 C4).

## 1. Tóm tắt

- **/choi v2 (FU-526) — xin anh duyệt ảnh `anh_choi.png`.** Chỉ sửa MỘT tệp tĩnh `choi.html` (+142 −11 dòng), không khởi động lại, không đổi số / bundle / kết quả /
  quyền. SAU: (a) số hôm trước có dấu ✓ (×nháy) / ✗ từng số + dòng «kết quả ngày DD/MM»; (b) số hôm nay thêm dấu từng số (trước giờ xổ ⏳); (c) cược phụ LUÔN có số —
  bundle hôm nay hoặc bundle gần nhất kèm nhãn ngày — và dấu dò (✓ · ✗ · ⏳ chưa dò · — không áp dụng · ? không đọc được); (d) dòng «Cách dò ✓/✗» ghi đúng luật chấm;
  (e) lượt làm mới 60 giây không đóng khối cược phụ đang mở. Ảnh có 4 khối: ① 00:30 06/12 (đúng lúc anh chụp) · ② 21:00 05/12 (đã dò) · ③ 16:20 05/12 (hôm nay mới có
  MN) · ④ nền sáng.
- **Kiểm:** `KIEM_CHOI=DAT` (K1–K6: 38 ca trạng thái × hiển thị · 9 kịch bản tải — treo, về muộn, lỗi mạng, HTTP 500, 401 …) · thử chặn **12/12** · bộ dò độc lập
  `KIEM_DOI_NGHICH_KQ=DAT` (mọi dấu trong ảnh khớp kết quả xổ thật) · kiểm trước máy chủ `KIEM_TRUOC_CHOI=DAT` (bản đang chạy = kho · khách 401 ở `/choi`, bảng vốn,
  bundle). Tác nhân kiểm đối nghịch tìm **8 lỗi** ở bản đầu và đã sửa — nặng nhất: số cược phụ gần như **vô hình ở nền sáng** (chữ xám #cbd5e1 trên nền trắng) và một
  lệnh tải phụ bị treo có thể làm cả bảng vốn đứng «Đang tải».
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  gỡ về dưới 1 phút.
- **3 càng — điều anh cần biết:** hệ chấm «3 số cuối của BẤT KỲ giải nào ở mọi đài» — khớp lời anh 26/06/2026 00:45 «… 3 CÀNG ĐANG NƠI LỎNG LÀ 3 CHỮ SỐ XUẤT HIỆN Ở BẤT KỲ GIẢI NÀO CỦA ĐÀI MIỀN NHA EM» (`docs/tong_ket_20261129/gd03/gd03.md:416`;
  03/09 anh nói thêm «3 càng anh đang xây dựng với số đuôi bạch thủ»). [PRJ-SELECTION-WINDOW-001: cố ý trích MỘT cửa sổ 31 ngày chỉ để minh hoạ hai cách chấm — KHÔNG phải tuyên bố hiệu quả; thước dài đủ bộ: lane_choi.md:323] Đo 05/11–05/12: **7/93** miền-ngày 3 càng hiện ✓ (MN 5 · MT 2) — **cả 7 đều KHÔNG trúng giải
  đặc biệt**. Hai kiểu chấm **không so với nhau được** (nền ngẫu nhiên 93 miền-ngày: «mọi giải» ≈ 3,58 · «giải ĐB» ≈ 0,21) — n nhỏ, **chưa được phép kết luận** (RM-04). Ngày 05/12: 469
  (MN) trúng nhờ giải tư Long An 54469; 075 (MT) nhờ giải sáu Đà Nẵng 6075.
- **«Hai lựa chọn» (FU-529 — chờ anh chọn):** A thêm 3 càng cho số thứ hai · B thêm bộ xiên thứ hai · C không thêm số, hiện thêm kiểu chấm giải đặc biệt. A · B · C2 đổi
  đường official (mã QD + cài sau 18:45 + phiếu cài + ảnh); C1 chỉ sửa tệp tĩnh.
- **Lỗi sẵn có (FU-528):** sau giờ xổ trang **tính lại nhãn khuyến nghị** — 21:00 05/12 MT hiện NGHỈ trong khi nhãn đã KHOÁ lúc 16:56 là CÂN NHẮC.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 00:33:09 | *"Xem dùm anh ảnh đính kèm có vẻ còn thiếu soát đó em, nếu /choi mà thiếu sót này thì không được rồi."* + ảnh /choi có chữ *«Xiên 2,3 ,3 càng số đâu? · 2 số thì có 2 option của xiên 2,3, 3 càng · Hết giờ xổ verify xong sao không stick xanh đỏ nếu trúng , trượt chứ em»* | YÊU_CẦU (**bản này**) |
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* (QD-097: /choi cài khi đủ 4 điều kiện + ảnh duyệt; «hai lựa chọn» tách riêng) | XÁC_NHẬN (V11288) |
| 06/12 01:00:15 | bài phân tích dán: duyệt ảnh chưa đủ — thử đủ trạng thái, quyền, sau cài; «hai lựa chọn» trình mẫu | YÊU_CẦU (V11288) |

## 3. Đào bới / phát hiện

### 3.1 /choi v2 — thay đổi và phép kiểm (`docs/phien_20261206/choi/`)

- Mã đề xuất: `de_xuat_sua_choi.py` (10 mốc, mỗi mốc khớp đúng 1 lần) ⇒ `choi_de_xuat.html` (sha bỏ CR `9788240ac71f83f6`; bản đang chạy `71814e721927ee24`).
- Trang đọc thêm 4 lệnh **GET** tới đường đã là admin (`/api/admin/choi-history?days=7` · `/api/final-bundle/history?region=…&limit=1`), gọi SAU bảng vốn, chờ tối đa
  4 giây rồi vẽ như cũ; về muộn thì vẽ lại; lượt cũ về muộn không vẽ đè lượt mới. Không thêm POST.
- Số liệu ảnh: gọi đúng hàm của 3 route trên BẢN CHÉP DB (đồng bộ 21:49 05/12) với đồng hồ giả; khối ③ phát lại trên bản chép đã gỡ dòng sinh sau 16:20.
- `kiem_choi.py` ⇒ K1 chỉ choi.html đổi · K2 38 ca · K3 dấu khớp `do_cuoc_phu_out.txt` + trạng thái bộ dò · K4 chỉ thêm GET admin · K5 bản cũ tái hiện đúng ảnh anh
  chụp (0 dấu, 9/9 ô cược phụ «⏳») · K6 9 kịch bản tải · THU_CHAN 12/12.

### 3.2 Tám lỗi tác nhân kiểm đối nghịch tìm ở bản đầu (đã sửa)

(1) dấu ✓ 3 càng dễ đọc nhầm — thêm dòng «Cách dò» · (2) nền sáng: số cược phụ gần như vô hình — đổi màu theo chủ đề + khối ④ · (3) lệnh phụ treo làm bảng vốn đứng —
chờ tối đa 4 giây · (4) không đọc được bundle thì hiện dấu chờ, không hiện «—» · (5)(6)(7) chú thích ảnh, phông, trích lời owner đúng nguyên văn · (8) phép K1 giòn với
tệp của phiên khác — thu về web/frontend/ (có thử chặn 6/6).

### 3.3 «Hai lựa chọn» + 3 càng (`hai_lua_chon.md` · `hai_lua_chon.png` · `hai_lua_chon_do.py`)

| | MN (1 số) | MT | MB |
|---|---|---|---|
| đang có 05/12 | 69 — 3 càng 469 ✓ · xiên 2 69-54 ✗ · xiên 3 — | 75 · 15 — 3 càng 075 ✓ · xiên 2 75-15 ✗ · xiên 3 75-15-23 ✗ | 34 · 60 — 3 càng 434 ✗ · xiên 2 34-60 ✗ · xiên 3 34-60-18 ✗ |
| A — 3 càng cho cả hai số | không thêm (MN chơi 1 số) | 075 + **115** | 434 + **360** |
| B — hai bộ xiên | xiên 2 thêm **69-99** | xiên 2 thêm **75-23** | xiên 2 thêm **34-18** |
| C — hai kiểu chấm 3 càng | 469: mọi giải ✓ · giải ĐB ✗ | 075: mọi giải ✓ · giải ĐB ✗ | 434: ✗ · ✗ |

Đo 05/11–05/12 (DB máy chủ, chỉ đọc): 93 miền-ngày có 3 càng + kết quả · trúng «mọi giải» 7 (nền ngẫu nhiên ≈ 3,58) · trúng «giải ĐB» 0 (nền ≈ 0,21) — mỗi đài 17 · 17 · 23 giải so với 1 giải ĐB nên hai kiểu KHÔNG so với nhau được; n nhỏ ⇒ chưa được phép kết luận (RM-04); thước dài `lane_choi.md:323`: 3,98% vs nền 3,85%, z +0,18. Tài liệu ≠ mã (§62): bảng chính sách `lo3_prefix` ghi 90
ngày · tối thiểu 10 lần · dự phòng ±1 nhưng mã chạy 180 ngày cứng (tham số mã của bộ tạo, KHÔNG phải cửa sổ đo hiệu quả — PRJ-SELECTION-WINDOW-001), không ngưỡng; lúc TẠO đếm chữ số đứng trước ở mọi vị trí, lúc CHẤM chỉ xét 3 số cuối; chữ hàng trăm
nhiều ngày chọn theo chênh lệch rất nhỏ (MN 69: chữ 4 và 9 cùng 30 lần); bảng chính sách ghi nguồn single_pick · xien2 · xien3 là `combo_super.*` nhưng mã lấy từ bảng điểm gộp phiếu của mọi model chính thức (main.py:10346) ⇒ đưa vào bản đồ đầu-cuối (FU-524). Không chấm cách nào «tốt hơn» (QD-085 G1).

### 3.4 Lỗi sẵn có (không thuộc lần sửa hiển thị)

- **FU-528:** sau giờ xổ trang tính lại nhãn khuyến nghị (MT 05/12 21:00 hiện NGHỈ, nhãn khoá 16:56 là CÂN NHẮC — `money_board_verdict_lock`).
- Số chính vàng nhạt ở nền sáng; thẻ đường gỡ về (`CHOI_OFFICIAL_FIXED=False`) không có dấu; nhãn «Chưa đọc được bundle» hiện cả khi API trả danh sách rỗng (hiếm).
- Tải thêm ~50 KB mỗi 60 giây (đường bundle trả cả `source_predictions_json` trang không dùng) — trang chỉ admin dùng; muốn gọn phải sửa máy chủ.

## 4. Hướng xử lý và vì sao chọn

- Tách **sửa hiển thị** (FU-526: không đổi số, cài tệp tĩnh, gỡ về dưới 1 phút) khỏi **đổi số official** (FU-529: A/B/C2 — chờ anh chọn) và **lỗi nhãn khuyến nghị**
  (FU-528: đọc mã bảng vốn trước khi đề xuất) — để mỗi việc một lượt kiểm (QD-086 C12), không trộn.
- Phiếu cài viết TRƯỚC khi xin duyệt (QD-097).

## 5. Đã làm gì

- Workflow dựng + kiểm đối nghịch /choi (2 tác nhân) · workflow mẫu «hai lựa chọn» (2 tác nhân) · `cai_choi.py` kiểm trước trên máy chủ (chỉ đọc) · `phieu_cai.md`.
- Mở FU-528 · FU-529; cập nhật FU-526.

## 6. Cổng kiểm

`KIEM_CHOI=DAT` · `THU_CHAN` 12/12 · `KIEM_DOI_NGHICH_KQ=DAT` · `KIEM_TRUOC_CHOI=DAT` · `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` ·
`_v10921_report_gate` ① ② — kết quả trong thông điệp commit. **Phiếu cài:** `docs/phien_20261206/choi/phieu_cai.md` (đủ 6 mục).

## 7. Vướng vấp

- Em hẹn ảnh v2 khoảng 02:00, rồi dời ~02:30: bản đầu có 8 lỗi (tác nhân kiểm đối nghịch bắt), phải sửa và dựng lại ảnh.
- Lúc đầu em định thêm 6 ký hiệu cố định; bản cuối dùng ✓ · ✗ · ⏳ · — · ? (PARTIAL không xảy ra ở cược phụ; ở số chính, dấu từng số cho thấy số nào trúng).

## 8. Gỡ về

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 9. Theo dõi tiếp

- FU-526 · UI0712-1 — chờ anh duyệt ảnh ⇒ cài ngay (ngoài 05:00–06:30 / 15:00–18:45) ⇒ kiểm sau cài + kiểm sống sau lượt dò kế tiếp · hạn 07/12.
- FU-529 — anh chọn A / B / C / cách khác + 3 càng kiểu nào · hạn 13/12.
- FU-528 — nhãn khuyến nghị tính lại sau giờ xổ: đọc mã bảng vốn, đề xuất · hạn 13/12.
- FU-524 — bản đồ đầu-cuối 12:00 (thêm 4 điểm tài liệu ≠ mã của lo3).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 00:33:09 «Xiên 2,3 ,3 càng số đâu? …» · 26/06/2026 00:45 «… 3 CÀNG ĐANG NƠI LỎNG LÀ 3 CHỮ SỐ XUẤT HIỆN Ở BẤT KỲ GIẢI NÀO CỦA ĐÀI MIỀN NHA EM» · 03/09 «3 càng anh đang xây dựng với số đuôi bạch thủ» | sổ tương tác · gd03.md:416 · FU-450 |
| `CODE_DID` | bundle có sẵn số + trạng thái; trang không lấy ra; 3 càng chấm mọi giải; nhãn khuyến nghị tính lại sau giờ xổ | `kiem_choi_out.txt` · `hai_lua_chon_do_out.txt` |
| `DOC_SAID` | nhãn «3 càng» trần trên trang · bảng chính sách lo3_prefix 90 ngày | choi.html · bảng chính sách |

**Lệch:** nhãn trang «3 càng» (DOC) ≠ chấm «lô 3 càng mọi giải» (CODE, khớp lời owner 26/06 00:45 — gd03.md:416) ⇒ ảnh v2 ghi rõ «Cách dò»; bảng chính sách lo3_prefix (DOC) ≠ mã 180
ngày (CODE) ⇒ bản đồ FU-524.

TanPhatAI cần làm: ghi FU-526 «ảnh /choi v2 chờ owner duyệt — phiếu cài sẵn»; mở FU-528 (nhãn khuyến nghị tính lại sau giờ xổ) và FU-529 (hai lựa chọn / 3 càng — chờ
owner chọn); ghi căn cứ luật chấm 3 càng hiện tại là lời owner 26/06 00:45 (gd03.md:416 — «3 càng đang nới lỏng là 3 chữ số xuất hiện ở bất kỳ giải nào của đài miền»), CHƯA có trong sổ quyết định — đang xin owner xác nhận; ghi 3 lệch tài liệu ≠ mã (lo3_prefix không được đọc · tạo/chấm 3 càng hai định nghĩa · nguồn combo_super.* trong bảng chính sách đã cũ); không có mã đi trước tài liệu.
