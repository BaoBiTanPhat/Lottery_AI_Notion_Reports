# V11212 — Tổng kết 5 tháng + kiểm thẳng nguồn kết quả xổ 2020–2026: không có quy luật khai thác được · `/choi` hiển thị số trong cửa sổ chọn · đề xuất gói GỌN

> **Phiên bản:** V11212 · **Ngày:** 29/11/2026 11:28 → ~12:15 ICT · **Repo riêng:** đăng ký trước `f819ed0` (11:44:18) · tài liệu + script tổng kết `751026f` (xem
> `CONVERSATION_CONTEXT` mục 4) · **governance_seq:** 526 · **Quyết định:** không có quyết định mới — trình owner `FU-464` · **Tầng (RM-12):**
> `REPORT_PROVEN` — **không đổi runtime**; mọi số đo chạy TRÊN VPS, DB `mode=ro`, script commit kèm.

## 1. Tóm tắt

- **Câu hỏi «vì sao mấy tháng không tìm ra phương pháp nâng kết quả» đã có trả lời bằng số:** kiểm thẳng **toàn bộ kết quả xổ 01/01/2020 →
  28/11/2026** (305.667 giải, 15.745 ngày-đài), 90 phép đăng ký TRƯỚC khi chạy ⇒ **không có quy luật nào khai thác được**. Phân bố đều, không đài
  nào lệch; 16 kiểu chiến thuật (gồm đúng các kiểu hệ đã dùng: lô rơi, gan, nóng/lạnh, miền trước ⇒ miền sau, bạc nhớ, số hay về) **bị loại trừ**
  ở mức đủ hoà vốn. Không phương pháp chọn số nào — ML, AI, luật, thêm model, đổi nền tảng — đổi được phần thiệt 2% của lô.
- **Lời/lỗ 01/07 → 28/11** (thước 50 điểm/số/đài, luôn đánh đủ): bạch thủ `/du-doan` **−65,0 triệu** · lô 2 số **−110,3 triệu** · số khoá `/choi`
  **+27,4 triệu**. Cả ba nằm trong ±1 độ lệch chuẩn quanh mức ngẫu nhiên dự báo (z −0,68 · −0,76 · +0,68). «Lỗ nặng, lỗ nhẹ, lời rất ít» chính là
  hình dạng của một trò chơi thiệt 2% có dao động lớn.
- **Sau khi owner nạp tiền (25 → 28/11, 4 ngày):** model AI chạy lại (10,2 lượt có số/ngày); Opus trúng 3/11 (ngẫu nhiên kỳ vọng 3,7). Mọi ô trong
  dao động ngẫu nhiên — 4 ngày là **chưa được phép kết luận** (RM-04).
- **Phát hiện mới — `/choi` hiển thị số TRONG cửa sổ chọn:** «lời dài hạn» trên trang trung bình **+0,55 triệu/miền-ngày**, số khoá đánh thật ngày
  kế **+0,07 triệu** (±0,19). Riêng MB: hiển thị +0,75, thật −0,19. `FU-468`.
- **Đề xuất gói GỌN G1–G6** (mục 4) — owner chọn (`FU-464`, hạn 03/12).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn |
|---|---|
| 29/11 ~11:28 | *«kiểm tra phân tích đánh giá tiếp các ngày qua sau khi add tiền vào bô sung model. Và phân tích tổng quan , toàn lực hơn nữa đề xuất xử lý mạnh mẻ tinh gọn chuẩn xác hơn nữa . hệ thống quá lâu để đo mà không tìm được một phương pháp phương án nào để xử lý nâng cao kết quá dự đoán. mấy tháng vừa qua tổng kết lại lỗ nặng , nhẹ và lời rất ít trong khi đầu tư quá lớn em ơi . xem kỹ dùm anh»* |

Bối cảnh trong sổ tương tác (không phải lời mới): 25/11 ~13:12 owner báo đã nạp tiền DeepSeek và Anthropic; 27/11 ~17:50 duyệt QD-084 (đóng
băng đường dự đoán). Trong phiên này owner không nói thêm.

## 3. Đào bới / phát hiện

1. **Các ngày sau khi nạp tiền (25 → 28/11)** — `_v11212_tong_ket.py` mục [2]:

   | | đo được |
   |---|---|
   | model AI có số mỗi ngày (3 miền) | 10,2 (trước nạp 11 → 24/11: 7,9 · roster thường 14/09 → 10/11: 11,9) |
   | Opus · gemini-2.5-flash · gpt-oss-120b · glm-5.1 · Sonnet — số #1 trúng | 3/11 · 5/12 · 4/9 · 3/6 · 1/3 (ngẫu nhiên kỳ vọng 3,7 · 4,2 · 3,2 · 1,9 · 1,2) |
   | tiền 4 ngày, thước 50 điểm | bạch thủ +3,3tr · lô 2 số −13,0tr · `/choi` +14,8tr — mọi ô \|z\| < 1,9 |
   | DeepSeek | 0 lượt — ngoài roster QD-080 (đã báo 25/11) |

   Kết luận: model nạp lại **chạy bình thường**; kết quả **không khác ngẫu nhiên**; n = 4 ngày ⇒ **chưa được phép kết luận** về chất lượng.

2. **Lời/lỗ theo tháng 01/07 → 28/11** — mục [3] (đầy đủ từng miền × tháng ở `evidence/tong_ket_V11212.txt`):

   | sản phẩm (3 miền) | vòng quay | THẬT | ngẫu nhiên kỳ vọng (−2%) | ±1 độ lệch chuẩn | z | miền-tháng âm |
   |---|---|---|---|---|---|---|
   | bạch thủ `/du-doan` | 962tr | **−65,0tr** | −19,2tr | 67,6tr | −0,68 | 8/15 |
   | lô 2 số `/du-doan` | 1.923tr | **−110,3tr** | −38,5tr | 95,1tr | −0,76 | 9/15 |
   | số khoá `/choi` (luôn đánh đủ) | 1.207tr | **+27,4tr** | −24,1tr | 75,5tr | +0,68 | 9/15 |

   Từng miền: bạch thủ MN −25,7 · MT −55,9 · MB +16,6 · lô MN −31,8 · MT −48,1 · MB −30,4 · `/choi` MN −9,7 · MT +61,4 · MB −24,2 (triệu). Ô lớn nhất
   MT `/choi` z +1,43 — một trong 9 ô miền × sản phẩm, không lặp lại ở bạch thủ MT (−55,9tr): nhiễu, không phải lợi thế.

3. **Tái lập số cũ (RM-11):** bảng đúc kết 27/11 ra **khớp 6/6** (MN −15,4/+8,4 · MT −40,0/−26,1 · MB +28,2/−2,3) — cùng thước. «~56 lượt gọi/ngày»
   và «~12» của đúc kết cùng một thước (dòng thô: 56,25 · 11,98) — không phải rút lại.

> ⚠ **RÚT LẠI — RL-090 (02/12/2026, V11251 · FU-482 N3):** «27 model AI, ~56 lượt gọi/ngày (01/08–13/09)» — 27 là model MỌI nhóm có ngày hợp lệ trong cửa sổ: 19 AI (9 bỏ phiếu + 10 chỉ chạy bóng) · 4 ML gốc · 3 ML gộp · 1 lai (combo-super); «~56/ngày» là số DÒNG dự đoán còn lưu (56,2/ngày) — lượt gọi thật ≥ 60,4/ngày (hợp dòng + trace, 44 ngày). Phép so «~56 vs ~12» cùng thước DÒNG (V11212) vẫn đúng tỉ lệ — chỉ chữ «lượt gọi» và «27 model AI» sai. Đo lại: `docs/phien_20261202/fu482/dem_model_01_08_13_09.py` (bảng `docs/tong_ket_20261129/model/model.csv` đã commit) · `docs/tong_ket_20261129/bao_cao_cuoi/bu/mts_05_luot_goi_ai.py` (+ `mts_05_out.txt`). Quyết định đã dựa vào: QD-084 đóng băng đường dự đoán — KHÔNG đổi (lý do là không model nào hơn ngẫu nhiên, không phải số model). Chi tiết: sổ rút lại (kho riêng) RL-090.

4. **Kiểm thẳng nguồn kết quả xổ** — `_v11212_kiem_nguon_xo.py`, **đăng ký trước** (ngưỡng, họ phép thử, phân loại viết trong tệp; commit `f819ed0`
   đẩy lên GitHub 11:44:18; chạy số thật 11:44:40). Trước khi đăng ký đã thử phương pháp trên **số giả lập** giữ đúng cấu trúc ngày-đài thật: 2 lần
   sạch ⇒ `KHONG_CO_QUY_LUAT_KHAI_THAC`; 1 lần cài hiệu ứng «lô rơi» giả ⇒ bắt đúng T3 ở cả 3 miền, không báo nhầm phép nào khác (RM-15).

   | phép | kết quả trên số thật |
   |---|---|
   | T1 phân bố 100 số mỗi miền | χ² p 0,76 · 0,40 · 0,87 — đều |
   | T1b từng đài (41 đài ≥ 300 ngày) | 0 đài lệch (p nhỏ nhất 0,00068 > ngưỡng 0,00011) |
   | T2a số hay về nửa đầu ⇒ nửa sau | r −0,08 · −0,01 · −0,23 — không giữ được |
   | T6 MB số × thứ trong tuần | p 0,82 |
   | 42 phép «độ nâng» (T2b · T3 · T4 · T5 · T7 · T8 · T9, từng miền + gộp) | **0 khai thác được** · **16 loại trừ** · 26 không tín hiệu, mẫu chưa đủ để loại trừ hẳn |

   Loại trừ ở mức hoà vốn (+2,04%, khoảng tin cậy mức họ): lô rơi (gộp +0,17% [−0,83; +1,17]) · gan 2–4 (−0,12%) và 5–9 ngày (+0,01%) · số về đài
   A ⇒ đài B cùng ngày (−0,16%) · miền trước ⇒ miền sau cùng ngày (−0,28%) · 10 số hay về nửa này ⇒ nửa kia (−0,72%) · bạc nhớ 100 cặp đào được
   (−0,96%). Chưa loại trừ hẳn nhưng không có tín hiệu: gan ≥ 10 ngày (hiếm), 10 số nóng (+0,23%) / lạnh (+1,13%, hai nửa +1,86% · +0,47%).
   ⇒ `NGUON_XO_V11212=KHONG_CO_QUY_LUAT_KHAI_THAC`.

5. **`/choi` hiển thị vs thật** — mục [6], PRJ-SELECTION-WINDOW-001 mục 3:

   | miền | ngày | phương pháp khác nhau | hiển thị (trong cửa sổ chọn) | thật (ngày kế) |
   |---|---|---|---|---|
   | MN | 126 | 2 | +0,09tr/ngày | −0,08 ± 0,32 |
   | MT | 134 | 14 | +0,78 | +0,46 ± 0,38 |
   | MB | 130 | 12 | +0,75 | −0,19 ± 0,30 |
   | 3 miền | 390 | — | **+0,55** | **+0,07 ± 0,19** |

   Bộ chọn lấy phương pháp lời nhất ~60 ngày qua rồi hiển thị chính số lời đó ⇒ luôn đẹp. Phương pháp MT/MB đổi gần như mỗi tuần — đuổi theo nhiễu.

6. **Đánh tiếp như 5 tháng qua** — mục [7], dưới giả định vừa kiểm: `/choi` vòng quay ~240tr/tháng ⇒ kỳ vọng −4,8tr/tháng; xác suất còn lời sau 1
   tháng 44% · 12 tháng (−57,6tr) 31% · 36 tháng (−172,7tr) 20%. Bạch thủ `/du-doan`: −3,8tr/tháng · lô 2 số: −7,6tr/tháng.

7. **Đầu tư:** dòng AI thô/ngày 56,25 (01/08–13/09) → 11,98 (14/09–10/11) → 11,5 (25–28/11). Hệ **không có sổ chi phí** (`model_latency_cost_audit_daily`
   ghi `NO_COST_ESTIMATE`, ngừng từ 06/05) — báo cáo không suy đoán số tiền. Crontab: **73** lệnh, **54** mang tên lane/shadow/selector/nghiên cứu
   (`evidence/cron_dem_V11212.txt`).

8. **Dữ liệu (RM-13):** `lottery_results` từ 2025 sạch. 2020–2021: 229 dòng đài miền Trung ghi nhãn MN (230 dòng trùng đã khử) ⇒ MN thiếu ~103 ngày;
   1 ngày MB 26 giải (loại). Bảng lane thử nghiệm `du_doan_test_model_budget_daily` có bộ đài MN 29/11 lẫn Khánh Hòa · Kon Tum, MT 28/11 ghi cả «Đắk
   Nông» lẫn «Đắc Nông» — lane thử nghiệm, không phải official (ghi vào `FU-467`).

## 4. Hướng xử lý và vì sao chọn

**Vì sao trước giờ «đo mãi không ra»:** bốn tháng đo **model** (cần ~590–775 ngày mỗi miền mới thấy +5 điểm). Câu hỏi đúng phải hỏi **trước**: chính
kết quả xổ có quy luật không — 7 năm dữ liệu có sẵn, chạy **5 giây**. Nguồn không có quy luật ⇒ không model nào hơn được ngẫu nhiên, đo thêm bao
lâu cũng vậy.

**Gói GỌN (khuyến nghị) — mỗi mục owner duyệt riêng, không mục nào đã làm:**

| mã | việc | vì sao (số) | đụng gì | anh làm |
|---|---|---|---|---|
| **G1** | **Đóng hẳn** mục tiêu «nâng tỉ lệ trúng» (thay «đóng băng tạm» QD-084): không model/lane/luật/thử nghiệm mới; cổng thử nghiệm giữ để chặn | kiểm nguồn 0/42 · 16 loại trừ | sổ quyết định | duyệt |
| **G2** | **Dừng bộ máy thử nghiệm** (thay Đợt 2 cũ «đo thêm qua shadow»): 54/73 lệnh cron theo tên; soi người đọc từng lệnh (RM-20), dừng theo nhóm, **giữ bảng làm bằng chứng**; 6 lane MN (FU-467) để nghỉ | đo thêm không thể ra gì; giảm tải bảo trì | cron, job — **làm SAU G4** vì `/choi` MT/MB đang đọc lane | duyệt từng nhóm, em trình danh sách trước |
| **G3** | **Cắt chi API**: (a) **ngưng nạp thêm** từ nay — không mất gì đo được (không model nào hơn ngẫu nhiên; 11 → 24/11 không có Opus vẫn ra bundle đủ 14/14 ngày cả 3 miền, 7–11 phiếu); (b) nếu anh duyệt: chỉ chạy model miễn phí | không model trả phí nào hơn ngẫu nhiên — đúng tiêu chí **chất lượng** anh đã khoá | (b) sửa sàn §59 (pool AI ≥ 3) + roster QD-080, chạy khô trước | chọn (a) / (a)+(b) |
| **G4** | **`/choi` trung thực + cố định**: bỏ «lời dài hạn» trong cửa sổ chọn, hiện lời/lỗ thật + đường kỳ vọng −2%; bỏ đổi phương pháp hằng tuần; luôn ra số | +0,55 hiển thị vs +0,07 thật | giao diện + bộ chọn `/choi` — **demo trước** | xem demo |
| **G5** | **Tiền cược — anh tự quyết.** Nếu chơi: ngân sách cố định/tháng, coi là chi phí; mức hiện tại kỳ vọng −4,8tr/tháng, giảm điểm thì lỗ kỳ vọng giảm đúng tỉ lệ; không tăng mức sau tháng lời | P(lời) 1 tháng 44% là may rủi | không | quyết |
| **G6** | **Theo dõi tối giản:** mỗi tháng một lần `_v11212_tong_ket.py` (1 giây) — một bảng thật vs kỳ vọng; kiểm nguồn mỗi năm (5 giây); thôi các phiên đo sâu hằng ngày | giảm thời gian + token | không | duyệt |

> ⚠ **RÚT LẠI — RL-086 (02/12/2026, V11247 · FU-482 N14):** «cắt một nửa LLM không mất gì đo được» · «chất lượng không đổi» · «ngưng nạp thêm — không mất gì đo được» NÓI QUÁ: phép chạy lại cắt nửa LLM (MN −0,79 · MT +0,72 · MB −0,74 điểm, p 1,0) không có khoảng tin cậy / ngưỡng phát hiện nào đã lưu, nên không chứng minh được «không mất gì». Phép đo gần nhất có khoảng tin cậy (LLM − ML, 817 ngày-miền): +0,86 ± 1,47 điểm, z +0,59 ⇒ khoảng 95% ≈ −2,0 … +3,7 điểm — không loại trừ được chênh dưới ~3,7 điểm ⇒ chữ đúng: «không phân biệt được» (RM-04 · tiền lệ RL-043). Đo lại: `docs/tong_ket_20261129/model/m11_phan_tich.py` (+ `m11_out.txt`, NHÓM toàn bộ). Quyết định đã dựa vào: căn cứ G3b (cắt chi API · roster gọn) — kết luận GIỮ, chỉ chữ phải đúng. Chi tiết: sổ rút lại (kho riêng) RL-086.

**Phương án khác:** giữ nguyên QD-084 (chi tiếp, không cải thiện) · dừng hẳn hệ thống (tiết kiệm nhất, mất sản phẩm ra số mỗi ngày).
**Không đề xuất:** chuyển Hermes, thêm model, thử nghiệm mới — đã có trả lời ở mục 3.4.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| tổng kết tiền + sau nạp | đúc kết 27/11 chỉ có tổng 01/08 → 25–27/11 | theo tháng × miền × sản phẩm, có nền ngẫu nhiên, z | V11212 | `_v11212_tong_ket.py` ⇒ `TONG_KET_V11212=XONG` · tái lập 6/6 |
| kiểm nguồn | «nếu ngẫu nhiên» là giả định | 90 phép, đăng ký trước | V11212 (`f819ed0`) | `NGUON_XO_V11212=KHONG_CO_QUY_LUAT_KHAI_THAC` · giả lập 3 lần |
| sổ | — | FU-464 cập nhật · **FU-468 mới** · FU-466 · FU-467 · đúc kết §6 · sổ tương tác 29/11 | V11212 | `_v11062_nang_version.py --kiem` ĐẠT (seq 526) |

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| `_v11212_kiem_nguon_xo.py --gia-lap 1 / 2` | `KHONG_CO_QUY_LUAT_KHAI_THAC` (đúng — số đều) |
| `_v11212_kiem_nguon_xo.py --gia-lap 3 --cai T3` | `CO_DAU_HIEU: T3` ở MN · MT · MB · gộp (đúng — bắt được hiệu ứng cài) |
| `_v11212_kiem_nguon_xo.py` (số thật, sha256 `efb24751…` = tệp đã đăng ký) | `KHONG_CO_QUY_LUAT_KHAI_THAC` |
| `_v11212_tong_ket.py` mục [4] | tái lập đúc kết 27/11: 6/6 KHỚP |
| `_v11062_nang_version.py --kiem` | ĐẠT · seq 526 · last V11212 |
| `_v10920_decision_ledger.py` · `_v10921_report_gate.py` ① ② | xem `CONVERSATION_CONTEXT` mục 4 |

## 7. Vướng vấp

- Số «lượt gọi AI» lần đầu không khớp số 27/11 (23,2 vs 56,3/ngày) — tìm định nghĩa gốc trước khi kết luận (RM-11): 56,3 là **dòng thô** (kể cả
  shadow, dòng rỗng, dòng sau hạn); thước «có số, trước hạn, không shadow» ra 23,2. Cùng thước thì khớp (56,25). Không có số sai.
- Bản đầu của phép kiểm nguồn dùng khoảng tin cậy mức họ cho từng miền ⇒ khoảng rộng; thêm phép **gộp 3 miền** cho cùng chiến thuật — sửa **trước**
  khi đăng ký và trước khi thấy số thật (chỉ thấy số giả lập).

## 8. Gỡ về

Không áp dụng vì V11212 **không đổi runtime**: hai script chỉ đọc (`mode=ro`), chạy tay; tài liệu thêm mới (prepend), sao lưu `backups/*.pre_v11212`
ở kho riêng.

## 9. Theo dõi tiếp

| việc | ai chặn | ở đâu |
|---|---|---|
| FU-464 — chọn gói GỌN G1–G6 (từng mục) hoặc phương án khác | **owner** | kho riêng `docs/FOLLOW_UP_TRACKER.md` · hạn 03/12 |
| FU-468 — `/choi` hiển thị số trong cửa sổ chọn: demo sửa | agent dựng demo → **owner** duyệt | như trên · hạn 03/12 |
| FU-466 — rút lại «P&L theo khuyến nghị» đúng chỗ đã công bố (số sạch đã có) | agent | như trên · hạn 05/12 |
| FU-467 — 6 lane MN: khuyến nghị để nghỉ (G2) | **owner** | như trên |
| FU-454 — `_v10800` thứ Hai 30/11 08:10 | lịch | như trên |
| FU-453 — phân loại lại 75 ngày 14/09 → 27/11 | **owner** | như trên |
| FU-463 — mật khẩu root mới (**đến hạn hôm nay 29/11**) | **owner** | kho riêng |
| demo nhãn «chưa có lợi thế» + 2 câu hỏi (FU-462/FU-255) | **owner** | kho riêng `web/frontend/_v11210_demo_nhan_preview.html` |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 29/11 ~11:28: kiểm các ngày sau khi nạp tiền, phân tích tổng quan, đề xuất mạnh mẽ tinh gọn; «lỗ nặng, nhẹ, lời rất ít, đầu tư quá lớn» | kho riêng `docs/SO_TUONG_TAC_OWNER.md` 29/11 |
| `CODE_DID` | nguồn không quy luật · lời/lỗ khớp ngẫu nhiên · `/choi` hiển thị +0,55 vs thật +0,07 | `evidence/*.txt` (VPS, `mode=ro`) |
| `DOC_SAID` | đúc kết 27/11 §3.1 «**nếu** kết quả xổ là ngẫu nhiên…»; FU-464 hướng (2) «một phép thử ~240 ngày» | kho riêng `docs/DUC_KET_HE_DU_DOAN_20261127.md` · `docs/FOLLOW_UP_TRACKER.md` |

**Lệch:** `DOC_SAID` «nếu ngẫu nhiên» (giả định) ⇒ nay `CODE_DID` đo trực tiếp; đúc kết thêm §6, FU-464 ghi hướng (2) không còn cần. `CODE_DID`
(`/choi` hiển thị số trong cửa sổ chọn) ≠ luật `PRJ-SELECTION-WINDOW-001` mục 3 ⇒ `FU-468`. `OWNER_SAID` «lời rất ít» ≠ số trang `/choi` hiển thị
(+0,55tr/miền-ngày) — số thật gần với cảm nhận của owner hơn số trên trang.

**TanPhatAI cần làm:** ghi kết luận `NGUON_XO_V11212=KHONG_CO_QUY_LUAT_KHAI_THAC` (90 phép đăng ký trước, commit `f819ed0`) vào trang tổng quan; ghi
lời/lỗ 01/07 → 28/11 (bạch thủ −65,0tr · lô −110,3tr · `/choi` +27,4tr, thước 50 điểm, đều trong dao động ngẫu nhiên); mở theo dõi `FU-468` (`/choi`
hiển thị số trong cửa sổ chọn) và cập nhật `FU-464` (gói GỌN G1–G6 chờ owner, hạn 03/12); nhắc `FU-463` đến hạn hôm nay. Code đi trước tài liệu:
không — script đăng ký trước commit `f819ed0`, tài liệu và script tổng kết cùng commit V11212.
