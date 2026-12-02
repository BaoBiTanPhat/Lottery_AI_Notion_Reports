# Chạy khô ĐỢT TỐI 03/12/2026 — 14b · 14c · FU-337 · FU-461 · FU-413 (CHƯA CÀI)

Tầng (RM-12): **CODE_READY + DRY_RUN**. Chưa cài, chưa commit. Cài sau 18:45 (QD-091: «câu đổi số chính thức chỉ cài sau 18:45, chạy khô trước»).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
bản sao đã xoá.

## 1. Owner đã duyệt gì — nguyên văn

| câu | lời duyệt | giờ |
|---|---|---|
| 14b · 14c · FU-337 | «2/ đồng ý các khuyến nghị …» (QD-091) — khuyến nghị: «14b gỡ dây chuyền luật đào khỏi đường ra số · 14c gỡ khối BT SWAP · FU-337 gỡ nốt khối Gan/HOT trong prompt (QD-037 thành «đã thi hành»)» | 02/12 23:38:43 |
| FU-461 | «đồng ý với các khuyến nghị đã được kiểm tra đối chứng tra soát kỹ nhé em» (QD-092) — khuyến nghị: «GỠ khối 10B. OWNER ANTI-TRAP DOCTRINE … cùng lần đổi prompt của 14b» | 02/12 23:56:25 |
| toàn bộ | «tiến hành xử lý hết các đề nghị khuyến nghị có bằng chứng rõ ràng nha em» | 03/12 00:01:22 |

## 2. Đổi gì (mã ở `docs/phien_20261203/dot_toi/staging/` — sinh bằng `sua_dot_toi.py`, tái lập được)

| việc | trước | sau |
|---|---|---|
| **14b — prompt** | Gói ngữ cảnh có MINED RULES · RULE TAILS · EVIDENCE TABLE (6 tuần, nguồn×giải) · «Rule candidates» · CONVERGENCE TRAP ALERT · WEEKDAY SCAN 8 tuần · SOURCE LIVINGNESS · SHADOW Block 1 (dòng luật) · Block 2–4 · BỐI CẢNH SOI CẦU (kể luật thành sự kiện) · khối cổng pha PB-18.0 (gpt-oss-120b); bộ «luật làm việc» RR-16.6 có 27 mục, 12 mục dựa hẳn vào luật | Gỡ hết các khối đọc luật đào. Bộ luật làm việc **RR-17.0 còn 15 mục** (gỡ 12 mục: 3 · 10A · 10B · 11–15 · 18–20 · 22; sửa câu ở 11 mục — chỉ BỎ phần trỏ luật, không thêm luật mới; giữ nguyên 4 mục) |
| **14b — số (ML/gộp)** | `MINED_RULES_MODE='soft'`: luật cộng điểm ở smart-ensemble · smart-ml · combo-super (PHASE 4 + CHỐT GẤP) · combo-no-token · cross_region | `'off'` (sửa `main.py` sau khi đợt sáng cài xong) + 3 chỗ dự phòng trong scheduler 'soft' → 'off'. Job chấm luật 20:15 và đào luật thứ Hai **vẫn chạy** (không đọc cờ này) |
| **FU-461** | «10B. OWNER ANTI-TRAP DOCTRINE» + khối «OWNER ANTI-TRAP CHECK» | gỡ cả hai |
| **FU-337** | prompt thật còn «🎯 TOP 5 GỢI Ý (Score/Zone/Trend/Gan)» · «⏳ GAN CAO» · «🔥 HOT» · «🎯 ĐỘ TIN CẬY WEIGHTS» · «⛔ SỐ NÊN TRÁNH» (COLD/HOT) · «🔴 OVERDUE (sắp về)» · «🟢 HOT BY GAP» · nhãn hot_cold/hot_streak · «Top 5 Score» (mục 5) · «Top Score» (5g) · «Top 10 Score» (yêu cầu) | gỡ hết; **giữ** câu G3 «GAN cao KHÔNG có nghĩa "sắp ra"» (QD-037 cố ý giữ) — còn đúng 1 lần mỗi prompt |
| **14c** | Diversity Pass: khi ≥6 model trùng một đuôi thì `UPDATE predictions SET main_numbers` — sửa ngược số bạch thủ ĐÃ LƯU của model yếu nhất | gỡ nhánh sửa số. Phần hạ strength (không đổi số) giữ nguyên |
| **FU-413** | 3 bản danh sách dự phòng còn đội 15 cũ (gpt_analyzer · main ×2) + **4 tập «model AI» viết cứng trong gói ngữ cảnh** thiếu gpt-oss-120b · glm-5.1 | dự phòng = đúng 10 phiếu; phân loại AI theo quy tắc loại trừ (không thuộc 4 ML, không thuộc 4 model gộp) |

**Phát hiện thêm khi soát tận mắt prompt mới (sửa cùng đợt, nhóm FU-413):** prompt MB đang nói SAI với model — «📉 MB Ceiling: Best No-token:
glm-5.1 (7,1%) · 💡 No-token mạnh hơn AI cho MB» (glm-5.1 là AI), «AI token models 14d: 0,0% (0/23)» (thiếu gpt-oss-120b · glm-5.1), «Đa dạng:
THẤP (AI=0)». Sau sửa (dump 02/12): «Best AI: glm-5.1 (7,1%) · Best No-token: smart-ml (6,7%)» · «AI token 14d: 1,9% (1/52)» · «Đa dạng: CAO (AI=1)».

## 3. Prompt dump từ hàm đang phục vụ (ngày 02/12, 3 miền × 3 model)

| miền | model | prompt hệ thống | prompt người dùng | gói ngữ cảnh | tổng |
|---|---|---|---|---|---|
| MN | claude-opus-4-6 | 6.845 → 6.739 | 35.286 → 14.059 | 11.500 → 1.311 | 42.131 → 20.798 |
| MN | gemini-2.5-flash | 6.845 → 6.739 | 35.259 → 14.032 | 11.500 → 1.311 | 42.104 → 20.771 |
| MN | gpt-oss-120b | 6.845 → 6.739 | 38.232 → 14.028 | 14.477 → 1.311 | 45.077 → 20.767 |
| MT | claude-opus-4-6 | 6.845 → 6.739 | 35.330 → 14.759 | 10.890 → 1.355 | 42.175 → 21.498 |
| MT | gemini-2.5-flash | 6.845 → 6.739 | 35.354 → 14.783 | 10.890 → 1.355 | 42.199 → 21.522 |
| MT | gpt-oss-120b | 6.845 → 6.739 | 38.277 → 14.729 | 13.867 → 1.355 | 45.122 → 21.468 |
| MB | claude-opus-4-6 | 6.845 → 6.739 | 37.582 → 16.317 | 12.869 → 2.599 | 44.427 → 23.056 |
| MB | gemini-2.5-flash | 6.845 → 6.739 | 37.606 → 16.341 | 12.869 → 2.599 | 44.451 → 23.080 |
| MB | gpt-oss-120b | 6.845 → 6.739 | 40.668 → 16.426 | 15.846 → 2.599 | 47.513 → 23.165 |

Tổng 9 prompt **395.199 → 196.125 ký tự (−50,4%)**. Gói ngữ cảnh sau sửa vẫn > 500 (sàn `CTX_PACK_SAN`) ⇒ bộ luật làm việc vẫn được bơm.

## 4. Quét bốn lỗi PRJ-PROMPT-COHERENCE trên bản dump — `QUET_PROMPT_DOT_TOI=SACH`

| phép | trước | sau |
|---|---|---|
| dấu vết gan/nóng/lạnh (17 chuỗi) | 270 lần | 0 |
| dấu vết luật đào (33 chuỗi) | 738 lần | 0 |
| dấu vết anti-trap (6 chuỗi) | 249 lần | 0 |
| câu G3 | 1/prompt | 1/prompt |
| mệnh lệnh «Khi … có "X"» treo | 0 | 0 |
| few-shot còn thói quen đã gỡ | — | sạch |
| hai câu ngược nhau: «OVERDUE (sắp về)» ↔ G3 · «Hội tụ MỚI có giá trị» ↔ mục 5g | CÓ | hết |
| cổng dự án `_v11107` (mệnh lệnh mồ côi) | ĐẠT | ĐẠT |

Mọi dòng còn chữ «rule/luật/gan» sau sửa đã đọc từng dòng (RM-09): câu G3 · tiêu đề «KỶ LUẬT …» · «(Volatility Rules)» · «MB CONFIDENCE RULES» ·
«Hai luật cứng H7 và H8» — đều KHÔNG trỏ vào luật đào. Chi tiết + diff: `quet_prompt_dot_toi_out.md`.

## 5. Số chính thức sẽ đổi bao nhiêu — CHẶN TRÊN (30 ngày 03/11 → 02/12, chỉ đọc DB, không phát lại)

Luật chỉ CỘNG điểm ⇒ tắt luật thì chỉ đổi được bộ số của model nào có số được luật cộng lọt vào bộ số cuối; ngày nào không có thì CHẮC CHẮN không đổi.

| miền | ngày | bộ số chính thức CHẮC KHÔNG đổi (phần ML/gộp) | CÓ THỂ đổi (tối đa) | smart-ensemble có thể đổi | smart-ml | combo-super |
|---|---|---|---|---|---|---|
| MN | 30 | 18 | 12 | 4 | 5 | 11 |
| MT | 30 | 24 | 6 | 2 | 0 | 6 |
| MB | 30 | 14 | 16 | 9 | 3 | 11 |

- Phần AI (prompt đổi) **không chạy khô được** — không gọi model trả tiền. Số AI sẽ khác một số ngày; chưa biết ngày nào.
- **14c:** BT SWAP sửa số 124 lần (24/04 → 07/09/2026), **0 lần từ 08/09** ⇒ gỡ không đổi số ngày nào gần đây; chỉ chặn việc sửa ngược về sau.
- Kỳ vọng tiền **không đổi** (−2% như mọi cách chọn — QD-085). Không hứa tăng trúng (RM-03).

## 6. Cổng sửa cùng đợt + thử chặn (RM-15) — `THU_CHAN_DOT_TOI=DAT (19/19)`

| cổng | vì sao phải sửa | thử chặn |
|---|---|---|
| `_v11001_kiem_prompt` (phép máy của QD-037) | **Báo «DAT» giả từ 06/08 tới nay** — chỉ quét chuỗi trong gpt_analyzer, trong khi gan/nóng sinh ở statistical_analyzer · metrics_calculator · feature_engineering | mã mới ⇒ DAT · cổng mới trên mã CŨ ⇒ TRƯỢT (bắt 11 dòng) · thêm lại «GAN CAO» ⇒ TRƯỢT · đổi tên hàm ⇒ TRƯỢT · cổng cũ trên mã cũ ⇒ DAT giả (đối chứng) |
| `_v11195` vế 6d (QD-081) | vế 6d «anti-trap còn trong prompt» bị QD-092 thay ⇒ đảo phép (ast, không tìm chuỗi thô) | mã mới ⇒ đạt · mã cũ ⇒ trượt · thêm lại lời gọi / chữ ANTI-TRAP ⇒ trượt · cả cổng QD-081 trên mã mới ⇒ DAT |
| C25 của bộ tự kiểm 18:05 | ba trường trace PB-18.0 chỉ sinh từ khối cổng pha (gỡ cùng 14b) ⇒ C25 cũ sẽ ĐỎ GIẢ đúng một ngày rồi im mãi ⇒ nay canh khối đó có quay lại không | mã mới ⇒ OK · gpt_analyzer cũ ⇒ LECH |

## 7. Còn lại — KHÔNG đổi trong đợt này (ghi để owner biết)

1. **Diversity Pass vẫn sửa ngược cột strength/verdict_reason** (không đổi số) — 775 lần, lần cuối 29/10. Trái tinh thần «đã chốt thì bất động» ⇒ đề xuất mục theo dõi mới, owner quyết.
2. Luật THỦ CÔNG (`pattern_rules`) 0/160 đang bật ⇒ khối Phase 20 trong prompt và PHASE 3c của combo-super đang NGỦ; đã sửa câu chữ để nếu bật lại một luật thì prompt không tự mâu thuẫn.
3. Prompt MB còn khuyên «accept 'SKIP' nếu evidence yếu» — có từ trước, trái quy tắc «luôn ra số» (V11022); bảng «🏆 HIỆU SUẤT THEO MODEL … AI nên ưu tiên patterns từ models có win_rate cao hơn» vẫn bơm cho official (cờ CONTEXT_ONLY_V2 tắt — V11150).
4. `prompt_registry.py` (sổ đăng ký lớp prompt) đã cũ từ trước (ghi RR-16.4 · CTX-16.4) — không ai đọc để quyết định.
5. **FU-497 · FU-224** (gỡ trang review hub /filter + API lọc 2 số cuối) — owner đã đồng ý «gỡ cùng 14b» nhưng là thay đổi GIAO DIỆN ⇒ cần duyệt ảnh trước (QD-086 C4). Sau 14b, trang đó mở được nhưng danh sách luật sẽ RỖNG.

## 8. Cài và gỡ về

- Cài: khung 18:46–19:55 (hoặc 21:40–23:20), một lần restart, so PID, 24 job, 0 Traceback, admin 401, `_v10647` 14/14, băm 4 bảng khoá; sau cài dump lại prompt từ mã ĐÃ CÀI và quét lại.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- Sổ: QD-037 → «đã thi hành»; kiem_code QD-089 D-2 (so BẰNG chuỗi phiên bản SP-4.5/RR-16.6/PB-20.2) đổi sang phiên bản mới; mô tả QD-081 vế 6d đổi.
