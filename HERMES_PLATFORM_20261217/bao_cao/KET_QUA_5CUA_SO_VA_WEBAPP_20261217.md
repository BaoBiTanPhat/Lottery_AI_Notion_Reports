# KẾT QUẢ 5 CỬA SỔ + WEBAPP BẢN SAO + ĐIỂM MẠNH/YẾU (H0097 · 17/12/2026)

## 1. Kết quả các phương pháp trên 5 cửa sổ 60 ngày (896 ô, sandbox)
| Phương pháp | Cửa sổ dương | Hơn baseline | Tổng P/L 896 ô | ROI | BT trúng | Lô2 WIN |
|---|---:|---:|---:|---:|---:|---:|
| **maj3_base** (≥3/5 AI cùng BT → AI + phụ đa số; <3 → baseline) | 4/5 | **5/5** | **+283,9M / 4.162,8M** | **+6,8%** | 332/896 (37,1%) | 131 |
| gptoss_base_maj (≥3 AI → AI; <3 → gpt-oss) | **5/5** | 3/5 | +244,05M / 4.162,8M | +5,9% | 336/896 (37,5%) | 122 |
| maj2_base (≥2/5 AI → AI; <3 → baseline) | — | — | +190,6M / 4.162,8M | +4,6% | 335/896 (37,4%) | 125 |
| baseline tần suất 30 ngày | — | — | +49,6M / 4.162,8M | +1,2% | 315/896 (35,2%) | 118 |

- 2 cửa sổ mới: **W2 17/04–15/06**: baseline −43,8M; maj3_base −9,7M; gptoss_base_maj **+24,3M**; webapp +14,05M. **W1 16/02–16/04**: baseline +38,8M; maj3_base **+82,7M (10,1%)**; gptoss_base_maj +14,5M; webapp +62,7M (chỉ 144 ô có bundle).
- Paired BT `maj3_base` vs baseline trên 896 ô: chỉ mới 107 · chỉ nền 90 · z≈**1,21** (chưa ý nghĩa 0,05); chênh P/L +234,3M nhưng phương sai lớn.

## 2. Webapp bản sao (chỉ đọc final_bundles để đối chiếu)
- 3 cửa sổ trước (538 ô): webapp −90,65M (−3,6%), BT 33,8%; W2 +14,05M; W1 +62,7M (144 ô) ⇒ xấp xỉ **−13,9M trên 862 ô** (ROI ≈ −0,3%); `maj3_base` +283,9M trên 896 ô.
- Cảnh báo cũ vẫn hiệu lực: bản sao có `model_count` lịch sử 6–15, thiếu bundle ở một số ngày → **chưa phải webapp thật**; cần Claude Code soi và/hoặc owner xuất dữ liệu thật.

## 3. Điểm mạnh / yếu để owner quyết
- **maj3_base:** mạnh nhất về tổng P/L/ROI, đơn giản, rẻ (chỉ 5 AI, không gọi thêm gpt-oss); thắng baseline cả 5 cửa sổ; yếu: có 1 cửa sổ lỗ nhẹ (−9,7M), nửa sau nhiều cửa sổ xấu, z=1,21 chưa ý nghĩa, lãi tập trung MB, nguy cơ overfit do quét 17+ quy tắc.
- **gptoss_base_maj:** dương cả 5/5 cửa sổ, ổn định hơn, nhưng ROI thấp hơn (5,9%) và chỉ thắng baseline 3/5.
- **Webapp bản sao:** nhiều model, lịch sử dài; 2/3 cửa sổ đầu âm; số liệu bản sao không đủ tin để kết luận webapp thật kém hơn.
- **Chưa đủ cơ sở live/tính tiền** cho bất kỳ phương pháp nào; cần soi webapp thật + thêm kiểm chứng/forward paper.

## 4. Đã chuẩn bị chỉ thị Claude Code
- File `docs/hermes/CHI_THI_CLAUDE_CODE_SOI_WEBAPP_20261217.md` (5 cửa sổ) — yêu cầu soi roster/model thay đổi theo thời gian, combo, weighted voting, fallback/can thiệp tay, `model_count`, xuất dữ liệu thật 5 cửa sổ, so sánh và trả lời câu 4 của owner; chỉ đọc, không sửa.
- Trong bản sao này **không có `claude` CLI** (`which claude` → không có) ⇒ cần owner đưa file chỉ thị cho Claude Code trên máy dev/máy thật.
