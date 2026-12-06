# Dòng thời gian PROMPT của lượt AI chính thức — 18/01 → 06/12/2026

> Dựng 06/12/2026 tối bằng một lượt đọc git + mã + CHANGELOG + trace (tác nhân phụ, chỉ đọc), đối chiếu tài liệu có sẵn `docs/tong_ket_20261129/prompt/prompt.md`
> (107 mục, 18/01 → 29/11). Bằng chứng chạy thật: `web/backend/prediction_trace.jsonl` (ảnh 06/12 18:41, 8.187 dòng từ 01/06; có `runtime_prompt_sha256` từ
> 04/09) + trace cũ 03/04 → 31/05. Trace trộn lượt chính thức và lượt bóng ⇒ lọc bằng `run_source` của DB. **Nhãn phiên bản không bám nội dung** (PB-20.1 có ít nhất
> 5 nội dung; RR-16.6 dùng hai lần). Số đo theo từng đời: `PHAN_TICH_ML_AI_GIAI_DOAN.md` §6.1 (em đo lại trên DB máy chủ).

| đời | nhãn | thời gian | prompt chứa gì · thay đổi chính |
|---|---|---|---|
| E0 | «tiền thật» (GPT-4o, nhiệt 0) | 18/01 → ~10/02 | vai «đang cược tiền của chính mình», SKIP nếu không chắc; đuôi ĐB/G8 + 5 đuôi hay về; cụm/trục/pha; Strength 0–10; 2 số JSON; chỉ MT và MB |
| E1 | v3/v4 thống kê (không commit) | ~10/02 → 16/03 | tỉ lệ thắng miền + «số thắng gần đây»; v3 luôn đoán, bỏ SKIP, số Python «PHẢI ưu tiên»; v4 nóng/lạnh, cặp, gan; luật tay; `rule_custom_prompt` (tới 24/04); đối chiếu luật 4 → 8 tuần; tự học từ thắng/thua 7 ngày; 3 số |
| E2 | V6.x | 16/03 → ~22/03 | 3 số, không SKIP; HOT/COLD z-score, GAN; Knowledge Base «Deep Focus»; hội tụ 7 nguồn (+1 Strength); giải nguồn MN/MT ĐB>G8>G7>G1>G2 (G3–G6 không soi); MB G7>ĐB>G6>G1>G2; 3 ví dụ mẫu; ~20/03 Phase 18 «1001 ngày» + Phase 19 |
| E3–E4 | RR-9.5 / CTX-10.0 → SP-4.0 / RR-10.2 | 23/03 → 30/03 | gói ngữ cảnh + REASONING_RULEBOOK: xếp hạng model, model hay theo thứ, luật khai thác, hội tụ; 29/03 TOP1 trước — **tối đa 2 số** |
| E5 | PB-16.4 | 30/03 → 16/04 | «BT North Star» (số [0] là KPI); xếp hạng BT 30 ngày; 08/04 thêm khối «SHADOW CONTEXT» cho mọi model |
| E6 | PB-17.0 | 16/04 → 20/04 | ép 3 lớp 12W/16W/4W, «HIGH_CONF_CURRENT = ưu tiên tuyệt đối» |
| E7 | PB-18.0 | 21/04 → 08/05 | khối chống bẫy của owner (FULL_SPENT/PARTIAL/FRESH), RR §10A/§10B, hợp đồng số chính §25 |
| E8 | SP-4.1 + PB-18.0 | 08/05 → 17/07 | «TỐI ĐA 2 số»; 05/06 MB bật rule stack + doctrine + xiên (tới 03/12); 02/07 bỏ 3 khối hiệu suất model trong gói ngữ cảnh; 05/07 sửa danh sách đài hôm nay |
| E9 | **PB-18.1 RULES-FIRST** | 18/07 → 06/08 | bơm danh sách số từ luật khai thác; số chính **phải** lấy từ danh sách (MN/MB) |
| E10–E13 | PB-18.4 / PB-20.0 / CTX-18.1–18.4 | 07/08 → 23/08 | bỏ gan/nóng/lạnh (V11001); luật thành «bằng chứng» kèm thống kê thật, bỏ ép chọn (V11014); kể chuyện «BỐI CẢNH SOI CẦU»; 08/08 sửa khối WEEKDAY SCAN (trước đó mọi prompt chính thức nhận dòng lỗi) |
| E14 | **PB-20.1 / CTX-18.6** (SP-4.4, RR-16.5) | 24/08 → 01/12 | ~48–57 nghìn ký tự; bảng tỉ lệ thắng model + «AI nên ưu tiên…», «SỐ ĐÃ TRÚNG GẦN ĐÂY»; dữ liệu xổ thô chỉ ~6–8% prompt; 9–10 cặp câu tự mâu thuẫn (dump 29/11) |
| E15 | PB-20.2 (SP-4.5) | 02/12 → 03/12 | V11222 gỡ Knowledge Base (khối dựng 26/04 gán nhầm 229 dòng đài MT thành MN) + Phase 18/19 + «RULE TAILS» |
| — | PB-21.0 | 03/12 18:46 → 19:18 | 0 lượt chính thức dùng |
| **E16** | **PB-22.0 thuần ngữ cảnh** (SP-5.0 · RR-18.0 · CTX-20.0) | **04/12 05:15 → nay** | QD-094: ~15 nghìn ký tự; chỉ dữ liệu: ĐIỀU KIỆN (số đuôi, giờ chốt, nguồn + độ trễ, nền) · DỮ LIỆU NGUỒN (6 giải MN/MT: ĐB·G1·G2·G5·G7·G8; MB 5 giải: ĐB·G1·G2·G6·G7) · KẾT QUẢ NGÀY TRƯỚC · LỊCH SỬ ĐÀI · YÊU CẦU · gói ngữ cảnh thuần · rulebook thuần 14 mục; ba AI cùng một chuỗi mỗi miền-ngày (khớp băm 12/12) |

**Ngoại lệ theo model / miền:** gpt-oss-120b (nhóm `SHADOW_GATE_MODELS`) nhận thêm khối pha + cổng phase-first tới 03/12; 26/04 → 08/08 gói ngữ cảnh bóng của nó
lỗi thành chuỗi 64 ký tự ở 9/21 lượt chính thức. MB có thêm doctrine/rule stack 05/06 → 03/12 và câu «MB HARD MODE» cho phép SKIP (trái «luôn ra số»).

**Đổi có thể làm khác số được chọn:** E1 · 3 → 2 số (29/03) · gói xếp hạng (E3/E5) · ép 3 lớp (E6) · chống bẫy (E7) · doctrine MB (05/06) · RULES-FIRST (E9) ·
08/08 sửa WEEKDAY SCAN · 24/08 bỏ thiên lệch «12 đuôi nhỏ nhất» · 02/12 gỡ Knowledge Base · **04/12 thuần ngữ cảnh**. **Chủ yếu chữ/hợp đồng:** SP-4.1 · §25 ·
nhãn luật trung thực · dấu vân tay · PB-21.0.

**Quyết định còn mở về prompt hiện tại:** FU-531 / Q12 (gói sửa theo ma trận A-10: đạt 9 · thiếu 7 · trái 10 · chưa kiểm 1) — từng mục cần mã QD; không nhằm trúng hơn.
Trong đó «giải nguồn MN/MT có G5»: chú thích mã `P2-H1: Owner SSOT includes G5 for MN/MT` (`gpt_analyzer.py:2558`) vào git ở `b43ebc9` (16/03); gốc là trang Notion
«18_CODE_VS_OWNER_ALIGNMENT» (agent viết ~15/03: *«owner wants [ĐB,G8,G7,G5,G1,G2] but code PRIORITY_PRIZES missing G5»* → «PHASE 2 UPDATE. G5 gap FIXED») —
**không có nguyên văn lời anh**; trang học thuyết «🎯 Hệ Thống Quy Luật Cross-Region» mô tả MT-set theo **5 góc G8/G7/G2/G1/ĐB** (không có G5). **[ĐÍNH CHÍNH V11300 — câu này NÓI QUÁ: trong trang đó tập 5 góc G8/G7/G2/G1/ĐB là tập dùng cho phép ĐỐI CHIẾU liên miền cùng ngày (match_check), không phải tập giải nguồn dự đoán; cùng trang có luật dự đoán MN-02 dùng **G5 đài Đắk Lắk** → MN D+1; trang do «TanPhatERP Team» soạn 12/02/2026, không phải nguyên văn owner. Kết luận giữ nguyên: chưa có nguyên văn owner yêu cầu G5 trong tập giải nguồn chung MN/MT ⇒ chưa xác minh nguồn]** ⇒ **chưa xác minh
nguồn** — không quy cho anh.

**Còn mở:** 18/01 → 16/03 không commit (chỉ có `WORK_LOG.md` trong `10a0bb5`); không có trace trước 03/04; trước 03/12 băm prompt không phủ gói ngữ cảnh + rulebook;
cờ `.env` theo thời kỳ (ngoài doctrine MB) chưa kiểm được.
