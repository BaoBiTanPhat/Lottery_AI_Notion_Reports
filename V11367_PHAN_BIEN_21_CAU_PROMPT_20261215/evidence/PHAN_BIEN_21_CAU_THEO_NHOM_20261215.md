# Phản biện tệp 21 chỗ lệch prompt — bản trước / sau theo nhóm, kèm tác động (15/12/2026)

> Theo tin anh 15/12 ~13:3x *«Xem xử lý tiếp nha em»* kèm bài phân tích anh chuyển, chỉ thị 3: *giữ nguyên runtime trong lúc trình; phản biện tệp 21 điểm —
> đặc biệt ví dụ mới, nhãn `CHOT_HA`, thang Strength, trần MB, giải nguồn và lịch sử cùng thứ / gần nhất; trình từng nhóm trước–sau và tác động; không xem
> «không vào máy trực tiếp» là không ảnh hưởng AI.* (đó là chữ của bài chuyển, không phải lời anh gõ).
> **Không sửa prompt nào, không cài gì.** Tệp gốc: `21_CAU_LECH_PROMPT_20261215.md` (V11363). Mục đích sửa (nếu sửa) vẫn là để prompt **không tự bảo
> ngược nhau** (PRJ-PROMPT-COHERENCE-001), **không** nhằm nâng tỉ lệ trúng (QD-085 G1). Tài liệu này không chấm trúng / trượt.

## 0. Tóm tắt

Em đồng ý cả năm điểm phản biện của bài anh chuyển. Em đo và thử thêm (mục 3 · 4), ra **bốn điều tệp 21 chỗ chưa thấy**. Hai trong số đó làm em **rút lại**
đề xuất cũ ở mục 1 (M1) và mục 3 (M3):

1. **Prompt không hề kể tên các nhãn `decision` được dùng.** Mẫu JSON chỉ có một giá trị `CHOT_HA`; chữ «SKIP» không xuất hiện ở đâu trong prompt; ví dụ 3
   viết «CHỐT 1 SỐ». Từ 05 → 14/12, claude trả nhãn **`CHOT_1_SO` ở 21/30** câu trả lời. Thử mã thật (mục 4): mọi nhãn ngoài bốn nhãn mã biết (`CHOT_HA` ·
   `CHOT` · `SKIP` · `BO_QUA`) đều **đi qua guard mà không bị soát** (không xét WR, không xét ngưỡng strength) và tính **×1,0** trong phiếu FINAL.
   ⇒ Đề xuất cũ cho M1 (đổi «CHỐT HẠ» thành «CHỌN», giữ nhãn `CHOT_HA`) có thể làm model **đặt thêm nhãn mới** kiểu `CHON` / `CHON_1_SO`. Các nhãn đó cũng
   tính ×1,0 và không qua guard. **Em rút đề xuất đó.**
2. **Strength lưu vào DB không phải điểm AI tự chấm.** Điểm AI chấm bị nhân một hệ số động 0,3–1,5 học từ 14 ngày gần nhất của chính model × miền
   (`strength_calibrator.py:96`), rồi qua lọc sau, guard, và trần MB 6,0. Ví dụ đo được: gemini MN chấm trung vị 6,5 → lưu 8,4; gpt-oss MT chấm 7,0 → lưu 5,0.
   ⇒ Đổi nghĩa thang thì trong 14 ngày hệ số này học trên dữ liệu trộn thang cũ và thang mới.
3. **Số phụ là biến thể của số chính** (luật U124 cấm): gemini **7/23** (2 đảo + 5 lệch ±1 một chữ số) · gpt-oss 2/23 · claude 0/3. Ví dụ mẫu đang dạy
   đúng kiểu đảo (64 / 46).
4. **Confidence: cả ba model chỉ dùng chữ CAO / TRUNG BÌNH / THẤP** — 89/90 câu trả lời, 1 câu trống, không câu nào ghi %. Trần «52% / 60%» của MB không
   có gì trên đầu ra để so; MB vẫn có 2/30 câu «CAO» dù luật nói MB tối đa khởi điểm TRUNG BÌNH.

**Khuyến nghị mới** (mục 5): chỉ trình **một đợt chữ an toàn** (nhóm 6 + phần câu chữ của nhóm 5). Nhóm 1 · 3 (nhãn + ví dụ) trình riêng **như một việc đổi
số**. Nhóm 2 (thang Strength) **chưa trình phương án cài**. Trần MB và lịch sử: anh chọn trong các phương án ở mục 5.

## 1. Cột «vào máy?» của tệp cũ — viết lại thành hai cột

Tệp cũ ghi «không» cho 18/21 mục. Bài anh chuyển nói đúng: chữ «không» đó chỉ có nghĩa là **bộ đọc không đọc thẳng trường đó**. Mọi chữ trong prompt đều có
thể làm model chọn số / nhãn / điểm khác đi, rồi gián tiếp đổi FINAL. Hai cột mới:

| cột | nghĩa | mục |
|---|---|---|
| **đường máy trực tiếp** | trường model trả được mã đọc vào phiếu FINAL | M1 (`decision` ⇒ ×1,5 / ×1,0 / SKIP) · M2 (`strength` ⇒ ×strength/10) · M3 (`secondary_number` ⇒ một phiếu) |
| **có thể đổi lựa chọn của AI — mạnh** | câu nói model phải chọn gì / theo cách nào, hoặc đổi dữ kiện model nhận | M5 (mục tiêu «xác suất cao nhất») · 14 (tập giải, nếu đưa thêm giải) · 15 (dòng giải nguồn) · 19 (lịch sử) · 20 (kết quả ngày trước) · M4 (thang tin cậy — đổi chữ model trả) |
| **có thể đổi lựa chọn của AI — yếu** | câu trỏ sai, câu tự mô tả, câu treo | M6 · M7 · M8 · M9 · M11 · M12 · M13 · M16 · C1-MB · C2-331 · C2-MB · MỚI-1 |

«Yếu» **không phải** «không». Muốn biết thật thì phải đọc tiến sau khi cài: phân bố nhãn, strength thô / lưu, tỉ lệ số phụ biến thể, chữ confidence —
mỗi model, 14 ngày trước / sau, **chỉ mô tả**, mấy ngày đầu ghi «chưa được phép kết luận» (~9 câu trả lời AI mỗi ngày). Đo trước khi cài thì phải gọi AI
— việc đó cần mã QD (QD-085 G1), tài liệu này không làm.

## 2. Sáu nhóm — trước · sau · tác động · phản biện

### Nhóm 1 — Nhãn chốt (`CHOT_HA`) · mục M1 + MỚI-1 + dòng S53 của M5

**TRƯỚC** (nguyên văn, prompt thật 14/12):
```
S51  - Strength ≥ 8: CHỐT HẠ 1 SỐ — chỉ thêm số 2 nếu có evidence ĐỘC LẬP riêng
S52  - Strength 6-7.9: CHỐT HẠ 1-2 SỐ — số 2 chỉ giữ khi có lý do riêng, KHÔNG bịa thêm
S68  → CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH
S74  → CHỐT HẠ: 47 (chính) — CHỌN CẨN THẬN (74 bỏ: không có evidence độc lập)
S80  → CHỐT 1 SỐ: 12 (chính) — rủi ro: tín hiệu yếu, chỉ 1 số, KHÔNG bịa thêm số phụ khi không có evidence
S113         "decision": "CHOT_HA",
U110  6. Đưa ra CHỐT HẠ rõ ràng — cân CHẤT LƯỢNG từng bằng chứng, … (mục 6)
U118  • KHÔNG "chắc chắn"/"chốt hạ" — DỰ ĐOÁN chưa verify
```
**Hiện trạng đo được (05 → 14/12):** nhãn AI trả — claude `CHOT_1_SO` 21 · `CHOT_HA` 8 · `DU_DOAN` 1; gemini `CHOT_HA` 30; gpt-oss `CHOT_HA` 29 · rỗng 1.
Sau guard — claude 5/8 `CHOT_HA` thành SKIP; gpt-oss 13/29; gemini 2/30. Hệ số phiếu claude: ×1,0 ở 22/30 câu (nhãn tự đặt), ×1,5 ở 3, SKIP ở 5.

**Phản biện đề xuất cũ** (đổi chữ ra lệnh thành «CHỌN», giữ nhãn máy): bài anh chuyển nói «AI vẫn thấy nhãn `CHOT_HA` trong JSON». Em thử thêm thì thấy chỗ
hở **nằm ở nhãn tự đặt**: ví dụ 3 «CHỐT 1 SỐ» đã đẻ ra `CHOT_1_SO`. Đổi chữ thành «CHỌN 1 SỐ» có thể đẻ ra `CHON_1_SO`. Cả hai đều ×1,0 và không qua
guard (mục 4). Vậy đổi chữ mà không khoá danh sách nhãn thì **chưa hết mâu thuẫn**, lại có thể đổi trọng số phiếu theo hướng không đoán được.

**SAU — ba phương án** (không cái nào đổi cách mã tính nhãn):

| mã | là gì | đổi gì trên FINAL | rủi ro |
|---|---|---|---|
| **N1a** giữ nguyên | không sửa | không | prompt vẫn vừa ra lệnh vừa cấm «chốt hạ»; claude tiếp tục ~70% câu ×1,0 không qua guard |
| **N1b** khoá danh sách nhãn + chữ trung tính | thêm vào mẫu JSON một dòng nói rõ `"decision"` chỉ nhận đúng một trong hai giá trị `CHOT_HA` (có chọn số) hoặc `SKIP` (bỏ lượt); chữ ra lệnh S51–S53 · S68 · S74 · S80 · U110 đổi thành «CHỌN …»; **giữ** hai câu cấm; U110 ghi «(mục 6 phần phương pháp)» | **có** — nhãn tự đặt của claude chuyển về `CHOT_HA` ⇒ bị guard soát (WR, ngưỡng strength) ⇒ ×1,5 hoặc SKIP thay cho ×1,0 | đổi số ⇒ cần mã QD như một việc đổi số; đo nhãn trước / sau |
| **N1c** chỉ sửa ví dụ 3 | S80 «CHỐT 1 SỐ» → «CHỐT HẠ 1 SỐ» cho cùng khuôn với S51 | có — như N1b nhưng nhỏ hơn | vẫn còn câu cấm «chốt hạ» ngược câu ra lệnh |

**Em khuyên N1b**, trình riêng một đợt, sau đợt chữ an toàn. Dòng S51–S53 do mã dựng từ ngưỡng trang Cài đặt (`gpt_analyzer.py` `_ap_nguong_strength`)
⇒ sửa cả hằng chữ trong mã. **Phải thử trước khi cài:** chạy lại `thu_hop_dong_nhan_1512.py` trên mã mới. Mọi nhãn trong danh sách khoá phải ra đúng
hệ số mã định; nhãn ngoài danh sách vẫn ra ×1,0 — ghi rõ là hành vi giữ nguyên, không sửa ngầm.

### Nhóm 2 — Thang Strength · mục M2 (+ phương án «đưa đủ giải» của mục 14)

**TRƯỚC:**
```
S28  ### 4. Thang STRENGTH (0-10) — tự chấm độ chắc của CHÍNH lập luận:
S29  - Trùng pha (nhiều đài báo cùng trục/biên): 0-2đ
S30  - Độ dày đuôi giải phụ (≥3 lần:2, 2 lần:1, ≤1:0): 0-2đ
S31  - Có mặt ở ĐB/G8 nguồn: 0-2đ
S32  - Nhịp chu kỳ (liên tiếp): 0-2đ
S33  - Ảnh đối XY/YX đều có dấu: 0-2đ
S40  - Đếm "nguồn evidence" … chỉ để BẠN thấy độ dày bằng chứng — KHÔNG có điểm thưởng.
S42  - ⇒ Đừng cộng điểm cho số chỉ vì nó xuất hiện ở nhiều nguồn. …
```
**Hiện trạng đo được:** strength lưu khác điểm AI chấm (bảng mục 3). Đường đi: điểm AI × hệ số động 0,3–1,5 (14 ngày gần nhất của model × miền, theo tỉ lệ
WIN từng khoảng strength — `strength_calibrator.py:96-140`) → lọc sau → guard (ngưỡng trang Cài đặt) → trần MB 6,0 (`database.save_prediction`) → phiếu
FINAL ×strength/10 (`main.py:10146`).

**Phản biện bản phác cũ** («Độc lập: các dấu hiệu đến từ đài / giải / ngày khác nhau: 0-4đ»): bài anh chuyển nói đúng — bản phác **vẫn thưởng điểm cho
nhiều đài / nhiều ngày**, tức vẫn là đếm nguồn. Khác nguồn không tự chứng minh là bằng chứng dự đoán. Gốc của vấn đề: prompt nói «chưa có quy luật nào được
kiểm chứng» (S10). Nếu vậy thì **không thang nào** đo được «độ chắc dự đoán» một cách thật. Thang nào cũng chỉ là một quy ước tự chấm — mà quy ước đó lại
nhân thẳng vào phiếu FINAL.

**SAU — chưa trình phương án cài.** Ba hướng để anh biết trước, chưa phải câu hỏi chốt:

| mã | là gì | hệ quả |
|---|---|---|
| **N2a** giữ thang, ghi rõ «quy ước tự chấm — chưa kiểm chứng» | thêm một dòng dưới S28 | **không gỡ được** hai câu bảo ngược nhau (S29–S30 cộng điểm ↔ S40–S42 cấm cộng) |
| **N2b** thang «độ đầy đủ dữ kiện» (không phải độ chắc dự đoán) | chấm: đủ đài / giải nguồn cho lập luận · lập luận khớp dữ kiện của chính ô hôm nay · không cùng gốc đếm hai lần — **không** điểm nào theo số đài, số lần lặp, nhịp | đổi phân bố strength ⇒ đổi mọi phiếu AI; hệ số động học lại trong 14 ngày trên dữ liệu trộn |
| **N2c** tách strength khỏi trọng số | sửa ở **mã** (không phải prompt): phiếu FINAL không nhân strength nữa | đổi số FINAL ⇒ mã QD + việc riêng, ngoài phạm vi prompt |

Trước khi trình N2b / N2c phải có: (1) bản nháp thang, (2) thử hợp đồng trên mã thật — đưa phân bố strength đo được qua hệ số động, guard và trần MB, xem
phiếu FINAL đổi bao nhiêu, (3) kế hoạch đọc tiến 14 ngày. **Không** gộp nhóm này với nhóm khác. Mục 14 phương án «đưa đủ giải» làm tiêu chí «độ dày đuôi»
phồng lên (khả năng một số đạt «≥ 3 lần» từ 1,62% lên 19,81% — số của `fu525/Q12_BAN4.md` D3) ⇒ chỉ xét cùng nhóm này.

### Nhóm 3 — Ví dụ mẫu dạy số phụ · mục M3 (+ dòng S58, ngoài 21 mục)

**TRƯỚC:**
```
S65  Dữ kiện: 3 đài MN đều có đuôi 46 và 64 (cụm 4-6); ĐB đuôi 46; G8 là 91 ⇒ cụm 4-6-9
S68  → CHỐT HẠ: 64 (chính), 46 (phụ — evidence độc lập: ảnh đối) — TÍN HIỆU MẠNH
S97          "secondary_number": "46",
S58  - Số secondary chỉ được giữ khi có evidence ĐỘC LẬP (khác source, khác family).
U124 - SỐ PHỤ không được là BIẾN THỂ của số chính — đảo vị trí (34→43) hoặc ±1 một chữ số …
```
**Phản biện đề xuất cũ** (số phụ 27 «evidence độc lập: hai đài MT khác nguồn»), theo hai điểm của bài anh chuyển:
- **Nguồn và thời điểm từng miền:** phần system (chứa ví dụ) **giống hệt** ở cả ba prompt. «Hai đài MT» là MT hôm qua với prompt MN và MT, nhưng là **MT hôm nay**
  với prompt MB. Ví dụ đọc khác nhau theo miền. ⇒ Ví dụ nên viết theo **NGUỒN 1 / NGUỒN 2** — đúng cách prompt đánh số dữ liệu (S45) — thay vì tên miền.
- **Khác nguồn ≠ bằng chứng:** gọi «hai đài khác nguồn» là «evidence độc lập» rồi kết «TÍN HIỆU MẠNH» là dạy lại đúng kiểu đếm nguồn mà S40–S42 cấm. Dòng S58
  định nghĩa «độc lập» = «khác source, khác family» cũng mắc lỗi này (tệp cũ chưa đếm).

**SAU — đề xuất mới (N3), giữ cấu trúc ví dụ:**
```
S65  Dữ kiện: NGUỒN 1 có 3 đài đều có đuôi 46 và 64 (cụm 4-6); ĐB một đài NGUỒN 1 đuôi 64; G8 là 91 ⇒ cụm 4-6-9; ĐB một đài NGUỒN 2 đuôi 29
S68  → CHỐT HẠ: 64 (chính), 29 (phụ — lý do riêng: ĐB NGUỒN 2, không cùng gốc, không phải biến thể của 64; vẫn là giả thuyết) — TÍN HIỆU MẠNH
S97          "secondary_number": "29",
S58  - Số secondary chỉ được giữ khi có lý do RIÊNG: không cùng gốc với số chính, không phải biến thể — vẫn ghi là giả thuyết.
```
(«CHỐT HẠ» ở S68 đổi theo nhóm 1 nếu anh chọn N1b; «Strength 8.5» ở S67 đổi theo nhóm 2 nếu đổi thang.)

**Tác động:** đường máy trực tiếp — số phụ là một phiếu trong FINAL. Nền đo được để đọc tiến: số phụ biến thể gemini 7/23 · gpt-oss 2/23 · claude 0/3.
Một hướng khác (**N3b**): bỏ hẳn số phụ khỏi ví dụ 1. Hướng này có thể kéo gemini / gpt-oss (23/30 câu có số phụ) về một số ⇒ bớt phiếu số phụ trong FINAL
⇒ là đổi số, em **không** khuyên. **Em khuyên N3**, cài cùng đợt với nhóm 1 (cùng chạm phần ví dụ, cùng cần đo nhãn và số phụ trước / sau).

### Nhóm 4 — Thang tin cậy và trần MB · mục M4 + câu U212 của M13 + C1-MB

**TRƯỚC:**
```
S116         "confidence": "CAO / TRUNG BÌNH / THẤP",
U142  - HIGH: chỉ khi có ≥2 loại evidence độc lập trong dữ kiện …
U145  - MB: KHÔNG BAO GIỜ bắt đầu từ HIGH. Max khởi điểm = MEDIUM.
U182  - Nếu evidence mạnh chỉ cho 1 số → confidence = CAO. KHÔNG bịa thêm số 2
U212  - Trần confidence cho MB: **52%** với model AI · **60%** với nhóm no-token. Không vượt.
```
**Hiện trạng đo được:** confidence không vào phiếu FINAL, không vào guard (đọc mã: `generate_final_bundle` không dùng; `prediction_guard.py` chỉ in chữ).
Model trả: MN THẤP 13 · TRUNG BÌNH 12 · CAO 5; MT TRUNG BÌNH 19 · THẤP 8 · CAO 2 · trống 1; MB TRUNG BÌNH 15 · THẤP 13 · **CAO 2**. Không câu nào ghi %.

**Phản biện đề xuất cũ** (đổi trần % thành «tối đa TRUNG BÌNH»): bài anh chuyển nói đúng — đây **không đơn thuần là đổi chữ**. Em tra gốc. Bảng anh duyệt ở
QD-094 (03/12 14:52, *«ok em làm đi em»*) có dòng *«context pack: … MB Ceiling (Best AI/No-token) … ⇒ **BỎ** phần thành tích; **GIỮ** kỷ luật chung (trần
confidence · không nói quá)»* (`docs/phien_20261203/notion_ai/danh_gia_0312_1100.md:65`). Hai con số 52% / 60% sinh từ khối «MB Ceiling (Best AI / No-token)».
Đọc theo bảng thì **số** thuộc vế BỎ, **trần** thuộc vế GIỮ. Nhưng anh chưa nói rõ trần phải ghi bằng gì ⇒ em **không tự đọc thay anh**.

**SAU — ba phương án cho riêng trần MB:**

| mã | là gì | hiện nay | đổi gì | rủi ro |
|---|---|---|---|---|
| **T1** giữ nguyên câu % | không sửa U212 | model không ghi % ⇒ câu không so được với đầu ra | không | câu còn hai số sinh từ thành tích (vế BỎ) |
| **T2** đổi sang nhãn | U212 → `- Trần confidence cho MB: tối đa TRUNG BÌNH. Không vượt.` (bỏ vế «nhóm no-token») | MB có 2/30 câu CAO | model có thể bớt chữ CAO ở MB; FINAL không đổi | đổi cách ghi một điều anh giữ ⇒ cần anh nói rõ |
| **T3** nhãn + ghi gốc | như T2, thêm `(mốc cũ 52% / 60% là số thành tích đã bỏ ở QD-094)` | như trên | như T2 | prompt dài thêm một vế; nhắc lại số đã bỏ |

**Em khuyên T2.** Các câu còn lại của nhóm này (U142–U145 viết theo một thang CAO / TRUNG BÌNH / THẤP; U182 → `- Nếu evidence mạnh chỉ cho 1 số → chỉ ghi
1 số. KHÔNG bịa thêm số 2`; luật riêng MB chỉ in ở prompt MB) **không chạm trần** ⇒ xếp vào đợt chữ an toàn.

### Nhóm 5 — Dữ kiện đưa vào prompt · mục 14 · 15 · M16 · C2-MB · 19 · 20

**5a. Giải nguồn (mục 14 · 15 · M16).**
```
TRƯỚC  S47  - Giải có trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm … Giải khác không đưa vào — giới hạn của dữ liệu, không phải nhận định.
TRƯỚC  U106  2. Đọc khối ĐIỀU KIỆN: miền · thứ · đài · giải nguồn · độ trễ · giờ chốt · nền b        (khối ĐIỀU KIỆN thật không có dòng giải nguồn)
TRƯỚC  S15  - Đuôi Giải ĐB và G8 từ TẤT CẢ đài nguồn
SAU    S47  … Tập giải này do hệ thống chọn — chưa kiểm chứng là tốt hơn tập khác; các giải còn lại có kết quả nhưng không đưa vào.
SAU    + một dòng khối ĐIỀU KIỆN: - Giải nguồn trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 · G6 · G7 (tập do hệ thống chọn)
SAU    S15  - Đuôi Giải ĐB của TẤT CẢ đài nguồn và G8 của các đài MN/MT (MB không có G8)
```
Tác động: **giữ tập giải** ⇒ dữ kiện model nhận không đổi; chỉ sửa câu sai sự thật + thêm một dòng anh đã duyệt ở QD-094 mà mã chưa làm. Gián tiếp yếu.
Phương án «đưa đủ giải» thuộc nhóm 2 (xem trên). Còn treo: gốc chữ G5 trong tập MN/MT chưa truy được lời anh.

**5b. Lịch sử đài hôm nay (mục 19).** Truy vấn lấy **3 kỳ gần nhất, không lọc thứ** (`gpt_analyzer.py:3114`). Chỉ lệch ở đài xổ hai buổi / tuần
(TP. HCM · Đà Nẵng · Khánh Hòa · Thừa Thiên Huế · Hà Nội). Với đài xổ một buổi / tuần, 3 kỳ gần nhất **chính là** 3 kỳ cùng thứ.
```
TRƯỚC  📋 TP. HCM (3 kỳ gần nhất):            ← tiêu đề khối «(MN, Thứ Hai)» + yêu cầu 4 «FOCUS VÀO THỨ»
         2026-12-12 (Thứ Bảy) · 2026-12-07 (Thứ Hai) · 2026-12-05 (Thứ Bảy)
```
Bài anh chuyển nói đúng: tệp cũ khuyên **lọc cùng thứ** — sửa được nhãn nhưng **bỏ mất** kỳ gần nhất khác thứ. Ba phương án:

| mã | là gì | dữ kiện đổi | độ dài |
|---|---|---|---|
| **L1** giữ dữ kiện, sửa nhãn | tiêu đề `(3 kỳ gần nhất — mọi thứ)`; yêu cầu 4 bỏ chữ «FOCUS VÀO THỨ», ghi «xem lịch sử các đài xổ hôm nay» | không | không đổi |
| **L2** lọc cùng thứ | tiêu đề `(3 kỳ gần nhất cùng Thứ Hai — cửa sổ chưa kiểm chứng)` | bỏ kỳ gần khác thứ ở 5 đài trên | không đổi |
| **L3** hai khối | giữ khối «3 kỳ gần nhất — mọi thứ»; **chỉ với đài xổ hơn một buổi / tuần** thêm khối «3 kỳ gần nhất cùng Thứ Hai — cửa sổ chưa kiểm chứng» | thêm, không bỏ | +133 → 168 ký tự mỗi miền-ngày có đài như vậy (đo trên prompt 14/12: MN TP. HCM 161 · MT Thừa Thiên Huế 168 · MB Hà Nội 133 — ≈ 0,9–1,1% prompt) |

**Em nghiêng L3** như bài anh chuyển. Giới hạn độ dài: mỗi đài tối đa hai khối, mỗi khối 3 kỳ. Tác động: gián tiếp mạnh — đổi dữ kiện model đọc ở 5 đài.
Không chọn được khối nào «tốt hơn» — cả hai chưa kiểm chứng; mục đích chỉ là nhãn nói đúng thứ nó chứa.

**5c. Kết quả ngày trước (mục 20).** Mã lấy 3 đài đầu (`gpt_analyzer.py:2949`) ⇒ Chủ Nhật MN mất một đài; khối này lặp ĐB / G8 đã có trong khối NGUỒN.
SAU: lấy đủ đài + nhãn `— cùng gốc với NGUỒN n, không phải bằng chứng thứ hai`. Tác động: gián tiếp mạnh — vế «có mặt ở ĐB / G8» của thang Strength (S31)
đang có thể đếm cùng một gốc hai lần; sửa nhãn có thể đổi điểm model chấm ⇒ **đọc tiến strength thô** sau khi cài.

**5d. «MB mỏng hơn 3-4 lần» (C2-MB, chỉ prompt MB).** Thật 2,0–2,7 lần so với MN · 1,3–2,0 lần so với MT. SAU: `• MB = 1 đài/ngày, 27 đuôi lô (ô MN 54–72 ·
ô MT 36–54); KHÔNG overclaim 'strong evidence' từ dữ liệu một đài`. Gián tiếp yếu — vẫn giữ lời nhắc thận trọng.

### Nhóm 6 — Câu treo, trỏ sai, câu tự mô tả · M5 (U179) · M6 · M7 · M8 · M9 · M11 · M12 · M13 · C2-331

Giữ nguyên đề xuất của tệp cũ (TRƯỚC / SAU nguyên văn ở `21_CAU_LECH_PROMPT_20261215.md` mục 3, các mục 5 · 6 · 7 · 8 · 9 · 10 · 12 · 17). Hai chỗ em sửa lại:
- **M5 (U179)** «chọn 1 số có xác suất trúng CAO NHẤT» → «có lập luận mạnh nhất từ dữ kiện»: tệp cũ xếp «không vào máy». Đây là **câu mục tiêu**, có thể đổi
  cách model chọn số ⇒ chuyển sang «gián tiếp mạnh». Vẫn xếp đợt chữ an toàn vì không chạm nhãn / điểm / số phụ, nhưng **đọc tiến** như các mục khác.
- **M12 (câu GAN)** vẫn **giữ nguyên** (QD-037) — không đổi.

## 3. Nền «trước» đo được — 05 → 14/12/2026, 90 câu trả lời chính thức (3 model × 3 miền × 10 ngày)

Phép đo: `do_nen_nhan_strength_1512.py` → `do_nen_nhan_strength_1512_out.txt` (DB máy chủ, chỉ đọc; cùng phép lọc combo-super: không shadow, không trễ).
**Chỉ mô tả hiện trạng** — không so trước / sau, không chấm trúng. n = 30 mỗi model ⇒ không dùng để kết luận model nào «khác» model nào.

| | claude-opus-4-6 | gemini-2.5-flash | gpt-oss-120b |
|---|---|---|---|
| nhãn AI trả | `CHOT_1_SO` 21 · `CHOT_HA` 8 · `DU_DOAN` 1 | `CHOT_HA` 30 | `CHOT_HA` 29 · rỗng 1 |
| nhãn sau guard | `CHOT_1_SO` 21 · SKIP 5 · `CHOT_HA` 3 · `DU_DOAN` 1 | `CHOT_HA` 28 · SKIP 2 | `CHOT_HA` 16 · SKIP 14 |
| hệ số phiếu theo nhãn | ×1,0: 22 · ×1,5: 3 · SKIP: 5 | ×1,5: 28 · SKIP: 2 | ×1,5: 16 · SKIP: 14 |
| strength trung vị AI chấm → lưu (MN · MT · MB) | 5,5→4,1 · 5,5→4,3 · 5,5→6,0 | 6,5→8,4 · 6,5→6,8 · 5,0→6,0 | 6,5→7,8 · 7,0→5,0 · 6,0→6,0 |
| có số phụ · số phụ biến thể | 3/30 · 0 | 23/30 · 7 (2 đảo, 5 ±1) | 23/30 · 2 (1 đảo, 1 ±1) |

Confidence chữ model trả (cả ba model): MN THẤP 13 · TRUNG BÌNH 12 · CAO 5 · MT TRUNG BÌNH 19 · THẤP 8 · CAO 2 · trống 1 · MB TRUNG BÌNH 15 · THẤP 13 · CAO 2.

## 4. Thử hợp đồng nhãn — prompt ↔ bộ lưu ↔ guard ↔ phiếu FINAL

Phép thử: `thu_hop_dong_nhan_1512.py` → `thu_hop_dong_nhan_1512_out.txt`. Chạy **mã thật trong kho**: gọi thẳng `prediction_guard.apply_prediction_guard`
(các hàm đọc DB thay bằng giá trị đặt sẵn: WR 35% / 45% · ngưỡng strength 6,0), và cắt đúng khối «Verdict weight» của `generate_final_bundle`
(`main.py:10148-10159`). Băm `main.py` / `prediction_guard.py` (bỏ CR) **khớp bản đang phục vụ** trên máy chủ. 10 nhãn × 2 strength × 2 WR = 40 tổ hợp.

| nhãn AI trả | guard soát? | nhãn sau guard · hệ số phiếu |
|---|---|---|
| `CHOT_HA` · `CHOT` | **có** (WR < 40% hoặc strength < ngưỡng ⇒ SKIP) | giữ ×1,5 · hoặc SKIP ×0,4 / ×0,7 |
| `SKIP` · `BO_QUA` | — | ×0,4 / ×0,7 |
| `CHOT_1_SO` · `DU_DOAN` · `DE_XUAT` · rỗng · `CHON` · `CHON_1_SO` | **không** | giữ nguyên nhãn · ×1,0 |

⇒ Câu hỏi «hệ có hiểu thống nhất không» — **chưa**. Prompt dạy một chữ, mẫu JSON dạy nhãn khác, mã chỉ biết bốn nhãn. Phần lệch rơi vào ×1,0 không qua guard.
Đây là hiện trạng, không phải lỗi mới. Có sửa hay không, sửa ở prompt (N1b) hay ở mã, là việc anh quyết.

## 5. Phương án mới cho anh — thay bảng (a) / (b) / (c) của tệp cũ

| mã | gồm | vì sao tách như vậy | cần gì |
|---|---|---|---|
| **P0** giữ nguyên | không sửa gì | — | không |
| **P1** đợt chữ an toàn | nhóm 6 (giữ M12) · 5a · 5d · phần nhóm 4 không chạm trần (U142–U145 · U182 · luật MB chỉ in ở prompt MB) | không chạm nhãn / strength / số phụ / dữ kiện | mã QD · phiếu cài 6 mục · cài sau 18:45 · dump lại prompt từ hàm đang phục vụ, khớp băm lượt thật · đọc tiến 14 ngày (mục 1) |
| **P2** nhãn + ví dụ | N1b + N3 | đường máy trực tiếp — đổi trọng số phiếu claude | mã QD **như một việc đổi số** · thử hợp đồng lại trên mã mới · đo nhãn + số phụ trước / sau |
| **P3** lịch sử + kết quả ngày trước | L1 / L2 / L3 (anh chọn) + 5c | đổi dữ kiện model đọc | mã QD · đọc tiến strength thô |
| **T** trần MB | T1 / T2 / T3 (anh chọn) | chạm điều anh GIỮ ở QD-094 | anh nói rõ cách ghi trần |
| **N2** thang Strength | **chưa trình** | chưa có bản nháp thang qua được phản biện | em làm bản nháp + thử hợp đồng với hệ số động rồi trình riêng |

Thứ tự em khuyên: **P1 → P2 → P3**, mỗi đợt một phiếu, đợt sau chỉ bắt đầu khi đợt trước đã chạy tự nhiên đủ ba miền. **T2** đi cùng P1 nếu anh chọn.
**N2** để sau cùng.

**Trả lời gọn mẫu:** «P1 · T2 · L3» · hoặc «P1 · T1» · hoặc «P0 giữ» · hoặc nêu mã từng phần (vd «P1 · P2 · L1 · T3»).

## 6. Chưa làm / chưa biết

- **Tác động lên AI chỉ đo được sau khi cài.** Đo trước phải gọi AI (cần mã QD — QD-085 G1). Kế hoạch đọc tiến: bảng mục 3 lặp lại sau mỗi đợt, 14 ngày, chỉ mô tả.
- Dòng «🎯 BT pick» trước JSON (M11): DB chỉ lưu JSON đã tách — vẫn chưa biết model có viết hay không.
- Ngoài 21 mục, tệp cũ đã nêu thêm: «26,5% so với nền 33,4%» thiếu cỡ mẫu · mã cắt strength MB ≤ 6,0 trong khi prompt MB vẫn nói «Strength ≥ 8» (đo lại: strength
  lưu MB tối đa 6,0 ở cả ba model) · chữ «nguồn evidence» hai nghĩa. Bản này thêm **S58** (nhóm 3). Các mục ngoài này chưa có đề xuất mới.
- Gốc chữ G5 (5a): chưa truy được lời anh.
- Hai tệp đo chỉ để kho riêng; hai tệp đầu ra (`do_nen_nhan_strength_1512_out.txt` · `thu_hop_dong_nhan_1512_out.txt`) kèm báo cáo.
