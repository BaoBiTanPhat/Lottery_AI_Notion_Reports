# V11264 — Rà 2 phân tích Notion AI: prompt AI chính thức chưa thuần ngữ cảnh (đo production) · «0/218» giữ nguyên · đính chính D-28 (03/12/2026)

> Tầng (RM-12): REPORT_PROVEN — đo trên trace production (bản đồng bộ 03/12 09:45) · dump từ hàm đang phục vụ · cổng có sẵn trong kho. Không đổi
> mã đang chạy, không cài, không ghi DB.

## 1. Tóm tắt

- Owner chuyển 2 bản phân tích Notion AI (11:00:20). Ý nặng nhất **ĐÚNG**: prompt AI chính thức **chưa thuần ngữ cảnh** — trace production
  2026-11-30: 40 lượt AI chính thức · phân bố contam_hits {4: 40} · lượt = 0: 0; cổng `CONTAMINATION_GATE_V2`: 1665 điểm ô nhiễm trước đợt tối → **969 sau đợt tối (−42%)**, **0/9 prompt đạt** cả hai.
- Đợt tối 03/12 đi đúng hướng nhưng không đụng phần thành tích model và «ĐỀ XUẤT PYTHON». Bước 2 (FU-519) trình owner — chưa làm.
- «0/218» (V11221) có vế tiền như Notion AI nêu, nhưng bỏ vế tiền vẫn **0/218** (p Holm nhỏ nhất 1,0).
- Agent đính chính: NOTION-D-28 ghi «bị thay bởi QD-085» cả mục là sai một phần — hợp đồng «LLM thuần ngữ cảnh» còn hiệu lực.

## 2. Owner yêu cầu gì (nguyên văn + giờ — prompt chính VÀ mọi yêu cầu trong phiên)

| giờ (VN) | nguyên văn |
|---|---|
| 03/12 11:00:20 | *"Có các phân tích từ AI Notion em xem dùm anh"* (kèm hai bản phân tích Notion AI) |

## 3. Đào bới / phát hiện

1. **Trace production** — mỗi lượt AI ghi `runtime_prompt_contam_hits` đo trên chuỗi đã gửi: 2026-11-30: 40 lượt AI chính thức · phân bố contam_hits {4: 40} · lượt = 0: 0.
2. **Cổng `CONTAMINATION_GATE_V2`** trên 18 bản dump (trước / sau đợt tối, 3 miền × 3 model): 1665 → 969 điểm; producer vi phạm 31 → 15;

> ⚠ **RÚT LẠI — RL-095 (03/12/2026, V11266):** số «1665 → 969 điểm» (cổng CONTAMINATION_GATE_V2, 9 prompt) đếm trên bản dump KHÔNG nạp .env máy chủ ⇒ prompt MB thiếu khối MB RULE STACK. Đo lại CÓ .env (cùng đầu vào ngày 02/12): trước đợt tối 1671 · sau đợt tối 972 điểm (đầu vào chuẩn hoá: 1674 · 975 — cổng lệch vị trí ở ký tự biến thể U+FE0F); 0/9 đạt KHÔNG đổi. Phép đo tái lập: `docs/phien_20261203/fu519/dump_vps_fu519.py` + `ket_luan_dump_vps.py`. Quyết định dựa trên số sai: duyệt bước 2 (QD-094) — dựa trên «0/9 đạt», giữ nguyên. Sổ rút lại (kho riêng) RL-095.

   0/9 → 0/9 đạt. Còn (MB): «Thứ … HAY RA» · «ĐỀ XUẤT PYTHON» (đáp án đưa sẵn kèm «AI nên ưu tiên») · lịch sử thắng của chính model · tổng chữ số
   số trúng · tần suất đuôi · hiệu suất gần đây / số đã trúng · bảng xếp hạng model + «ưu tiên patterns từ models có win_rate cao hơn» · MB HARD
   MODE («AI TOKEN GẦN NHƯ BẤT LỰC», «accept SKIP», «4 tuần 0 WIN → xem xét SKIP»).
3. **SKIP** không làm mất số (bộ gộp: phiếu × 0,4–0,7) — nhưng là chỉ đạo dựa trên thành tích.
4. **«0/218»** — tiêu chí (2) có «tiền theo nháy > 0»; bỏ vế tiền: chỉ 2/218 khung z ≥ 2 (lane HYBRID bạch thủ +2,26 · deepseek-reasoner song thủ
   +2,00), cả hai p Holm 1,0 ⇒ 0/218 theo đúng thước TRÚNG/TRƯỢT.
5. **Thiết kế thuần ngữ cảnh tháng 9** (kho `web/backend/_canonical_v11165/`): 35 producer có cách xử lý định sẵn — khối luật «đổi thành điều kiện
   trung lập», rổ số / thành tích model «bỏ», dữ kiện thô «giữ». Thử chạy bản dựng MB 03/12: tầng 2 lấy điều kiện từ luật đào, gắn nhãn theo số
   trong cửa sổ chọn (vd «26/39 = 66,7% vs nền 42,1% → KHÁC_NỀN_DƯƠNG») và kèm đuôi suy ra ⇒ trái luật cửa sổ chọn và QD-091 14b ⇒ không dùng nguyên.
6. **NOTION-D-28** gán sai trạng thái đêm 03/12 (agent) — đã sửa.
7. **FU-461** — đề xuất «đóng» trong bản 33 câu là của agent (chưa tra QD-081 6d), không phải do owner chưa trả lời.
8. Job luật vẫn chạy sau 14b (17:00 · 20:15 · 20:30 · 04:45 · T2 00:30) — chưa soát người đọc; soát sau lượt cài tối rồi trình owner.

## 4. Hướng xử lý và vì sao chọn

- Không sửa prompt ngay: bước 2 đổi đầu vào AI chính thức ⇒ owner duyệt bảng giữ / bỏ trước (như 14b), rồi chạy khô + dump + cổng V2 9/9, cài sau 18:45.
- Lượt cài tối nay giữ nguyên (đã duyệt, đi đúng hướng, không thêm ô nhiễm).
- Bước 2 thêm ĐIỀU KIỆN trung lập (đúng A-10) thay vì để AI chỉ có dữ kiện thô — trả lời đúng lo ngại «tinh gọn quá tay».

## 5. Đã làm gì (CODE_DID)

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| sổ quyết định NOTION-D-28 | «SUPERSEDED_BY_QD085» cả mục | ACTIVE · `thay_boi_mot_phan` QD-085 | 03/12 11:14 (đính chính giờ 11:29: bản đầu ghi nhầm «~12:10») | sổ 0 TRÔI |
| đo ô nhiễm | chưa có số trên trace / dump sau đợt tối | trace 40/40 · cổng V2 0/9 → 0/9 | `do_o_nhiem_trace.py` · `quet_o_nhiem_v2_dump.py` | tái lập |
| FU-519 | — | mở, chờ owner | V11264 | — |

## 6. Cổng kiểm

`_v10920_decision_ledger.py` 0 TRÔI · `CONTAMINATION_GATE_V2` (có sẵn, thử chặn từ tháng 9) · cổng báo cáo ① ②.

## 7. Vướng vấp

Không có vướng vấp kỹ thuật; một lỗi của agent được tìm ra (trạng thái D-28) và sửa trong phiên.

## 8. Gỡ về

Sổ: `git revert`. Không có gì trên máy chủ.

## 9. Theo dõi tiếp

- 18:46 hôm nay: lượt cài tối (14b · 14c · FU-337 · FU-461 · FU-413 · FU-497/224 · khoá quản trị · FU-517).
- FU-519: chờ owner duyệt bảng bước 2. Sau lượt tối: soát người đọc 5 job luật (RM-20) rồi trình.
- FU-486 (05/12) · FU-462 (~09/12) · FU-516.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | mục 2; hợp đồng D-28 (27/08 21:19) · A-10 (04/09/2026 23:27) | `docs/SO_TUONG_TAC_OWNER.md` · sổ quyết định · Notion Current Control (chỉ đọc) |
| `CODE_DID` | prompt chính thức còn 4/5 dấu thành tích model ở 40/40 lượt | trace production · dump · cổng V2 |
| `DOC_SAID` | Notion AI: «còn win rate … SKIP»; sổ kho: D-28 «bị thay» | hai bản phân tích · sổ quyết định (đã sửa) |

**Lệch giữa các lớp:** `OWNER_SAID` (D-28 · A-10 thuần ngữ cảnh) ≠ `CODE_DID` (prompt chính thức ô nhiễm 100% lượt) — FU-519. `DOC_SAID` (sổ: D-28 bị
thay) ≠ `OWNER_SAID` — đã sửa sổ.

TanPhatAI cần làm: ghi NOTION-D-28 CÒN HIỆU LỰC (chỉ vế «signal trước, ranking sau» đóng theo QD-085 G1); ghi «prompt AI chính thức chưa thuần ngữ cảnh — đo production 40/40 lượt; đợt tối 03/12 giảm 42% nhưng 0/9 đạt» và FU-519 chờ owner; «0/218» đúng cả theo thước TRÚNG/TRƯỢT; FU-461 «đề xuất đóng là của agent»; theo dõi lượt cài tối 03/12.
