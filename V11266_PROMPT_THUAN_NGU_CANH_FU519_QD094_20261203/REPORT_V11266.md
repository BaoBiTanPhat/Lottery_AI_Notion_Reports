# V11266 — Prompt AI chính thức THUẦN NGỮ CẢNH (FU-519 bước 2 · QD-094) + bản trace F15 thứ hai (03/12/2026 tối)

> Phiên: 03/12/2026 14:52 → 19:22 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** + dump từ mã ĐANG CHẠY với biến
> của tiến trình dịch vụ (RUNTIME_PROVEN cho nội dung prompt). Lượt AI đầu tiên ăn prompt thuần: MN 05:15 04/12.

## 1. Tóm tắt

Owner duyệt bước 2 lúc 14:52:41. Cài 19:18 03/12 (một lần khởi động lại): PID 2399487 → 2426446 · «Added job» 24 · Traceback 0 · admin ⇒ 401 · biến lane trong TIẾN TRÌNH dịch vụ = all · phiên bản SP-5.0 · RR-18.0 · CTX-20.0 · PB-22.0 · _v10647 14/14 OK · QD-027 ĐẠT · 4 bảng khoá dòng cũ giữ nguyên (predictions = (+0) · final_bundles = (+0) · lottery_results = (+0) · model_daily_eval = (+0)).

Trước cài (bản sao máy chủ, 54 lượt dump, 0 lần gọi provider; lượt «có .env» nạp đúng .env gốc máy chủ như dịch vụ): official THẬT sau đợt tối 972 điểm ô nhiễm, cổng V2 0/9, MB còn khối luật 3/3 · bước 2 kéo cần gạt «off» Y HỆT bản cũ 18/18 tệp, và (có .env) = bản cũ BỎ ĐÚNG khối luật MB · bước 2 mặc định cổng V2 9/9 (đầu vào chuẩn hoá 9/9). Sau cài (mã ĐANG CHẠY + biến tiến trình dịch vụ + .env): cổng V2 9/9 · cổng mồ côi `_v11107` ĐẠT + thử chặn 4/4 · bộ thử cờ lane `_v11152` ĐẠT.

Không phải thử nghiệm nâng tỉ lệ trúng (QD-085 G1 giữ nguyên) — kỳ vọng tiền −2% không đổi. Mục đích: AI tự phân tích từ dữ kiện, không bị dẫn
dắt bởi thành tích hay đáp án dựng sẵn — hợp đồng owner NOTION-D-28 «LLM thuần ngữ cảnh» + A-10.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 03/12 14:52:41 | *«Bước 2 thuần ngữ cảnh: anh nhắn «ok bước 2» nếu theo đúng bảng trên, hoặc ghi dòng nào cần sửa, hoặc «để sau». ==>ok em làm đi em ⏎ (không bắt buộc) Có giữ thêm một bản trace 11,7 MB ở nơi khác ngoài máy anh không? ==> làm luôn sạch sẻ đi»* | XÁC_NHẬN + YÊU_CẦU (QD-094) |

Phần trước «==>» là câu hỏi của agent (tin trả lời lời 11:00:20); owner chép lại rồi trả lời.

## 3. Đào bới / phát hiện

1. **Phát hiện ~16:00 (soát người đọc job luật, RM-20): .env gốc máy chủ đặt MB_PROMPT_DOCTRINE_ENABLE=1 từ 05/06 (V10701-M4-LIVE) ⇒ prompt MB official thật có khối «MB RULE STACK (35 PROD + 77 MANUAL) + MB EXPERT DOCTRINE» (≈2,4 nghìn ký tự; câu «Runtime đã cộng PRODUCTION vào score» SAI từ 14b). Mọi bản dump trước đây chạy bản sao KHÔNG nạp .env ⇒ không thấy ⇒ đợt tối 14b SÓT khối này. QD-091 14b thay quyết định bật 05/06 ⇒ gỡ cả ở bản cũ (`_GO_MB_RULE_STACK_14B`); bản thuần vốn không tới khối này.** ⇒ rút lại hai câu đã công bố (RL-094 · RL-095, ghi chú tại đúng chỗ gốc ở kho công khai).
2. Prompt official THẬT sau đợt tối (bản sao máy chủ, CÓ .env, đầu vào ngày 02/12): 972 điểm ô nhiễm trên 9 prompt, cổng V2 0/9;
   trước đợt tối 1671 · độ dài 9 prompt 402,438 → 203,361 ký tự (-49.5%).
3. Cổng V2 bắt nhiều hơn bảng owner duyệt — nhãn «ƯU TIÊN n» của nguồn, thứ hạng giải ⭐, few-shot đếm nguồn, câu «trọng số cao nhất», dòng tail-only
   không truy được về số gốc. Xử theo đúng nguyên tắc của bảng (bỏ chỉ đạo / rổ số; giữ dữ kiện) — ghi đủ ở bảng mục 5.
4. Phép tự thử [3] của cổng mệnh lệnh mồ côi `_v11107` TRƯỢT từ đợt tối (14b gỡ khối «EVIDENCE TABLE» nó dùng làm khối thật) — đo trên bản sao mã đợt tối
   chưa có bước 2 ⇒ lỗi có từ trước, cùng họ (RM-07) ⇒ vá.
5. Hai nơi khác còn trỏ thẳng bản cũ (§60.2): `/api/system-prompt-raw` · bảng áp lực prompt (main.py) ⇒ sửa theo regime.
6. Khối «CẶP ĐÔI» bản cũ xếp các cặp đồng hạng theo thứ tự băm — đổi theo từng tiến trình Python (lần so đầu A ≠ B chỉ vì điều này) ⇒ phép so cố định hạt băm.
7. Máy dev thiếu gói anthropic / google-genai ⇒ chạy khô máy dev chỉ chụp 3/9 lượt (gpt-oss-120b); bản 9/9 đo trên máy chủ.
8. Bản thuần đầu tiên VÔ TÌNH bỏ câu G3 «GAN cao KHÔNG có nghĩa "sắp ra"» khi gỡ mục «KẾT HỢP THỐNG KÊ» — câu owner cho giữ cố ý (QD-037);
   phép `_v11001` vẫn báo ĐẠT vì quét cả tệp (bản cũ còn câu đó) ⇒ rà quyết định cũ (§60.2) mới thấy ⇒ đưa lại nguyên văn vào mục 5 bản thuần
   (đúng 1 lần mỗi prompt), chạy lại toàn bộ phép.

## 4. Hướng xử lý và vì sao chọn

Hai bản cùng sống trong mã, chọn theo công tắc lane V11152 (thiết kế sẵn có, trace đã ghi regime) — gỡ về chỉ cần một biến + restart, đã chứng minh bản
cũ y hệt. Mặc định trong MÃ đổi «all» để mọi tiến trình (dịch vụ · kịch bản kiểm · dump) thấy cùng một bản; tệp unit dịch vụ đổi shadow → all.
Cài lúc **19:18** trong khung 18:46–19:55 — SỚM hơn mốc 21:40 đã báo owner: mọi phép trước cài đạt lúc 19:17, nguyên tắc cài ở khung gần nhất.
Máy chủ có **0 dòng `predictions`** tạo từ 18:40 tới sau lúc khởi động lại (đọc 19:22:42 — `docs/phien_20261203/fu519/dem_luot_ai_tu_1840.py`)
⇒ không lượt AI chính thức nào ăn prompt bản cũ còn khối MB RULE STACK; lượt đầu tiên ăn prompt thuần là MN 05:15 04/12.

## 5. Đã làm gì (CODE_DID) — TRƯỚC / SAU / PHIÊN BẢN / KIỂM

| khối | TRƯỚC (PB-21.0 · SP-4.6 · RR-17.0 · CTX-19.0) | SAU (PB-22.0 · SP-5.0 · RR-18.0 · CTX-20.0) |
|---|---|---|
| ĐỀ XUẤT PYTHON + «AI nên ưu tiên» + mục 5b «SỬ DỤNG CHỈ SỐ ĐỊNH LƯỢNG (ƯU TIÊN)» | có (cả khối CHỈ SỐ ĐỊNH LƯỢNG: cụm · pha + confidence · Strength Python · cặp gương) | bỏ cả khối (đáp án dựng sẵn; câu dùng nó — 5b — bỏ) |
| THỐNG KÊ (📈 TĂNG · Thứ … HAY RA) · CẶP ĐÔI · FEATURE ENGINEERING (digit sum winning · TOP POSITIONS) · «🎯 Tần suất đuôi» | có | bỏ (rổ số). KHÔNG thêm bảng tần suất 00–99: chất nền là tần suất — loại owner đã bỏ ở FU-337 |
| LỊCH SỬ DỰ ĐOÁN CỦA BẠN · TRÍ TUỆ TỰ HỌC · HIỆU SUẤT GẦN ĐÂY · HIỆU SUẤT THEO MODEL · LEGACY RULES | có | bỏ |
| gói ngữ cảnh: Model Performance · BT ranking · Riêng thứ · Hội tụ spread · Đa dạng model · MB Ceiling · WEEK-SLOT · DIRECT-HIT · MB HARD MODE · MB CALIBRATION · SHADOW Block 1 | có | bỏ — gói chỉ còn NGUYÊN TẮC + KỶ LUẬT HÌNH THỨC (+ MB: dữ kiện một đài, không nói quá) |
| số WR cứng «MN ~57% · MT ~61% · MB ~47%» · YÊU CẦU mục 3 · chuỗi thua · «trọng số cao nhất» ĐB+G1 · ANTI-HERDING ML | có | bỏ (RR-18.0, 14 mục) |
| nguồn «ƯU TIÊN n» · giải «⭐1…⭐6» · 5h «tập trung ⭐1/⭐2 nguồn ƯU TIÊN 1 … TÍN HIỆU RẤT MẠNH» | có | «NGUỒN n» = thứ tự hiển thị; giải theo thứ tự trên vé; mỗi giải ghi đủ số đã xổ «→ đuôi» |
| few-shot «Convergence: 64 → 3 nguồn …» · JSON mẫu liệt kê 3 đuôi | có | bỏ dòng đếm nguồn (trái phép đo 5g); ví dụ ghi rõ «số GIẢ ĐỊNH, không phải gợi ý»; JSON mẫu 2 phần tử |
| 5e «hôm trước lặp 3+ lần → có thể tiếp tục» | có | dữ kiện bối cảnh — «tiếp tục / đảo chiều» chưa kiểm chứng ngoài cửa sổ chọn |
| lịch sử đài hôm nay «top=» · KẾT QUẢ NGÀY TRƯỚC MB «G8=» | có | bỏ «top=»; ĐB ghi đủ số → đuôi; MB không ghi «G8» (MB không có G8 — giá trị là số đầu G7, nhãn cũ sai) |
| **THÊM** khối ĐIỀU KIỆN | — | miền · thứ · đài · số đuôi lô · hạn chốt · giờ xổ · nguồn + độ trễ · nền b ≈ 1 − 0,99^N · trạng thái bằng chứng (0/42 · 60,0% vs 60,4% · hội tụ không hơn nền) — KHÔNG kèm đuôi |
| GIỮ | dữ liệu nguồn · kết quả ngày trước · lịch sử đài · ràng buộc miền · kỷ luật hình thức · hợp đồng đầu ra · ngưỡng Strength (luật DB 6/8) · câu G3 «GAN cao KHÔNG có nghĩa "sắp ra"» (QD-037 cố ý giữ) | giữ |
| khối «MB RULE STACK + MB EXPERT DOCTRINE» (gói cũ, cờ .env máy chủ =1 từ 05/06) | CÓ ở prompt MB official thật — kể cả SAU đợt tối 14b | không bơm ở bản nào (QD-091 14b hoàn tất) |
| vân tay prompt trong trace | chỉ băm system + thân (thiếu gói + bộ luật) | băm TRỌN payload gửi đi; trace khai đúng phiên bản bản đã gửi |
| `/api/system-prompt-raw` · bảng áp lực prompt (main.py) | luôn trả / trừ bản cũ | theo regime đang phục vụ / của từng lượt |

> ⚠ **RÚT LẠI — RL-111 (08/12/2026 · Q12 C3 (a) · FU-531 · REPORT_V11266 bảng mục 5):** «vân tay phủ trọn payload gửi đi» **nói quá**. Đúng (mã `gpt_analyzer.py` = máy chủ): băm trace `runtime_prompt_sha256` = sha256(system + «<<<USER>>>» + thân prompt) — phủ gói ngữ cảnh + bộ luật nối sau (đúng phần FU-519 sửa) nhưng **không phủ câu đuôi «chỉ JSON» do tầng gọi hãng nối thêm** (Anthropic · Gemini nối vào system: «QUAN TRỌNG: Trả về ĐÚNG JSON format theo yêu cầu. KHÔNG trả về text thuần, chỉ JSON.»; OpenRouter nối vào user: «QUAN TRỌNG: Trả về JSON theo đúng format đã quy định. CHỈ trả về JSON.») và **không phủ tham số gọi hãng**. Dump payload đã khớp băm trace: câu đuôi 0 lần trong chuỗi đã băm. «0 dấu ô nhiễm» vẫn đúng cho payload gửi đi (câu đuôi không mang dấu nào) ⇒ quyết định cài QD-094 / đóng FU-519 **giữ**. Đo lại: `docs/phien_20261206/fu525/rut_lai_rl111.py`. Chi tiết: sổ rút lại (kho riêng) RL-111.

PHIÊN BẢN: V11266 · cài 19:18 03/12. KIỂM: `docs/phien_20261203/ghi_so/kiem_qd094.py` ⇒ QD094_DAT (+ thử chặn 4/4) · cổng V2 9/9 trên dump sau cài ·
cỡ prompt sau cài (system + user): {'MN/claude-opus-4-6': 14716, 'MN/gemini-2.5-flash': 14716, 'MN/gpt-oss-120b': 14716, 'MT/claude-opus-4-6': 15223, 'MT/gemini-2.5-flash': 15223, 'MT/gpt-oss-120b': 15223, 'MB/claude-opus-4-6': 15345, 'MB/gemini-2.5-flash': 15345, 'MB/gpt-oss-120b': 15345}.

Bản trace F15 thứ hai (FU-514): đã làm lúc 14:58 — sha256 khớp từng byte · đếm lại 2880 lượt · 27 model; chi tiết chỉ ở kho riêng.

## 6. Cổng kiểm

Chạy khô máy dev (`chay_kho_cuc_bo.py`): A ≡ B 6/6 · cổng V2 A 0/3 · C 3/3 · `_v11107` 4/4 · `_v11152` 13/13 · `_v11001` · `_v11195` ĐẠT.
Dump máy chủ trước cài (`dump_vps_fu519.py` + `ket_luan_dump_vps.py`) ⇒ DAT. Bộ cài `web/backend/_v20261203_cai_fu519.py --cai` ⇒ CAI_FU519=XONG.
Tối nay trên cây đã ghi bước 2 (máy dev, TRƯỚC cài): `kiem_qd094` ĐẠT + thử chặn 4/4 · `_v20261203_kiem_dot_toi` ĐẠT + thử chặn 9/9 ·
`kiem_qd044_sau_14b` 12/12 ô (bản cũ + thuần) + thử chặn 4/4 · `_v10920` 0 TRÔI. Sau cài: `_v11152` chạy lại trên mã đã cài 13/13.
Sổ: QD-094 kiem_code (khớp 1/1) · `_v10920` 0 TRÔI · cổng báo cáo ① ②.

## 7. Vướng vấp

- Phép thay trong heredoc làm hỏng chuỗi `\n` (bài học cũ) ⇒ sửa bằng công cụ Edit.
- Phép kiểm QD-094 bản đầu soi tải ghép THIẾU khối ĐIỀU KIỆN ⇒ cổng bắt đúng «mồ côi» ⇒ thêm khối vào tải ghép.
- Lượt dump «trước đợt tối» (`head_env`) lấy 4 tệp prompt bằng `git show HEAD:` — commit đợt tối trước lượt dump sẽ đổi HEAD và làm số «trước đợt tối»
  sai lặng lẽ ⇒ ghim commit `ea29c48` + kiểm sha = cột «cu» của manifest đợt tối (4/4 khớp) trước khi chạy.
- Bản nháp tài liệu ghi FU-519 · FU-300 «CLOSED_PASS» ngay sau cài — tự nâng tầng (RM-12): dump từ mã đang chạy chưa phải lượt thật ⇒ sửa thành
  `DEPLOYED_PENDING_LIVE_VERIFY`, đóng sau khi đọc trace lượt AI chính thức đầu tiên của từng miền 04/12 (RM-16).
- Bản nháp ghi thử chặn QD-094 «3/3» — thực tế 4 ca (thêm ca bật lại khối MB RULE STACK) ⇒ sửa 4/4; «`_v11152` 13/13» chạy lại trên mã đã cài để
  tái lập (RM-11).

## 8. Gỡ về

Nhanh: tệp unit dịch vụ đặt lại công tắc lane về shadow (bản trước cài giữ ở kho riêng) · daemon-reload · restart, so PID — official về prompt cũ y hệt.
Đủ: chép bản trước cài của gpt_analyzer · main · _v11107 về chỗ cũ, xoá _v11152_test_lane.py, restart. Kho: `git revert`.

## 9. Theo dõi tiếp

- Sáng 04/12 sau MN 05:15 · MT 16:42 · MB 17:42: trace production mỗi lượt AI chính thức — regime CONTEXT_ONLY_V2 · PB-22.0 · contam_hits 0 (RM-16).
- Theo dõi tỉ lệ lượt AI ra số hợp lệ (không lỗi định dạng) 3 ngày đầu — prompt ngắn hơn, ví dụ đổi.
- KHÔNG kết luận gì về tỉ lệ trúng (QD-085 G1; n cần ~590–775 ngày mỗi miền).
- FU-520: dừng 4 job luật + bộ canh tự đào lại — CHỜ OWNER (G2); soát người đọc RM-20: không đường ra số nào còn đọc dữ liệu luật sau tối nay.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 14:52:41 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | mục 5 · 6 | đầu ra bộ cài · dump trước/sau cài |
| `DOC_SAID` | bảng duyệt `danh_gia_0312_1100.md` mục 4 · RUNBOOK_FU519_TOI | `docs/phien_20261203/` |

Lệch: `DOC_SAID` (tài liệu cơ chế B2) mô tả prompt cũ ⇒ sửa trong bản này. `OWNER_SAID` = `CODE_DID` sau cài.

TanPhatAI cần làm: đồng bộ Notion (chỉ đọc kho) — prompt AI chính thức nay THUẦN NGỮ CẢNH (SP-5.0 · RR-18.0 · CTX-20.0 · PB-22.0) từ 19:18 03/12; NOTION-D-28 còn hiệu lực và đã thi hành; theo dõi trace sáng 04/12.
