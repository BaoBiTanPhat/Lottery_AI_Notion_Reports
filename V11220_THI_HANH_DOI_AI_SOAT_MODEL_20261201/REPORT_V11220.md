# V11220 — Thi hành sớm gói đổi đội AI (3 model/miền · 10 phiếu · combo-super dùng đúng 3 AI và gọi được GPT · tắt cổng phiếu miền Bắc · hết báo đỏ giả 05:05) + soát kỹ model không token, combo-super, miền/thứ/đài

> **Phiên bản:** V11220 (kho riêng `10d6aca`) · **Ngày:** 01/12/2026 18:42 → ~20:10 ICT · **governance_seq:** 534 ·
> **Tầng (RM-12):** gói đổi đội AI `CODE_PUSHED` + `DEPLOYED` (restart 19:30:11) — `RUNTIME_PROVEN` CHƯA (lượt thật đầu tiên: chuỗi AI miền Nam 02/12
> 05:15) · số đo model / tiền `REPORT_PROVEN` (đọc DB production chỉ đọc, có script) · ba nhánh soát `REPORT_PROVEN` (agent chính tự kiểm lại các điểm
> nặng nhất trong mã). **Bằng chứng:** `evidence/` (bản lọc) · 4 ảnh demo G4 `evidence/anh_g4_1…4.png`.

## 1. Tóm tắt

- **Đã cài tối 01/12 (không đợi thứ Hai 07/12, theo lời owner 18:42:34 — QD-088):** đội AI mỗi miền đúng **claude-opus-4-6 · gemini-2.5-flash ·
  gpt-oss-120b**; mỗi miền **10 phiếu**; combo-super chỉ dùng đúng 3 AI đó và **gọi được gpt-oss-120b** (trước đây không bao giờ gọi được vì thiếu đường
  lấy khoá — 54/183 lượt combo chạy chỉ bằng ML); **tắt cổng loại phiếu ở miền Bắc**; hết **báo đỏ giả lúc 05:05**. Chạy thử trước trên bản sao: 21 miền-
  ngày (25/11 → 01/12) cho **số chính thức giống hệt** mã cũ; cài một lần, một restart, 4 bảng khoá nguyên vẹn.
- **Vì sao không dùng model AI "cao hơn":** cùng 45 ngày (30/07 → 13/09) hệ đã chạy song song cả bản lớn hơn — claude-opus-5-fast 27,8% · gpt-5.5 30,3% ·
  gpt-5.6-sol-pro 35,8% · gemini-3.6-flash 27,7% — so với ba model đang dùng 29,1–32,8%, nền ngẫu nhiên ~34,3%: **không model nào trúng hơn mức ngẫu
  nhiên**. Không cần thêm khoá hãng (đã có đủ ba). Khuyến nghị giữ ba bản đang chạy.
- **Soát kỹ (chỉ đọc):** lịch đài, thứ, múi giờ, cách chấm trúng và cách tính tiền đều đúng (1.026/1.026 dự đoán tháng 11 khớp kết quả cùng ngày cùng
  miền). Lỗi thật tìm được: LSTM học có lẫn đáp án (gốc của "LSTM đứng yên") · đặc trưng lúc dự đoán của meta/xgb/rf khác lúc học · combo-super hỏi lại
  AI riêng và hay chèn một số "luật đào" không model nào chọn · lời nhắc AI chính thức nạp một "Knowledge Base" cũ từ 26/04 lẫn đài miền Trung gán nhầm
  miền Nam. Các lỗi này **không làm trúng ít hơn hay nhiều hơn** về lâu dài (nguồn xổ ngẫu nhiên — V11212) nhưng làm hệ không làm đúng điều nó nói; sửa
  thì đổi số chính thức ⇒ chờ owner (Câu D).
- **Kết quả 01/12:** số chính thức trượt cả ba miền. Nếu luôn đánh số chính thức từ 01/07 (50 điểm/số/đài, tính theo nháy): MN −31,1 · MT −52,2 ·
  MB −30,9 triệu — trong mức dao động may rủi quanh kỳ vọng −2%.

## 2. Owner yêu cầu gì (nguyên văn)

Giờ là **giờ máy lúc gửi** (bản chép phiên Claude Code).

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 01/12 18:42:34 | *"Vấn đề anh cần em xem thật kỹ  và tiến hành xử lý luôn nếu đã quyết , kéo dài làm gì cho mất thời gian và mệt mỏi. ⏎ -3 model Ai anh cần em xem lại : claude-opus-4-6, gemini-2.5-flash, gpt-oss-120b, tại sao quyết định các model này mà không phải là các model cao hơn gpt sao không dùng  gpt 5 mini v.v... opus , gemini thì sao? có cần anh add key hãng vào không em? ⏎ - các model notoken câc phương pháp thuật toán học máy , nạp tích lũy số liệu diễn ra thế nào?  ⏎ - model combo-super cũng cần xem lại cơ chế thuật toán thật kỹ chọn số như thế nào , tổ hợp đã chạy kết hợp giữa các model no token và model AI  đã đúng chưa ? chứ model AI đang chạy các model này mà tổ hợp lại kết hợp với các model khác thì không ổn nha em ⏎ - Cơ chế thuật toán độc lập riêng lẻ miền thứ đài cũng cần xem kỹ nha em. ⏎ - hôm nay hết chu kỳ quay rồi em xem thử và tổng kết xử lý tiếp . kế hoạch tinh gọn cần triển khai sớm đi em. dài ngày quá mệt mỏi rồi"* | YÊU_CẦU + HỎI + ĐỔI_ƯU_TIÊN | ĐÃ_LÀM (cài gói đổi đội AI · trả lời 5 câu) · CHỜ_OWNER (Câu C · Câu D · 4 ảnh G4) |

Không có lời owner nào khác trong phiên tới lúc viết bài.

## 3. Đào bới / phát hiện

**3.1 Kết quả ngày 01/12** — số chính thức: MN 46 · MT 60-93 · MB 93-63, **0 nháy** ở cả ba. `/choi` theo nhãn hôm nay (MN nghỉ · MT đủ 76-60 · MB nửa
27-36): −4,95 triệu. Model lẻ có trúng: MN meta-learning + xgboost (21) · MT claude-opus-4-6 + random-forest (37), smart-ml (98) · MB lstm (52) — bình
thường với may rủi. gpt-oss-120b không ra số ở MT (trả về sau 157 giây nhưng không có số); 30 ngày qua không ra số 5/93 lượt.

**3.2 Model AI — vì sao không dùng bản cao hơn** (`evidence/so_model_ai.txt`, bạch thủ, chỉ dòng tạo trước hạn chốt, nền ngẫu nhiên tính theo số giải thật
từng ngày):

| cùng 45 ngày 30/07 → 13/09 | trúng bạch thủ | nền ngẫu nhiên | z | tiền nếu đánh bạch thủ 50 điểm/đài |
|---|---|---|---|---|
| claude-opus-4-6 (đang dùng) | 32,8% | 34,3% | −0,36 | −13,2 tr |
| gemini-2.5-flash (đang dùng) | 32,8% | 34,3% | −0,36 | −18,1 tr |
| gpt-oss-120b (đang dùng) | 29,1% | 34,2% | −1,26 | −45,2 tr |
| claude-opus-5-fast (bản Claude lớn hơn) | 27,8% | 34,3% | −1,60 | −88,0 tr |
| gpt-5.5 | 30,3% | 34,5% | −1,00 | −41,4 tr |
| gpt-5.6-sol-pro | 35,8% | 34,6% | +0,30 | +0,5 tr |
| gpt-5-mini | 31,3% | 34,3% | −0,74 | −30,4 tr |
| gemini-2.5-pro | 36,5% | 34,3% | +0,56 | +1,5 tr |
| gemini-3.6-flash | 27,7% | 34,7% | −1,60 | −57,2 tr |

Trên ~27 model so cùng lúc, |z| lớn nhất 1,74 — không model nào khác nền (RM-04: không model nào "kém" hay "giỏi", chỉ là may rủi). Khoá của cả ba hãng
đã có trên máy chủ: Claude và Gemini gọi được cả bản mới nhất; tài khoản OpenAI trực tiếp hết tiền từ 13/09 (muốn GPT-5 phải nạp tiền, không phải thêm
khoá). Đổi lên Claude Opus 5.5 / Fable 5.2 còn phải sửa mã: hai bản này từ chối tham số nhiệt độ mà mã gọi Claude đang gửi. Độ trễ 01/10 → 01/12:
claude-opus-4-6 trung vị 54 s (chậm nhất 86 s) · gemini-2.5-flash 38 s (246 s) · gpt-oss-120b 39 s (710 s).

**3.3 Model không token — học và nạp số liệu thế nào** (`evidence/soat_no_token.md`). Mỗi miền một bộ model; câu model học: "kỳ tới số XX có về lô ở bất
kỳ giải nào, bất kỳ đài nào của miền không". Meta-learning / XGBoost / Random Forest xếp lại 20 số ứng viên mà công thức thống kê 30 ngày chọn sẵn (học 300
kỳ); LSTM đọc bảng 100 số × 30 kỳ (học 500 kỳ); smart-ml, smart-ensemble gộp hai model. Kết quả cào 16:30 · 17:30 · 18:30 từ 3 trang, chỉ ghi khi đủ đài
đủ giải; dự đoán 05:00 bằng dữ liệu tới hôm qua; học lại mỗi Chủ nhật 02:00 (13/13 tuần thành công); không học trong ngày; trọng số thống kê đứng yên từ
13/09. AUC lần học 29/11: 0,47–0,56 (0,5 = tung đồng xu). Lỗi: **LSTM học có lẫn đáp án** — lúc học đưa số đuôi về của chính ngày cần đoán vào đầu vào,
lúc dự đoán thật ô đó bằng 0 ⇒ số #1 trùng hôm qua 53% / 42% / 77% số ngày (MN/MT/MB) — gốc của "LSTM đứng yên" · **meta/xgb/rf** lúc dự đoán đặt 4 đặc
trưng = 0 trong khi lúc học có giá trị thật · **smart-ensemble** so nhãn sai (17/19 lượt áp ngược đổi top-2) · học lại đè thẳng model đang chạy, không cổng so.

**3.4 combo-super — chọn số thế nào, kết hợp có đúng không** (`evidence/soat_combo.md`). Mỗi lượt chấm 4 ML + các AI mà đội chính thức của miền đó cho phép,
lấy 3 model điểm cao nhất (bắt buộc ≥ 1 ML, ≥ 1 AI), rồi tự chạy lại ML và tự hỏi lại AI, trộn ra 2 số, nộp 1 phiếu. **Không dùng AI ngoài đội chính
thức** (0/183 lượt). Nhưng: GPT không bao giờ gọi được (đã sửa V11220) · câu trả lời AI của combo khác câu chính thức của chính model đó 136/150 lần ·
phần ML ở miền Bắc lệch bản chính thức 195/244 lần · 19/20 lượt gần đây bị chèn một số "luật đào", 14/19 lượt là số không model nào chọn.

**3.5 Miền / thứ / đài** (`evidence/soat_mien_thu_dai.md`). Lịch đài 10 tuần khớp 21/21 ô · dự đoán theo miền (một bộ số cho cả miền), trúng khi số ra ở
bất kỳ đài nào, xiên phải cùng đài · tiền 50 điểm/số/đài, 18k / 27k mỗi điểm, trả 98k/nháy ⇒ kỳ vọng −2% mọi miền mọi thứ · miền sau dùng kết quả miền
trước cùng ngày (có chủ ý, không rò tương lai) · ngày-thứ-múi giờ không lệch. **Lỗi thật:** lời nhắc AI chính thức nạp "Knowledge Base" dựng 26/04 từ
lịch sử có 229 dòng đài miền Trung bị gán nhầm miền Nam — vd "Thứ Năm MN — ĐB hay ra 42" chỉ đứng đầu nhờ 45 dòng miền Trung; ngày 17/09 claude-opus-4-6
chọn 42 làm số chính MN và trích đúng câu này; model chính thức trích Knowledge Base 96/132 lượt MN · 75/116 MT · 85/131 MB (11–12/2026) · một luật viết
cứng cho MN thứ Năm lấy nguồn "Đà Nẵng … D" (đài miền Trung, không xổ thứ Năm).

## 4. Hướng xử lý và vì sao chọn

- **Cài ngay gói đổi đội AI** (đã có QD-087, chạy thử sạch) — owner yêu cầu triển khai sớm (QD-088). Giữ khóa OpenRouter cho combo-super dù có rủi ro
  chạm hạn 300 giây (gpt-oss-120b chậm nhất 710 s): owner đã duyệt sửa lỗi này 13:23:59; rủi ro được theo dõi bằng ngưỡng số (≥ 2 lượt TIMEOUT trong 7
  ngày ⇒ làm sớm Câu D).
- **Không tự sửa các lỗi của 3.3–3.5** dù đã rõ: mọi sửa đều đổi số chính thức ⇒ cần owner duyệt (QD-084/085). Gom thành **một gói "sửa cho đúng"** (Câu D)
  để một lần chạy thử, một lần cài.
- **G4 chưa cài:** giao diện chỉ đổi sau khi owner duyệt ảnh (QD-086 C4) ⇒ gửi 4 ảnh trong phiên.

## 5. Đã làm gì

| việc | trước | sau | kiểm |
|---|---|---|---|
| Đội AI gọi token (mỗi miền) | 4 model: MN thêm claude-sonnet-4-6 · MT, MB thêm glm-5.1 | **3 model cả ba miền**: claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b | tự kiểm 35/35 · thử chặn: thêm model lạ ⇒ hỏng |
| Phiếu `/du-doan` mỗi miền | 11 | **10** (7 không gọi token + 3 AI) | bộ kiểm FU-465a 10/10 |
| Danh mục AI của combo-super | 5 | **3 = đúng đội AI** | phát lại: ba miền chỉ thấy 3 AI |
| combo-super lấy khoá OpenRouter | thiếu ⇒ gpt-oss-120b không bao giờ gọi được | có — cùng khoá đường chính thức | bản sao đọc được khoá |
| Cổng loại phiếu miền Bắc | loại model có bạch thủ 30 ngày < 12% (xgboost bị loại 25/31 ngày) | **tắt** — đủ 10 phiếu; MN, MT giữ | phát lại: 8 → 10 phiếu |
| Báo động 05:05 | báo đỏ giả mỗi sáng (số MN ra 05:16–05:31) | mốc 06:05 | thử chặn hai chiều trên dữ liệu thật |
| Phép máy QD-081 vế 6a | «glm-5.1 vẫn CORE MT» | «glm-5.1 đã rút khỏi đội» (QD-087 thay) | thử chặn hai chiều |
| Cài | — | một lần khởi động lại lúc 19:30:11 · tiến trình mới · 42 job đăng ký (bằng lần trước) · 0 lỗi · health 200 · trang quản trị không đăng nhập ⇒ 401 · 4 bảng khoá: predictions 17718 → 17718 dòng, dòng cũ không đổi · final_bundles 831 → 831 dòng, dòng cũ không đổi · lottery_results 15995 → 15995 dòng, dòng cũ không đổi · model_daily_eval 17582 → 17582 dòng, dòng cũ không đổi | `CAI_DOI_AI_V11220=XONG` |

Ghi sổ: QD-088 (lời owner 18:42:34) · QD-087 thêm phép máy + ghi thi hành · QD-074/075 mẫu số 11 → 10 (giữ biểu thức cũ) · 4 mặt luật sửa tay + 2 mặt sinh
lại ("hiện 10/10") · FU-489 … FU-494 mới · cập nhật FU-483 · 484 · 485 · 486 · 487 · 475 · 481 · sổ tương tác (append-only).

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| chạy thử trên bản sao (mã cũ vs mã mới, 21 miền-ngày, không gọi model) | 0 miền-ngày đổi số chính thức · `CHAY_KHO_V11220=DAT` |
| tự kiểm đội AI | 35/35 · thử chặn: thêm model lạ vào miền Nam ⇒ 2 phép hỏng, khôi phục ⇒ 35/35 |
| bộ kiểm 10 phiếu (FU-465a) trên máy chủ | 10/10 — kể cả phát lại lịch sử theo đội đúng ngày (14/09 → 01/12 đội 4 model, từ 02/12 đội 3) |
| báo động 05:05 — thử chặn hai chiều trên dữ liệu thật (chỉ đọc) | 05:05 chưa có số ⇒ OK · 06:05 chưa có ⇒ CRITICAL · có số ⇒ OK |
| cài | `CAI_DOI_AI_V11220=XONG` — chi tiết mục 5 |
| sổ quyết định (chạy phép máy trên máy chủ) | lượt 19:37: 1 TRÔI — QD-081 khoản 6a «giữ glm-5.1» chưa ghi bị QD-087 thay (sót từ V11219) ⇒ ghi quan hệ thay thế hai chiều + đảo phép 6a (thử chặn hai chiều) ⇒ lượt 19:49 (sau khi đồng bộ bản chụp dữ liệu): **0 TRÔI** |
| sáu mặt luật | đồng bộ — 4 mặt sửa tay + 2 mặt sinh lại, mỗi tệp đổi đúng 2 dòng |
| cổng rút lại · cổng cửa sổ chọn — 6 tệp bằng chứng + 2 tệp bài | rút lại SẠCH · cửa sổ chọn: lần đầu bắt 3 chỗ (bảng so model AI 2 · soát model không token 1) — đều là số không chọn cửa sổ hoặc độ dài dữ liệu đầu vào ⇒ thêm ghi chú loại số, không sửa cổng ⇒ SẠCH |
| đối chiếu câu trích bằng máy | 6 câu «» · 6 khớp cùng một tệp nguồn · 0 rải rác · 0 không thấy |
| quét lộ (địa chỉ máy chủ · đường dẫn máy · lệnh đăng nhập · khoá · vận hành / an toàn máy chủ) | 0 chỗ trên 2 tệp bài + 6 tệp bằng chứng (bằng chứng đi qua bộ lọc công khai; che thêm 1 dòng tên tệp trạng thái nội bộ) |
| cổng báo cáo ② V11220 · ① toàn dải | chạy sau khi đẩy — kết quả ghi ở CONVERSATION_CONTEXT |

## 7. Vướng vấp

- Phép R11 của bộ tự kiểm đội AI đã hỏng sẵn trên máy chủ (30/32) vì giả định một model đang bị cách ly — sửa thành giả lập cách ly.
- Công cụ cài bản nháp so số job đăng ký sai khung (đếm cả job thêm về sau trong 3 ngày, và dùng mốc giờ có kèm thứ mà journalctl không đọc được) — bắt
  được khi rà trước giờ cài, sửa thành "3 phút đầu sau khởi động" ở cả trước và sau.
- Khoảng 19:30–20:00 không có job nào của đường ra số chính thức (chỉ lane thử) ⇒ cài sớm hơn khung 21:40 dự tính.

## 8. Gỡ về

Chép lại 6 tệp bản sao `.pre_v11220` trên máy chủ rồi khởi động lại dịch vụ, so PID trước/sau (lệnh đủ ở kho riêng). Sổ: `git revert`.

## 9. Theo dõi tiếp

| mục | việc | ai chặn · ở đâu | hạn |
|---|---|---|---|
| FU-483 · FU-484 · FU-487 | kiểm sống lượt thật đầu tiên trên mã mới: combo-super thấy đúng 3 AI, không còn lỗi khoá OpenRouter, bundle miền Bắc 10 phiếu, 05:05 không báo đỏ | agent — chuỗi AI 02/12 05:15 · 16:42 · 17:42 | 02/12 |
| FU-475 | G4 (dừng lane thử · /choi số chính thức · tiền theo nháy · nhãn · dừng tối ưu trọng số) | owner duyệt 4 ảnh (C4) → chạy thử → cài 07:30 sáng hôm sau | 03/12 |
| FU-481 | Câu C (giữ / đổi model AI) · Câu D (gói "sửa cho đúng") · "giữ / theo dõi giấy" tổ hợp top-3 · 14b · 14c · 15–27 | owner | 06/12 |
| FU-486 · 489 · 490 · 491 · 492 · 485 | các lỗi của Câu D | owner (Câu D) | — |
| FU-493 · FU-494 | học lại không cổng so · 7 lỗi nhỏ miền/thứ/đài | cửa sổ bảo trì tháng (C12) | — |
| FU-477 | đọc bản tin tháng G6 lượt đầu (20:30 01/12) | agent | 02/12 |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung |
|---|---|
| `OWNER_SAID` | 01/12 18:42:34 — nguyên văn ở mục 2 (đủ) |
| `CODE_DID` | 6 tệp đổi (mục 5) · chạy thử 21 miền-ngày 0 đổi số · cài 19:30:11, PID đổi, journal không lỗi, 4 bảng khoá nguyên vẹn |
| `DOC_SAID` | QD-087 ghi "thi hành thứ Hai 07/12" ⇒ lệch với `CODE_DID` (cài 01/12) — xử bằng QD-088 (lời owner 18:42:34) trong cùng phiên · luật "An toàn cứng … 11/11" ⇒ sửa "10/10" đủ sáu mặt |

**TanPhatAI cần làm:** ghi nhận QD-088 (owner 01/12 18:42:34 — triển khai sớm; gói đổi đội AI đã cài tối 01/12, QD-087 nay có phép máy) · đội AI mỗi miền
= claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b, 10 phiếu/miền, cổng miền Bắc đã tắt · theo dõi kiểm sống 02/12 (FU-483/484/487) · chờ owner Câu C,
Câu D, 4 ảnh G4 · FU-489 … FU-494 mới. Không có code nào đi trước tài liệu sau khi bài này đẩy.
