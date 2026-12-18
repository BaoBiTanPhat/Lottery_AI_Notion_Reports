# BC_HERMES_QUOTA_FORENSIC_P0_ADDENDUM_20261218 — Báo cáo bổ sung sau kiểm soát độc lập

**Kèm theo:** `BC_HERMES_QUOTA_FORENSIC_P0_20261218.md` (báo cáo chính). Addendum này **không lặp lại** báo cáo cũ, chỉ bổ sung/chỉnh sửa.
**Phạm vi:** READ-ONLY. Không gọi API trả phí. Không triển khai thay đổi — chờ anh phê duyệt.

**Trạng thái điều chỉnh (theo yêu cầu kiểm soát):**

| Hạng mục | Trạng thái |
|---|---|
| Request Forensics | ✅ COMPLETE |
| Billing Source Identification | ✅ COMPLETE |
| Context Forensics | ✅ COMPLETE (phân rã ước lượng — mục 3) |
| Compression Root Cause | ✅ COMPLETE (mục 4) |
| Fallback Governance Root Cause | ✅ COMPLETE (owner xác nhận 18/12 ~22:00: **CÓ đổi model trong app, khoảng 14h**) |
| Quota Reconciliation | ⛔ BLOCKED — PROVIDER CLARIFICATION REQUIRED |
| Governance Root Cause | ✅ COMPLETE |
| Corrective Action | ⏳ PENDING APPROVAL |
| Incident Closure | ❌ NOT APPROVED |

---

## 1. Kết luận được GIỮ NGUYÊN (từ báo cáo chính)

1. 4 requests = 4 lần gọi Nous API 14:01–14:37, do anh thao tác trên Hermes Desktop (phiên `local-eca63c5…`), không hacker, không job nền.
2. Chỉ 1 request thành công (14:34:52, id `chatcmpl-JB7au7zEwENzearqoW1Je83eTRPO4`) — nó đốt 100% hạn mức ngày.
3. Số token portal khớp log từng số (out 451, write 274.860, read 0, input ngoài cache 3).
4. ChatGPT cá nhân và Hermes Plus là **hai nguồn quota độc lập**; sự cố nằm ở nguồn Hermes Plus.
5. Mọi request sau 14:34:53 bị 402 cho tới reset.

## 2. Kết luận được ĐIỀU CHỈNH (chấp nhận phê bình của kiểm soát độc lập)

| Điểm | Kết luận cũ | Kết luận điều chỉnh |
|---|---|---|
| «Fallback đúng thiết kế, không phải lỗi» | Đánh đồng logic với thiết kế | **Tách 3 lớp:** (a) logic chạy đúng cấu hình — đúng; (b) **thiết kế kiểm soát tài nguyên có lỗ hổng** — xác nhận (thiếu preflight quota/context khi chuyển provider); (c) bảo vệ ngân sách owner — không đạt. H01 đổi từ RULED_OUT → **CONFIRMED một phần (governance gap)**: routing đúng logic nhưng không có kiểm tra ngân sách trước khi chuyển. |
| «Hermes tự fallback sang Nous» | Fallback tự động | **Điều chỉnh + CHỐT (OWNER_SAID 18/12 ~22:00):** anh xác nhận **CÓ đổi model trong app, khoảng 14h** (giờ chính xác không rõ). Vậy việc chuyển sang Nous lúc 14:01 là **thao tác chọn model của anh**, không phải cơ chế fallback tự động. |
| «Nous tính quota chính xác / không lỗi billing» | RULED_OUT lỗi | **UNKNOWN toàn bộ** — chưa có công thức chính thức (mục 7). |
| «Không có cơ sở yêu cầu hoàn trả» + câu «not requesting a refund» | Em tự quyết | **RÚT LẠI.** Quyền yêu cầu thuộc anh. Ticket đã sửa: yêu cầu xem xét **one-time quota restoration / goodwill** (mục 9). |
| «Hạn mức ngày ≈ 275k tokens» | HIGHLY_LIKELY | Hạ xuống **SUSPECTED** — chỉ là suy luận từ 1 điểm dữ liệu, không phải công thức. |

## 3. Context Breakdown (phân tích Request Dump THẬT, không suy diễn từ log)

Nguồn: `sessions/request_dump_local-eca63c5…_20261218_143453_995997.json` — bản ghi **request 402 lúc 14:34:53**, gửi lại ngay sau request thành công, cùng cấu trúc context (290 messages + 20 tools). Đây là bản context thật gửi đến provider.

Phương pháp: đếm **ký tự chính xác** từng thành phần; quy đổi token bằng hệ số hiệu chỉnh từ chính dump này (572.861 ký tự messages ↔ 274.863 input token ghi trong log → ≈ 2,08 ký tự/token). **Đây là ƯỚC LƯỢNG cục bộ, không phải số provider đếm, không gọi model để đếm.**

| Thành phần | Ký tự (đo chính xác) | Tỷ trọng | Ước token | Nguồn |
|---|---:|---:|---:|---|
| **System prompt** (1 tin) | 40.746 | 7,1 % | ~19.600 | SOUL + luật + memory + skills + tool list mở đầu |
| **User — compact summary** (1 tin) | 109.356 | 19,1 % | ~52.600 | `[CONTEXT COMPACTION — REFERENCE ONLY]` — kết quả nén lúc 13:47 |
| **User — tệp dán** (1 tin) | 63.536 | 11,1 % | ~30.600 | Attachment `web-616a…-pasted.txt` anh dán lúc 12:59 |
| **User — tin khác** (1 tin) | 136 | 0,02 % | ~100 | tin ngắn |
| **Assistant** (72 tin) | 16.244 | 2,8 % | ~7.800 | trung vị 0 ký tự (nội dung nằm ở tool_calls); tin dài nhất 12.407 |
| **Tool results** (214 tin) | 342.843 | **59,8 %** | ~164.800 | kết quả 214 lần gọi công cụ (median 917 ký tự/tin) |
| **Tổng messages** | **572.861** | 100 % | **~274.900** ✅ khớp log `in=274.863` |
| Tools schema (20 tool, ngoài messages) | ~42.600 | — | ~20.500 (ước riêng) | `browser_exec…tool_call`; khả năng cao KHÔNG nằm trong `in` (tổng đã khớp khi chưa cộng) |

**Phát hiện Context Inflation (có bằng chứng, không phỏng đoán):**

- **60 % context là kết quả tool** (214 tin) — phần lớn là dữ liệu làm việc hôm 16–18/12 dồn lại trong 1 phiên.
- **2 tin user đơn lẻ chiếm 30 % context**: bản tóm tắt nén (52,6k tok) + tệp anh dán (30,6k tok).
- Dữ liệu **bị defer KHÔNG nằm trong request**: 70 tool bị defer (~21.685 tok ước trong log) **không gửi** — đúng như kiểm soát lưu ý, số đó chỉ là chi phí quản lý nội bộ, không phải phần gửi đi. Em đã kiểm chứng: body thật chỉ có 20 tools.

## 4. Compression Root Cause — vì sao ngưỡng 231.200 mà gửi 274.863

**Cơ chế thật (đọc mã + cấu hình + log):** ngưỡng nén = `threshold` × **context window của model THEO PROVIDER ĐANG DÙNG** (`config.yaml:686`, `:732-736`; log `Preflight compression … (model …, ctx …)`). Ngưỡng **không cố định** — nó nhảy theo provider.

| Thời điểm | Provider | Context window của gpt-6.3-astra | Ngưỡng nén | Context lúc đó | Nén? |
|---|---|---|---|---|
| 12:59 | openai-codex (ChatGPT) | 272.000 (log 12:59) | **231.200** (85 % do `codex_gpt55_autoraise: true`) | 239.183 | ✅ CÓ — nén xong (reclaim 111.846 tok) |
| 13:47 | openai-codex | 272.000 | 231.200 | 236.591 | ✅ CÓ (lần 2) |
| **14:01 trở đi** | **nous** | **1.050.000** (log 14:01:21: `Cached context length openai/gpt-6.3-astra@…inference-api.nousresearch.com → 1,050,000`) | **525.000** (50 %; 892.500 nếu áp 85 %) | 274.863 | ❌ KHÔNG — 274.863 ≪ 525.000 |

**Trả lời câu hỏi của kiểm soát:** chênh lệch 43.663 token (274.863 − 231.200) là do **so ngưỡng của provider cũ với context của provider mới**. Ngay khi phiên chuyển sang Nous, cùng model được khai báo context 1.050.000 → ngưỡng nén tăng ≥ 2,3 lần → phiên 274k không còn vượt ngưỡng → gửi nguyên vẹn. **Không có lỗi thực thi nén** — nén đã chạy đúng 2 lần trước đó (12:59, 13:47) khi còn ở ChatGPT.

**Giải pháp có cơ sở kỹ thuật (không phải con số tùy ý):** bật `compression.threshold_tokens` — **tính năng native** của Hermes, chính tài liệu config ghi: *«absolute token cap for the compression trigger… **Survives model switches and fallback activations**»* (`config.yaml:748-752`). Đặt giá trị tuyệt đối thì ngưỡng không còn nhảy theo provider.
**Đề xuất giá trị: 128.000** — căn cứ: (a) dưới xa hạn mức ngày quan sát (~274.860) nên chặn được sự cố; (b) trên context làm việc thường ngày của em (~30–50k) nên không nén quá sớm làm mất chi tiết. (Giá trị 60k của bản đánh giá trước là phỏng đoán — em xin điều chỉnh thành 128k kèm căn cứ; anh có thể chọn giá trị khác, quyền quyết ở anh.)

## 5. Fallback Governance Root Cause

**Bằng chứng đã soi (mã nguồn + log):**

- `agent/credential_pool/pool.py:1432` — khi pool provider cạn chỉ **ghi log** «no available entries», **không tự chuyển provider**. Credential pool chỉ xoay vòng khoá **trong cùng một provider**.
- Log 13:49–14:01: pool `openai-codex` cạn (429 + «no available entries») → lúc 14:01:22 turn mới ghi `model=openai/gpt-6.3-astra provider=nous` — **tên model đổi dạng** (thêm prefix `openai/`), dấu hiệu phiên được đổi sang model khác (route qua provider `nous` theo cấu hình `model.provider: nous`, `config.yaml:128`).
- **Không tìm thấy cơ chế «tự động fallback giữa provider»** trong log và mã đã soi. Provider đích của mỗi turn do **model phiên chọn** quyết định, không phải do lỗi quota tự chuyển.

**Kết luận CHỐT (CONFIRMED — OWNER_SAID 18/12 ~22:00):** anh xác nhận **CÓ đổi model trong app khoảng 14h** ngày 18/12 (giờ chính xác không rõ, khớp log turn 14:01:22 đầu tiên mang model `openai/gpt-6.3-astra provider=nous`). Vậy việc chuyển sang Nous là **thao tác chọn model của anh sau khi ChatGPT hết quota** — không phải fallback tự động của hệ thống.

**Lỗ hổng quản trị (CONFIRMED — đúng như kiểm soát chỉ ra):** dù chuyển bằng cách nào, hệ thống **không có** bất kỳ tầng kiểm tra nào trước khi gửi request sang nguồn quota mới: không preflight context, không ước lượng cache-write, không kiểm tra quota đích, không hỏi xác nhận. Phiên 274k được chuyển nguyên vẹn sang gói mới. **Đây là Governance Root Cause** — phân biệt với Direct Technical Cause (cache miss ghi 274.860 token) và Provider Policy (hạn mức ngày nhỏ hơn context phiên).

## 6. Native Capability Assessment (Hermes Agent v1.0.6 đang cài trên VPS)

Kiểm tra trên: cấu hình `config.yaml` (2.555 dòng), mã nguồn `~/.hermes/hermes-agent/agent/`, tài liệu `hermesagent.com/docs/llms.txt`, skill `hermes-agent` kèm 18 reference.

| Cơ chế | Native? | Tham chiếu | Cấu hình hiện tại | Đánh giá / áp dụng |
|---|---|---|---|---|
| Context compression (ngưỡng tỷ lệ) | ✅ CÓ | `config.yaml:696-736` | threshold 0.50, floor 0.75 (<512k), autoraise codex 85 % | Đang bật — nhưng ngưỡng nhảy theo provider (mục 4) |
| **Context budget tuyệt đối** | ✅ CÓ | `config.yaml:748-752` `compression.threshold_tokens` | **CHƯA BẬT** (đang comment) | **Chính là bản vá cho sự cố này — bật là xong, không cần custom code** |
| Per-model ngưỡng nén | ✅ CÓ | `config.yaml:743` `model_thresholds` | chưa dùng | Dự phòng |
| Retry policy + fallback chain (trong cùng provider) | ✅ CÓ | `config.yaml:1331-1342` | mặc định | Đã chạy đúng (retry 3 lần rồi dừng) |
| Circuit breaker sau lỗi billing | ✅ CÓ (một phần) | `gateway.log:1440` `bot_loop_guard … holding until its billing limit resets` | tự động | Đã hoạt động: giữ phiên 86.356s tới reset, **nhưng chỉ chặn bot tự nhắn, không chặn phiên KHÁC/session khác cùng provider** |
| Prompt cache warmer | ✅ CÓ | `agent/prompt_cache_lifecycle/warmer.py` + log 17-18/12 | tự động | Giữ cache nóng cho phiên dài (đang chạy, tốn ~$0.001-0.003/lần trên codex) |
| Tool-result prune (giảm context thừa) | ✅ CÓ | `config.yaml:852-873` | bật (min_reclaim gate) | Giảm tool results thừa nhưng không đủ cho phiên 290 tin |
| Model routing (API server) | ✅ CÓ | `config.yaml:1179-1203` | chưa cấu hình | Không liên quan sự cố |
| Provider routing (chỉ OpenRouter) | ✅ CÓ | `config.yaml:353-384` | không áp dụng | Không liên quan |
| **Preflight quota/cost trước khi gửi** | ❌ KHÔNG | — | — | **Lỗ hổng chính; native có `threshold_tokens` bù phần context, chưa có bù phần quota** |
| **Fallback guard (chặn chuyển provider khi context lớn)** | ❌ KHÔNG | — | — | Bù bằng chính sách vận hành (mục 8) + `threshold_tokens` |
| **Cost/token budget theo agent/task** | ❌ KHÔNG (chưa thấy trong bản này) | — | — | Bù bằng giám sát log + cảnh báo |
| Usage monitoring | ✅ CÓ (log) | `agent.log` «API call #N: … in= out= cache=» | tự động | Đủ dữ liệu để dựng cron giám sát (mục 8) |
| Session handoff | ✅ CÓ | `/new`, `--resume`, compact summary | — | Dùng để chuyển phiên không mất tiến độ |

**Kết luận:** P0 **không cần custom code, không cần plugin** — chỉ bật 1 dòng config native (`threshold_tokens`) + 1 chính sách vận hành. P1/P2 mới cần cron giám sát nhỏ.

## 7. Quota Accounting Unknowns (điều chỉnh theo yêu cầu kiểm soát)

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Subscription Accounting Error | **UNKNOWN** | Chưa có công thức đối soát |
| Portal Request Accounting (cách đếm «4 Requests») | **UNKNOWN** | Cần Nous xác nhận |
| Daily Quota Formula | **UNKNOWN** | Không công bố trong tài liệu Hermes hiện có |
| Cache Write Weight | **UNKNOWN** | 274.860 write = 100 % ngày — hệ quả quan sát, không phải công thức |
| Cache Read Weight | **UNKNOWN** | Chưa có request thứ 2 thành công để đo |
| Eligibility for Quota Restoration | **UNKNOWN** | Chờ Nous trả lời ticket |
| «Hạn mức ngày ≈ 275k token» | Hạ cấp → **SUSPECTED** | Suy luận từ 1 điểm dữ liệu, không trình bày như công thức |

## 8. Corrective Action Plan (CHỜ DUYỆT — chưa triển khai gì)

### P0 — Khắc phục khẩn cấp (2 việc, không tốn phí)

1. **Bật `compression.threshold_tokens: 128000`** (native, 1 dòng config; em sao lưu `config.yaml` trước, restart nhẹ gateway nếu cần, so PID trước/sau). Hiệu quả: mọi phiên — kể cả khi đổi provider — sẽ nén trước khi context chạm 128k → không bao giờ gửi được request 274k sang nguồn quota mới. Rollback: bỏ 1 dòng, khôi phục backup.
2. **Chính sách vận hành phiên (quy ước, không phải code):** khi một phiên đang dùng provider X bị hết quota và muốn chuyển sang provider Y: nếu context > 100k → **cấm gửi nguyên phiên**; bắt buộc mở phiên mới + dán bản tóm tắt tiến độ (dùng chính compact summary Hermes tạo ra) — gói gọn trong vài nghìn token.

### P1 — Kiểm soát vận hành

3. **Giám sát usage hằng ngày (cron Hermes):** mỗi 20:45, đọc `agent.log` ngày hôm đó, tổng token theo provider (nous / deepseek / openai-codex), ghi vào sổ `docs/hermes/`; cảnh báo Telegram khi tổng usage provider nous ước > 50 % ngân sách ngày. (Dùng dữ liệu log có sẵn — không tốn phí.)
4. **Ghi nhận chi phí DeepSeek riêng:** cùng cron trên, tổng token DeepSeek/ngày — DeepSeek **không miễn phí**, tiền tính theo bảng giá DeepSeek (anh kiểm tra balance trong tài khoản DeepSeek). Số đo ngày 18/12: 152 call · in 25.409.308 · out 149.606 token.

### P2 — Phòng ngừa dài hạn (chỉ làm khi cần)

5. Nếu Nous công bố API usage → thay ước lượng bằng số chính thức. Nếu Nous bổ sung cơ chế cảnh báo/preflight → chuyển sang dùng native. **Không tự build công cụ trùng tính năng native.**

## 9. Revised Nous Support Ticket (tiếng Anh — CHỜ ANH DUYỆT, chưa gửi)

Đã sửa theo yêu cầu: **bỏ câu «not requesting a refund»**, thêm yêu cầu giải thích cơ chế + xem xét khôi phục quota một lần. Không cáo buộc Nous. (Bản dưới dựa trên bản do bộ phận kiểm soát soạn — em giữ nguyên ý, chỉ kiểm tra số liệu khớp log.)

> Dear Nous Research Support Team,
>
> I subscribed to Hermes Plus ($20/month) on December 18, 2026. Shortly after activating the subscription, my entire daily usage allowance was exhausted by a single successful inference request.
>
> My Nous Portal currently shows: Daily usage 100% · Weekly 37% · Monthly 12% · Requests 4 · Input tokens 3 · Output tokens 451 · Cache reads 0 · Cache writes ≈ 274,900 · Additional spend $0.00.
>
> Our internal investigation identified the successful request:
> - Request ID: `chatcmpl-JB7au7zEwENzearqoW1Je83eTRPO4`
> - Timestamp: December 18, 2026, 07:34:52 UTC
> - Model: `openai/gpt-6.3-astra`
> - Total input: 274,863 · Output: 451 · Cache writes: 274,860
>
> The request originated from an existing Hermes Desktop session after switching from another provider to Nous Portal.
>
> Could you please help clarify the following?
> 1. What is the exact usage calculation for Hermes Plus, including model-specific weights for input, output, cache writes, and cache reads?
> 2. Why did this single request consume 100 % of the daily, 37 % of the weekly, and 12 % of the monthly allowance?
> 3. Is this usage consistent with the intended subscription policy, or could there be an accounting issue?
> 4. Are rejected requests (404/402) included in the request counter?
> 5. Is there a way to estimate usage before submitting a large-context request, or any safeguard against a provider switch exhausting a full daily allowance?
> 6. How does the portal display «Input Tokens: 3» for a request with 274,863 input tokens — is this input excluding cache, and can it be shown more clearly?
>
> Given that this incident occurred immediately after activating the subscription, I would also appreciate your consideration of a **one-time quota restoration or goodwill credit**, if possible. I would like to continue using Hermes for my projects, but I need a clearer understanding of the usage policy and available cost-control mechanisms.
>
> Thank you for your assistance.
> Best regards, Tan Tran

## 10. Chi phí và rủi ro

| Hạng mục | Đánh giá |
|---|---|
| Chi phí điều tra | 0 API trả phí — toàn bộ bằng log/dump/config/mã nguồn cục bộ |
| Chi phí DeepSeek (không miễn phí) | 18/12: 152 call · in 25,4M · out 149,6k token → tiền theo bảng giá DeepSeek; anh kiểm tra balance DeepSeek; em sẽ theo dõi token/ngày trong cron P1 |
| Rủi ro khi bật `threshold_tokens: 128000` | Phiên dài nén thường xuyên hơn → mất chi tiết giữa phiên (đã có compact summary bù). Rollback đơn giản (bỏ 1 dòng + backup). |
| Rủi ro khi gửi ticket | Không có — chỉ là yêu cầu giải thích + đề nghị xem xét, không cáo buộc |
| Rủi ro nếu KHÔNG làm P0 | Sau mỗi reset, một phiên context lớn qua nous sẽ đốt lại 100 % ngày → lặp lại sự cố |

## 11. Tiêu chí nghiệm thu

1. Sau khi bật `threshold_tokens`: log xuất hiện `Preflight compression` khi context ≥ 128.000 **trước khi gửi** request (kiểm chứng bằng log, không cần gọi API thật).
2. Sau reset (19/12 14:37): mọi request qua nous chỉ từ **phiên mới**; không phiên nào gửi context > 128k.
3. Cron giám sát (P1) chạy được 1 vòng, ghi đúng tổng token/provider của 1 ngày, gửi được cảnh báo thử.
4. Nhận được phản hồi Nous (hoặc ghi nhận chưa phản hồi) cho ticket.

## 12. Owner Decision Required

| # | Quyết định | Em khuyên | Ghi chú |
|---|---|---|---|
| 1 | Anh có **đổi model trong app lúc ~14:00** ngày 18/12 không (từ model ChatGPT sang `openai/gpt-6.3-astra`)? | ✅ **ĐÃ XÁC NHẬN (18/12 ~22:00): CÓ, khoảng 14h** | Đã chốt mục 5: thao tác người dùng, không phải fallback tự động |
| 2 | Duyệt **bật `threshold_tokens: 128000`** (native, 1 dòng, có backup)? | **CÓ** | Anh muốn giá trị khác thì cho số |
| 3 | Duyệt **chính sách phiên** (phiên >100k không chuyển provider nguyên vẹn, bắt buộc phiên mới + tóm tắt)? | **CÓ** | Không tốn phí |
| 4 | Duyệt **gửi ticket Nous** (bản mục 9)? | **CÓ** | Gửi xong em lưu lại và theo dõi |
| 5 | Duyệt **cron giám sát usage** (P1, dùng log có sẵn)? | **CÓ** | Em làm trong bản sao, không đụng gì khác |

**Trạng thái đóng sự cố:** giữ `INVESTIGATION INCOMPLETE` (Quota Reconciliation BLOCKED chờ Nous) + `CORRECTIVE PENDING APPROVAL`. Em không triển khai bất kỳ thay đổi nào cho tới khi anh duyệt các mục trên.
