# REPORT V11367 — Phản biện tệp 21 chỗ lệch prompt theo nhóm: trước / sau · tác động · đo nền nhãn / strength / số phụ · thử hợp đồng nhãn

**Ngày:** 15/12/2026 (14:4x → 15:0x) · **Tầng:** `REPORT_PROVEN` (đo chỉ đọc trên DB máy chủ + thử mã thật trong kho, băm khớp bản đang phục vụ) ·
**không sửa prompt, không cài gì** (runtime giữ nguyên) · **Căn cứ:** owner «Xem xử lý tiếp nha em» (15/12 ~13:3x) kèm bài phân tích dán vào — chỉ thị 3.

## 1. Tóm tắt

- **Tệp mới cho anh:** `chi_thi_1512/prompt/PHAN_BIEN_21_CAU_THEO_NHOM_20261215.md`. Tệp xếp 21 chỗ lệch thành **sáu nhóm dễ hiểu** (nhãn chốt · thang Strength ·
  ví dụ mẫu · tin cậy + trần MB · dữ kiện đưa vào · câu treo). Mỗi nhóm có trước / sau nguyên văn, tác động, và phản biện.
- **Đồng ý cả năm điểm phản biện của bài anh chuyển.** Đo + thử thêm ra bốn điều tệp 21 chỗ chưa thấy:
  1. Prompt **không kể tên nhãn `decision`** nào được dùng (mẫu JSON chỉ có `CHOT_HA`, không có chữ «SKIP»; ví dụ 3 viết «CHỐT 1 SỐ»). 05 → 14/12 claude trả
     `CHOT_1_SO` ở **21/30** câu. Thử mã thật: nhãn ngoài 4 nhãn mã biết **đi qua guard không bị soát, tính ×1,0** trong phiếu FINAL.
  2. Strength lưu = điểm AI chấm × **hệ số động 0,3–1,5 học từ 14 ngày** (`strength_calibrator.py:96`), rồi qua guard và trần MB 6,0 — ví dụ gemini MN chấm 6,5
     → lưu 8,4.
  3. Số phụ là biến thể của số chính: gemini **7/23** · gpt-oss 2/23 · claude 0/3.
  4. Confidence: model chỉ dùng chữ CAO / TRUNG BÌNH / THẤP (89/90, 1 trống, 0 câu ghi %); MB có 2/30 câu «CAO».
- **Rút hai đề xuất cũ** của tệp 21 chỗ: M1 (đổi «CHỐT HẠ» → «CHỌN», giữ nhãn máy — có thể đẻ thêm nhãn tự đặt ×1,0) và số phụ 27 ở M3 («hai đài khác
  nguồn» vẫn là đếm nguồn; ví dụ đọc khác nhau theo miền). Đã ghi chú ở đầu tệp gốc trỏ sang bản phản biện.
- **Cột «vào máy?» viết lại thành hai cột:** đường máy trực tiếp (M1 · M2 · M3) và «có thể đổi lựa chọn của AI» (mạnh / yếu). «Yếu» không phải «không».
- **Phương án mới:** P0 giữ · **P1 đợt chữ an toàn** · P2 nhãn + ví dụ (coi như đổi số) · P3 lịch sử + kết quả ngày trước · T trần MB (T1 / T2 / T3) · N2 thang
  Strength **chưa trình**. Em khuyên P1 → P2 → P3, T2 đi cùng P1, L3 (hai khối lịch sử). Trả lời gọn mẫu: «P1 · T2 · L3».

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 ~13:3x (giờ ước — tin IDE không mang giờ) | «Xem xử lý tiếp nha em» | YÊU_CẦU |

Kèm bài phân tích anh dán vào (không phải lời anh gõ). Chỉ thị 3 trong bài: *«Prompt: giữ nguyên runtime trong lúc trình. Phản biện file 21 điểm: đặc biệt ví
dụ mới, nhãn `CHOT_HA`, thang Strength, trần MB, giải nguồn và lịch sử cùng thứ/gần nhất. Trình từng nhóm trước–sau và tác động; không xem "không vào máy trực
tiếp" là không ảnh hưởng AI.»* Bài có bảng năm điểm phản biện (ví dụ số phụ · `CHOT_HA` · thang Strength · trần MB 52% / 60% · lịch sử cùng thứ) — bản này
trả lời từng điểm. Không có lời owner mới trong phiên kể từ V11366.

## 3. Đào bới / phát hiện

### 3.1 Đường đi của nhãn `decision` (đọc mã)
- Câu trả lời AI → `verdict.decision` → guard `prediction_guard.apply_prediction_guard` → cột `predictions.verdict` → phiếu FINAL `main.py:10148-10159`
  (`CHOT`/`CHOT_HA` ×1,5 · `SKIP`/`BO_QUA` ×0,7 hoặc ×0,4 · nhãn khác ×1,0).
- Guard chỉ soát WR (`:203`), độ phủ (`:297`) và ngưỡng strength (`:330`) khi nhãn là `CHOT_HA` / `CHOT`.
- Prompt thật 14/12 (cả ba miền): chữ «SKIP» không có; mẫu JSON một giá trị `"decision": "CHOT_HA"`; ví dụ 3 «→ CHỐT 1 SỐ: 12».

### 3.2 Đường đi của strength (đọc mã)
- Điểm AI → `calibrate_strength` × hệ số động 0,3–1,5 (14 ngày, theo tỉ lệ WIN từng khoảng strength, `strength_calibrator.py:96-140`; gọi ở
  `scheduler.py:4881` · `:6235`) → lọc sau → guard → trần MB ≤ 6,0 (`database.save_prediction`, chú thích V21) → phiếu ×strength/10 (`main.py:10146`).

### 3.3 Đo nền 05 → 14/12 (`prompt/do_nen_nhan_strength_1512.py`, DB máy chủ chỉ đọc)
- 90 câu trả lời chính thức (3 model × 3 miền × 10 ngày; không shadow, không trễ — cùng phép lọc combo-super). Bảng đủ ở tệp phản biện mục 3.
- Chỉ mô tả; n = 30 mỗi model ⇒ **chưa được phép kết luận** gì về khác biệt giữa model.

### 3.4 Thử hợp đồng nhãn (`prompt/thu_hop_dong_nhan_1512.py`)
- Gọi guard thật (các hàm đọc DB thay bằng giá trị đặt sẵn) + cắt đúng khối trọng số trong `generate_final_bundle`; 10 nhãn × 2 strength × 2 WR = 40 tổ hợp.
- Băm `main.py` / `prediction_guard.py` bỏ CR khớp máy chủ (`5e0b7050eb0fbd58` · `e232171f59ff9660`).
- Kết quả: 6 nhãn ngoài danh sách (`CHOT_1_SO` · `DU_DOAN` · `DE_XUAT` · rỗng · `CHON` · `CHON_1_SO`) luôn giữ nguyên, ×1,0, không bị soát.

### 3.5 Gốc trần MB 52% / 60% (tra tài liệu)
- Bảng anh duyệt ở QD-094 (03/12 14:52 «ok em làm đi em»): *«context pack: … MB Ceiling (Best AI/No-token) … ⇒ **BỎ** phần thành tích; **GIỮ** kỷ luật chung
  (trần confidence · không nói quá)»* (`docs/phien_20261203/notion_ai/danh_gia_0312_1100.md:65`).
- Số thuộc vế BỎ, trần thuộc vế GIỮ — anh chưa nói trần ghi bằng gì ⇒ trình T1 / T2 / T3.

### 3.6 Lịch sử đài (đo trên prompt 14/12)
- Lệch chỉ ở đài xổ hai buổi / tuần. Một khối «3 kỳ» dài 161 ký tự (MN TP. HCM) · 168 (MT Thừa Thiên Huế) · 133 (MB Hà Nội) — ≈ 0,9–1,1% prompt.

### 3.7 Ví dụ mẫu đọc khác nhau theo miền (đọc prompt)
- Phần system giống hệt ở cả ba miền ⇒ «hai đài MT» là MT hôm qua với prompt MN / MT nhưng MT hôm nay với prompt MB.
- Dòng S58 («evidence ĐỘC LẬP (khác source, khác family)») mắc cùng lỗi đếm nguồn — ngoài 21 mục, bản này thêm vào nhóm 3.

## 4. Hướng xử lý và vì sao chọn

- **Không sửa prompt** (chỉ thị: giữ runtime trong lúc trình; sửa cần mã QD mới — QD-101 đang giữ «như QD-094»).
- **Đo trước khi phản biện:** nhãn, strength và số phụ đều đo được trên DB mà không gọi AI ⇒ đo để có số «trước» thật, thay vì suy từ chữ prompt.
- **Thử bằng mã thật**, không chép logic bằng tay: guard gọi thẳng; khối trọng số cắt từ `main.py`; so băm với máy chủ (RM-13 · RM-14).
- **Rút hai đề xuất cũ ngay ở tệp gốc** (ghi chú đầu tệp), để người đọc tệp cũ không làm theo.
- **Không đo tác động AI trước khi cài:** phải gọi AI ⇒ cần mã QD (QD-085 G1); thay bằng kế hoạch đọc tiến 14 ngày, chỉ mô tả.

## 5. Đã làm gì

| tệp | việc |
|---|---|
| `chi_thi_1512/prompt/PHAN_BIEN_21_CAU_THEO_NHOM_20261215.md` | bản phản biện theo sáu nhóm + nền đo được + thử hợp đồng + phương án mới |
| `chi_thi_1512/prompt/do_nen_nhan_strength_1512.py` + `_out.txt` | đo nền nhãn / strength / số phụ / confidence 05 → 14/12 (tệp đo chỉ để kho riêng) |
| `chi_thi_1512/prompt/thu_hop_dong_nhan_1512.py` + `_out.txt` | thử hợp đồng nhãn trên mã thật, 40 tổ hợp, so băm máy chủ (tệp thử chỉ để kho riêng) |
| `chi_thi_1512/prompt/21_CAU_LECH_PROMPT_20261215.md` | thêm ghi chú đầu tệp: đề xuất M1 và số phụ 27 (M3) đã rút, cột «vào máy?» nghĩa hẹp, đọc bản phản biện trước |
| `chi_thi_1512/ghi_tai_lieu_v11367.py` | bốn mặt + dòng bảng việc mở (prompt) + một dòng sổ tương tác |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `do_nen_nhan_strength_1512.py` | `NEN_NHAN_STRENGTH=XONG · n=90` · analysis_text lỗi JSON 0 |
| `thu_hop_dong_nhan_1512.py` | `THU_HOP_DONG_NHAN=XONG · 40 tổ hợp · băm khớp máy chủ` |
| `_v11085 --tep` · `_v11088 --tep` trên bản phản biện + hai tệp đầu ra (trước khi ghi) | `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` cả 3 |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `_v10920` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11367_20261215.md` sau khi chạy |

## 7. Vướng vấp

- **Đề xuất của chính em ở V11363 có lỗ hổng** em không thấy lúc viết: đổi chữ «CHỐT HẠ» mà không khoá danh sách nhãn. Bài anh chuyển chỉ ra hướng; thử mã mới
  thấy cơ chế (nhãn tự đặt ⇒ ×1,0, không qua guard). Đã rút ở tệp gốc.
- **Cột «vào máy?» của tệp cũ dễ đọc thành «không ảnh hưởng»** — đúng điều bài anh chuyển cảnh báo; nay tách hai cột.
- Lần đầu xem số strength, em suýt so điểm AI chấm giữa các model như nhau — thật ra strength lưu đã qua hệ số riêng từng model × miền ⇒ bảng ghi cả hai cột.

## 8. Gỡ về

Không cài gì ⇒ không có gì để gỡ trên máy chủ. Trong kho: xoá các tệp mới ở mục 5 và bỏ đoạn ghi chú đầu tệp 21 chỗ (một đoạn `> **Cập nhật 15/12/2026
chiều …**`). Bốn mặt chỉ thêm khối mới.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| **prompt: anh chọn P0 / P1 / P2 / P3 · T1 / T2 / T3 · L1 / L2 / L3** (dòng gọn ở tệp phản biện mục 5) | **anh**; mọi phương án trừ P0 cần mã QD mới | — (không phải mục theo dõi) |
| N2 thang Strength: bản nháp + thử hợp đồng với hệ số động | agent, chỉ khi anh muốn đi tới nhóm 2 | — |
| đọc lượt tự nhiên FU-539 17:16 · 18:16 · 18:50 · 19:16 · 19:51 · 04:51 (16/12) + D7 · ảnh chụp số chốt 15:50 · 17:00 · 18:00 | agent, chờ giờ | 16/12 |
| FU-493: anh chọn D3 · D4 bản chỉ báo · D2 | **anh** | D3 trước 02:00 Chủ Nhật 20/12 |
| FU-539 E2 lịch nghỉ Tết cho cảnh báo cào | **anh** | trước 04/02/2027 |
| câu Hermes (QD-084 / QD-085 G1) · giao diện FU-496 thử gỡ từng đợt + anh xem trình duyệt | agent soạn · anh | FU-496 17/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem xử lý tiếp nha em» (15/12 ~13:3x) — chỉ thị 3 nằm trong bài dán, không phải lời anh gõ; QD-094 bảng «BỎ phần thành tích; GIỮ kỷ luật chung (trần confidence …)» anh duyệt 03/12 14:52 | sổ tương tác · `OWNER_DECISION_LEDGER.json` QD-094 · `danh_gia_0312_1100.md:65` |
| `CODE_DID` | nhãn ngoài 4 nhãn mã biết đi qua guard không bị soát, ×1,0; strength lưu = điểm AI × hệ số động 0,3–1,5 + trần MB 6,0; confidence không vào FINAL / guard | `thu_hop_dong_nhan_1512_out.txt` · `main.py:10146-10159` · `prediction_guard.py:203` · `strength_calibrator.py:96` |
| `DOC_SAID` | tệp 21 chỗ: «vào máy? — không» cho 18/21 mục · đề xuất M1 đổi chữ giữ nhãn · số phụ 27 «evidence độc lập» | `21_CAU_LECH_PROMPT_20261215.md` mục 2 · 3 |

**Lệch phải báo:** `DOC_SAID` (tệp 21 chỗ của chính em) ≠ `CODE_DID` ở hai chỗ: đề xuất M1 không tính đến nhãn tự đặt; cột «vào máy?» bị đọc thành «không ảnh
hưởng». Đã ghi chú rút ở đầu tệp gốc. `DOC_SAID` (prompt S58 · ví dụ 1) ≠ luật prompt S40–S42 — thuộc nhóm 3, chờ anh chọn P2.

TanPhatAI cần làm: (1) ghi V11367 vào «00 · Current Control» ở tầng `REPORT_PROVEN` — không sửa prompt, không cài gì; prompt vẫn ở trạng thái «giữ như QD-094» (QD-101), chờ anh chọn P0–P3 · T · L; (2) **không** dẫn lại đề xuất M1 (đổi «CHỐT HẠ» thành «CHỌN», giữ nhãn) và số phụ 27 của tệp 21 chỗ — đã rút; (3) theo dõi câu trả lời của anh cho dòng gọn «P1 · T2 · L3» (hoặc khác). Không có code đi trước tài liệu trong bản này.
