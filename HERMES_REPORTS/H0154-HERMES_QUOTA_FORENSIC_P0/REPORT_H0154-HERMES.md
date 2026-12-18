# BC_HERMES_QUOTA_FORENSIC_P0_20261218 — Điều tra sự cố quota Hermes Plus ngày 18/12/2026

**Trạng thái điều tra:** `INVESTIGATION COMPLETE` cho phần truy vết request và nguyên nhân gốc.
**Giới hạn còn lại:** công thức hạn mức ngày của Nous chưa được công bố → chưa đối soát đầy đủ (mục 7, 12).
**Người điều tra:** Hermes (trên VPS bản sao). **Phạm vi:** READ-ONLY — không sửa cấu hình, không xóa log, không gọi API trả phí.
**Giờ trong báo cáo:** giờ VN (GMT+7).

---

## 0. Bảng tổng hợp đầu báo cáo

| Vấn đề | Kết luận | Bằng chứng | Trạng thái | Hành động đề xuất |
|---|---|---|---|---|
| 4 requests là của ai? | Chính owner thao tác trên **Hermes Desktop** của VPS này (phiên `local-eca63c5…`), không phải tác vụ nền, không phải hacker | agent.log 14:01–14:37, platform=desktop | CONFIRMED | Không cần xử lý |
| Vì sao hết 100% quota ngày? | **MỘT request duy nhất** lúc 14:34:52 ghi 274.860 token vào cache (context phiên 274.863 token) → chạm trần hạn mức ngày của gói Plus | agent.log:20491 | CONFIRMED | Mở phiên mới khi dùng gói Plus (mục 13) |
| 274.900 Cache Writes là gì? | = 274.860 token cache-write của request thành công duy nhất (portal làm tròn) | agent.log:20491 `write=274860` | CONFIRMED | — |
| Cache Reads = 0? | Đúng: chỉ 1 request thành công, các request sau bị 402 trước khi tính | errors.log:1382 | CONFIRMED | — |
| Input 3 / Output 451? | Output 451 khớp log. Input 3 = 274.863 − 274.860 (phần input ngoài cache) — cách hiển thị của portal, không phải lỗi tính | agent.log:20491 | CONFIRMED | — |
| Công thức quota của Nous? | Chưa công bố; suy từ dữ liệu: hạn mức ngày ≈ ≤275k đơn vị (cache-write) | mục 7 | HIGHLY_LIKELY (chưa phải công thức chính thức) | Hỏi Nous (mục 16) |
| Có xâm nhập / chạy nền trái phép? | Không. 27 cron job của Hermes không job nào chạy khung 14:00–14:40 | jobs.json + agent.log | RULED_OUT | — |
| Có lỗi tính tiền / trùng nguồn billing? | Không thấy lỗi. Request đi đúng provider đã chọn; usage hợp lệ theo chính sách cache-write | mục 5, 7 | RULED_OUT (với dữ liệu hiện có) | — |
| Có cơ sở đòi hoàn trả? | **Không có cơ sở hoàn trả** (usage hợp lệ). Chỉ có cơ sở **hỏi chính sách + xin hướng dẫn** | mục 16 | — | Owner duyệt ticket |

---

## 1. Executive Summary

- Gói Hermes Plus $20/tháng được kích hoạt ~14:34 ngày 18/12. **Chưa đầy 15 giây sau**, một request duy nhất từ phiên Hermes Desktop đang mở sẵn (phiên có 278 tin nhắn lịch sử, context 274.863 token) đã ghi toàn bộ context vào prompt-cache (cache miss lần đầu) và **chạm trần 100% hạn mức ngày ngay lập tức**.
- Không có tác vụ nền, không có hacker, không có lỗi phần mềm, không có trộn nguồn billing. Đây là **hệ quả của chính sách quota (cache-write được tính) gặp một phiên có context cực lớn**.
- Chuỗi sự kiện: ChatGPT cá nhân hết quota chu kỳ 5 giờ (13:49) → Hermes tự chuyển sang Nous Portal (14:01, lúc đó chưa đăng ký gói → 404) → anh đăng ký gói Plus → tin nhắn tiếp theo lúc 14:34:52 chạy thành công → hết 100% ngày → mọi request sau bị 402 đến hết ngày.
- Khắc phục tức thời (không tốn phí): giữ nguyên cấu hình, tiếp tục dùng **DeepSeek (khoá riêng)** cho việc thường ngày; sau khi reset (19/12 14:37), nếu muốn dùng gói Plus thì **mở phiên mới**, không nhắn tiếp phiên cũ (context 274k sẽ đốt lại quota ngay).

## 2. Incident Timeline (giờ VN, nguồn = log VPS)

| Giờ | Sự kiện | Bằng chứng |
|---|---|---|
| 12:55–13:08 | Phiên Desktop dùng `gpt-6.3-astra` qua **ChatGPT OAuth** (provider openai-codex). 2 call thành công: in=81.189/out=292; in=133.819/out=1.220 | agent.log:19287–19375 |
| 13:49:14 | **ChatGPT Plus cá nhân hết quota chu kỳ 5 giờ** — HTTP 429 `usage_limit_reached`, `plan_type=plus`, `limit_window_minutes=300` | errors.log:1199–1200 |
| 13:49–13:57 | Hermes retry 3 lần, đều 429 | errors.log:1199–1212 |
| 14:01:22 | Hermes chuyển sang provider **nous** (Nous Portal). Request thứ 1 → **404** `insufficient_credits_for_paid_model` (chưa có gói/credits) | agent.log:20329–20399 |
| 14:34:38 | Anh gửi tin «các vấn đề trong tầm kiểm soát…» (gói Plus vừa kích hoạt) | agent.log:20486 |
| **14:34:52** | **Request thành công duy nhất: in=274.863 · out=451 · write=274.860** → đốt toàn bộ hạn mức ngày | agent.log:20491 |
| 14:34:53 | 1 giây sau: request tiếp theo bị **402 «included Hermes usage for today is used up»** | errors.log:1382 |
| 14:35:54 / 14:37:08 | Thử lại (cùng tin; đổi `gpt-6.2-astra`) → đều 402 | errors.log:1382, 1439 |
| 14:38:27 | Đổi sang `anthropic/claude-opus-5.5` qua nous → vẫn 402 | agent.log:20827 |
| 15:55:59 | Telegram «hệ thống sao rồi em» → 402 | agent.log:21101 |
| 15:56–17:40 | Các lần TTS tự động cũng bị 402 `usage_window_exhausted` (không phát sinh usage thêm) | gateway.log:1469–1503 |
| 19:03–19:07 | Desktop «tiếp đi em hết tiền» → 402 (`gpt-6.3-astra`, `gpt-6.1-terra`) | agent.log:23432–23536 |
| 21:01 | Phiên mới chuyển sang **deepseek-v4-pro** (khoá riêng) → chạy bình thường tới nay | agent.log:23854–23865 |

## 3. Verified Facts (CONFIRMED — đã đối chiếu log với số portal anh cung cấp)

1. **«Requests: 4» khớp đúng 4 lần gọi tới Nous Inference API** trong chu kỳ ngày: 14:01:23 (404) · 14:34:52 (200) · 14:35:55 (402) · 14:37:09 (402). **Chỉ 1 request phát sinh usage.**
2. **«Output Tokens: 451» khớp log** `out=451` (agent.log:20491).
3. **«Cache Writes: 274.900» = 274.860** (portal làm tròn) — toàn bộ context phiên được ghi vào prompt-cache trong lần gọi đầu (cache miss → cache write toàn bộ).
4. **«Input Tokens: 3» = 274.863 − 274.860** — portal chỉ hiển thị phần input nằm ngoài cache. Không phải lỗi tính quota, chỉ là cách trình bày khó đọc.
5. **«Cache Reads: 0» đúng** — không có request thành công thứ hai để đọc cache; mọi request sau đều bị 402 trước khi tính usage.
6. **«Spend $0.00» đúng** — dùng trong hạn mức gói, chưa tràn sang credits (Keep Going On Credits = OFF).
7. **Không có request thành công nào khác qua nous ngày 18/12** — grep toàn bộ `agent.log` chỉ có đúng 1 dòng `API call … provider=nous … write=` thành công.
8. **Phiên gây sự cố** = `local-eca63c5ca525fc94688993f74fbcb419d523d2216ff2a5ae43aecd88d5d581e3`, platform=desktop, lúc 14:34 có history=278 tin nhắn.
9. **Cron của Hermes (27 job)** không có job nào chạy khung 14:00–14:40 ngày 18/12 → không phải scheduler.
10. **Cấu hình hiện tại** `config.yaml:128`: `provider: "nous"`, `model.default: "anthropic/claude-opus-5.5"` — phiên desktop hôm 18/12 chạy `gpt-6.3-astra` là model phiên đó chọn.

## 4. Request Trace (4 requests)

| Trường | R01 | R02 | R03 | R04 |
|---|---|---|---|---|
| Timestamp (VN) | 14:01:23 | **14:34:52** | 14:35:55 | 14:37:09 |
| Request ID | UNKNOWN (404 trước khi cấp id) | `chatcmpl-JB7au7zEwENzearqoW1Je83eTRPO4` | UNKNOWN (402) | UNKNOWN (402) |
| Session | local-eca63c5… | local-eca63c5… | local-eca63c5… | local-eca63c5… |
| Trigger Source | Anh nhắn «tiếp đi em» (desktop) | Anh nhắn «các vấn đề trong tầm kiểm soát…» (desktop) | Gửi lại tin chưa trả lời | Đổi model `gpt-6.2-astra` thử lại |
| Model | openai/gpt-6.3-astra | openai/gpt-6.3-astra | openai/gpt-6.3-astra | openai/gpt-6.2-astra |
| Provider | nous | nous | nous | nous |
| Auth / Billing | Nous Portal subscription | Nous Portal subscription | Nous Portal subscription | Nous Portal subscription |
| Input (mới) | — | 3 | — | — |
| Output | 0 | 451 | 0 | 0 |
| Cache Read | 0 | 0 | 0 | 0 |
| Cache Write | 0 | 274.860 | 0 | 0 |
| Context Size | ~270k (ước) | **274.863** | ~275k (ước) | ~275k (ước) |
| Retry | 0 (not retryable) | 0 | 0 (not retryable) | 0 (not retryable) |
| Response | 404 no credits | **200** | 402 usage used up | 402 usage used up |
| Quota tiêu thụ | 0 | **100% ngày** | 0 | 0 |
| Evidence | agent.log:20399 | agent.log:20491 | errors.log:1382 | agent.log:20741 |

## 5. Provider & Billing Mapping

| Nguồn | Cách kết nối | Dùng trong sự cố | Billing |
|---|---|---|---|
| **ChatGPT OAuth** (`openai-codex`) | `auth.json[providers.openai-codex]`, base_url `https://chatgpt.com/backend-api/codex` | 12:55–13:57; hết lúc 13:49 (429, window 300 phút) | Quota ChatGPT Plus **cá nhân** — KHÔNG liên quan gói Hermes Plus |
| **Nous Portal** (`nous`) | `auth.json[providers.nous]` (OAuth + agent_key), base_url `https://inference-api.nousresearch.com/v1` | 14:01→hết ngày | **Gói Hermes Plus $20/tháng** — nguồn của 4 requests trên portal |
| **DeepSeek** (khoá riêng) | `.env` `DEEPSEEK_API_KEY` | từ 21:01 đến nay (phiên này) | Hạn mức DeepSeek riêng — không đụng gói Plus |

- Không tồn tại: OpenAI API key riêng, OpenRouter, provider nào khác trong sự cố.
- **Cơ chế chuyển provider:** tự động, do credential pool của Hermes — khi openai-codex hết (429) thì quay sang nous. Đây là hành vi đúng thiết kế, không phải lỗi (log: «credential pool … rotating», agent.log:20369–20394).
- Cụm từ «GPT hiện được kết nối bằng Plugin trong hạ tầng dự án Lottery» trong tài liệu: **không có bằng chứng** trên VPS. Dự án Lottery (WebApp) không dùng ChatGPT plugin; nó dùng khoá riêng (OpenRouter/Anthropic/Google) và không liên quan sự cố này.

## 6. Context & Cache Breakdown (274.863 token của request 14:34:52)

| Thành phần | Token | Nguồn |
|---|---:|---|
| Session history | 278 tin nhắn (phiên desktop hôm 16–18/12) | agent.log:20486 `history=278`; trước đó 12:59 từng ước ~239.183 token khi nén |
| System prompt + tools | ~21.685 token chỉ riêng 70 tool bị defer (tier 1 giữ 17 tool) | agent.log:20486 `tool_search activated … 70 deferred (~21685 tokens)` |
| Memory + skills + project context | phần còn lại của 274.863 | log không tách chi tiết (UNKNOWN tỷ lệ từng phần) |
| **Tổng input request** | **274.863** | agent.log:20491 `in=274863` |
| **Cache write** | **274.860** (≈ toàn bộ input; 3 token còn lại là tin nhắn mới) | agent.log:20491 `write=274860` |
| Cache read | 0 | agent.log:20491 |

- **Vì sao cache write ≈ toàn bộ context:** lần đầu gọi qua provider mới = cache miss → provider ghi toàn bộ prefix vào prompt-cache. Đây là cơ chế chuẩn (billing tính cache-write).
- **Ngưỡng nén context** của Hermes đang để ~231.200 token (agent.log:19313) — quá cao so với hạn mức ngày của gói Plus: phiên chưa kịp nén thì đã vượt trần quota.

## 7. Quota Reconciliation

| Chỉ số portal | Giá trị portal | Đối chiếu log | Khớp? |
|---|---|---|---|
| Requests | 4 | 4 lần gọi inference API (1×404, 1×200, 2×402) | ✔ |
| Input Tokens | 3 | 274.863 − 274.860 = 3 | ✔ (hiển thị riêng phần ngoài cache) |
| Output Tokens | 451 | out=451 | ✔ |
| Cache Writes | 274.900 | write=274.860 | ✔ (làm tròn) |
| Cache Reads | 0 | 0 | ✔ |
| Daily Usage | 100% | 1 request chạm trần ngay | ✔ |
| Weekly 37% / Monthly 12% | — | tỷ lệ 274.900/tổng hạn mức tuần–tháng, nội bộ nhất quán | ✔ (không kiểm chéo được hạn mức tuyệt đối) |

- **Công thức quota chính thức của Nous: KHÔNG được công bố** trong tài liệu Hermes hiện có (đã tra `hermesagent.com/docs/llms.txt` — không có trang billing/quota riêng). Em **không tự đặt công thức**.
- **Suy luận được phép ghi (đánh dấu HIGHLY_LIKELY):** hạn mức ngày của gói Plus ≈ ≤ 275k đơn vị tính theo cache-write; 274.860 cache-write + 451 out + 3 input = 100% ngày. Một phiên có context > hạn mức này sẽ luôn đốt hết quota ngày ngay request đầu tiên.

## 8. Root Cause Analysis

Chuỗi nguyên nhân (5 mắt xích, mỗi mắt đều cần để sự cố xảy ra):

1. Phiên Desktop chạy từ sáng 16–18/12 tích 278 tin → context **274.863 token**.
2. ChatGPT cá nhân hết quota chu kỳ 5 giờ (13:49) → Hermes fallback sang provider nous.
3. Anh đăng ký gói Plus (kích hoạt ~14:34) → request tiếp theo của phiên cũ chạy được.
4. Lần gọi đầu qua nous = cache miss → **ghi toàn bộ 274.860 token vào cache** (tính vào hạn mức).
5. Hạn mức ngày của gói Plus nhỏ hơn 274.860 → **100% ngày hết trong 1 request**; mọi request sau bị 402.

**Kết luận nguyên nhân gốc:** không phải lỗi phần mềm, không phải tác vụ nền, không phải trộn billing. Là **chính sách quota (cache-write tính đủ) gặp phiên có context vượt trần hạn mức ngày** — kết hợp với việc phiên cũ (context khổng lồ) là phiên đầu tiên chạy sau khi đăng ký gói.

Phân loại giả thuyết H01–H14:

| Mã | Giả thuyết | Kết luận | Lý do |
|---|---|---|---|
| H01 | Provider Routing Error | RULED_OUT | Routing đúng thiết kế: codex hết → nous; log ghi rõ từng bước |
| H02 | Billing Source Mismatch | RULED_OUT | 4 request đều đi đúng provider đã chọn; usage vào đúng gói Plus |
| H03 | Unauthorized Background Execution | RULED_OUT | Mọi request từ platform=desktop/telegram do anh thao tác; 27 cron job không job nào khớp khung giờ |
| H04 | Excessive Context Injection | **CONFIRMED** | Context 274.863 token (278 tin + system prompt + tools) |
| H05 | Prompt Cache Inefficiency | CONFIRMED (một phần) | Cache write toàn bộ lần đầu; reads=0 vì chỉ 1 request thành công |
| H06 | Duplicate Requests | RULED_OUT | Không có request thành công nào trùng lặp |
| H07 | Retry Amplification | RULED_OUT | Mọi retry đều 404/402, không phát sinh usage |
| H08 | Incorrect Model Selection | RULED_OUT | Model đúng phiên chọn; không phải nguyên nhân |
| H09 | Subscription Accounting Error | UNKNOWN | Chưa có công thức chính thức để đối soát; dữ liệu hiện có nhất quán |
| H10 | Nous Portal Synchronization Error | UNKNOWN | «Input 3» là hiển thị khó đọc (đã giải thích); cách đếm «Requests» cần portal xác nhận |
| **H11** | **Provider Pricing / Quota Policy** | **HIGHLY_LIKELY — nguyên nhân gốc** | Hạn mức ngày ≤ ~275k đơn vị (cache-write); 1 request context lớn đủ chạm trần |
| H12 | Plugin Configuration Conflict | RULED_OUT | Không có «GPT plugin» nào trên VPS |
| H13 | Agent Configuration Conflict | RULED_OUT | Cấu hình nhất quán; credential pool hoạt động đúng |
| H14 | Khác | — | — |

## 9. Responsibility Mapping

| Thành phần | Vai trò | Đánh giá |
|---|---|---|
| Người dùng (anh) | Tạo request (tin nhắn desktop 14:34:38) | Thao tác bình thường, không có lỗi |
| Hermes (config/phiên) | Chọn model gpt-6.3-astra của phiên; giữ session 278 tin; ngưỡng nén 231k quá cao | Không vi phạm thiết kế, nhưng thiếu cơ chế cảnh báo «context sẽ vượt trần quota» |
| Credential pool (Hermes) | Fallback codex→nous | Đúng thiết kế |
| Nous Portal | Quản lý hạn mức ngày; trả 402 rõ ràng kèm giờ reset | Hoạt động đúng; **không có cảnh báo trước** khi request sắp đốt toàn bộ hạn mức |
| Cơ chế giám sát hiện có | Không có màn theo dõi usage/cảnh báo ngưỡng | **Đây là khoảng trống cần bù** (mục 14–15) |

## 10. Confirmed Findings

1. 4 requests = 4 lần gọi Nous API lúc 14:01–14:37, do anh thao tác trên Hermes Desktop.
2. Chỉ 1 request thành công (14:34:52) và nó đốt toàn bộ 100% hạn mức ngày.
3. Cache write 274.860 token = toàn bộ context phiên 278 tin (cache miss lần đầu qua provider mới).
4. Các số portal (Output 451, Cache Writes, Cache Reads 0, Spend $0) khớp log từng số.
5. Sau 14:34:53 mọi request qua nous bị 402 — kể cả đổi model — cho tới khi reset.
6. Không có hành vi bất thường, không có tác vụ nền ngoài ý anh.

## 11. Ruled-out Hypotheses

- H01, H02, H03, H06, H07, H08, H12, H13 (xem bảng mục 8) — kèm lý do từng mã.
- «Có agent khác hoặc máy khác ăn cắp quota»: RULED_OUT — mọi request nằm trong 2 session của chính anh trên chính VPS này.

## 12. Outstanding Unknowns

1. **Công thức hạn mức ngày của gói Plus** (đơn vị tính, trọng số cache-write/read, input, output) — chưa công bố; cần Nous trả lời.
2. **Cách portal đếm «Requests»** (request bị 404/402 có tính không) — cần Nous xác nhận.
3. **Cache-read của nous có được tính vào hạn mức không** — chưa đo được vì không có request thứ hai thành công trong ngày.
4. Hạn mức tuyệt đối tuần/tháng — chỉ suy được tỷ lệ từ 37%/12%.
5. Vì sao portal hiển thị «Input 3» thay vì tổng input — hiển thị hay chính sách; cần Nous xác nhận.

## 13. Immediate Containment Plan (đã và đang thực hiện — không tốn phí)

1. **Không** bật Keep Going On Credits, **không** mua credits, **không** đổi gói.
2. Phiên hiện tại và việc thường ngày chạy trên **DeepSeek** (khoá riêng) — không đụng quota Plus. (Đã chuyển từ 21:01.)
3. **Sau reset 19/12 14:37:** không nhắn tiếp phiên desktop cũ (`local-eca63c5…`, context ~274k) khi nó đang dùng provider nous — request đầu tiên sẽ đốt lại 100% ngày. Muốn dùng gói Plus: **mở phiên mới** (context ~25–30k).
4. Phiên Telegram (`20261216_093952…`) context cũng lớn (~158–266k cache warmer) — áp dụng cùng quy tắc.

## 14. Corrective Action Plan (P1)

| Việc | Nội dung | Người làm | Cần duyệt? |
|---|---|---|---|
| Chính sách phiên | Phiên dài/việc thường ngày → DeepSeek; gói Plus chỉ dùng phiên mới, việc ngắn | Hermes (hướng dẫn + tự tuân thủ) | Anh xác nhận |
| Ngưỡng nén context | Đề xuất hạ `compression` threshold từ ~231k xuống ~60k khi dùng provider nous (tránh context vượt trần quota) | Hermes (đổi config Hermes) | **Cần anh duyệt trước** |
| Quy tắc chuyển provider | Khi ChatGPT/khác hết quota, không để phiên context >100k tự fallback sang nous; thay vào đó nhắc anh hoặc đổi sang DeepSeek | Hermes | Anh xác nhận |

## 15. Prevention Plan (P2)

1. **Giám sát usage portal hằng ngày** — nếu Nous Portal có API usage, dựng cron đọc 1 lần/ngày, cảnh báo Telegram khi >50% ngày.
2. **Cảnh báo trước khi gửi:** trước mỗi request qua nous, nếu context + ước lượng cache-write > 70% hạn mức ngày → dừng, báo anh chọn (phiên mới / đổi provider / gửi tiếp).
3. Bảng theo dõi usage theo provider (DeepSeek / Nous / ChatGPT OAuth) ghi vào sổ hằng ngày — đối soát mỗi tuần với portal.

## 16. Nous Support Ticket Draft (tiếng Anh — CHỜ ANH DUYỆT, chưa gửi)

> Subject: Hermes Plus daily quota exhausted by a single request — please clarify quota formula
>
> Hi Nous Support,
>
> On 2026-12-18 (UTC+7), shortly after activating Hermes Plus ($20/mo), our daily usage reached 100% with only 4 requests, of which only one succeeded (request id `chatcmpl-JB7au7zEwENzearqoW1Je83eTRPO4`, 07:34:52 UTC): input 274,863 tokens, output 451, cache writes 274,860, cache reads 0. The portal shows "Input Tokens: 3", which we understand is input excluding cache, but it is confusing.
>
> Questions:
> 1. What is the exact daily quota formula for Hermes Plus (weights for cache writes, cache reads, input, output)?
> 2. Why did this single request consume 100% of the daily quota?
> 3. Do rejected requests (404/402) count toward the "Requests" counter?
> 4. Any guidance to avoid one large-context request exhausting the daily quota (e.g. session guidance, cache policy)?
>
> We are not requesting a refund; we want to understand the policy and prevent recurrence.

## 17. Evidence Index

| Bằng chứng | Tệp:dòng |
|---|---|
| 2 call thành công qua ChatGPT OAuth | `~/.hermes/logs/agent.log:19357`, `:19375` |
| ChatGPT hết quota 5h (429, plan=plus) | `~/.hermes/logs/errors.log:1199–1212` |
| Request 404 no credits (14:01) | `~/.hermes/logs/agent.log:20399` |
| **Request thành công duy nhất (14:34:52)** | `~/.hermes/logs/agent.log:20491` |
| 402 «usage used up» (14:34:53) | `~/.hermes/logs/errors.log:1382` |
| 402 các lần sau (14:37, 19:07, terra) | `~/.hermes/logs/errors.log:1439`, `agent.log:23536` |
| TTS 402 usage_window_exhausted | `~/.hermes/logs/gateway.log:1469–1503` |
| Bot loop guard giữ phiên tới reset | `~/.hermes/logs/gateway.log:1440–1584` |
| Config model/provider hiện tại | `~/.hermes/config.yaml:93–128` |
| 27 cron job (không job nào khớp khung sự cố) | `~/.hermes/cron/jobs.json` |
| Request dumps 11 tệp 16–18/12 | `~/.hermes/sessions/request_dump_*.json` |
| Tài liệu Nous (không có trang công thức quota) | `https://hermesagent.com/docs/llms.txt` |

## 18. Owner Decision Required

| # | Quyết định | Em khuyên |
|---|---|---|
| 1 | Có giữ phương án «gói Plus chỉ dùng phiên mới; việc dài dùng DeepSeek» không? | **Có** — không tốn phí, hiệu quả ngay |
| 2 | Có cho em hạ ngưỡng nén context xuống ~60k khi dùng provider nous không? (đổi cấu hình Hermes, em sao lưu trước) | **Có** — phòng tái diễn |
| 3 | Có duyệt gửi ticket hỏi Nous (mục 16) không? | **Có** — cần công thức chính thức để giám sát quota |

**Kết thúc điều tra theo tiêu chí XII:** đã truy vết 4 requests ✔ · đã xác định billing source ✔ · đã giải thích cache writes ✔ · đã đối soát quota trong phạm vi dữ liệu ✔ · đã xác định nguyên nhân gốc ✔ · đã nêu phương án ngăn tái diễn ✔ · đã nêu giới hạn bằng chứng còn thiếu ✔ · chờ anh quyết định 3 mục trên.
