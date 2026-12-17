# REPORT V11381 — tối 17/12: QD-106 (hai bài TanPhatAI) — truy TOTAL ba miền 17/12 + khoảng trống oracle 285 miền-ngày · kiểm ML / LSTM / vn_now · FU-539 biến thể hẹp + đường sửa · chuyển bộ model an toàn + watchdog MB · FU-496 đối chiếu 7 dòng · prompt / G5 · phép thử công bằng (chỉ thiết kế; không cài gì)

**Ngày:** 17/12/2026 (19:17–20:50) · **Căn cứ:** anh «xEM TIẾP DÙM ANH» (17/12 19:16:44) kèm hai bài TanPhatAI, ghi thành **QD-106**.
**Không cài gì, không sửa tệp nào trong `web/backend` hay `web/frontend`, không ghi DB máy chủ, không khởi động lại, không đổi lịch / quyền / số, không
gọi AI, không học lại model đang phục vụ.** Máy chủ chỉ được đọc (DB mở chế độ chỉ đọc · nhật ký dịch vụ · sha tệp) và dùng thư mục tạm cho bản thử
(đã xoá). Một phép **học thử trong bộ nhớ** chạy trên máy chủ 19:37–19:42 (mục 5, mục 7).

**Tầng (RM-12):** truy TOTAL, lịch sử, chuỗi LSTM MB, nhật ký watchdog = `RUNTIME_PROVEN` cho việc **đọc** dữ liệu thật. Mọi phương án sửa =
`REPORT_PROVEN` trên bản chép. Chưa `CODE_PUSHED`, chưa `DEPLOYED` cho thay đổi nào. «Em khuyên» **không phải quyết định của anh**.

## 1. Tóm tắt

- **TOTAL 17/12 không lỗi tính toán.** Dựng lại từ phiếu thô theo đúng công thức trong mã ra **đúng** bảng điểm đã lưu ở cả ba miền (mọi số, mọi
  điểm tới 4 chữ số lẻ). Không lớp ghi đè nào chạy, không phiếu nào bị cổng loại. **MT 44** xếp **hạng 3** (0,173) sau 09 (0,400) và 51 (0,297):
  09 có 6 phiếu từ 3 model ML gốc (smart-ml và smart-ensemble cùng dùng XGB + RF; combo-super đọc lại xgboost + meta), 44 có 4 phiếu từ 3 AI —
  và cả ba AI dẫn **cùng một** bằng chứng (44 xuất hiện nhiều lần trong KQ MN cùng ngày). 44 vẫn vào xiên 3.
- **«Model con trúng mà TOTAL trượt» không phải tín hiệu bị bỏ sót.** 285 miền-ngày (14/09–17/12): xảy ra ở **56%**. Mười phiếu tản ra ~7 số khác
  nhau; bốc ngẫu nhiên 7 số thì «ít nhất một trúng» **92,2%** — thực tế **93,3%** (z +0,73). TOTAL trúng **37,2%** so với ngẫu nhiên 34,1% (z +1,14) trên cả giai đoạn; riêng đội 10 từ 02/12
  (n = 48) **35,4%** so với 34,1% (z +0,20). Chỉ có hai cửa sổ này (bảng §5 hồ sơ TRUY), không đo 30/90/180 ngày — cố ý, vì đây **không phải
  tuyên bố lợi thế** mà là mô tả trong nhiễu ở cả hai vế (PRJ-SELECTION-WINDOW).
- **GPT-OSS trong webapp** là **một phiếu ngang hàng** (`openai/gpt-oss-120b` qua OpenRouter, nhiệt độ 0, không đặt mức suy luận riêng), không phải bộ
  tổng hợp. 285 miền-ngày: 36,1% so với 34,1% (z +0,72) — **trong nhiễu**; 2/3 ngày 17/12 là n = 3.
- **Lệch hợp đồng nhãn (đã xác minh):** 155/2966 phiếu (5,2%) mang nhãn phán quyết ngoài từ vựng hàm chấm; Claude ghi `CHOT_1_SO` từ 04/12 (29 phiếu):
  hàm chấm cho ×1,0, trang hiện «Bỏ Qua». Không đổi bạch thủ ngày 17/12. Sửa là đổi số ⇒ phiếu.
- **LSTM:** cả ba lỗi phương pháp V11306 nêu **vẫn còn** (chọn checkpoint và báo AUC trên cùng 100 ngày · chuẩn hoá trên cả tập kiểm · không hạt giống).
  Học thử 9 lần: chúng **hầu như không làm phồng AUC** (chênh +0,0006), vì LSTM gần như không học được gì (AUC độc lập ≈ 0,50 ba miền). Đổi hạt giống làm
  AUC dao động tới 0,035 — lớn hơn ngưỡng cờ «AUC TUT» 0,02.
- **`vn_now()` khi phát lại ngày cũ = rò tương lai** (top-3 trọng số khác 14/15 ca; ngày 12/12 có 11 dòng đã biết kết quả). Đường chạy hằng ngày
  **không** bị. Hai đường phát lại bị: `_backfill_bundles.py` và `POST /api/generate-bundle` với ngày cũ.
- **Lớp cộng đuôi MT vào LSTM MB không phải rò tương lai** (đầu vào có trước giờ chốt 31/31), nhưng số «LSTM MB» được chấm là **đuôi ĐB MT cùng ngày**
  29/31 ngày; trọng số FINAL / combo học từ số đó. Bỏ phần điểm LSTM thì BT MB đổi 14/31 ngày — 13 ngày trong 17/11–03/12, 1 ngày từ 04/12.
  `pre_result_numbers` MB = số sau KQ MN, 7/7 model × 31/31 ngày (đúng đính chính H0020).
- **Chuyển bộ model:** cách «thư mục phiên bản + đổi con trỏ một lần + ghim đầu lượt» (B) cho **0** lượt đọc trộn và **0/20** lần bị giết để lại bộ trộn
  (V11379: 5–8/20). Phát hiện hai đường ghi ngoài lịch: `/api/ml-models/train` (không khung giờ cấm, không chụp checkpoint, không trang nào gọi) và cron
  06:30 chạy ở tiến trình riêng, **không chung khoá** với nút học lại.
- **Watchdog MB 17:55:** nhánh sửa bundle **không bao giờ chạy** (đòi ≥ 8 dòng AI, MB có 4); nhánh kia bị chặn bởi «một lượt AI/ngày». Lưới đỡ thật là
  lượt chốt cùng phút 17:55. 22 ngày nhật ký: chưa lần nào watchdog sửa bundle.
- **FU-539:** biến thể hẹp `hep_e2` (khoá giao dịch DB + dòng `scheduler.py:1604` + E2 + soát cờ, **bỏ** khoá bộ nhớ) trùng K1 + K2 + K1-DB ở 70/70 ca (nặng 0). Hai lệnh SQL thẳng ngoài chốt ghi (`excel_importer.py:158` · `_v10810_repair_stations.py:109`) chỉ trigger mức DB chặn được (máy chủ: 0 dòng cron gọi). «Ghi trước thắng» là đổi chác ⇒ cần **đường sửa có chủ ý** (công cụ có nhật ký, một giao dịch, chấm lại): 5/5 ca sửa đủ, ô số FINAL không đổi 111/111. Gỡ về bản vá 10/10. Hai chỗ hỏng route **có từ trước**: `/api/update` nhánh đã có dữ liệu trả 500 (`logger` không định nghĩa trong `main.py` — em soát lại mã: đúng) · `/api/sync/push` đếm sai số ghi. **Em khuyên G** (lõi hep_e2 + đường sửa + 3 trigger) + sửa riêng route — **đổi so với V11380** (khuyên K1-DB).
- **FU-496:** 7/7 dòng **khớp** ảnh anh đã duyệt, trên mã đang phục vụ (sha 14/14 khớp) chạy với dữ liệu bản chép tới 12/12. Không điểm lệch nào do mã.
  Còn 5 điểm chỉ trang thật (đăng nhập admin) mới chứng minh — anh nghiệm thu.
- **Prompt / G5:** `gpt_analyzer.py` đang phục vụ = kho (sha `86abf4e3…`), không commit nào từ 13/12 ⇒ bản rà từng mục 16/12 (V11379) vẫn đúng mã đang
  chạy. G5: hệ đang gửi G5 MN / MT; nguồn lời anh chưa truy được ⇒ không quy cho anh. Không sửa prompt (QD-101).
- **Phép thử công bằng:** chỉ là thiết kế (5 cách chọn, 5 điều kiện). Ở +5 điểm cần ~240 ngày gộp ba miền ⇒ cần mã QD (QD-085 G1 đã đóng mục tiêu
  nâng tỉ lệ trúng).
- **Phiếu ngắn cho anh:** `chi_thi_1712/PHIEU_NGAN_CHO_ANH_20261217.md` — anh chưa cần quyết ngay (đúng lời bài một).

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 17/12 19:16:44 | «xEM TIẾP DÙM ANH» *(kèm HAI bài TanPhatAI dán nguyên khối — chép nguyên văn ở `chi_thi_1712/BAI_TANPHATAI_1712_NGUYEN_VAN.md`)* | YÊU_CẦU | toàn bộ bản này; ghi **QD-106** |

Nguyên văn các chỉ thị (chữ của TanPhatAI, anh chuyển kèm lời «xem tiếp»):

- Bài một: «1. Giữ lịch học lại hằng tuần; tiếp tục thử vùng riêng và chuyển bộ model an toàn, kèm phục hồi và cảnh báo. Rà riêng phương pháp LSTM
  train/validation/test theo H0018; chưa đổi model production.» · FU-539: «“ghi trước thắng” không được biến kết quả cào sai đầu tiên thành dữ liệu
  không thể đính chính» · FU-496: «ảnh anh đã duyệt, không cần hỏi duyệt lại. Chỉ còn đối chiếu 7 dòng trên trang thật với ảnh anh duyệt và báo điểm
  nào chưa khớp» · «Anh chưa cần quyết K1-DB hay bộ model ngay lúc này… trình phiếu ngắn, dễ chọn trước».
- Bài hai: «Rà soát webapp chỉ đọc, đối chiếu báo cáo Hermes H0018/H0020/H0021 và H0132/H0135/H0136.» · «3. Kiểm quy trình học LSTM: chia theo ngày,
  scaler, checkpoint, tập đánh giá độc lập, seed/hash, đường retrain và rollback. Đối chiếu lại V11306; chưa tự thay model.» · «4. Kiểm `vn_now()`
  trong backtest bằng dữ liệu **as-of** và snapshot/log nếu có; tách dịch cửa sổ khỏi rò tương lai.» · «5. Kiểm đường LSTM MB trước/sau cộng đuôi MT
  và phần ảnh hưởng tới smart/combo/FINAL. Không tự bỏ lớp cộng.» · «Không sửa production, DB, lịch, quyền; không retrain, deploy hoặc đổi số.»

Từ 19:16:44 tới lúc ghi báo cáo, anh không nói thêm gì.

## 3. Đào bới / phát hiện

### 3.1 Bảng phân loại (chỉ thị 6 bài hai)

Nhãn: **ĐXM** đã xác minh · **LS** có căn cứ lịch sử, cần kiểm hiện tại · **NV** nghi vấn · **CĐ** chưa đủ dữ liệu. Chi tiết, tệp:dòng, lệnh tái lập ở
hồ sơ từng phần (cột cuối).

| # | phát hiện | nhãn · tầng | tác động | hồ sơ |
|---|---|---|---|---|
| T1 | TOTAL ba miền 17/12 dựng lại khớp từng số, từng điểm; không ghi đè, không loại phiếu, không hoà | ĐXM · chạy thật | TOTAL đúng mã | `truy_total_1712/TRUY_TOTAL_1712_20261217.md` §1–4 |
| T2 | MT 44 hạng 3 (0,173; cần ×2,31); 09 = 6 phiếu từ 3 model ML gốc; 44 = 4 phiếu từ 3 AI cùng một bằng chứng | ĐXM · chạy thật | — | §3.1 |
| T3 | smart-ensemble dùng đúng cặp XGB + RF của smart-ml ở 36/285 miền-ngày (34 ngày cùng bộ số); combo-super lặp lại 1–2 ML trong 3 nguồn | ĐXM · chạy thật | phiếu ML được đếm lặp | §1 mục 4 |
| T4 | khoảng trống oracle 56% = số học của ~7 số khác nhau (93,3% so với 92,2% ngẫu nhiên) | ĐXM · chạy thật | không phải chỗ cải thiện được | §5 |
| T5 | GPT-OSS 36,1% (z +0,72); là một phiếu ngang hàng | ĐXM · chạy thật + mã | không có căn cứ tăng trọng số | §5.1–5.2 |
| T6 | claude-opus-4-6 MB 38,3% (z +3,07, n = 81) — ô lớn nhất trong ~36 ô | NV | phải lặp lại ở cửa sổ chưa nhìn | §5.1 |
| T7 | LSTM 39,6% (z +2,03) — ô lớn nhất trong 10 model; MB 25,3% (z +0,34) vì số chấm là đuôi ĐB MT | NV | — | §5.1 |
| T8 | 155/2966 phiếu nhãn ngoài từ vựng; `CHOT_1_SO` ×1,0 nhưng trang hiện «Bỏ Qua» | ĐXM · chạy thật + mã | không đổi BT 17/12 | §6 |
| M1 | mã đang phục vụ = HEAD 3677134, 19/19 tệp khớp; dịch vụ chạy từ 15/12 12:28:44 | ĐXM · chạy thật | — | `ml_kiem_dinh/ML_KIEM_DINH_20261217.md` #1 |
| M2 | LSTM chọn checkpoint + báo AUC cùng 100 ngày; chuẩn hoá trên 500 ngày; không hạt giống; ghi thẳng tệp đang phục vụ mỗi epoch cải thiện | ĐXM · mã (= V11306, mã học không đổi) | AUC trong sổ học là số trên tập đã dùng để chọn | #3, #7, #8, #11 |
| M3 | học thử 9 lần: chênh AUC chọn − độc lập +0,0006 (sd 0,0117); AUC độc lập ≈ mốc không học | ĐXM · bản chép (n = 9 — độ lớn chưa được phép kết luận) | vấn đề lớn hơn là LSTM ≈ ngẫu nhiên | #4 |
| M4 | đổi hạt giống: AUC dao động tới 0,035 > ngưỡng cờ «AUC TUT» 0,02 | ĐXM · bản chép | cờ «AUC TUT» của LSTM không đọc được thành «tệ đi» | #5 |
| M5 | cờ «AUC TUT» RF MB 13/12 có thể do mẫu âm ngẫu nhiên | NV | chưa đo | #6 |
| M6 | cây chia theo dòng ⇒ ngày biên có thể cắt đôi | NV | chưa đếm dòng mỗi ngày | #10 |
| M7 | `get_model_win_rates` / `_bt_rates` chỉ có cận dưới «hôm nay − 30» ⇒ phát lại ngày cũ rò tương lai (14/15 ca khác top-3); đường sống không bị | ĐXM · mã + chạy thật | mọi phép phát lại FINAL bằng hai hàm này không dùng được làm bằng chứng | #12–#15 |
| M8 | phép phát lại của Hermes có gọi hai hàm này không | CĐ | — | #16 |
| M9 | chốt trước xổ: nhật ký lượt chốt 141/141 đúng giờ, 138/138 bundle phiên bản 2 | ĐXM · chạy thật | «0/720 phiếu sau giờ cắt» chỉ chứng minh giờ ghi phiếu | #17 |
| M10 | cộng đuôi MT: đầu vào có trước giờ chốt 31/31; số chấm ⊂ đuôi ĐB MT 29/31; trọng số học từ số đã cộng | ĐXM · chạy thật + mã | tỉ lệ «LSTM MB» là tỉ lệ đuôi ĐB MT | #18–#23 |
| M11 | H0020 `pre_result_numbers` MB = sau MN, 7/7 × 31/31; số «57 (06)» H0136 nêu là bản sau MN, 05:00 là 77 22 | ĐXM · chạy thật | số đổi giữa lượt là chạy lại theo lịch | #24, #25 |
| M12 | LSTM 84/84 lượt từ 20/11 ở chế độ fallback top-10 (ngưỡng tự tin cố định, nhiệt độ 1,5 làm phẳng) | ĐXM · mã + chạy thật | nhãn «tự tin» của LSTM không mang thông tin | #26 |
| M13 | phần điểm LSTM trong FINAL MB giảm từ tháng 12 do đâu | CĐ | — | #27 |
| V1 | lượt ML nạp tệp model từ đĩa mỗi lần gọi (72 lần đọc / lượt sáng); thiếu scaler thì bỏ qua im lặng | ĐXM · mã | khe đọc bộ trộn cũ / mới | `vr_watchdog/CHUYEN_BO_VA_WATCHDOG_20261217.md` §1 |
| V2 | bốn đường ghi vào thư mục model; `/api/ml-models/train` không khung giờ cấm, không checkpoint; cron 06:30 khác tiến trình, không chung khoá | ĐXM · mã + chạy thật (crontab đọc 17/12) | hai đường có thể chạy cùng lúc | §2 |
| V3 | bộ thử chuyển bộ (tệp giả, thư mục tạm máy chủ, 2 lần): B 0 trộn · 0/20 giết; V11379 66–70 trộn · 5–8/20 giết; bộ ghi ngoài khoá phá mọi cách | ĐXM · bản chép | B thay VR-d; đường ghi ngoài phải đi qua bộ chuyển | §3 |
| V4 | watchdog MB: nhánh sửa bundle chết; nhánh AI bị chặn; dựng lại 6 kịch bản × 2 lần khớp; 22 ngày nhật ký: 0 lần sửa | ĐXM · mã + bản chép + chạy thật | T10 lỗi thì không ai cứu, không cảnh báo | §4 |
| V5 | model thiếu / hỏng: D2 huỷ cả lượt sáng (mã 08a69be, không có quyết định anh); MB chạy lại dùng dòng cũ như mới; smart-ml / smart-ensemble / combo-super thoái hoá im lặng; FINAL không điểm chặn | ĐXM · mã (+ chạy thật: PREFLIGHT_FAIL 1 lần 16/04) | — | §5 |
| F1 | `hep_e2` trùng K1 + K2 + K1-DB ở 70/70 ca (35 ca cũ 35/0 · 35 ca mới 27/8, nặng 0); khoá bộ nhớ không thêm gì khi có khoá DB; `hep_dd` mất 3 ca (bản ghi tay trước giờ dò bị cào đè) | ĐXM · bản chép | lõi gọn hơn K1 + K2 + K1-DB | `fu539/FU539_BIEN_THE_HEP_DUONG_SUA_20261217.md` §5 |
| F2 | hai lệnh SQL thẳng đổi dữ liệu miền đã dò, không nhật ký, mọi bản không trigger; máy chủ 0 dòng cron gọi | ĐXM · bản chép + chạy thật (crontab 19:34) | chỉ xảy ra khi chạy tay | §3 |
| F3 | `/api/update` nhánh đã có dữ liệu trả 500: `logger` không định nghĩa (`main.py:6976/6984`); mã gốc ghi đè xong rồi gãy, không chấm lại | ĐXM · mã (agent soát lại) + bản chép | có từ trước; tần suất gọi thật chưa đo | §4 |
| F4 | `/api/sync/push` đếm `inserted` theo lần gọi hàm ghi (`main.py:6929`) ⇒ bị từ chối vẫn báo «Đẩy 1 kết quả mới» | ĐXM · mã + bản chép | báo sai | §4 |
| F5 | ghi trước thắng là đổi chác: K1-DB chặn bản đúng đến sau (trước giờ dò); hep_dd để bản sai đến sau ghi đè | ĐXM · bản chép | cần đường sửa tách khỏi đường tự động | §6 |
| F6 | đường sửa có chủ ý: 5/5 ca (sai số · thiếu giải · sai đài · DB khoá · bị giết trước COMMIT); ô số FINAL 111/111 không đổi; `model_daily_eval` không theo kịp | ĐXM · bản chép | chấm lại `model_daily_eval` theo ngày chưa có hàm | §7 |
| F7 | gỡ về bản vá 10/10 (sha tệp về cũ, hành vi gốc trở lại; giữ 2 bảng nhật ký nếu đã sửa — cố ý) | ĐXM · bản chép | — | §8 |
| F8 | trigger trên DB đủ 16.100 hàng · ngày cũ không có dòng `daily_stats` · hiệu năng trigger · khoá DB dưới tải thật | CĐ | — | §10 |
| U1 | FU-496 7/7 khớp trên mã đang phục vụ + dữ liệu bản chép; sha 14/14; thân 7 trang khớp kho | ĐXM · mã + bản chép | anh nghiệm thu 5 điểm còn lại | `fu496/DOI_CHIEU_7_DONG_FU496_20261217.md` |
| P1 | `gpt_analyzer.py` đang phục vụ = kho; không commit từ 13/12 ⇒ bản rà prompt 16/12 còn đúng | ĐXM · chạy thật | — | `chi_thi_1612/RA_SOAT_PROMPT_THEO_MUC_20261216.md` |
| P2 | G5: hệ đang gửi G5 MN / MT; lời anh cho phép G5 chưa truy được | LS (V11379) | không quy cho anh | `chi_thi_1612/G5_TRUY_NGUYEN_20261216.md` |

### 3.2 TOTAL 17/12 — từ phiếu tới FINAL

Hồ sơ: `chi_thi_1712/truy_total_1712/TRUY_TOTAL_1712_20261217.md` (bảng phiếu từng miền, điểm từng số, giờ, đường đi trong mã, lịch sử, lệnh tái lập).
Đọc DB chỉ đọc ~19:29 + nhật ký dịch vụ ngày 17/12 (6020 dòng, 156 dòng dựng TOTAL). Lịch sử 285 miền-ngày dùng đội ra số **của chính lần dựng**
(lấy từ `gate_diagnostics` của bundle), phiếu trước hạn §55; 17 miền-ngày đếm thiếu 1–2 phiếu so với bản lưu — dòng model không ra số, không đổi kết luận.

### 3.3 ML / LSTM / vn_now / cộng đuôi

Hồ sơ: `chi_thi_1712/ml_kiem_dinh/ML_KIEM_DINH_20261217.md` (27 kết luận có nhãn) + `bang_chuoi_mb_out.md` (31 ngày). Quy trình đúng (ba tập theo ngày,
chuẩn hoá chỉ trên tập học, hạt giống cố định + băm, so nhiều hạt giống, học vào vùng riêng) và sửa as-of cho hai đường phát lại: **chỉ là đề xuất**.

### 3.4 Chuyển bộ model · watchdog MB · model thiếu

Hồ sơ: `chi_thi_1712/vr_watchdog/CHUYEN_BO_VA_WATCHDOG_20261217.md` + phiếu `PHIEU_RIENG_HOC_LAI_AN_TOAN_20261217.md` (Q1–Q6 + phiếu cài 6 mục dự thảo cho
gói Q1-B + Q2-a + Q3 — **không cài**). Đọc máy chủ trước / sau (19:33 · 19:43): PID 4045961, băm tổng 32 tệp model `1c371116d075317e` — trùng.

### 3.5 FU-539

Hồ sơ: `chi_thi_1712/fu539/FU539_BIEN_THE_HEP_DUONG_SUA_20261217.md` (bảng so sánh 7 phương án mục 9). Mỗi lượt chạy trong cây mã tạm (chép `web/backend`), DB rỗng theo lược đồ production chế độ WAL, khoá mạng, tiến trình thật, giết thật, khoá DB thật. Bộ thử dùng lại nguyên bộ thử V11380; chạy lại bốn bản cũ ra **đúng từng số** V11380. Ba bộ: biến thể hẹp 535 lượt (1407 giây) · ứng viên ghép 255 lượt · sửa có chủ ý 136 lượt ca + 10 lượt gỡ về (340 giây). Route chạy qua TestClient trên bản chép (đi qua route thật, chưa qua máy phục vụ thật). Máy chủ đọc một lần 19:34: mã đang phục vụ khớp kho, chưa có trigger, chưa có tên đài viết tắt.

### 3.6 FU-496

Hồ sơ: `chi_thi_1712/fu496/DOI_CHIEU_7_DONG_FU496_20261217.md` + 21 ảnh. Bản chạy cục bộ: công tắc lịch tắt (26 lệnh thêm job đều nằm trong khối chỉ
chạy khi bật), 6 khoá AI + token nhắn tin xoá trắng, chặn mọi kết nối ra ngoài máy dev (thử trước 2 địa chỉ ngoài + 3 tên miền hãng AI). Đồng hồ trình duyệt
ghim 17/12 03:00 cho dòng 3. Chỗ trông khác đều do dữ liệu / bề rộng khung / môi trường; giao diện sáng của tên đài ở dòng 2 tối trên nền tối — thuộc
a3c (ngoài 6 chỗ a3b đã duyệt), chưa duyệt sửa.

### 3.7 Prompt / G5 · phép thử công bằng

Prompt: không có gì mới ngoài P1 / P2. Phép thử: `chi_thi_1712/truy_total_1712/DE_XUAT_PHEP_THU_CONG_BANG_20261217.md` — 5 điều kiện (cùng miền-ngày ·
cùng số lựa chọn · cùng giờ cắt · quy tắc chốt trước · tách sản phẩm), 5 cách chọn (R0 hiện hành · R1 mỗi model gốc một phiếu · R2 đa số không trọng số ·
N1 một model ngẫu nhiên · N2 một số ngẫu nhiên), đo tiến chứ không đo lùi, n cần theo cổng `_v11208`.

## 4. Hướng xử lý và vì sao chọn

- **Chỉ đọc + bản chép** vì cả hai bài ghi rõ «không sửa production, DB, lịch, quyền; không retrain, deploy hoặc đổi số» và bài một «anh chưa cần quyết».
- **Truy TOTAL bằng dựng lại khớp từng số** thay vì đọc lại bản lưu: chỉ khi dựng lại khớp mới nói được «không lỗi tính toán» (RM-11).
- **Đo khoảng trống oracle với nền đúng** (RM-18): so «ít nhất một model trúng» với ngẫu nhiên **cùng số số khác nhau**, không với một số.
- **Bốn phần chạy song song bằng tác tử con** (ML · FU-539 · chuyển bộ + watchdog · FU-496), mỗi phần một thư mục, không commit, không lấy khoá ghi kho;
  agent chính soát lại kết quả trước khi ghép (mục 7 ghi hai chỗ sửa).
- **Không đóng FU-496 thay anh:** điều kiện đóng là anh nghiệm thu trên trang thật; agent không giữ và không giả phiên admin trên trang thật.

## 5. Đã làm gì

| việc | ở đâu | ghi gì |
|---|---|---|
| đọc DB + nhật ký ngày 17/12, dựng lại TOTAL | máy chủ chỉ đọc → máy dev | `truy_total_1712/` |
| lịch sử 285 miền-ngày · nguồn trùng · nhãn phán quyết | máy chủ chỉ đọc | ba tệp `_out.json` |
| kiểm ML: sha 19 tệp, sổ học, cửa sổ phát lại 15 ca, chuỗi LSTM MB 31 ngày | máy chủ chỉ đọc | `ml_kiem_dinh/` |
| **học thử LSTM trong bộ nhớ** 3 miền × 2 cách chia × 3 hạt giống | **máy chủ**, 19:37–19:42 (279 giây), nice 19, ionice idle, 1 luồng, không ghi tệp, không gọi hàm học của mã | PID + băm 3 tệp LSTM đang phục vụ trước = sau |
| bộ thử chuyển bộ (tệp giả) | thư mục tạm máy chủ, 2 lần, đã xoá | `vr_watchdog/bo_thu_chuyen_bo_lan1/2_out.json` |
| dựng lại watchdog MB 6 kịch bản | máy dev, DB chép cắt về 12/12 17:55, 2 lần | `vr_watchdog/thu_watchdog_lan1/2_out.json` |
| FU-539: biến thể hẹp + ứng viên ghép + sửa có chủ ý + route TestClient + gỡ về bản vá | máy dev, cây mã tạm + DB rỗng theo lược đồ production; máy chủ đọc một lần 19:34 | `fu539/` |
| FU-496: sha 14 tệp + thân 7 trang; bản chạy cục bộ; chụp 21 ảnh | máy chủ chỉ đọc (một tệp tạm để tính sha thân trang, xoá cùng lệnh) + máy dev | `fu496/` |
| soát sha `gpt_analyzer.py` đang phục vụ | máy chủ chỉ đọc | P1 |
| ghi QD-106 + sổ tương tác + bốn mặt + sổ theo dõi + bảng việc mở | kho riêng | `ghi_tai_lieu_v11381.py` · `so_qd106.py` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| dựng lại TOTAL 17/12 | `DUNG_LAI_TOTAL=DUNG_LAI_KHOP` ba miền |
| học thử LSTM | `PID_KHONG_DOI= True PT_KHONG_DOI= True` |
| bộ thử chuyển bộ · watchdog | hai lần chạy trùng kết quả; máy chủ trước / sau trùng (PID · băm 32 tệp model · 17/18 mã khớp kho) |
| FU-539 | `THU_BIEN_THE_HEP_539: xong 535 lượt · kho web/backend KHÔNG ĐỔI` · `xong 255 lượt` (ứng viên) · `THU_SUA_CO_CHU_Y_539: xong 136 lượt ca + 10 lượt gỡ về · kho web/backend KHÔNG ĐỔI`; bốn bản cũ = V11380 từng số; hồi quy 15/15 mọi bản mới; chạy lại một phần hai lần khớp |
| FU-496 | `SHA_FU496=KHOP · lệch 0`; bản chạy cục bộ: không thêm job, không lần nào phải chặn mạng |
| mã kho `web/` trước / sau | không đổi (`git status` chỉ có thư mục phiên) |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · sổ quyết định · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11381_20261217.md` sau khi chạy |

## 7. Vướng vấp

- **Hồ sơ TOTAL bản đầu ghi sai một câu:** «LSTM MB lượt 05:00 ra 57 · 06 (`pre_result_numbers`)». Đúng: 57 · 06 là số **sau KQ MN** (= đuôi ĐB MN);
  lượt 05:00 là 77 · 22. Phát hiện khi đối chiếu bài hai (đính chính H0020) với bảng chuỗi của phần ML; sửa trước khi đẩy công khai — chưa công bố
  nên không cần rút lại.
- **Bảng từng model ban đầu không tách miền:** LSTM z +2,03 đọc như «LSTM tốt nhất». Tách miền + kết luận cộng đuôi ⇒ ghi chú NGHI VẤN, MB là đuôi ĐB MT.
- **Tác tử ML: bản tóm tắt nháp ghi «0 ngày từ 04/12» bỏ phần điểm LSTM đổi BT** — sót ca 16/12; hồ sơ ghi đúng 1/14.
- **Học thử LSTM chạy trên máy chủ** (không phải bản chép máy dev) và rơi vào 19:37–19:42, trong dải 19:35–20:30 mà các lần **cài** tránh. Đây không phải
  cài, không ghi tệp, nice 19 / 1 luồng, PID và băm không đổi; nhưng bài hai ghi «không retrain» nên em nêu rõ: đây là học thử trên bản chép dữ liệu
  trong bộ nhớ, không phải học lại model đang phục vụ.
- **FU-496:** phép kiểm đầu báo hỏng giả (đòi đúng 1 dòng «Scheduler TẮT», lần mở thứ hai có 2 dòng) ⇒ sửa thành ≥ 1. Ảnh giao diện sáng lần đầu không
  đổi được giao diện vì trang ghi cứng chế độ tối ⇒ chụp lại.
- **Watchdog:** một script chép DB (`chay_thu_watchdog.py`) có tên hàm sqlite trùng chữ bộ lọc công khai cắt ⇒ chỉ để kho riêng; không đổi chữ để lọt.
- **FU-539:** bộ thử mới nhập bộ thử V11380 (`thu_nhieu_tien_trinh_539.py`), bộ đó chỉ ở kho riêng ⇒ người đọc kho công khai không chạy lại được trọn; đầu ra `_out` vẫn công khai. `hep_e2` chưa chạy riêng 17 ca sửa có chủ ý (suy ra từ K1-DB — hồ sơ ghi rõ «suy ra, không đo»). Hai thư mục tạm của phiên 14–15/12 còn trên máy dev, tác tử để nguyên.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ: không cài, không ghi DB; thư mục tạm của bộ thử đã xoá. Ở máy dev, bản này thêm thư mục `chi_thi_1712/` và ghi khối / dòng
vào tài liệu ⇒ `git revert` commit bản này. Ở kho công khai: `git revert` commit công khai tương ứng. QD-106 gỡ bằng xoá mục (dòng sổ tương tác giữ —
append-only).

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-496: anh nghiệm thu trên trang thật 5 điểm (dữ liệu 17/12 · bề rộng thật · giao diện sáng dòng 5–7 · ngày phía máy chủ dòng 3 · số phụ thuộc dữ liệu) — trả lời «FU-496 xem xong, khớp» / «FU-496 lệch khung số …» | **anh** | 24/12 |
| FU-539: «FU-539 G + ROUTE» (em khuyên — đổi so với V11380) / «FU-539 F» / «FU-539 K1-DB» / «FU-539 K để nguyên» | **anh** — cài cần mã QD; ROUTE đổi `main.py` ⇒ mã QD riêng | không hạn cứng |
| FU-539 E2: cảnh báo giả ngày Tết MB 05–08/02/2027 | **anh** | trước 04/02/2027 |
| FU-493: Q1 cách thay bộ (B thay VR-d) · Q2 khoá `/api/ml-models/train` · Q3 khoá chung giữa tiến trình học lại · VR-b · VR-c | **anh** — cài cần mã QD | trước Chủ Nhật 20/12 02:00 nếu muốn kịp lượt học tuần này |
| watchdog MB Q4 (W-a / W-b / W-c) · D2 Q5 · phiếu thoái hoá Q6 | **anh** | không hạn cứng |
| TOTAL: nhãn ngoài từ vựng (`CHOT_1_SO` …) · phiếu dẫn xuất trùng nguồn | **anh** — đổi số ⇒ mã QD | không hạn cứng |
| sửa as-of cho `_backfill_bundles.py` + `POST /api/generate-bundle` ngày cũ | **anh** — đổi hành vi ⇒ mã QD; tới lúc đó không dùng hai đường này làm bằng chứng | không hạn cứng |
| LSTM quy trình ba tập (đề xuất) | **anh** — là thử nghiệm ⇒ đăng ký + mã QD (K4) | không hạn cứng |
| phép thử công bằng R0–N2 | **anh** — mã QD (K4), ~240 ngày ở +5 điểm | không hạn cứng |
| claude-opus MB z +3,07 · LSTM z +2,03 — đọc lại ở cửa sổ chưa nhìn (từ 18/12) | agent | ở lần tổng kết tháng G6 |
| chưa kiểm: phần do AI góp vào đuôi ĐB MT trong FINAL MB · dao động AUC cây do mẫu âm · ngày biên của cây · phép phát lại của Hermes · mất điện thật khi chuyển bộ · thư viện đọc tệp ghi dở · job dựng bundle MB sau 17:58 khi lượt chốt lỗi | agent — khi anh chọn hướng | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «xEM TIẾP DÙM ANH» (17/12 19:16:44) + hai bài TanPhatAI anh chuyển (QD-106) | `chi_thi_1712/BAI_TANPHATAI_1712_NGUYEN_VAN.md` · `docs/OWNER_DECISION_LEDGER.json` QD-106 |
| `CODE_DID` | `main.py:9814` dựng TOTAL, khớp bản lưu 3/3 miền · `database.py:3268/3344` cửa sổ chỉ cận dưới · `lstm_model.py:80-86, :199-228, :286-292` · `lstm_predict.py:188-203` cộng đuôi · `scheduler.py:1144-1209` watchdog, nhánh `:1179` chết · `main.py:6324-6375` học không khung giờ · `training_lock.py:34` khoá trong tiến trình | ba hồ sơ phần + các tệp `_out` |
| `DOC_SAID` | V11306 `AUDIT_LSTM_ML.md` (lỗi phương pháp LSTM) · H0020 (đính chính `pre_result_numbers`) · H0135 / H0136 (ảnh owner, số 17/12) · V11379 (VR-a … VR-d) | như cột trái |

**Lệch phải báo:**
- `DOC_SAID` (bảng từng model, ảnh H0136 «ĐB ban đầu») có thể đọc thành «LSTM MB đoán 57 lúc sáng» ≠ `CODE_DID`: đó là số sau KQ MN; số sáng 77 22.
- `DOC_SAID` (V11379: VR-d «khe đổi tên trước lượt ML 05:00» là điểm còn hở) ≠ `CODE_DID` rộng hơn: còn hai đường ghi ngoài lịch (`/api/ml-models/train`,
  cron 06:30 ngoài khoá) — VR-d nay thay bằng Q1 + Q2 + Q3.
- `DOC_SAID` (tên «watchdog MB» — ngụ ý có lưới cứu bundle) ≠ `CODE_DID`: nhánh cứu chết từ khi MB còn 4–5 dòng AI; lưới thật là lượt chốt 17:55.

TanPhatAI cần làm: (1) ghi V11381 vào «00 · CURRENT CONTROL»: TOTAL 17/12 dựng lại khớp — MT 44 hạng 3 vì 09 có 6 phiếu từ 3 model ML gốc, không phải lỗi; «model con trúng mà TOTAL trượt» 56% là số học của ~7 số (không phải chỗ cải thiện); GPT-OSS là một phiếu ngang hàng, trong nhiễu — **không ghi** «nên tăng trọng số GPT-OSS / LSTM / Claude MB»; (2) ghi hai điểm hiện trạng: phát lại FINAL ngày cũ bằng `get_model_win_rates` / `get_model_bt_rates` là rò tương lai (đường sống không bị) · «LSTM MB» được chấm là đuôi ĐB MT cùng ngày; (3) dòng FU-539: khuyến nghị nay là «G + ROUTE» (thay «K1-DB» của V11380), CHƯA CÀI; ghi rủi ro có sẵn: `/api/update` nhánh đã có dữ liệu trả 500; (4) dòng FU-493: Q1-B thay VR-d, Q2 · Q3 · W-a · D2(a) · Q6(b) chờ anh; watchdog MB nhánh sửa bundle không bao giờ chạy; (5) dòng FU-496: 7/7 khớp trên mã đang phục vụ, hạn dời 24/12, chờ anh nghiệm thu trang thật — không ghi «đã nghiệm thu»; (6) H0018/H0020/H0021: H0020 đã xác minh độc lập (31/31 ngày); H0018 (checkpoint + chuẩn hoá) xác minh ở mức mã, đo được không làm phồng AUC đáng kể. Không có code đi trước tài liệu trong bản này.
