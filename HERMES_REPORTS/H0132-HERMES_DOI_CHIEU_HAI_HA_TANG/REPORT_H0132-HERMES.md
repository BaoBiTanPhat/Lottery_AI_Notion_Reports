# H0132-HERMES — ĐỐI CHIẾU HAI HẠ TẦNG: CHỈ THỊ CLAUDE CODE SOI GỐC RỄ + BÁO CÁO HERMES + GOM YÊU CẦU OWNER

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0132-HERMES

---

# CHỈ THỊ CHO CLAUDE CODE — SOI GỐC RỄ WEBAPP THẬT & ĐỐI CHIẾU HAI HẠ TẦNG (17/12/2026)

> **Owner (17/12 ~17:50):** «mình có 2 hạ tầng song song để kiểm chứng mà nên tận dụng chứ em? như webapp và
> hermes các gốc rễ như đơn model, phương pháp cơ chế quy tắc quy luật gì gì đó dự đoán sao tại sao có kết quả
> đó đúng sai trúng trượt như nào em xem dùm anh nha em. em không soi được webapp thì chỉ thị claudecode soi
> không can thiệp xử lý chỉ soi và báo cáo, và của em thì em báo cáo để claude phân tích xem xét đối chiếu qua
> lại để nhận thấy sai đúng ở đây lý do gì nguyên nhân gì nha em».
> **RÀNG BUỘC: CHỈ ĐỌC — KHÔNG sửa mã/DB/cron, không deploy/restart, không gửi Telegram, không in khoá.**
> Báo cáo vào `docs/ban_giao_hermes/BAO_CAO_CLAUDE_CODE_GOC_RE_20261217/BAO_CAO_CHINH.md` + JSON/CSV kèm
> `tệp:dòng`/lệnh tái lập (RM-11), ghi tầng bằng chứng (RM-12).

## 0. Đã có gì (không hỏi lại)
- Chỉ thị trước `docs/hermes/CHI_THI_CLAUDE_CODE_SOI_WEBAPP_20261217.md` + báo cáo `BAO_CAO_CLAUDE_CODE_SOI_WEBAPP_20261217/` (17/12 sáng) + 3 đính chính RL-129/130/131.
- Báo cáo phía Hermes để đối chiếu: `docs/hermes/BAO_CAO_HERMES_GUI_CLAUDE_DOI_CHIEU_20261217.md`.

## 1. Việc cần làm — GỐC RỄ (root cause) của webapp

### A. Đơn model (từng model một)
1. Danh sách mọi model từng chạy (ML, smart, combo, AI, no-token) — tên, file/module, provider, đang active/shadow/tắt theo giai đoạn.
2. **Với từng model:** đầu vào → cách tính điểm → tại sao chọn 2 số đó → lịch sử trúng/trượt (nếu có) → điểm mạnh/yếu.
3. Model nào đóng góp thực sự vào `final_bundles` (phân rã đóng góp); model nào chỉ hiển thị.

### B. Phương pháp / cơ chế / quy tắc / quy luật
4. Tổng hợp phiếu → bạch thủ/lô2/xiên/3 càng: công thức, trọng số, tie-break, cổng gạt, fallback, can thiệp tay, override.
5. Có «quy luật» nào (tần suất, chu kỳ, cầu, pattern) không — nêu bằng chứng thống kê (có vượt ngẫu nhiên không).
6. **Truy nguyên 1 ngày cụ thể** (17/12 MN: BT 66) + 2–3 ngày khác: từ phiếu thô → total → ra 66 như thế nào; ai/vì sao.

### C. Đúng / sai / trúng / trượt — vì sao
7. Chấm theo luật Song thủ 2 số (lô + đề, 50K/số, mọi đài): 17/12 và 5 cửa sổ — trúng/trượt từng sản phẩm, P/L.
8. Phân tích ca trúng/ca trượt: nguyên nhân (model nào sai, tổng hợp sai, thiếu model, data, hay ngẫu nhiên).
9. So sánh song song với Hermes Platform (12 luồng, MAJ3_BASE, baseline…) trên cùng ngày/cùng cửa sổ: **chỗ nào webapp đúng/hơn, chỗ nào Hermes đúng/hơn, vì sao**.
10. Trả lời cho owner: hai hạ tầng đang bổ khuyết gì cho nhau; nên lấy gì từ webapp, lấy gì từ Hermes.

### D. Câu hỏi mở (nếu thiếu dữ liệu thì ghi rõ, không suy đoán)
11. Liệt kê file/DB/cấu hình cần owner cung cấp nếu không đọc được.

## 2. Định dạng
- Mỗi khẳng định: `tệp:dòng` + lệnh/SQL tái lập + tầng bằng chứng (REPORT_PROVEN / CODE_DOC / CHƯA KIỂM).
- Kết thúc: 10 dòng tóm tắt + 5 việc Hermes nên làm tiếp + 3 câu cần owner xác nhận.


---

# BÁO CÁO HERMES GỬI CLAUDE CODE — GỐC RỄ PHÍA HERMES ĐỂ ĐỐI CHIẾU HAI HẠ TẦNG (17/12/2026)

> Kèm chỉ thị `CHI_THI_CLAUDE_CODE_DOI_CHIEU_GOC_RE_20261217.md`.
> Mục đích: Claude đối chiếu «gốc rễ» webapp với Hermes — model, phương pháp, cơ chế, quy tắc → vì sao ra số,
> đúng/sai, trúng/trượt, nguyên nhân. Số liệu dưới đây Hermes tự báo, có file tái lập.

## 1. Hermes Platform — gốc rễ phía Hermes (trạng thái 17:50 17/12)

- **Dữ liệu:** `docs/hermes/HERMES_PLATFORM/data/hermes_platform.sqlite` — bảng `hermes_results` (kết quả xổ công khai, 16.0xx dòng 2020→17/12; **KHÔNG đọc DB webapp**), `hermes_predictions` (phiếu), `hermes_bundles` (12 luồng), `hermes_eval` (chấm).
- **5 AI** (OpenRouter, temperature 0): claude-opus-4-6 · gemini-3-flash · gpt-oss-120b · gpt-5-mini · kimi-k2.5 — mỗi model nhận cùng 1 prompt (tần suất 30 ngày: 2 số cuối ĐB, 2 số cuối tất cả giải, 3 số cuối; 8 kỳ gần nhất) → trả 5 sản phẩm.
- **1 baseline** `hermes-truyen-thong`: điểm = all_tail + 0,5 × tail_db (30 ngày) → BT hạng 1, phụ hạng 2; xiên theo hạng; 3 càng = 3 số cuối tần suất cao nhất.
- **Tổng hợp:** gpt-oss-120b đọc 6 phiếu → `HE RMES-PLATFORM-1.0` (5 sản phẩm: bạch thủ, lô2=[BT,phụ], xiên2, xiên3, 3 càng 000–999). Prompt ghi «KHÔNG bắt buộc 2 chữ số cuối trùng bạch thủ» cho 3 càng.
- **Quy tắc chọn FINAL hiện tại:** `MAJ3_BASE` — ≥3/5 AI cùng BT → lấy BT đó + phụ đa số AI; <3 → baseline. SHADOW = `GPTOSS_BASE_MAJ`.
- **12 luồng chấm:** MAJ3_BASE (FINAL) · GPTOSS_BASE_MAJ (SHADOW) · AI_MAJORITY · AI_WEIGHTED · GPTOSS_ONLY · BASELINE · CLAUDE_ONLY · GEMINI_ONLY · GPT5_ONLY · KIMI_ONLY · GOC_FREQ7 · GOC_FREQ14.
- **Giờ & cổng:** MN 07:05 (cutoff 15:45) · MT 16:36 (cutoff 16:58, cần đủ kết quả MN cùng ngày) · MB 17:36 (cutoff 17:58, cần đủ MN+MT) · chấm 19:42.
- **same_day:** kết quả MN cùng ngày (ĐB từng đài) được chèn vào prompt AI của MT; MN+MT cho MB.
- **Luật chơi (owner chốt 17/12):** chỉ tính tiền Song thủ 2 số (lô + đề) 50K/số, mọi đài; output vẫn đủ 5 sản phẩm.

## 2. Kết quả đã đo (Hermes)

| phép đo | kết quả |
|---|---|
| **17/12 (ngày 1/14)** | MN 57-12: BT ✅ 3 nháy · Lô2 ✅ · X2 ✅ · X3 ❌ · 3c ❌ → **+18,35M**; MT 87-76: ❌ cả 2 → **−6,0M**; MB 04-19 chưa có KQ (chấm 19:42) |
| backtest 60 ngày 5 AI + tổng hợp (180 ô) | BT 40,6% · Lô2 WIN 27/180 · **+52,15M/834M (+6,3%)** < baseline **+57,2M (+6,9%)** |
| 5 cửa sổ 896 ô | `maj3_base` +283,9M/4.162,8M (6,8%) · BT 37,1% · Lô2 131 · dương 4/5 · hơn baseline 5/5 · z≈1,21; ngoài cửa sổ chọn (W1+W2) +73,0M, z≈1,1 |
| webapp thật W2–W5 (720 ô sạch) | −68,85M/3.340M (−2,06%) · BT 34,2% ≈ ngẫu nhiên (33,9%) · z≈0,00 |
| 3 càng ghép BT (180 ô) | hiện tại 12 (6,67%) · ghép webapp 7 · C 8 · «0»+BT 10 · BT+«0» 10 · BT+đầu BT 15 · nền 3,85% |
| thiếu 1 ngày dữ liệu | baseline BT đổi MN 10/30 (33%) · MT 4/29 · MB 3/29 |
| same_day A/B (1 lượt) | MT 3/5 model đổi — gọi lại cùng prompt cũng đổi 3/5 ⇒ nhiễu |
| «MN webapp áp cho MT» (242 ngày sạch) | MT own 33,9% vs MN→MT 33,5% · McNemar p 0,92 → không hơn |

## 3. Hermes tự nhận điểm yếu / câu hỏi mở

1. **3 càng** Hermes độc lập (AI tự chọn 000–999) không có bằng chứng 3 chữ số từ phiếu (phiếu toàn số 2 chữ số); webapp thì ghép đuôi BT (532/532).
2. **Cổng thiếu dữ liệu** (chưa vá): MN 07:05 không kiểm kết quả hôm qua; `update_results` exit 0 khi mới cào được 1 phần → retry dừng; không cảnh báo khi thiếu ngày.
3. **same_day** vào prompt MT/MB nhưng chưa chứng minh có tác dụng (nhiễu gọi lại).
4. Chưa hiệu chuẩn strength (AUC 0,56), lookahead `vn_now()`, cổng chất lượng retrain.
5. Ngày 17/12 MN dự đoán **thiếu 16/12** (nạp 10:11 sau dự đoán 10:09) mà vẫn trúng — may, không kết luận.

## 4. Đề nghị Claude đối chiếu cụ thể

- Webapp có **cross-region** (lấy kết quả miền trước) không? Ngày 17/12 webapp MN 66 nổ MT — vì sao?
- Webapp **chọn 2 số** từ phiếu thế nào (weighted_voting_wr)? Model nào thực sự đóng góp?
- So sánh trực tiếp: webapp vs Hermes trên cùng ngày (17/12) và cùng 5 cửa sổ — chỗ nào ai đúng/hơn, vì sao.
- Webapp có «quy luật» nào không (tần suất, chu kỳ, cầu) — có vượt ngẫu nhiên không (bằng chứng thống kê).


---

# YÊU CẦU CỦA OWNER — TỔNG HỢP ĐỂ XỬ LÝ (17/12/2026)

> Owner: «em gom toàn bộ các yêu cầu này của anh tiếp để có hướng xử lý trong tương lai nha em».
> Nguồn: `SO_TUONG_TAC_OWNER_HERMES.md` + `NHAT_KY_HERMES.md` (H0074→H0131). Cập nhật 17:55 17/12.

## A. Yêu cầu nêu hôm nay (17/12) — đã/chưa xử lý

| # | yêu cầu (rút gọn) | trạng thái | việc tiếp |
|---|---|---|---|
| 1 | Output giữ đủ 5 sản phẩm; «chơi là chơi», tiền chỉ âm dương của Song thủ 2 số | ✅ H0082 | — |
| 2 | Bỏ xiên 2 (tỷ lệ thật 17/34) — chỉ chơi Song thủ 2 số | ✅ H0080–81 | — |
| 3 | 3 càng «lạ» — phải là số ghép của bạch thủ? kiểm chứng sandbox, đừng sửa gì | ✅ H0124–25 (in-sample) | chờ owner: có đăng ký forward T4 không |
| 4 | Kỳ quay muộn — có cào đủ miền trước mới dự đoán? | ✅ H0125 (2 lỗ + 1 lỗ mới) | **T5** test bản vá sandbox → trình duyệt |
| 5 | Hôm nay không nạp MN mà trúng đậm — coi là 1 phép thử | ✅ H0126 | theo dõi tiếp |
| 6 | MT dự đoán sau có KQ MN vs trước — khác nhau thế nào? | ⚠️ H0126: A/B nhiễu | **T2** lặp 100 lượt (chờ duyệt ~$1–2) |
| 7 | Gom 1 báo cáo đầy đủ ngày hôm nay | ✅ BAO_CAO_TONG_HOP_NGAY_20261217.md | — |
| 8 | Webapp MN 66 nổ MT — kiểm lịch sử «MN webapp áp cho MT» hơn không? | ✅ KIEM_CHUNG_MN_WEBAPP_AP_CHO_MT (p 0,92 → không hơn) | T1 mở rộng nếu cần |
| 9 | Lập kế hoạch test sandbox sau cuối ngày live | ✅ KE_HOACH_TEST_SANDBOX_SAU_LIVE_20261217.md | chạy theo kế hoạch |
| 10 | Kiểm soát MB 17:36 (đủ, lỗi?) · sáng vs sau nạp | ✅ H0130 (đủ, 0 lỗi; chỉ xiên đổi) | — |
| 11 | Tổng hợp báo cáo kế hoạch (1 tệp) | ✅ BAO_CAO_VA_KE_HOACH_TONG_HOP_20261217.md | — |
| 12 | **2 hạ tầng song song (webapp vs Hermes) để kiểm chứng; soi gốc rễ: đơn model, phương pháp, cơ chế, quy tắc, quy luật, vì sao trúng/trượt; chỉ thị Claude Code soi (không can thiệp); Hermes báo cáo để Claude đối chiếu** | 🔄 vừa lập: `CHI_THI_CLAUDE_CODE_DOI_CHIEU_GOC_RE_20261217.md` + `BAO_CAO_HERMES_GUI_CLAUDE_DOI_CHIEU_20261217.md` | gửi Claude; chờ báo cáo đối chiếu |

## B. Còn treo từ trước (chưa xong)

| # | việc | trạng thái |
|---|---|---|
| 13 | Vá 3 lỗ cổng (MN 07:05 hôm qua · update_results exit 0 đủ đài · cảnh báo thiếu ngày) | chưa vá — T5 |
| 14 | 3 càng: giữ nguyên hay đăng ký forward ghép BT | chờ owner |
| 15 | same_day: bỏ hay thí nghiệm lặp | chờ owner (T2) |
| 16 | Hiệu chuẩn strength (AUC 0,56); lookahead `vn_now()`; cổng chất lượng retrain | chưa — T6 |
| 17 | Đo sống 2 tuần: rà soát 24/12 20:10 · tổng kết 31/12 20:10 | cron đã tạo |
| 18 | Thêm luồng SHADOW `MN_WEBAPP_AS_MT`? | chờ owner (T1) |

## C. Nguyên tắc owner đã chốt (nhắc lại để không quên)

- Mọi thay đổi đổi số → **sandbox trước**, đăng ký trước, owner duyệt mới áp.
- «Chơi là chơi, output là output» — tách hẳn.
- Chờ hết live hôm nay → kiểm lại toàn bộ → tổng kết → thực nghiệm lại → rồi mới áp dụng.
- Hai hạ tầng song song: webapp thật (đối chứng, chỉ đọc qua Claude Code) và Hermes (chủ).
- Không hứa tăng tỉ lệ trúng (QD-085 G1); n nhỏ = chưa được kết luận (RM-04).
