# H0129-HERMES — KIỂM «MN WEBAPP ÁP CHO MT» + KẾ HOẠCH TEST SANDBOX SAU LIVE

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0129-HERMES

---

# KIỂM CHỨNG «LẤY DỰ ĐOÁN MIỀN NAM (WEBAPP) ÁP CHO MIỀN TRUNG» — 17/12/2026

> **Owner:** «miền trung sổ xong rồi kết quả dự đoán tệ thật sự tệ song thủ cũng không trúng nổi…
> hiện tại webapp miền nam dự đoán 66 và nổ miền trung 66 nha em. còn dự đoán thực sự của miền trung
> trên webapp trượt nha em… lịch sử trước đó em kiểm thử tỷ lệ final miền trung trong webapp trúng
> nhiều hơn hay là lấy dự đoán của miền nam trên webapp trúng nhiều hơn».
> Chỉ đọc; sandbox; in-sample; chưa kết luận từ 1 ngày.

## A. Hôm nay 17/12 (MT 3 đài: Quảng Bình · Bình Định · Quảng Trị)

| nội dung | kết quả |
|---|---|
| Hermes MT (16:37) **87-76** | 87 ❌ · 76 ❌ (không có trong 42 đuôi 2 số của MT) → song thủ trượt; xiên2 87-76 ❌ · xiên3 87-76-80 ❌ · 3 càng 780 ❌ → **P/L −6.000.000đ** (cược 6,0M) |
| Webapp **MN 66** đánh cho MT | **66 về 2 đài** (Quảng Bình ĐB `561466`, Bình Định `58966`) → 2 nháy lô (9,8M) + đề QB (4,75M) = **14,55M → lãi +11,55M** nếu đánh 1 số 66 |
| Webapp MN **30** (phụ) đánh cho MT | 30 về 1 nháy (Quảng Trị `58230`) → **+1,9M** |
| Webapp MN 66-30 → song thủ trên MT | cược 6,0M → thắng 19,45M → **+13,45M** |
| Webapp **MT** (chính chủ) | owner cho biết **trượt** (OWNER_SAID — bản sao không có bundle 17/12 MT) |

- 66 về 2 đài là chuyện bình thường (tỉ lệ BT trúng MT lịch sử ~34–37 %).
- **Nguồn kết quả MT 17/12: cào trực tiếp bằng `scraper` (chỉ đọc, chưa ghi DB) — `hermes_results` MT 17/12 sẽ vào lúc 17:36 khi job MB chạy.**

## B. Lịch sử: `final_bundles` webapp (bản sao, 875 dòng 28/02→16/12)

Phép so: **BT của bundle MT cùng ngày** vs **BT của bundle MN cùng ngày** → chấm trên kết quả MT (đuôi 2 số, mọi giải, mọi đài).

| tập | n ngày | MT own | MN→MT | chênh |
|---|---:|---:|---:|---:|
| **Sạch 17/04→14/12** (bỏ W1 vì bundle tạo sau giờ xổ — RL-130) | 242 | **33,9 %** (82) | **33,5 %** (81) | −0,4 pp · McNemar z 0,1 · **p 0,92** |
| Tất cả 28/02→14/12 | 290 | 36,6 % (106) | 34,1 % (99) | −2,5 pp |
| 60 ngày cuối | 60 | 38,3 % (23) | 35,0 % (21) | −3,3 pp |
| 30 ngày cuối | 30 | 43,3 % (13) | 46,7 % (14) | +3,3 pp |

5 sản phẩm (290 ngày, own vs cross): lô2 WIN 14,1 % vs 10,7 % · xiên2 6,6 % vs 6,9 % · 3 càng 3,4 % vs 3,8 % → **own hơn hoặc bằng**.

- Paired (242 ngày sạch): chỉ-own-trúng 55 ngày · chỉ-cross-trúng 54 ngày → **không khác nhau**.
- ⇒ **Lịch sử KHÔNG ủng hộ «lấy MN webapp áp cho MT»**; hôm nay chỉ là 1 trường hợp lẻ (n=1) — không kết luận.
- Muốn theo dõi tiếp: thêm **luồng SHADOW `MN_WEBAPP_AS_MT`** (đăng ký trước) trong kế hoạch test sandbox sau live.


---

# KẾ HOẠCH TEST SANDBOX SAU CUỐI NGÀY LIVE 17/12/2026

> Lập 17:40 · 17/12/2026. **Chỉ thực thi sau khi live ngày 1 chấm xong (19:42).**
> Nguyên tắc: chỉ đọc · không ghi live · không gửi Telegram · đăng ký trước cái gì gọi API ·
> kết quả in-sample chỉ để sàng lọc, muốn đổi luật phải qua owner (QD-104 · QD-085 G1).

## 0. E0 — Ngay sau 19:42: tổng kết ngày 1 (không gọi API)

- Đọc `hermes_eval` 17/12 (12 luồng), ledger `pl_song_thu_theo_phuong_phap.jsonl`, coverage 3 miền.
- Bảng: 5 sản phẩm × từng luồng, FINAL (MAJ3_BASE) vs SHADOW (GPTOSS_BASE_MAJ) vs BASELINE; chi phí.
- Chốt số ngày 1: MN 57-12 **+18,35M** (BT 3 nháy) · **MT 87-76 −6,0M** (87, 76 đều trượt) · MB (17:36) …
- Ghi đối chiếu: webapp MN **66** nổ MT 2 đài (QB 561466 · BĐ 58966) → +13,45M nếu đánh 66-30 trên MT; webapp MT trượt (OWNER_SAID).

## 1. Các test sandbox

### T1 · «MN webapp áp cho MT» (ý owner) — **sơ bộ XONG, chưa kết luận**
- Đã đo (`bao_cao/KIEM_CHUNG_MN_WEBAPP_AP_CHO_MT_20261217.md`): 242 ngày sạch 17/04→14/12: **MT own 33,9 % vs MN→MT 33,5 %** (McNemar p 0,92) · 290 ngày: 36,6 vs 34,1 · 30 ngày cuối: 43,3 vs 46,7 · 5 sản phẩm own ≥ cross.
- Còn làm: (a) bootstrap CI 5 sản phẩm × 5 cửa sổ; (b) nếu anh muốn: đăng ký luồng SHADOW `MN_WEBAPP_AS_MT` chạy 2 tuần (đọc từ webapp? — chỉ có bản sao, 870/875 bundle khớp thật đến 15/12).

### T2 · `same_day` (MN same-day trong prompt MT/MB) — cần lặp để tách nhiễu
- Đã làm: A/B 1 lượt (MT 3/5 model đổi; MB 1/5) — nhưng gọi lại cùng prompt cũng đổi 3/5 ⇒ **nhiễu = hiệu ứng**.
- Đề xuất: 1 ngày × 5 model × 2 nhánh × **10 lần lặp** (≈100 lượt, ~$1–2). Đọc: tỉ lệ đổi BT/phụ giữa 2 nhánh so với tỉ lệ đổi giữa các lần cùng nhánh; ngưỡng: hiệu ứng > 2× nhiễu.
- Nếu ≤ nhiễu → xin owner bỏ same_day khỏi prompt (nền H0052: cross-region same-day không tín hiệu).

### T3 · Thiếu 1 ngày dữ liệu — đã đo sơ bộ, mở rộng
- Đã đo: bỏ ngày gần nhất → baseline BT đổi MN 10/30 (33 %) · MT 4/29 · MB 3/29; phụ 63/66/52 %.
- Còn: bỏ ngày cách 2–3; bỏ 2–3 ngày liền; so baseline vs 5 AI; mô phỏng P/L 60 ngày khi thiếu 16/12 (ví dụ 17/12 MN thiếu đã khác xiên3 25→87).

### T4 · 3 càng «ghép bạch thủ» — đăng ký trước, forward
- Đã đo in-sample (180 ô): hiện tại 12 · ghép webapp 7 · C 8 · «0»+BT 10 · BT+«0» 10 · BT+đầu BT 15 · nền 6,9 (3,85 %); khi BT trúng 86,8 % có ≥1 chữ số ghép đúng, chọn 1 chữ số ≈ 9,9 %.
- Còn: chốt 1 luật (vd hàng trăm = tần suất 180 ngày + đuôi = BT) → đăng ký trước → forward 60 ngày (hoặc SHADOW 2 tuần); ngưỡng đọc trước: hit > nền + cần n đủ lớn.

### T5 · Vá 3 lỗ cổng — test sandbox trước, chưa áp
- (a) MN 07:05 kiểm kết quả hôm qua đủ đài; (b) `update_results` exit 0 chỉ khi đủ đài; (c) cảnh báo khi `thong_ke` thấy ngày gần nhất < hôm qua.
- Test: bản sao DB — 7 tình huống: đủ · MN 2/3 · MT thiếu · MN 16/12 thiếu · thiếu cả ngày · thiếu lần 2 · đủ lại. Sau khi pass → trình owner duyệt → mới sửa live.

### T6 · Tồn đọng từ trước (H0053) — chưa làm
- Hiệu chuẩn strength (AUC 0,56; strength 5→36,3 %, 6→33,9 %, 7→44,4 % — quá tự tin) · lookahead `vn_now()` trong `get_model_bt_rates/win_rates` · cổng chất lượng retrain.

### T7 · Việc mới hôm nay — vì sao MT 17/12 trượt
- Phiếu 5 AI MT 16:37: claude 87-76 · gemini 87-76 · gpt-oss 87-76 · gpt-5-mini 49-76 · kimi 87-14 → đa số 87; `14` (kimi phụ) và `80` (xiên3) có về nhưng BT 87/76 không về.
- ⇒ không phải lỗi kỹ thuật; là kết quả xấu (đa số phiếu sai). Ghi nhận, n=1, không kết luận.

## 2. Thứ tự & thời lượng

| khi | việc | tốn API? |
|---|---|---|
| 19:42–20:10 | **E0** tổng kết ngày 1 (chấm 12 luồng, P/L) | không |
| 20:10–21:00 | **T5** test vá cổng (sandbox) · **T3** mở rộng · **T1** mở rộng | không |
| tối nay / sáng 18/12 | **T2** same_day lặp (nếu anh duyệt chi ~$1–2) | có |
| sau khi anh duyệt | **T4** đăng ký 3 càng ghép BT · **T6** | (T4: sau) |

## 3. Đăng ký trước & đầu ra

- Test có gọi API (T2, T4): ghi `DANG_KY_THU_NGHIEM.json` (mã TN · câu hỏi · n · ngưỡng · ngày đọc) trước khi chạy.
- Đầu ra: `docs/hermes/DU_DOAN_HERMES/bao_cao/<ten>_20261217.md` + JSON trong `/root/sandbox_hermes/runs/<exp>/`.
- Không test nào được sửa live; mọi đề xuất sửa live → trình owner → QD.
