# V11320 — FU-523 v2 phần 1: ảnh TRƯỚC | SAU 4 chỗ chỉ đổi chữ / hiển thị (Q11 mục 10 · 12 · 13 + ô Fix 7 FU-500) — chờ anh duyệt (08/12/2026)

> Phiên: 08/12/2026 trưa · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — ảnh đề xuất; CHƯA cài, không đổi trang thật, không ghi máy chủ.
> Căn cứ: chỉ thị owner chuyển 07/12 ~11:13 (QD-099 (g)) «Giao diện mới ngoài phần đã duyệt: trình ảnh trước. Không duyệt cả 15 mục chỉ bằng nhãn “không đổi số”.» · QD-086 C4 (đổi giao diện phải có ảnh duyệt trước).

## 1. Tóm tắt

Ảnh: [`evidence/anh_phan1.png`](http<đường dẫn máy dev>). Bốn chỗ, mỗi chỗ anh duyệt riêng được; KHÔNG chỗ nào đổi số:

| # | chỗ | đang sai | đề xuất |
|---|---|---|---|
| ① | thẻ «Bạch Thủ Lô» (Q11 mục 10) | nhãn «Rất mạnh / Khá mạnh» đếm cả phiếu gộp, ngưỡng thời 15 phiếu, đứng ngay trên câu «Chưa có lợi thế đo được» — 34/54 bundle 20/11–07/12 hiện «Rất mạnh», chỉ 1 có ≥ 4 model gốc | «x phiếu chọn số này · y model gốc + z phiếu gộp», đọc phiếu của CHÍNH số bạch thủ |
| ② | /app cột «DĐ Ban Đầu» (Q11 mục 12) | chú thích «lúc 05:00 — chưa có KQ cùng ngày» sai với MB (số MB là lượt chạy lại sau dò MN ~16:35) | tiêu đề «DĐ Trước KQ» + chú thích đúng từng miền + nhãn «sau dò MN» ở ô MB |
| ③ | lý giải combo-super + cảnh báo /app (Q11 mục 13) | «[hot_cold] … số đang 'nóng'» (thật ra = xác suất ML > 0,6) · «Coverage thấp: chỉ 3/8 models» mỗi ngày dù combo chọn đúng 3 nguồn | «xác suất ML cao» (khoá «hot_cold» GIỮ — PHASE 6 đọc khoá) · chỉ báo khi < 3 nguồn |
| ④ | Cài đặt ô Fix 7 (FU-500) | ô sửa khoá chung 5 trong khi MB chạy khoá riêng 6; «mặc định 5» ≠ mặc định trong mã 2,5 | hiện ngưỡng đang chạy MN 5 · MT 5 · MB 6, chỉ đọc, «khoá theo QD» |

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* + chỉ thị Q11: «Giao diện mới ngoài phần đã duyệt: trình ảnh trước. Không duyệt cả 15 mục chỉ bằng nhãn “không đổi số”.» | YÊU_CẦU |
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em.  các mục còn lại em tự xử lý được cũng tiến hành luôn. hi vọng mai có kết quả tốt đẹp , giờ anh đi ngủ đây"* | XÁC_NHẬN · YÊU_CẦU (căn cứ làm việc tự làm) |

Không có lời mới của owner từ 09:42 tới lúc ghi bản này.

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: bản này KHÔNG tuyên bố hiệu quả bạch thủ nào — «lợi thế» chỉ là trích câu G4 đang hiện trên trang; số trong mục 1 · 3 là đếm NHÃN hiển
> thị, không phải tỉ lệ trúng.

- **① nhãn bạch thủ** (`main.py` Step 6 · `du-doan.html` hàm `getConfidenceFromConsensus`): máy chủ ghi `consensus_level` = strong khi người bầu bạch thủ ≥ 4,
  moderate ≥ 2; trang khách chỉ đọc mức này (`topVoters` chỉ tính ở nhánh admin — và admin đếm phiếu HẠNG 1, không phải bạch thủ khi có ghi đè MN). Phân bố
  54 bundle (DB máy chủ, đọc 2026-12-08 10:38): «Rất mạnh» 34 (2–3 gốc 31 · ≤ 1 gốc 2 · ≥ 4 gốc 1) · «Khá mạnh» 18 · «Trung bình» 2.
  Ví dụ MN 04/12 BT 73: «Rất mạnh» = meta-learning + 3 phiếu gộp (combo-super · smart-ml · smart-ensemble).
- **② cột /app**: `database.py` cuốn chiếu «DĐ Trước» theo mốc cào miền trước (MB = 17:30) ⇒ số MB ở cột này là lượt cuối trước 17:30 = lượt chạy lại sau dò MN
  (bản đồ 1.27: 14/14 dòng LSTM · 13/14 smart-ensemble). MN không có ô này (chạy sau KQ hôm trước); MT = lượt 05:00.
- **③ combo**: khoá yếu tố «hot_cold» được PHASE 6 + bộ đo hiệu quả đọc (Q7 đo: hệ số «hot_cold» 1,878 lượt MN 08/12) ⇒ chỉ đổi CHỮ hiển thị, không đổi khoá.
  Cảnh báo tự học chỉ để hiển thị (không vào điểm / verdict — đọc `combo_super.py`: chỉ in + lưu `reasoning_json.warnings`).
- **④ Fix 7**: `prediction_guard._get_min_strength_for_chot` đọc khoá theo miền trước, thiếu thì khoá chung, thiếu cả hai thì `DEFAULT_MIN_STRENGTH_FOR_CHOT = 2.5`;
  docstring hàm ghi «Default 5.0» — thêm một chỗ chữ ≠ mã (ghi nhận, không sửa trong ảnh này).

## 4. Hướng xử lý và vì sao chọn

- Chỉ chữ / hiển thị, mỗi chỗ một khung riêng để anh duyệt từng chỗ (anh thích duyệt nhỏ từng bước). Phần 2 (11 điểm v2 còn lại + FU-496) làm tiếp, hạn 13/12.
- ① bỏ chữ «mạnh» thay vì tính lại ngưỡng theo nguồn gốc: mọi mức «mạnh» đều trái câu «Chưa có lợi thế đo được» ngay dưới; ghi số phiếu thật thì đúng mà không gợi ý lợi thế.
- ④ trang không còn lối sửa ngưỡng (đổi ngưỡng = đổi cách chấm phiếu). Khoá ở API (nhóm khoá nào cần mã QD) vẫn là câu FU-500 — anh chọn rồi em làm.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| đọc dữ liệu | — | `doc_du_lieu_phan1.py` (DB máy chủ, chỉ đọc) | V11320 | 54 bundle · 3 lý giải · 16 khoá rules · 11 dòng MB |
| bản sửa đề xuất | — | `de_xuat_phan1.py`: 10 chỗ / 6 tệp (du-doan.html · index.html · app.js · settings.js · settings.html · combo_super.py) | V11320 | áp được 10/10 · `node --check` app.js · settings.js · 3 khối script du-doan.html · `compile` combo_super.py |
| ảnh | — | `anh_phan1.py` ⇒ `anh_phan1.png` (khung ① ③ ④ chạy đúng hàm của trang trong Edge không giao diện) | V11320 | đã xem ảnh trước khi gửi |

## 6. Cổng kiểm

- Không cài ⇒ không có phiếu cài. Khi anh duyệt: phiếu cài 6 mục — frontend (tệp tĩnh, không khởi động lại) + `combo_super.py` (cần khởi động lại ⇒ cài sau 18:45,
  gộp một lần khởi động lại). `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bộ dựng ảnh: tệp trang trên máy dev xuống dòng CRLF ⇒ cắt khối hỏng — chuẩn LF khi cắt; f-string không chứa được biểu thức có dấu `\` — tách ra biến.

## 8. Gỡ về

- Không đổi gì đang chạy. Khi cài: trả 6 tệp bản trước (frontend không khởi động lại; combo_super.py khởi động lại một lần).

## 9. Theo dõi tiếp

- **Anh duyệt từng khung ① ② ③ ④** (đồng ý / sửa / bỏ) ⇒ em lập phiếu cài, cài ở khung tối gần nhất.
- FU-523 phần 2 (11 điểm v2 + FU-496) — hạn 13/12. FU-500: anh chọn nhóm khoá cần mã QD (khuyến nghị ở tin 09:50).
- Chiều/tối 08/12: kiểm chạy thật MT (16:50) · MB (~17:46, Q3 đạt thì đóng FU-530) · Q7 (~18:15) · cài đợt tối sau 18:45.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | chỉ thị Q11 «Giao diện mới ngoài phần đã duyệt: trình ảnh trước. Không duyệt cả 15 mục chỉ bằng nhãn “không đổi số”.» | `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md` dòng 174 · QD-099 (g) |
| `CODE_DID` | thẻ bạch thủ đếm cả phiếu gộp · cột /app MB là lượt sau dò MN · «hot_cold» = xác suất ML · ô Fix 7 sửa khoá chung | `evidence/anh_phan1_so_lieu.txt` · mã đọc ở mục 3 |
| `DOC_SAID` | nhãn / chú thích trên 4 trang nói khác mã (mục 1) · docstring `_get_min_strength_for_chot` «Default 5.0» ≠ 2,5 | mục 3 |

TanPhatAI cần làm: ghi FU-523 phần 1 — ảnh 4 chỗ (Q11 mục 10 · 12 · 13 + FU-500 ô Fix 7) chờ owner duyệt từng khung; chưa cài; không có mã đi trước tài liệu.
