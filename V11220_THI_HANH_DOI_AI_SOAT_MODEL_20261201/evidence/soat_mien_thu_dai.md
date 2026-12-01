# Soát cơ chế miền · thứ · đài (nhánh soát chỉ đọc, đối chiếu DB VPS 01/12/2026)

> Tầng (RM-12): `REPORT_PROVEN` — đọc mã + đọc trực tiếp DB, trace, nhật ký trên VPS (`mode=ro`); không sửa, không restart. Script tái lập:
> `soat_mien_thu_dai/q2_calendar.py … q16_kbcite.py`. Agent chính tự kiểm: `_knowledge_base.json` trên VPS ghi 2026-04-26 00:45 và được nạp ở
> `gpt_analyzer.py:3096-3112`.

## (a) Tóm tắt

1. **Lịch đài khớp thực tế.** 10 tuần (22/09 → 30/11): không thiếu ngày, không lẫn đài. MN 3 đài (thứ 7: 4) · MT 2 đài (thứ 5, thứ 7, CN: 3) · MB 1 đài.
   Bảng đếm số đài trong mã khớp 21/21 ô. Một bảng TÊN đài sai ở MN thứ 2/3/4 — chỉ dùng in cảnh báo.
2. **Dự đoán theo miền, không theo từng đài.** Mỗi model một bộ số cho cả miền mỗi ngày; bạch thủ / lô 2 / lô 3 trúng khi số ra ở bất kỳ đài nào trong miền;
   xiên 2/3 bắt buộc cùng một đài. Cách tính tiền `/choi`: 50 điểm/số/đài · 18.000đ/điểm MN, MT · 27.000đ/điểm MB · trả 98.000đ/điểm/nháy ⇒ kỳ vọng −2% mọi
   miền, mọi thứ. Tỉ lệ trúng khác nhau chỉ vì số đài: chọn bừa 1 số — MB 24% · MT ngày 2 đài 30% · ngày 3 đài 42% · MN thứ 7 52%.
3. **Các miền không chạy độc lập — có chủ ý.** MN dùng kết quả hôm qua của cả 3 miền; MT dùng thêm MN cùng ngày; MB dùng thêm MN + MT cùng ngày. 89/105 luật
   khai thác lấy nguồn miền khác (MN: 26/35 từ MB hôm qua). Không rò tương lai: thứ tự xổ khoá trong mã, 105/105 luật hợp lệ về thời gian.
4. **Có trộn sai thật — trong prompt của model AI chính thức.** Prompt nạp `_knowledge_base.json` dựng 26/04/2026 (cũ 7 tháng) từ toàn bộ lịch sử gồm **229 dòng
   đài miền Trung bị gán nhầm MN** (2020–2021). Ví dụ «Quy luật Thứ Năm MN — ĐB hay ra 42 (19 lần)»: 42 đứng đầu nhờ 45 dòng MT; bỏ ra thì 11 đứng đầu, 42
   hạng 3. Ngày 17/09 claude-opus-4-6 chọn 42 làm số chính MN và trích đúng câu này. Prompt còn có «luật hàng đầu» viết cứng MN thứ Năm lấy nguồn «Đà Nẵng … D»
   (đài MT, không xổ thứ Năm, xổ sau MN — không thể có thật). Tháng 11–12 model chính thức trích Knowledge Base 96/132 lượt MN · 75/116 MT · 85/131 MB.
5. **Ngày, thứ, múi giờ: không lệch.** Chấm lại tháng 11: 1.026/1.026 dự đoán · 90/90 bundle · 1.015/1.015 `model_daily_eval` khớp kết quả cùng ngày cùng miền
   (đối chứng lệch 1 ngày chỉ khớp 323/990).

## (b) Bằng chứng (trích)

| Nội dung | Bằng chứng | Trạng thái |
|---|---|---|
| Số đài theo (miền, thứ) đúng 21/21 ô | `scheduler.py:116-126`; `main.py:17973-17977`; q2 | Đang chạy |
| Tên đài dự kiến MN thứ 2/3/4 sai | `scheduler.py:1623-1625` (cảnh báo `STATION_INCOMPLETE`) | Đang chạy, chỉ log |
| Chấm trúng toàn miền, đếm nháy qua mọi đài · xiên cùng đài | `database.py:2925, 2400-2426, 4849, 4893-4920` | Đang chạy |
| Cách tính tiền | `_v10759_money_board.py:17-18, 365-366` | Đang chạy |
| Thống kê cho ML gộp mọi đài, chỉ dùng ngày trước, cửa sổ 30 ngày | `statistical_analyzer.py:50-108, 119-124, 604-710` | Đang chạy |
| Lịch sử riêng từng đài (3 kỳ) chỉ có trong prompt AI | `gpt_analyzer.py:3051-3093` | Đang chạy |
| Knowledge Base cũ + lẫn dữ liệu bẩn | `gpt_analyzer.py:3096-3170`; `_deep_focus_v3.py:98-131, 184-200`; q8 | Đang chạy |
| Prompt chính thức vẫn chế độ cũ | `LLM_CONTEXT_ONLY_V2_LANE=shadow`; trace `LEGACY_PROMPT` 01/12 | Đang chạy |
| Luật viết cứng MN_T5 «Đà Nẵng … D»; hai câu mâu thuẫn; «ngày mạnh/yếu» | `gpt_analyzer.py:2555-2562, 2584-2588, 2635` | Đang chạy (trích 8 lần 11–12/2026) |
| MB chạy lại sau MT: LSTM +0,05 cho đuôi ĐB của MT | `scheduler.py:6133-6136`; `lstm_predict.py:300` | Đang chạy, đổi phiếu MB |
| MT chạy lại sau MN · hệ số ×1,15 | `scheduler.py:6130`; `main.py:9985-9986` | Đã tắt |
| MT ai_chain ×0,95 | `main.py:9987-9988` | Đang chạy |
| combo-super bị ép ≥ 1 số luật | `knowledge_weights.py:304-326`; `combo_super.py:2161-2215`; nhật ký 01/12: MN chèn 07, MB chèn 63 | Đang chạy |
| Lớp ghi đè V10640 MN | `_v10640_official_perslice_override.py:67, 78`; `main.py:10235-10248` — đổi bạch thủ MN 10/92 ngày từ 01/09 | Đang chạy (QD-081 6c giữ) |
| Cổng loại phiếu theo miền | `main.py:9752-9763` — tháng 11 MB loại 49 lượt, MT 4, MN 0 | MB đã tắt V11220 |
| Mốc khoá số MN 15:45 · MT 16:58 · MB 17:58 khớp 4 module | `_v10782_freeze.py:32` + 3 module | Đang chạy |

## (c) Lỗi

| # | Mức | Lỗi | Đổi số official? | Theo dõi |
|---|---|---|---|---|
| 1 | CAO | Knowledge Base cũ 7 tháng, lẫn 229 dòng MT gán nhầm MN, tên đài tách đôi; mục «ĐB gần» là số tháng 4 | Có — lệch phiếu AI (ngày đổi hẳn bạch thủ CHƯA KIỂM ĐƯỢC — trace không lưu toàn văn prompt) | FU-490 |
| 2 | CAO | Khối luật viết cứng Phase 18/19 (nguồn không thể có, câu mâu thuẫn, «TOP RULE 69–90%» ≈ chọn bừa 2 đuôi) | Có — gián tiếp qua phiếu AI | FU-490 |
| 3 | TB | V10640 MN coi bạch thủ ≥ 35% là «chuyên gia» trong khi nền MN đo 46,8% ⇒ 12/12 model đạt, bộ lọc không lọc | Có — 10/92 ngày; owner giữ (QD-081 6c) — chỉ báo | — |
| 4 | TB | Ngưỡng cổng phiếu cố định, không theo nền từng miền ⇒ chỉ chặn ở MB | Có ở MB — MB đã tắt V11220 | — |
| 5–7 | THẤP | Tên đài log MN thứ 2/3/4 · vốn MT `/choi` theo số đài ngày gần nhất · override-watch đếm 1 nháy/đài | Không | FU-494 |
| 8–9 | THẤP tiềm ẩn | Cầu luật combo lấy ngày hôm nay · chốt nhìn trước `/choi` chỉ so giờ | Hôm nay không | FU-494 |
| 10 | THẤP | MB học dùng MT hôm trước, dự đoán dùng MT cùng ngày | Nhỏ | FU-494 |
| 11 | Ghi chú | Nhãn `mt_rerun_post_mn_boost 1.15` vẫn ghi dù cơ chế đã tắt | Không | FU-488 |
| 12 | CHƯA KIỂM ĐƯỢC | Mã đài «BTN» → Bạc Liêu ở bộ cào dự phòng (`scraper.py:493`) | Hiện không | FU-494 |
