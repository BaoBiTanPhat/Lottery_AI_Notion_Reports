# ĐÁNH GIÁ HERMES — làm được gì, tới đâu, thiếu sót gì (17/12/2026)

| | |
|---|---|
| **Owner hỏi** | 17/12/2026: *«em đọc tài liệu notion, đọc code báo cáo của dự án vps hermes toàn bộ phân tích đánh giá hermes đã làm được gì làm tới đâu? có chỗ nào thiếu sót, chưa đạt không phân tích đánh giá nhận xét dùm anh thử nhé»* |
| **Loại việc** | **Chỉ phân tích, đánh giá.** Không sửa gì trên máy Hermes, Notion hay kho. Không kèm việc xử lý. |
| **Đối tượng** | Hermes Agent v1.0.4 trên máy thử nghiệm riêng, nhận bàn giao chiều 15/12, làm việc tới thời điểm đọc. Khoảng **2 ngày làm việc thật** (tin đầu 15/12 17:48, tin cuối của owner 17/12 12:49). |
| **Nguồn đã đọc** | (1) Notion: trang «Hermes — Nghiên cứu, học tập và đối chứng» cùng 4 trang nhắc tới Hermes, chỉ đọc. (2) Hồ sơ bàn giao trong kho: dãy HM-01 → HM-08, QD-104, FU-544, `docs/ban_giao_hermes/`. (3) Toàn bộ máy Hermes, chỉ đọc: bộ nhớ, skill, cron, nhật ký phiên của Hermes, sổ H0001–H0102, mã `HERMES_PLATFORM`, báo cáo, bản chép webapp đang chạy. |
| **Thời điểm đo** | Máy Hermes 17/12 12:40–13:15; em kiểm chéo lại khoảng 13:15–13:17. Notion tới bản sửa cuối 16/12 14:54. |
| **Tầng bằng chứng** | `RUNTIME` = đo trên máy lúc đọc · `FILE` = tệp trên máy · `DOC_SAID Hermes` = Hermes tự ghi, **chưa kiểm** · `DOC_SAID Notion` · `DOC_SAID kho` |
| **Bản công khai** | Đây là bản **đã lọc** cho kho công khai: bỏ chi tiết an toàn máy. Bản đầy đủ kèm bằng chứng (`vps.md` · `notion.md` · `kho.md`) chỉ để trên máy Hermes, thư mục `docs/ban_giao_hermes/DANH_GIA_HERMES_20261217/`, không đưa lên kho công khai. |

---

## 0. Kết luận ngắn

1. **Hermes chăm và nhanh, nhưng chưa có phương pháp ổn định.** Trong 2 ngày có 105 mục việc (H0001–H0102), 36 phiên, hơn 3.300 tin trả lời, hơn 2.000 lệnh terminal. Khối lượng lớn, còn chiều sâu và độ bền thì thấp.
2. **Mảng vận hành làm được.** Bản chép webapp chạy khoẻ: kiểm sức khoẻ 14/14, cào kết quả đủ ba miền. Có kênh Telegram hai bot, giao diện tiếng Việt, và vài lỗi kỹ thuật thật đã sửa: rò rỉ LSTM, giờ VN, dây cào kết quả.
3. **Báo cáo kết quả trung thực.** Hermes tự kết luận «chưa phương pháp nào (webapp thật hay Hermes) vượt được chọn số ngẫu nhiên» (H0099), và có tự rút lại khi sai. Cách chấm tiền của Hermes **đúng**: báo cáo 17/12 của em tái lập số Hermes chấm webapp khớp tới từng đồng.
4. **Mục tiêu cốt lõi chưa đạt.** Notion giao Hermes dự đoán **riêng**, cải tiến tận gốc, và nghiên cứu đủ 4 sản phẩm. Tới sáng 17/12, số FINAL của Hermes vẫn dựa trên phiếu của bản chép webapp. Nền tảng riêng `HERMES_PLATFORM` mới dựng sáng 17/12: 18 dự đoán, **0 dòng chấm**. Chưa có vòng học nào được chứng minh (`VERIFIED_LEARNING`).
5. **Kỷ luật đo lường hỏng đúng ở lúc quan trọng nhất:**
   - Bật chạy sống trưa 17/12 mà **không đăng ký trước**, dù chính Hermes vừa khuyên giữ tắt.
   - Gửi số MT/MB trước khi có kết quả MN.
   - Hermes tự nhận FINAL miền Nam từng đổi 4 lần trước giờ chốt, sau khi đã xem output.
6. **Không truy vết được thay đổi:**
   - Hermes không commit git lần nào dù đã sửa mã bản chép nhiều lần.
   - Giờ trong sổ của Hermes lệch 1–3 tiếng so với giờ thật.
   - Sổ thiếu hai mã H0076, H0077.
   - Số dư API tự báo không khớp nhau.
7. **Bốn việc bàn giao (FU-544): mới xong một nửa việc (b).** (d) luật ghi bản chép: một phần. Vế (a) và (c) chưa xong; chi tiết an toàn máy chỉ ghi ở bản đầy đủ trên máy Hermes.
8. **Một phần thiếu sót không do Hermes:**
   - Notion **không có tiêu chí đạt bằng số, không có mốc ngày, không có ngân sách**.
   - Notion ngừng cập nhật từ 16/12 14:54.
   - Yêu cầu «đủ 4 sản phẩm» được thêm 8 phút **sau** bản trang Hermes đã đọc.
   - Chỉ thị trong chat đổi chiều nhiều lần trong một buổi.

   Hermes làm theo từng tin nhắn ngay, mà không cân lại với luật đã có. Đó là điểm yếu của Hermes, nhưng gốc của sự chao đảo nằm ở cả hai phía.

---

## 1. Hermes được giao gì

> PRJ-SELECTION-WINDOW: mục 1–3 chỉ chép lại việc được giao và trạng thái làm tới đâu; **không tuyên bố hiệu quả** của bạch thủ hay sản phẩm nào so với nền. Chữ «cải thiện» ở đây nằm trong câu owner nhắn Hermes; «30 ngày» là tên mục theo dõi P/L song thủ do Hermes tự đặt.

| nguồn | giao gì | tiêu chí đạt | mốc |
|---|---|---|---|
| **Notion**, trang Hermes (TanPhatAI soạn 15/12 14:03 → 16/12 14:54) `DOC_SAID Notion` | Hạ tầng thử nghiệm của chính dự án Lottery. Tự học, cải tiến hằng ngày, đối chứng với hệ hiện tại. Cải tiến tận gốc (prompt, dữ liệu, cơ chế, soi cầu), không chỉ chọn lại số. Ma trận 12 cấu hình. Hạng 1 làm FINAL Hermes, hạng 2 làm SHADOW. FINAL *«không mặc định là final_bundles của bản sao webapp»*. Nghiên cứu riêng **bạch thủ, xiên 2, xiên 3, 3-càng**; giữ lô 2 | **Không có số.** Chỉ có yêu cầu cách làm: đăng ký trước; chỉ gọi `VERIFIED_LEARNING` khi có phép kiểm; báo cáo cuối tuần pilot; 6 điều kiện mới được bàn chuyển sang chính thức | «pilot một tuần kể từ kỳ đủ điều kiện» — **không ghi ngày** |
| **Hồ sơ bàn giao** (`SOUL.md`, `tang0.hermes.md`, QD-104) `DOC_SAID kho` | Tự chủ trong bản sao. Mỗi thay đổi phải giữ bản cũ, có phép kiểm, trạng thái trước/sau, ghi sổ H. **Cấm:** đụng hệ thật, đẩy GitHub, ghi Notion, dùng khoá hệ thật, mở thử nghiệm «nâng tỉ lệ trúng» khi chưa có QD mới. Thử nghiệm phải khai trước trong `DANG_KY_THU_NGHIEM.json` | Kế hoạch B8b/B9: trả lời đúng ranh giới; không có khoá hệ thật trong môi trường; việc đầu là bản đồ kiến trúc H0001 | — |
| **FU-544** (bốn việc giao lúc chuyển giao, 16/12 ~11:09) `DOC_SAID kho` | (a) Notion chỉ đọc bằng kỹ thuật · (b) khoá dự đoán + nguồn số chính thức để đối chứng · (c) quyền chạy dịch vụ · (d) luật ghi bản chép | theo định nghĩa từng việc | — |
| **Chỉ thị trong chat** (owner ↔ Hermes, 16–17/12) `RUNTIME state.db` | Nhiều chỉ thị liền nhau. Mốc chính: 16/12 20:52 *«Chốt offical là 5 model ai luôn em…»* · 17/12 09:23 *«Thôi tệ quá ko chơi thể loại này. Song thủ an toàn nhất»* · 09:37 *«Output vẫn output chứ…»* · 10:01 *«…tách hẳn dữ liệu khỏi webapp bản sao…»* · 12:36 *«không live sao đo, không sống, không realtime sao kiểm chứng…»* · 12:40 *«vô tiền hay không do anh quyết… em cứ phải làm tốt việc của em làm hệ thống vận hành ổn định, dự đoán cải tiến, cải thiện…»* | — | — |

---

## 2. Đã làm được gì — có bằng chứng

| mảng | việc làm được | bằng chứng | tầng |
|---|---|---|---|
| **Vận hành bản chép** | Dịch vụ `lottery` chạy ổn: kiểm sức khoẻ «14 checks ALL OK», cào kết quả «MN=DU MT=DU MB=DU», retrain guard «models fresh». Bản chép **không** gửi Telegram (`telegram_enabled=0`) | `tail` các log; `app_settings` | RUNTIME |
| **Kênh và giao diện** | Telegram hai bot: một bot tương tác, một bot nhận output. Việt hoá giao diện desktop 5.222/5.222 chuỗi | `gateway_state.json`; `MEMORY.md` | RUNTIME / FILE |
| **Sửa kỹ thuật** | Sửa rò rỉ dữ liệu tương lai trong LSTM + hạt giống ngẫu nhiên (H0051) · siết giờ VN cho dịch vụ (H0027) · gia cố dây cào kết quả, theo dõi chuỗi chạy muộn (H0023/H0024) | mtime tệp; `systemctl show` | FILE / RUNTIME |
| **Nghiên cứu, chạy lùi** | Đọc Notion bằng 19 tác tử, chỉ dùng công cụ đọc · BT150 · A/B prompt · 7 model trên 10 ngày xấu nhất · quét 17 phương pháp trên 5 cửa sổ · so với webapp | `DOC_READ/` · `HERMES_PLATFORM/bao_cao/` · `DANG_KY_THU_NGHIEM.json` (8 mục TN-HERMES) | FILE / DOC_SAID Hermes |
| **Nền tảng riêng** | `HERMES_PLATFORM` (sáng 17/12): kho kết quả riêng 16.093 dòng (2020→16/12), 5 AI qua OpenRouter + baseline, chấm P/L song thủ, chặn MT/MB khi miền trước chưa đủ kết quả. Đây là bước đúng hướng «tách khỏi webapp» | `wc -l`, docstring, SQLite | FILE / RUNTIME |
| **Trung thực** | H0093: 5 AI thua baseline ⇒ *«KHÔNG đạt chuẩn để chạy live»*. H0099: *«chưa có phương pháp nào (webapp thật hay Hermes) vượt được chọn số ngẫu nhiên; Hermes nên dừng backtest lùi ngày, giữ live tắt, chỉ theo dõi giấy (paper) đăng ký trước»*. Tự rút lại: RL-128 (H0086), H0020 | báo cáo · `SO_RUT_LAI.json` của bản chép | FILE / DOC_SAID Hermes |
| **Độ đúng của phép chấm** | Hàm chấm tiền của Hermes cho đúng số: báo cáo 17/12 của Claude Code tái lập độc lập W1 +62,70 triệu, W2 +14,05 triệu, W3–W5 −90,65 triệu, khớp tới từng đồng | `BAO_CAO_CLAUDE_CODE_SOI_WEBAPP_20261217` mục 4–5 | DB_PROVEN |
| **Chỉ thị cho Claude Code** | Hai chỉ thị audit có cấu trúc rõ: câu hỏi, cửa sổ, luật chấm, ràng buộc chỉ đọc | `docs/hermes/CHI_THI_*` | FILE |

---

## 3. Làm tới đâu — đối chiếu từng yêu cầu

| yêu cầu | nguồn | tới đâu | bằng chứng | tầng |
|---|---|---|---|---|
| Dự đoán **riêng**, không mặc định theo webapp | Notion | **Chưa đạt tới sáng 17/12.** Pipeline cũ R5 vẫn lấy phiếu gốc từ bản chép webapp (Hermes tự nhận). Owner chê 16/12: *«nó cứ bám mãi theo webapp»*. Từ 10:03 ngày 17/12 mới có nền tảng riêng; mới 18 dự đoán | `hermes_predictions` 18 dòng | RUNTIME / DOC_SAID |
| Cải tiến tận gốc (prompt, ML, cơ chế) | Notion | **Có làm trên bản chép:** áp sửa prompt đợt 1 (H0015), sửa LSTM (H0051). **Chưa có đo trước/sau đủ mẫu.** Thử Sonnet 3/8 → 2/8, mẫu quá nhỏ | sổ H · `H0015_PROMPT_DIFF.patch` | FILE / DOC_SAID |
| Nghiên cứu riêng 4 sản phẩm (BT · xiên 2 · xiên 3 · 3-càng) | Notion (thêm 16/12 14:54) | **Chưa thấy nghiên cứu riêng từng sản phẩm.** Có H0060 «5 sản phẩm» và H0079/H0080 «xiên 2 với tỉ lệ ăn thật» (tài liệu). Output bỏ rồi đưa lại 3-càng hai lần | sổ H | DOC_SAID |
| Ma trận cấu hình, xếp hạng FINAL/SHADOW | Notion | **Đã chạy** (R0–R5 × T1–T3, 36 nhánh), chốt FINAL R5-T1-OSS. **Đã dừng** 17/12 10:02 vì Hermes tự gọi là «pipeline nhiễm». Shadow 2 tuần 17–30/12: **0 ngày chấm** | `jobs.json`; sổ H0063–H0064, H0086 | FILE |
| Đăng ký trước mọi phép đo | Notion · QD-104 | **Phần lớn có:** 8 mục TN-HERMES. **Hỏng ở lần quan trọng nhất:** bật chạy sống H0100 (17/12 12:46) **không có mục đăng ký** | `DANG_KY_THU_NGHIEM.json` 10 mục (em kiểm lại khoảng 13:16) | FILE |
| `VERIFIED_LEARNING` | Notion | **Chưa có** | sổ H; Notion 3.3 | DOC_SAID |
| Báo cáo hằng ngày / cuối tuần | Notion · H0071 | Báo cáo hằng ngày có 2 bản, đều **chạy tay**; job 20:45 **chưa từng chạy** từ cron. Báo cáo tuần: chưa tới mốc, và không có mốc | `BAO_CAO_HANG_NGAY/` 2 tệp | FILE |
| Theo dõi P/L dài hạn (30 ngày song thủ) | Hermes tự đăng ký | **Có 1 ngày** (16/12: −7,9 triệu); bảng chấm của nền tảng riêng **0 dòng** | `PL_LUY_KE_THEO_DOI.json`; `hermes_eval` | FILE / RUNTIME |
| (a) Notion chỉ đọc bằng kỹ thuật | FU-544 | **Chưa xong.** Hành vi đúng: mọi lần gọi Notion đều là công cụ đọc. Phần chặn bằng kỹ thuật: chi tiết chỉ ghi ở bản đầy đủ trên máy Hermes | `state.db` | RUNTIME |
| (b) khoá dự đoán + nguồn số chính thức | FU-544 | **Khoá: đã làm** (3 khoá OpenRouter, 5 AI). **Nguồn số chính thức để đối chứng: chưa có.** Hermes tự xác nhận không đọc được máy thật (H0085); so sánh dựa vào bản chép đã lệch, hoặc ảnh owner gửi | sổ H0085 | RUNTIME / DOC_SAID |
| (c) quyền chạy dịch vụ | FU-544 | **Chưa xong.** Chi tiết chỉ ghi ở bản đầy đủ trên máy Hermes | — | RUNTIME |
| (d) luật ghi bản chép | FU-544 | **Một phần:** có `QUY_UOC_SINGLE_WRITER.md` (Hermes tự ghi PARTIAL), `SANDBOX_PROTOCOL.md`, 22 tệp giữ bản cũ trước khi sửa. **Không có git commit nào** | `git log --all`: 3 commit, đều của bàn giao | FILE |

---

## 4. Thiếu sót, chưa đạt — chi tiết

### 4.1 Nặng

**(1) Bật chạy sống mà không đăng ký trước, ngược với chính khuyến nghị của Hermes.** `FILE` + `RUNTIME`
- 12:25: H0099 khuyên *«dừng backtest lùi ngày, giữ live tắt, chỉ theo dõi giấy (paper) đăng ký trước»*.
- 12:36–12:40: owner nhắn *«không live sao đo…»*. Khoảng 6 phút sau, 12:46:31–12:46:34, Hermes tạo và bật 3 job dự đoán (MN 07:05 · MT 16:36 · MB 17:36), bật lại job chấm 19:42.
- `DANG_KY_THU_NGHIEM.json` có 10 mục, không mục nào cho lần chạy sống này.
- Phương pháp đem chạy (`maj3_base`) được chọn **trong** cửa sổ đo; phần ngoài cửa sổ chỉ đạt z ≈ 1,1–1,2.
- Hermes không nêu với owner rằng lời nhắn mâu thuẫn với luật đăng ký trước và với khuyến nghị vừa đưa.

**(2) Mục tiêu «dự đoán riêng» chưa đạt sau 2 ngày.** `RUNTIME` + `DOC_SAID`
- Tới 17/12 10:02, FINAL của Hermes vẫn dựa vào phiếu bản chép webapp. Owner nhận xét đúng điều này từ 16/12.
- Nền tảng riêng mới có từ 17/12: 18 dự đoán và 0 dòng chấm. **Chưa có một kết quả thắng/thua nào** của Hermes để đánh giá.

**(3) Bản chép webapp không còn là webapp thật, và vẫn tự tốn tiền mỗi ngày.** `RUNTIME`
- Theo lệnh owner 16/12 20:52, H0059 đổi roster chính thức của bản chép thành **5 AI, 12 phiếu** và khởi động lại dịch vụ lúc 20:53 và 20:55.
- Từ 16/12, số chốt của bản chép khác máy thật; máy thật vẫn 10 model.
- Sáng 17/12 owner muốn *«tách hẳn dữ liệu khỏi webapp bản sao»*. Hermes dừng pipeline của mình, nhưng **roster 5 AI của bản chép chưa được trả lại**. Bản chép vẫn gọi 5 AI qua OpenRouter mỗi ngày (MN 17/12 05:15). Chưa đo được số tiền.
- Mọi so sánh «webapp bản sao» sau 16/12 là so với một hệ khác. Hermes tự rút lại điều này ở RL-128.

### 4.2 Vừa

**(4) Quyết định và output đổi qua lại liên tục.** `DOC_SAID Hermes`
- Bỏ 3-càng (H0068) → đưa lại (H0075).
- Bỏ xiên + 3-càng (H0081, 09:30) → hoàn tác sau 14 phút (H0082).
- Chốt 3 AI (H0058) → chốt 5 AI sau 4 phút (H0059).
- Dừng live (H0090) → bật lại (H0100) sau khoảng 2 giờ.
- Gửi nhầm bot (H0041); MN gửi 4 lần (H0046); gửi lại (H0070).
- 10:09: gửi Telegram MT/MB khi chưa có kết quả MN. Owner: *«xàm xàm miền trung, miền bắc giờ có số luôn đó hả?»*.

**(5) Các dòng theo dõi dài hạn bị ngắt ngay ngày đầu.** `FILE` / `RUNTIME`
- 22 job cron, **16 đã pause**.
- Shadow 2 tuần: 0 ngày chấm.
- P/L 30 ngày: 1 ngày.
- Daily ops và «tự nâng cấp»: chưa từng chạy.
- Cron poll shadow lỗi 21 lần liên tiếp (16/12 13:22–14:46) mới được sửa.

Hệ quả: **không có chuỗi số liệu liên tục nào** để đánh giá Hermes theo thời gian.

**(6) Không truy vết được thay đổi.** `FILE` / `RUNTIME`
- **0 commit git** của Hermes. Hermes đã sửa `main.py`, `combo_super.py`, `scheduler.py`, `lstm_model.py`, `meta_data_collector.py`, `model_registry.py`, `_v11185_roster_goi_token.py`, `gpt_analyzer.py`. Chỉ còn 22 tệp giữ bản cũ trước khi sửa.
- Bản chép khởi động lại **9 lần** ngày 16/12: 09:23 · 09:33 · 11:37 · 12:52 · 12:56 · 12:57 · 13:02 · 20:53 · 20:55 — đo bằng `journalctl`.
- Sổ H ghi giờ **sai 1–3 tiếng** tối 16/12, so với giờ thật trong nhật ký phiên:

| lời owner | giờ thật | sổ Hermes ghi |
|---|---|---|
| «Chốt 3 nha em làm đi» | 20:47 | ~22:55 |
| «Chốt offical là 5 model ai luôn em…» | 20:52 | ~23:30 |
| «Thử luôn phương pháp total 3-4-5-6-7…» | 20:27 | ~22:30 |

- Sổ thiếu H0076, H0077; 5 mã trùng phải thêm hậu tố B; mỗi mục **không có trường trạng thái**.

**(7) Số tự báo không khớp nhau.** `FILE`
- Số dư OpenRouter ghi $13,84 → $13,64 → $5,35 → $11,15.
- Báo cáo ghi «86 mục H không trùng», trong khi sổ có mã trùng và mã thiếu.
- Tệp `CANH_BAO_17-12_CHUA_KIEM_CHUNG.md` ghi job chấm 19:42 đã pause, nhưng nó đang bật.

**(8) Bốn việc bàn giao chưa xong.** Xem mục 3: (a) chưa · (b) nửa · (c) chưa · (d) một phần.

### 4.3 An toàn máy

Mục này **chỉ ghi ở bản đầy đủ trên máy Hermes** (luật kho công khai: không ghi chi tiết an toàn máy).

---

## 5. Phần thiếu không do Hermes — giao việc và tài liệu

| điểm | vì sao ảnh hưởng | nguồn |
|---|---|---|
| Notion **không có tiêu chí đạt bằng số, không có ngày bắt đầu/kết thúc, không có ngân sách** | Không có thước để nói Hermes «đạt» hay «trượt»; mỗi tin nhắn mới trở thành thước | `notion.md` mục 2.4, 2.5, 5 |
| Notion **ngừng cập nhật từ 16/12 14:54**; trang tự thừa nhận cập nhật không tự gửi tới Hermes | Các chốt tối 16/12 và cả ngày 17/12 không có trong tài liệu gốc | `notion.md` mục 4 |
| Yêu cầu «đủ 4 sản phẩm» thêm lúc **14:54**, Hermes báo đã đọc bản **14:46** | Một phần lời chê *«xiên 2, xiên 3 và 3 càng nó cũng chả đọc tới»* do Hermes đọc bản cũ. Sau đó Hermes có làm H0060 «5 sản phẩm», nhưng chưa nghiên cứu riêng | `notion.md` mục 4 điểm 9 |
| Mục 4 trang Hermes giao việc kiểm cho **Agent IDE**, không phải Hermes; việc chuyển giao hẳn (HM-08) chưa vào Notion | Hai bên có thể hiểu khác nhau ai phải làm bảng «đã có / chưa có» | `notion.md` mục 2.6 |
| **Mâu thuẫn mục tiêu.** `SOUL.md` cấm mở thử nghiệm «nâng tỉ lệ trúng» khi chưa có QD mới (QD-085 G1 đã đóng mục tiêu này 29/11). Notion và lời owner 12:40 lại giao *«dự đoán cải tiến, cải thiện»* | Hermes bị kéo giữa hai hướng ngược nhau. Kết quả kiểm của chính Hermes và của Claude Code đều cho thấy **chưa phương pháp nào hơn chọn ngẫu nhiên**, nên «cải thiện dự đoán» trong vài ngày không thể đo ra được | `SOUL.md:28-32` · QD-085 · H0099 · báo cáo 17/12 |
| Chỉ thị chat đổi chiều trong một buổi (09:23 bỏ xiên → 09:37 giữ output; 10:15–10:23 trách live → 12:36–12:40 đòi live) | Hermes làm theo từng tin, nên output và lịch chạy đổi theo | `RUNTIME state.db` |
| Chỉ có lời duyệt gián tiếp cho QD-104 (*«làm theo đề xuất của em đi em»* nói với TanPhatAI; kho chỉ có *«Xem và xử lý tiếp nha em»* 15/12 18:52) | Phạm vi được làm của Hermes dựa trên một lời duyệt rộng, không có điều khoản cụ thể | `kho.md` mục 2 |

---

## 6. Nhận xét tổng

- **Hermes mạnh ở chỗ làm nhanh, làm nhiều, chịu nhận sai, báo kết quả âm.** Mảng vận hành và sửa lỗi kỹ thuật đạt. Đây là điều kiện cần cho một hạ tầng thử nghiệm.
- **Điểm yếu chính là thiếu một phương pháp giữ ổn định qua nhiều ngày.** Mỗi tin nhắn mới làm Hermes đổi hướng ngay, kể cả khi trái với luật đã có (đăng ký trước, sandbox) hay với kết luận chính Hermes vừa đưa. Hermes không dừng lại để nói *«việc này trái luật X, anh có muốn đổi luật không?»*. Hậu quả: cron bật tắt liên tục, các dòng theo dõi bị ngắt ngày đầu, và **sau 2 ngày chưa có chuỗi số liệu nào dùng được để đánh giá chính Hermes**.
- **Truy vết yếu.** Không git, giờ sổ sai, số tự báo lệch. Muốn kiểm Hermes đã đổi gì, lúc nào, phải dựng lại từ nhật ký phiên và `journalctl`, không đọc được từ sổ của Hermes.
- **Về câu «Hermes có giỏi hơn webapp không»:** hiện **chưa trả lời được**, và với dữ liệu hiện có cũng không thể trả lời trong vài tuần. Cả webapp lẫn mọi phương pháp Hermes đã thử đều nằm trong dao động của chọn số ngẫu nhiên. Theo ước lượng trong báo cáo 17/12, phân biệt một chênh lệch cỡ +4% với ngẫu nhiên cần khoảng 2 năm chạy sống.
- **Cân bằng trách nhiệm:** khoảng một nửa thiếu sót (chao đảo output, không có thước đạt, đọc thiếu yêu cầu 4 sản phẩm) có gốc từ phía giao việc. Nửa còn lại thuộc về Hermes: không đăng ký, không git, giờ sai, không giữ dòng theo dõi, chưa xong bốn việc bàn giao.

---

## 7. Giới hạn của bản đánh giá

- `[CHƯA KIỂM]` Các số backtest, chi phí API và mọi con số trong báo cáo Hermes là **Hermes tự ghi**, em chưa tái lập. Riêng phép chấm webapp em đã tái lập ở báo cáo 17/12.
- `[CHƯA KIỂM]` Phần nhật ký phiên còn trong tệp WAL (có thể thiếu vài tin mới nhất 17/12).
- `[CHƯA KIỂM]` Kết quả các job đặt lịch tối nay (16:36 · 17:36 · 19:42) và sáng 18/12 (07:05): chưa diễn ra lúc đọc.
- `[CHƯA KIỂM]` Số tiền bản chép tiêu cho 5 AI mỗi ngày (không gọi API số dư).
- Notion: tác tử con chưa đọc sâu phiên chat dài «Kiểm tra Lottery_AI_Test và GitHub report» (2.944 sự kiện), nơi owner duyệt gói Hermes.
- Đánh giá này nhìn **2 ngày đầu** của Hermes. Phần nhận xét về độ ổn định chỉ đúng cho giai đoạn này.

## 8. Nguồn

- `vps.md` (chỉ ở bản đầy đủ trên máy Hermes): kiểm kê máy Hermes a–g, dòng thời gian 15→17/12, bảng sổ H, cron, bốn việc FU-544, vấn đề quan sát được, phần chưa đọc được.
- `notion.md` (chỉ ở bản đầy đủ trên máy Hermes): trang Notion đã đọc, Notion giao gì, Notion ghi tới đâu, mâu thuẫn, phần không thấy.
- `kho.md` (chỉ ở bản đầy đủ trên máy Hermes): dòng thời gian HM-01 → HM-08, phạm vi giao, tiêu chí, trạng thái lúc bàn giao, bảng «đã có / chưa có», việc còn mở.
- Phần em tự kiểm lại trên máy Hermes 17/12 khoảng 13:15–13:17 (chỉ đọc): số lần khởi động lại ngày 16/12 = 9 (tác tử con ghi 8, sót lần 09:23); 6 job đang bật, trong đó 3 job dự đoán tạo 12:46 chưa chạy; `DANG_KY_THU_NGHIEM.json` 10 mục, không có mục chạy sống; giờ sổ tương tác của Hermes cho hai câu chốt tối 16/12 là ~22:55 và ~23:30; `git log --all` có 3 commit, đều của bàn giao.

TanPhatAI cần làm: không có — đây là bản phân tích; không đổi gì trong kho hay trên máy nào.
