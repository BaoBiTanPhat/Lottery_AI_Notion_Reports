# Q12 · FU-531 — GÓI SỬA PROMPT AI THEO A-10, TRÌNH TỪNG THAY ĐỔI (06/12/2026)

> Theo yêu cầu bài TanPhatAI owner chuyển 06/12 chiều: mỗi thay đổi ghi **TRƯỚC (nguyên văn) · SAU (đề xuất) · dữ kiện AI nhận có thêm/bớt không ·
> phần quy luật trung lập được giữ · cách kiểm sau cài**. Số dòng theo payload thật MN 06/12 (`dump/2026-12-06/payload_MN_2026-12-06.txt`, khớp băm
> trace; phần system dòng 1–121 giống hệt ở MN · MT · MB). **CHƯA SỬA GÌ** — prompt đang đóng băng (QD-084 · QD-094), mọi thay đổi cần mã QD.
>
> **Đính chính V11294:** bản trước gọi nhóm A là «11 sửa chữ». Sai một phần — hai mục cũ A6 (bỏ khối «KẾT QUẢ NGÀY TRƯỚC») và A7 (lọc lịch sử đài theo
> thứ) **đổi dữ kiện AI nhận**. Bảng này chuyển chúng sang nhóm **D** (đổi dữ kiện), cùng tập giải nguồn và thang Strength.
>
> Sửa prompt để đúng A-10 **không** tự chứng minh tăng tỉ lệ trúng (QD-085 G1). Mọi thay đổi có thể làm câu trả lời AI đổi ⇒ số AI và FINAL có thể đổi;
> tác động chỉ đo được khi chạy thật.

## Nhóm A — chỉ sửa chữ (không thêm/bớt dữ kiện AI nhận) · khuyến nghị duyệt trọn nhóm **[ĐÍNH CHÍNH V11297: KHÔNG khuyến nghị duyệt trọn nhóm — duyệt từng mục; «không thêm/bớt dữ kiện» ≠ «không đổi hành vi AI / bộ đọc» — bản 2 ở V11297]**

| mã | TRƯỚC (nguyên văn · dòng) | SAU (đề xuất) | vì sao |
|---|---|---|---|
| A1 | «Strength ≥ 8: **CHỐT HẠ** 1 SỐ…» · «Strength 6-7.9: **CHỐT HẠ** 1-2 SỐ…» (51-52) · ví dụ «→ **CHỐT HẠ**: 64…» (68, 74) · «6. Đưa ra **CHỐT HẠ** rõ ràng…» (240) | «CHỌN 1 SỐ» · «CHỌN 1–2 SỐ» · «→ CHỌN: …» · «6. Đưa ra lựa chọn rõ ràng…». Giữ nhãn máy `"decision": "CHOT_HA"` (mã chấm phiếu đọc nhãn này — `scheduler.py:4647`), thêm chú thích «nhãn máy, không phải lời khẳng định» | gỡ mâu thuẫn với lệnh cấm «chốt hạ» (248, 339) — M1 mức cao |
| A2 | ba thang confidence: «CAO / TRUNG BÌNH / THẤP» (116) · «HIGH… MEDIUM… LOW» (272-275) · «Nếu evidence mạnh chỉ cho 1 số → confidence = CAO» (312) · cấm «tin cậy cao» (339) | một thang CAO / TRUNG BÌNH / THẤP; luật cấp (272-275) đổi sang thang này; **bỏ** câu 312; 339 giữ cấm lời nói quá nhưng ghi rõ «nhãn CAO theo mục 4 được phép» | gỡ ba câu ngược nhau — M4 |
| A3 | ví dụ 1 «→ CHỐT HẠ: 64 (chính), **46** (phụ — evidence độc lập: ảnh đối)» (68) · JSON mẫu `"main_number": "64"`, `"secondary_number": "46"` (96-97) | ví dụ 1 chỉ giữ số chính (hoặc số phụ KHÔNG là biến thể, kèm lý do độc lập); JSON mẫu số phụ không là biến thể; mọi số ví dụ ghi «giả định» (kể cả JSON mẫu và ví dụ ở KỶ LUẬT HÌNH THỨC 254) | ví dụ đang dạy đúng điều 254 cấm — M3 |
| A4 | «Width > **Diversity** > **Recency** > Caution» (287) · «`numbers[0]` = BẠCH THỦ», «`numbers[1]`» (310, 313) · «`main_numbers[1]`» (327) · «OUTPUT BẮT BUỘC … được parser bỏ qua nếu thiếu» (322) | «Width > Caution» (hoặc định nghĩa hai kỷ luật kia) · `prediction.main_number` / `prediction.secondary_number` · đưa 3 trường của mục 13 vào JSON mẫu và bỏ chữ «BẮT BUỘC» mâu thuẫn | mệnh lệnh trỏ vào thứ không có — M7 · M8 · M9 |
| A5 | «GAN cao KHÔNG có nghĩa "sắp ra" **— chỉ là thông tin tham khảo**» (37) | «GAN cao KHÔNG có nghĩa "sắp ra".» (giữ phần owner giữ — QD-037) | vế đuôi ngầm nói có dữ liệu gan — M12 |
| A6 | «Không được copy **số mạnh phổ biến** vào main mà không ghi justification.» (331) | bỏ câu | trỏ vào bộ số đồng thuận đã gỡ (QD-094 BỎ) |
| A7 | «1 SỐ DUY NHẤT … có **xác suất trúng lô CAO NHẤT**» (309) · «Phân tích **pattern riêng** của từng đài» (237) | «1 số có lập luận mạnh nhất từ dữ kiện» · «đọc dữ kiện riêng từng đài; mọi "pattern" ghi rõ là giả thuyết» | ngược câu «mọi số cùng nền b, chưa có quy luật kiểm chứng» — M5 · M6 |
| A8 | ba con số «nền» không ghi thước: 33,4% (41) · 41,9% (131) · 60,4% (134) · chữ «WIN» cho tiêu chí định dạng (334) · «G8 từ TẤT CẢ đài nguồn» (15) · «không chứa tỉ lệ thắng» (9, 245) | ghi thước cạnh từng nền (vd «nền của ô "3 nguồn" — thước 90 ngày 07/08») · «Tiêu chí đạt chuẩn định dạng» · «G8 (MN/MT; MB không có G8)» · «không chứa thành tích model» | nhãn sai/mập mờ — M13 · M14 · M15 · M16 |
| A9 | 4 mệnh lệnh riêng MB + «nhóm no-token» trong prompt MN/MT (260 · 275 · 283 · 342-343) | in luật MB chỉ ở prompt MB; bỏ «nhóm no-token» khỏi prompt AI | lẫn luật miền khác (A-10 câu 1 «đúng miền») |
| A10 | «BẮT BUỘC ghi reasoning: "🎯 BT pick: XX — lý do: ..." TRƯỚC khi format output» (315) ↔ câu đuôi tầng gọi hãng «chỉ JSON» | đưa phần «BT pick — lý do» vào một trường JSON (vd `analysis.bt_pick_reasoning`) | hai lệnh ngược nhau — M11 |
| A11 | dòng 8 và YÊU CẦU 2 (236) nói khối ĐIỀU KIỆN có «giải nguồn» — khối 127-135 không có | thêm một dòng «Giải nguồn: …» vào khối ĐIỀU KIỆN (cùng nội dung dòng 47 — không thêm dữ kiện mới) | tự mô tả lệch |

**Giữ nguyên (quy luật trung lập A-10 câu 1 đã có):** miền · thứ · bộ đài · số đuôi lô · nền b (131) · độ trễ nguồn D/D-1 (130, 289-293) · hạn chốt/giờ xổ (129)
· trạng thái bằng chứng (132-135) · phương pháp cụm/trục/pha ghi là «công cụ lập luận, không phải quy luật đã chứng minh» (10) · kỷ luật độ rộng ≤ 2 số.

## Nhóm D — ĐỔI DỮ KIỆN AI NHẬN · quyết riêng từng mục

| mã | TRƯỚC | phương án | dữ kiện thêm/bớt | ghi chú |
|---|---|---|---|---|
| D1 | «📅 KẾT QUẢ NGÀY TRƯỚC (2026-12-05): Bình Phước … Hậu Giang … Long An …» (208-211) — cắt 3 đài (`gpt_analyzer.py:2946`), thiếu TP. HCM; lặp ĐB/G8 đã có ở NGUỒN 3 | (a) **bỏ khối** (khuyến nghị) **[ĐÍNH CHÍNH V11297: trái QD-094 GIỮ «kết quả ngày trước» — khuyến nghị nay là LẤY ĐỦ ĐÀI, ghi rõ cùng gốc NGUỒN 3; bỏ khối cần anh đổi QD-094]** · (b) lấy đủ đài | (a) BỚT một khối lặp — không mất thông tin (NGUỒN 3 có đủ 4 đài) · (b) thêm đài thiếu, vẫn lặp | lặp cùng gốc trái RR §3 (269) |
| D2 | «🏛️ LỊCH SỬ ĐÀI XỔ HÔM NAY (MN, Chủ Nhật)» + «4. **FOCUS VÀO THỨ**» — truy vấn 3 kỳ gần nhất KHÔNG lọc thứ (`:3107-3112`) | (a) **lọc đúng thứ** (khuyến nghị — đúng nhãn và YÊU CẦU 4) · (b) giữ dữ kiện, đổi tiêu đề thành «3 kỳ gần nhất, mọi thứ» và bỏ «FOCUS VÀO THỨ» | (a) ĐỔI dữ kiện ở đài xổ 2 buổi/tuần (vd TP. HCM T2+T7, Đà Nẵng T4+T7); đài xổ 1 buổi/tuần không đổi · (b) không đổi dữ kiện | ngày 05/12: TP. HCM 2/3 kỳ là Thứ Hai |
| D3 | 6/18 giải MN/MT, 11/27 số MB (47; dữ liệu 139-206) — tập ⭐ học thuyết V6.1 «G3-G6 KHÔNG soi» **[RÚT LẠI V11297 — phản biện độc lập · chỗ gốc: báo cáo + ma trận V11294 (06/12) · câu sai: «đúng tập ⭐ của học thuyết V6.1 "G3-G6 KHÔNG soi" (b43ebc9)» · điều đúng: tập ⭐ V6.1 của MN/MT là ĐB·G8·G7·G1·G2 — KHÔNG có G5 (`gpt_analyzer.py:379-381`) mà `_GIAI_THUAN` MN/MT có G5; gốc thật = `PRIORITY_PRIZES` V2.5b (`gpt_analyzer.py:2546-2561`) + G5 theo chú thích «P2-H1: Owner SSOT includes G5 for MN/MT» (`:2558`; tìm trong tài liệu: 0 — chưa tra được nguồn owner); MB khớp tập ⭐. Kiểm: `sed -n '377,386p;2544,2562p' web/backend/gpt_analyzer.py` · quyết định đã dựa trên câu sai: không có (Q12 D3 chờ anh; khuyến nghị (a) không phụ thuộc gốc). Kết luận «câu 47 "giới hạn của dữ liệu" sai sự thật — tập con do mã chọn, chưa kiểm chứng» GIỮ.]** | (a) **đưa đủ 18 giải** MN/MT · đủ 27 số MB · (b) giữ 6 giải, sửa câu 47 thành «chỉ đưa 6 giải theo cấu hình mã (học thuyết V6.1, chưa kiểm chứng)» | (a) THÊM 12 số mỗi đài MN/MT, 16 số MB — prompt dài thêm khoảng 2–3 nghìn ký tự · (b) không | không giả định thêm dữ liệu làm tăng tỉ lệ trúng; câu hỏi là «không nhồi lựa chọn chưa kiểm chứng» (A-10 câu 2) |
| D4 | thang Strength cộng điểm «Trùng pha (nhiều đài báo cùng trục/biên): 0-2đ» · «Độ dày đuôi giải phụ (≥3 lần:2…)» · «Nhịp chu kỳ (liên tiếp)» (29-32) | (a) **bỏ 3 tiêu chí** trái mục 6 và mục 5 (đổi thang còn 2 tiêu chí ĐB/G8 và ảnh đối, hoặc chấm theo chất lượng bằng chứng) · (b) giữ, ghi rõ là quy ước chưa kiểm chứng | đổi CÁCH AI tự chấm ⇒ strength/verdict phiếu AI đổi ⇒ hệ số phiếu trong FINAL có thể đổi | boost trá hình (A-10 câu 2) — M2 mức cao |
| D5 | chỉ một câu toàn hệ «CHƯA có quy luật nào được kiểm chứng ngoài cửa sổ chọn» (132) | thêm dòng `Cửa sổ của ô này: NO_VERIFIED_WINDOW` cho ô miền × thứ đích. **Chỉ ghi khi đã rà**: rà toàn bộ 21 ô trước (hiện chưa ô nào có bằng chứng backtest gốc + ngoài thời gian trong kho) | thêm một nhãn | A-10 câu 3; không tự kết luận mọi ô khi chưa rà xong |
| D6 | các tuyên bố đã đo thiếu trường: hội tụ «3 nguồn» 26,5% vs 33,4% (41) · «0/42 chiến thuật» (133) · luật đào 60,0% vs 60,4% (134) · KỶ LUẬT HÌNH THỨC «đã đo riêng» (253-254) · trần MB 52% / 60% (342) · «MB mỏng hơn 3-4 lần» (MB05:284) | mỗi câu: bổ sung đủ provenance (mã phép đo) · nền (thước) · mẫu (n) · độ bất định · trạng thái bằng chứng — **câu nào không chuyển sạch được thì bỏ** (A-10 câu 2 «drop/block»). Trần MB: gốc «ceiling 52% cho best AI, 60% cho best no-token» (CP-7.9) là thành tích nhóm model ⇒ đề xuất bỏ hoặc thay bằng điều kiện trung lập về số đuôi lô MB **[ĐÍNH CHÍNH V11297: QD-094 GIỮ trần confidence, BỎ phần thành tích ⇒ GIỮ trần, chỉ thay con số 52% / 60% bằng trần theo nhãn — không bỏ trần]** | thêm/bớt câu thông tin, không thêm số dự đoán | owner GIỮ «trần confidence» và «kỷ luật hình thức» theo QD-094 ⇒ hai câu này cần anh quyết riêng |

## Nhóm C — cổng / vận hành (không đổi số)

C1 cổng máy kiểm A-10 câu 2 theo nghĩa (thay đếm 5 chuỗi) · C2 đưa `_HAN_CHOT_THUAN` (`gpt_analyzer.py:908`) vào bộ tự kiểm giờ chốt · C3 sửa chú thích «vân tay
phủ trọn payload gửi đi» (`:6138-6140`) và băm thêm câu đuôi theo hãng · C4 ngưỡng Strength 6/8 sửa được trên trang Cài đặt không qua QD — gộp FU-500.

## Kiểm sau cài (cho mọi mục được duyệt)

1. Dump lại prompt bằng `dump_khop_bam.py` sau lượt đầu tiên có mã mới ⇒ băm khớp trace của lượt đó (chứng minh bản dump = bản gửi, phần đã băm) + đối chiếu câu đuôi.
2. Chạy lại ma trận A-10 trên payload mới (cùng 27 vế) — mỗi mục duyệt phải chuyển sang CO; cổng chuỗi chỉ hỗ trợ, không tự chứng nhận ngữ nghĩa.
3. So trước–sau payload theo từng mục (diff chữ) + đếm ký tự; ba miền riêng.
4. Báo riêng **đã cài** (sha tệp phục vụ, PID) và **đã chạy tự nhiên** (lượt AI thật đầu tiên có băm khớp bản dump mới).
