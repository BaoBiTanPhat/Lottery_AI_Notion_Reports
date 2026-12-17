# H0131-HERMES — BÁO CÁO + KẾ HOẠCH TỔNG HỢP (1 TỆP)

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0131-HERMES

---

# BÁO CÁO + KẾ HOẠCH TỔNG HỢP — HERMES · NGÀY 17/12/2026

> Lập lúc **17:45, 17/12/2026** (trước 19:42 chấm; MB chưa có kết quả xổ).
> Nguồn: `NHAT_KY_HERMES.md` H0074→H0130 · `hermes_platform.sqlite` · `HERMES_PLATFORM/bao_cao/*` ·
> `DU_DOAN_HERMES/bao_cao/*`. Gộp: `BAO_CAO_TONG_HOP_NGAY_20261217.md` + `KE_HOACH_TEST_SANDBOX_SAU_LIVE_20261217.md`
> + cập nhật MT/MB 17:12→17:45.
> Trạng thái: live **ngày 1/14** (17–31/12) · **chưa áp dụng** bản vá nào.

---

## PHẦN A — BÁO CÁO NGÀY

### A1. Tóm tắt 10 dòng

- Sáng: không có tin dự đoán ra Telegram (poll từ 13:00, 7 cron `deliver=local`) → **mở poll 05:00**; 08:40 MN chốt (BT 66) — rồi pipeline cũ **dừng hẳn**.
- 10:09 Hermes Platform (5 AI + baseline + gpt-oss tổng hợp) gửi 3 miền 17/12; **16/12 nạp lúc 10:11:08** → dự đoán MN 17/12 dùng dữ liệu đến 15/12 (thiếu 1 ngày, không cảnh báo).
- Từ 10:15: tách khỏi webapp, dựng `HERMES_PLATFORM` (kho riêng, 5 AI, tổng hợp, chấm, cron riêng); 13 cron cũ pause; service `lottery` bản sao disabled.
- Đo: 60 ngày 5 AI **+52,15M (6,3%) < baseline +57,2M (6,9%)**; 5 cửa sổ 896 ô `maj3_base` +283,9M (6,8%) hơn baseline 5/5 nhưng z≈1,21 (chưa đạt); webapp thật 720 ô **≈ ngẫu nhiên** (−2,06%, z≈0,00).
- 17/12 là **ngày 1/14** đợt đo sống: 12 luồng chấm; rà soát 24/12 20:10; tổng kết 31/12 20:10.
- **MN 17/12 (57-12): BT 57 ✅ 3 nháy · Lô2 ✅ · Xiên2 ✅ · Xiên3 ❌ · 3c 039 ❌ → +18,35M** (cược 6,0M → thắng 24,35M).
- **MT 17/12 (87-76): trượt cả 2 → 5 sản phẩm ❌ → −6,0M**; webapp MN 66 nổ MT 2 đài (lẻ); webapp MT trượt (owner).
- **MB 17/12 (17:36): 04-19** · X2 04-92 · X3 04-49-92 · 3c 262 — **chưa có kết quả** (chấm 19:42).
- Sandbox cuối ngày: 3 càng ghép BT ~9,9%/con (86,8% nếu mua cả 10); thiếu 1 ngày → baseline BT đổi 33% (MN); same_day ≤ nhiễu; MN webapp→MT không hơn (p 0,92).
- **3 lỗ cổng chưa vá** · chốt hướng: chờ hết live → kiểm lại → tổng kết → thực nghiệm lại → xin duyệt.

### A2. Dòng thời gian (VN)

| giờ | việc |
|---|---|
| 08:30–08:50 | H0078: hệ khoẻ; vì sao không có tin (poll 13–17h + 7 cron `deliver=local`); chạy poll tay → MN 08:40 BT 66-30; đổi poll `*/2 5-17`; chặn gọi lại model lỗi parse |
| 08:50–09:45 | H0074–H0082: điều tra gửi lại; khôi phục 3 càng (tham khảo); xiên 2 tỷ lệ thật (MB 17 · MN/MT 34) → 60 ngày +0,60M/19,8M → **owner bỏ xiên 2, chỉ chơi Song thủ 2 số**; hoàn tác: output đủ 5 sản phẩm, tiền chỉ tính Song thủ |
| 09:50–10:15 | H0083–H0087: một nguồn sự thật; làm rõ chỉ đọc bản sao cục bộ; **dựng HERMES_PLATFORM**; **gửi 3 miền 17/12 lúc 10:09–10:10**; **10:11:08 mới nạp 16/12** |
| 10:15–10:45 | H0088–H0093: kiểm 16/12 (−7,9M); **backtest 60 ngày 5 AI không đạt**; nhận vi phạm quy tắc đổi số |
| 10:45–12:15 | H0094–H0098: 17 quy tắc + 5 cửa sổ 896 ô (`maj3_base` +283,9M); đọc báo cáo Claude: 3 đính chính (RL-129/130/131), webapp thật ≈ ngẫu nhiên |
| 12:35–15:00 | H0101–H0118: **thứ tự miền** (MN 07:05 · MT 16:36 · MB 17:36) + `same_day` + preflight; dừng service bản sao; đăng ký live bổ sung; backup; GitHub |
| 15:05–16:05 | H0120–H0123: **12 luồng chấm**; bỏ khoá 60 ngày, khoá từng kỳ; **kế hoạch đo sống 2 tuần** (mốc 24/12, 31/12) |
| 16:20–17:25 | H0124–H0127: sandbox 3 càng · cổng đủ kết quả (2 lỗ) · «không nạp MN» · same_day · **số «đủ ngày» MN: 57-12, X3 57-12-87** |
| 17:30–17:45 | H0129–H0130: **MT 17/12 trượt −6,0M**; webapp MN 66 → MT +13,45M (lẻ); **MN→MT lịch sử không hơn (p 0,92)**; **MB 17:36 chốt 04-19, 0 lỗi, 13 bundle**; sáng vs sau nạp: chỉ xiên đổi |

### A3. Quyết định của anh hôm nay

- **Bỏ xiên 2** — chỉ chơi **Song thủ 2 số (lô + đề)**.
- **Output giữ đủ 5 sản phẩm**; tiền tách riêng, chỉ âm dương tiền của Song thủ.
- Chuyển sang **nền tảng Hermes riêng**, webapp thật là đối chứng.
- **Mọi thay đổi đổi số làm sandbox trước**; «đợi hết live hôm nay → kiểm lại toàn bộ → tổng kết → thực nghiệm lại → mới áp dụng».
- Khung **đo sống 2 tuần**, 12 luồng, sàng lọc cuối tuần.

### A4. Thay đổi mã / hạ tầng trong ngày

- **HERMES_PLATFORM** dựng mới: `hermes_platform_store.py`, `hermes_import_results.py`, `hermes_platform_guard.py`, `hermes_platform_models.py`, `hermes_platform_update_results.py`, `hermes_platform_cham.py`, wrappers `hermes_platform_mn/mt/mb.sh`, `_morning.sh`, `_evening.sh`.
- **Cron**: `91367e80688d` MN 07:05 · `793683fc6237` MT 16:36 · `57a1020945fc` MB 17:36 · `bd21bc4c28bf` chấm 19:42 · `ca5f6203ff52` 24/12 20:10 · `ce5ab03850bc` 31/12 20:10; pause cron ALL cũ `f18120380aff`; 13 cron cũ pause; service `lottery` bản sao inactive/disabled.
- **Prompt**: thêm `same_day` (MT←MN, MB←MN+MT); preflight `_du_ket_qua_mien_truoc`; 12 luồng từ cùng phiếu.
- **Đăng ký**: `DANG_KY_THU_NGHIEM.json` 10 → 12 mục.
- **Output**: hoàn tác bỏ xiên/3 càng (H0082); giữ `🎯 Chơi song thủ 2 số (lô+đề)`.
- **Sandbox scripts**: `sandbox_3cang_ghep_bt.py`, `sandbox_3cang_dieu_kien_bt.py`, `sandbox_guard_ket_qua.py`, `sandbox_kiem_tong_hop_20261217.py`, `sandbox_same_day_ab_20261217.py`, `run_1ngay_2026-12-17_du_ngay/`.

### A5. Số liệu chính

**Live 17/12 (ngày 1):**

| miền | dự đoán (FINAL) | kết quả | P/L Song thủ |
|---|---|---|---|
| MN | 57-12 · X2 57-12 · X3 57-12-25 · 3c 039 | BT ✅ 3 nháy (14157·157·465157) · Lô2 ✅ · X2 ✅ · X3 ❌ · 3c ❌ | **+18,35M** (cược 6,0M, thắng 24,35M) |
| MT | 87-76 · X2 87-76 · X3 87-76-80 · 3c 780 | tất cả ❌ (QB 561466 · BĐ 443472 · QT 806537) | **−6,00M** |
| MB | 04-19 · X2 04-92 · X3 04-49-92 · 3c 262 | chưa có kết quả (chấm 19:42) | — |
| **Tạm** | | | **+12,35M** (MN+MT) |

- Sáng vs sau nạp: **BT/phụ/3 càng giữ nguyên** cả MT (87-76) & MB (04-19); chỉ **xiên2/xiên3 đổi** (MT X2 76-80→87-76; MB X2 04-08→04-92, X3 04-19-92→04-49-92).
- **Số «đủ ngày» MN (sandbox)**: 57-12 · X3 57-12-87 · 3c 039 → chỉ khác live ở xiên3 (25→87, trúng). Baseline đủ ngày: 12-25-039.
- **Webapp MN 66 → MT**: 66 về 2 đài (QB ĐB 561466 · BĐ 58966) → +11,55M (1 số); 30 về 1 nháy → +1,9M; song thủ 66-30 → **+13,45M**. Webapp MT trượt (OWNER_SAID).
- Webapp bản sao 17/12 MN: BT 66 ❌ (MN) · lô2 66-30 1/2 · 3c 766 ❌ · x2/x3 ❌.

**Backtest / kiểm chứng:**

| phép đo | kết quả |
|---|---|
| 60 ngày 5 AI + tổng hợp (180 ô) | BT 73/180 40,6% · Lô2 WIN 27 · **+52,15M/834M (6,3%)** < baseline +57,2M (6,9%) → không đạt |
| 5 cửa sổ 896 ô | `maj3_base` +283,9M/4.162,8M (6,8%) · BT 37,1% · Lô2 131 · dương 4/5 · hơn baseline 5/5 · z≈1,21 |
| ngoài cửa sổ chọn (W1+W2) | +73,0M/~356 ô, z≈1,1 → chưa kết luận |
| webapp thật W2–W5 (720 ô sạch) | −68,85M/3.340M **ROI −2,06%** ≈ ngẫu nhiên (z≈0,00); BT 34,2% vs 33,9% |
| 3 càng ghép BT (180 ô, in-sample) | A hiện tại 12 (6,67%) · B webapp 7 · C 8 · D 10 · E 10 · F 15 · nền 3,85% |
| 3 càng khi BT trúng | BT trúng 42,2% (76/180); khi trúng 86,8% có ≥1 chữ số ghép đúng; chọn 1 chữ số ≈9,9% |
| thiếu 1 ngày (30 ngày) | BT đổi MN 10/30 (33%) · MT 4/29 · MB 3/29; phụ 63/66/52% |
| same_day A/B (1 lượt) | MT 3/5 model đổi · MB 1/5 — gọi lại y hệt cũng đổi 3/5 ⇒ ≤ nhiễu |
| MN webapp→MT (242 ngày sạch) | own **33,9%** vs cross **33,5%** · McNemar p 0,92 → không hơn |

### A6. Lỗi / thiếu sót phát hiện

1. Không có lịch gửi tin sáng (poll 13–17h + 7 cron local) → đã mở poll 05:00.
2. 3 càng Hermes «độc lập» ≠ webapp ghép BT — chưa sửa (chỉ tham khảo).
3. **MN 07:05 không kiểm tra kết quả hôm qua đủ đài** — chưa vá.
4. **`update_results` exit 0 khi total>0** → retry dừng khi cào được 1 phần → có thể mất dự đoán MT/MB cả ngày — chưa vá.
5. **Không cảnh báo khi dự đoán thiếu ngày** (MN 10:09 thiếu 16/12) — chưa vá.
6. `same_day` chưa đo được (nhiễu gọi lại).
7. Webapp thật ≈ ngẫu nhiên (đã rút 3 kết luận cũ RL-129/130/131).
8. 17/12 MN trúng khi thiếu 16/12 → may, không kết luận.

---

## PHẦN B — KẾ HOẠCH TEST SANDBOX (sau 19:42 hôm nay)

> Chỉ đọc · không ghi live · không gửi Telegram · cái gì gọi API thì đăng ký trước.

| mã | việc | khi | tốn API? |
|---|---|---|---|
| **E0** | Tổng kết ngày 1 sau 19:42: `hermes_eval` 12 luồng, ledger, coverage, FINAL vs SHADOW vs BASELINE; chốt P/L 3 miền | 19:42–20:10 | không |
| **T1** | «MN webapp áp cho MT» — **sơ bộ XONG** (242 ngày: 33,9 vs 33,5; p 0,92 → không hơn). Còn: bootstrap, 5 sản phẩm × 5 cửa sổ; tuỳ anh: luồng SHADOW `MN_WEBAPP_AS_MT` 2 tuần | 20:10–21:00 | không |
| **T2** | `same_day` — A/B lặp 10 lần × 5 model × 2 nhánh (~100 lượt, **~$1–2**); đọc: hiệu ứng so với nhiễu (ngưỡng > 2×) | tối nay/sáng mai — **cần anh duyệt** | có |
| **T3** | Thiếu dữ liệu — mở rộng: bỏ ngày cách 2–3, bỏ 2–3 ngày liền, baseline vs AI, mô phỏng P/L | 20:10–21:00 | không |
| **T4** | 3 càng «ghép bạch thủ» — chốt 1 luật → **đăng ký trước** → forward 60 ngày (hoặc SHADOW 2 tuần) | sau khi anh duyệt | sau |
| **T5** | **Vá 3 lỗ cổng** — viết bản vá + test 7 tình huống trên bản sao DB → trình anh duyệt → mới sửa live | 20:10–21:00 | không |
| **T6** | Tồn đọng H0053: hiệu chuẩn strength (AUC 0,56), lookahead `vn_now()`, cổng chất lượng retrain | khi có thời gian | không |
| **T7** | Vì sao MT 17/12 trượt: phiếu 5 AI (3 model 87-76, gpt-5-mini 49-76, kimi 87-14; 14, 80 có về) → kết quả xấu, không phải lỗi | đã xong | — |

### Việc cần anh quyết (để tối/ sáng mai)

1. **T2** — cho chạy same_day lặp (~$1–2)?
2. **T4** — có đăng ký thí nghiệm 3 càng ghép BT (forward 60 ngày) không?
3. **T5** — sau khi test sandbox pass, cho vá 3 lỗ cổng chứ?
4. Có muốn thêm luồng SHADOW `MN_WEBAPP_AS_MT` (T1) không?

### Mốc sắp tới

- **19:42 hôm nay** — chấm 12 luồng 17/12 + P/L + Telegram (mốc cuối ngày 1).
- **18/12 07:05** — MN kỳ mới (cửa sổ đủ 16/12 + 17/12).
- **24/12 20:10** — rà soát tuần 1 · **31/12 20:10** — tổng kết 2 tuần.
