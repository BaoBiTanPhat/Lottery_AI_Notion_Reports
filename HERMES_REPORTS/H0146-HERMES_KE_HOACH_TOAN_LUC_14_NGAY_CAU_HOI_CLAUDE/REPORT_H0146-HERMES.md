# H0146-HERMES — KẾ HOẠCH TOÀN LỰC 14 NGÀY LIVE · CÂU HỎI GỬI CLAUDE CODE · ML · TEST LẠI PROMPT

**Ngày:** 17/12/2026 21:45 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0146-HERMES

---

# KẾ HOẠCH TOÀN LỰC 14 NGÀY LIVE (18–31/12/2026) · CÂU HỎI GỬI CLAUDE CODE · ML · TEST LẠI PROMPT

> Owner 17/12 ~21:45 (voice): «tiếp tục lập kế hoạch cho tương lai cho các ngày live, hàng ngày live… đẩy các thắc mắc
> cần biết để so sánh lên GitHub anh sẽ báo Claude Code đọc và aidit cho em. Tổng hợp lại toàn bộ toàn diện, tổng lực…
> ML có khác không, có cần tìm hiểu không? Sao không thấy nêu. Vấn đề Test 60 ngày lần trước khi quyết định đổi prompt,
> test trên các ngày tệ nhất thì prompt mới lại hiệu quả? Lúc đó webapp chạy prompt như nào — tới giờ webapp cũng fix
> nhiều nên prompt không ngoại lệ. Em cũng cần test lại chỗ này so sánh chóp này luôn.»

## A. LỊCH MỖI NGÀY LIVE (18–31/12) — việc & người

| giờ | việc | mã/cron | ai |
|---|---|---|---|
| 07:05 | **MN**: kiểm đủ kết quả 17/12 → 5 AI + baseline → tổng hợp → chốt FINAL + 12 luồng → gửi Telegram | `91367e80688d` | tự động |
| 16:36 | **MT**: cổng đủ kết quả MN hôm nay → dự đoán → chốt → gửi | `793683fc6237` | tự động |
| 17:36 | **MB**: cổng đủ MN+MT → dự đoán → chốt → gửi | `57a1020945fc` | tự động |
| 19:42 | **Chấm**: 12 luồng × 3 miền × 5 sản phẩm → `hermes_eval` · ledger P/L · E0 báo cáo (kèm per-model, oracle đúng nền, strength, đối chiếu webapp) | `bd21bc4c28bf` | tự động |
| 20:05 | **Đọc E0 + ghi NHAT_KY + báo owner** — phát hiện bất thường (thiếu dữ liệu, thiếu bundle) | — | Hermes |
| 20:10 (24/12) | **Rà soát giữa kỳ** — chỉ đọc, KHÔNG đổi FINAL | `ca5f6203ff52` | tự động |
| 20:10 (31/12) | **Tổng kết 14 ngày** (18–31/12) + báo cáo | `ce5ab03850bc` | tự động |
| thứ 7/CN | Sandbox queue T1–T12 (đăng ký trước) | — | Hermes |

**Nguyên tắc bất di bất dịch:** 18–31/12 **FINAL cố định MAJ3_BASE**; 11 luồng shadow chạy ngầm; mọi thứ đổi số → sandbox + đăng ký trước + owner duyệt; ngày thiếu dữ liệu loại khỏi 14 ngày chính (ghi riêng).

## B. ĐO GÌ MỖI NGÀY (E0 bổ sung)

1. **Tầng dữ liệu**: đủ đài/giải? giờ nạp? «dữ liệu mới nhất lúc sinh phiếu»? ngày thiếu?
2. **Tầng model**: từng model 5 AI + baseline: BT trúng? phụ trúng? `strength`; calibration strength (bucket); per-model hit rate tích lũy.
3. **Tầng tổng hợp**: 12 luồng × 3 miền × 5 sản phẩm (BT · Lô2 · Xiên2 · Xiên3 · 3 càng — cờ riêng); P/L Song thủ 2 số; coverage.
4. **Quan hệ sản phẩm**: xiên2 ↔ lô2 (trùng); xiên3 (số thứ 3); 3 càng có chứa 2 số cuối BT? — đếm hằng ngày.
5. **Oracle (nền đúng)**: `1−(1−b)^k`, k = số số khác nhau mỗi ô.
6. **Đối chiếu webapp** (từ ảnh owner / Claude): model trùng tên — số Hermes vs webapp — trúng? — **ô «một bên đúng một bên sai»** (đếm).
7. **Chi phí / lỗi**: số lượt gọi, token, lỗi, độ trễ.

## C. ML — CÓ KHÁC KHÔNG, CÓ CẦN TÌM HIỂU KHÔNG

- **Hiện trạng:** Hermes Platform **KHÔNG có model ML** — chỉ 5 AI + baseline tần suất (`hermes-truyen-thong`). Webapp có **4 ML** (Random Forest · XGBoost · LSTM · Meta-Learning) + **2 smart** (Smart XGB+RF · Smart Meta+LSTM) + COMBO Super.
- **Đã soát (16/12, SOAT_PHUONG_PHAP_ML_20261216.md):** 5 rủi ro CAO — (C1) LSTM lấy test làm validation, chuẩn hoá toàn 500 ngày gồm test; (C2) chưa bằng chứng hơn ngẫu nhiên (AUC 0,47–0,56; 60 ngày trúng ngang baseline); (C3) lọc top-30 không làm giàu; (C4) hiệu chuẩn lệch (scale_pos_weight ~3 → prob 0,789 khi tỉ lệ dương 0,235); (C5) adaptive top-5/10 LSTM chết (100 % fallback từ 1/11).
- **Trả lời owner:** ML **khác** — cơ chế, dữ liệu, retrain khác hẳn AI; **cần tìm hiểu** vì webapp dùng nó như 6/10 luồng. Đưa vào sandbox **T12** (dưới đây) — **chưa làm** vì Hermes chưa có ML.
- **T12 (đề xuất, sandbox):** dựng lại 4 ML trên `hermes_platform.sqlite` (16k kết quả), cùng cửa sổ 60 ngày / 180 ô, đăng ký trước; so với 5 AI + baseline; đo retrain cadence. Chỉ dùng kết quả xổ Hermes (không đọc DB webapp).

## D. TEST LẠI PROMPT — CHUỖI SỰ KIỆN ĐÃ CÓ

| ngày | việc | kết quả |
|---|---|---|
| 16/12 sáng | **BT150** (150 ngày–miền) «AI tổng hợp» 5 biến thể (claude 37,33 % · gpt-oss 41,61 % · gemini-3-flash 39,33 % · sonnet-5 40,0 %) vs M0 34,67 % | **tất cả z ≤ 1,72 → chưa tín hiệu** |
| 16/12 | Sửa prompt PB-22.0 → 22.1 → **22.2** (sửa 3 lỗi nhãn/0 số/từ cấm; chặn hồi quy JSON Claude) | A/B trên **8 ngày–miền** (n rất nhỏ) |
| 16/12 tối | **H0056–H0057: 7 model × 30 ngày–miền xấu nhất** (10/ngày/miền) prompt **PB-22.2** | mỗi model **5–8/30** (nền 32,4 %) → **không vượt nền**; TOTAL 7 model **6/30 = 20 %**; ML 3/30 & 2/30; **webapp bundle 0/26** |

**Trả lời câu «prompt mới lại hiệu quả?»:** trên 30 ngày xấu nhất **không** — prompt PB-22.2 không đưa model nào vượt nền, TOTAL cũng không; n=30 chỉ để sàng lọc.
**«Lúc đó webapp chạy prompt như nào»:** chưa biết — cần Claude trả lời (Q1–Q3, Q5 dưới).
**«Tới giờ webapp cũng fix nhiều»:** → **test lại so sánh chóp (total)**: sau khi Claude cho prompt/roster webapp hiện tại → sandbox chạy lại trên **cùng 30 ngày xấu nhất** (và mở rộng 90 ngày–miền) 3 nhánh: prompt Hermes hiện hành · prompt webapp (nếu có) · PB-22.2 — cùng model, cùng snapshot — đăng ký trước.

## E. CÂU HỎI GỬI CLAUDE CODE (đọc trên GitHub — chỉ đọc, không sửa)

**Prompt / dữ liệu**
1. Webapp prompt hiện tại: version, nội dung chính, cửa sổ dữ liệu, số mẫu/phiếu — có lưu trữ version không?
2. Lịch sử fix prompt từ 15/12 → nay: ngày nào, đổi gì?
3. Prompt webapp lúc 16/12 (các ngày xấu nhất H0056: MN 05-08…, MT 06-16…, MB 05-24…) là bản nào?
4. «DĐ Sau KQ 🔄»: sinh khi nào, từ nguồn nào, công thức — có dùng kết quả miền trước không?

**Model / ML**
5. Roster webapp hiện tại: đủ 10 model? model nào, version nào (AI + ML).
6. ML webapp: features, retrain cadence (lần gần nhất), validation — có leak không; 4 ML + 2 smart + COMBO có gì khác nhau?
7. Cùng model gpt-oss-120b / claude-opus-4-6: webapp cho số khác Hermes 0/3 miền ngày 17/12 — khác prompt, dữ liệu hay tham số?

**Total / quy tắc**
8. Total webapp chọn số thế nào (weighted_voting_wr, strength, tie-break); có luật soi cầu nào (`pattern_rules`, `cau_registry`) đang dùng?
9. Tỷ lệ trúng BT webapp 60/90 ngày gần nhất — nền so đúng (miền–ngày) là bao nhiêu?

## F. THỨ TỰ VIỆC EM LÀM TIẾP

1. **Hôm nay**: đẩy H0146 (kế hoạch + câu hỏi) lên GitHub → anh báo Claude đọc.
2. **18–31/12 hằng ngày**: E0 bổ sung (per-model, strength, quan hệ sản phẩm, oracle, đối chiếu webapp).
3. **Sandbox chờ duyệt:** T12 (ML) · T11 (A/B prompt, kể cả test lại 30 ngày xấu nhất với prompt mới của webapp) · T9 · T10 · T8 · T4 · T5.
