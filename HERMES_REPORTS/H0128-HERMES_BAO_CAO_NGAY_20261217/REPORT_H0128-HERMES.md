# H0128-HERMES — BÁO CÁO TỔNG HỢP NGÀY 17/12/2026

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0128-HERMES

---

# BÁO CÁO TỔNG HỢP NGÀY 17/12/2026 — HERMES (bản sao Lottery_AI_Test)

> Lập lúc **17:25, 17/12/2026** (trước khi chấm 19:42). Nguồn: `NHAT_KY_HERMES.md` H0074→H0127 (54 mục trong ngày),
> `hermes_platform.sqlite`, các báo cáo `HERMES_PLATFORM/bao_cao/` + `DU_DOAN_HERMES/bao_cao/`.
> **Chưa áp dụng** bất kỳ bản vá nào trong các việc cuối ngày — chờ hết live hôm nay.

## 0. Tóm tắt 10 dòng

- Sáng: không có tin dự đoán ra Telegram → nguyên nhân poll bắt đầu 13:00 + 7 cron `deliver=local` → **mở poll 05:00**; MN chốt 08:40 (BT 66) — sau đó pipeline cũ **dừng hẳn**.
- 10:09 Hermes Platform (5 AI + baseline + gpt-oss tổng hợp) gửi 3 miền 17/12; **16/12 chỉ được nạp lúc 10:11:08** → dự đoán MN 17/12 dùng dữ liệu đến 15/12 (thiếu 1 ngày, không cảnh báo).
- Từ 10:15: tách khỏi webapp, dựng nền tảng Hermes riêng (`HERMES_PLATFORM`: kho riêng, 5 AI, tổng hợp, chấm, cron riêng).
- Đo: backtest 60 ngày 5 AI **+52,15M (ROI +6,3%) < baseline +57,2M (+6,9%)** → không đạt; 5 cửa sổ 896 ô: `maj3_base` +283,9M (6,8%) hơn baseline 5/5 nhưng z≈1,21, ngoài cửa sổ chọn +73M z≈1,1 → **chưa đủ chứng minh**; webapp thật 720 ô ≈ ngẫu nhiên (ROI −2,06%, z≈0,00).
- 17/12 là **ngày 1/14** đợt đo sống (17–31/12), 12 luồng chấm; mốc rà soát 24/12 20:10, tổng kết 31/12 20:10.
- **Kết quả MN 17/12 (57-12): BT 57 trúng cả 3 đài (3 nháy) · Lô2 ✅ · Xiên2 ✅ · Xiên3 ❌ · 3 càng 039 ❌ → Song thủ +18,35M** (cược 6,00M, thắng 24,35M).
- MT 16:37 chốt 87-76 (có kết quả MN) — chờ 17:15; MB 17:36 chưa chạy; chấm 19:42.
- Sandbox cuối ngày: 3 càng «ghép bạch thủ» chỉ ~9,9% nếu chọn 1 con (86,8% nếu mua cả 10); thiếu 1 ngày dữ liệu làm baseline BT đổi 33% (MN); `same_day` A/B ≤ nhiễu gọi lại.
- **3 lỗ cổng chưa vá**: (a) MN 07:05 không kiểm kết quả hôm qua; (b) retry dừng khi cào được 1 phần; (c) không cảnh báo khi dự đoán thiếu ngày.
- Chốt hướng: **chờ hết live hôm nay → kiểm lại toàn bộ → tổng kết, đánh giá → thực nghiệm lại sandbox → mới xin duyệt áp dụng.**

## 1. Dòng thời gian (giờ VN)

| giờ | việc |
|---|---|
| 08:30–08:50 | H0078: hệ khoẻ; vì sao không có tin Telegram (poll 13–17h + 7 cron `deliver=local`); chạy tay poll → MN FINAL 08:40 **BT 66-30**; đổi poll `*/2 5-17`; chặn gọi lại model lỗi parse (kimi-k2.5) |
| 08:50–09:05 | H0074/H0075 (phiên khác): điều tra gửi lại; khôi phục 3 càng (tham khảo) trong output |
| 09:00–09:45 | H0079–H0082: xiên 2 tỷ lệ thật (MB 1 ăn 17 · MN/MT 1 ăn 34) → 60 ngày +0,60M/19,8M (gần hoà) → **owner bỏ xiên 2/3, chỉ chơi Song thủ 2 số**; sau hoàn tác: **output giữ đủ 5 sản phẩm, tiền chỉ tính Song thủ** |
| 09:50–10:10 | H0083–H0085: thống nhất một nguồn sự thật; phát hiện vì sao Hermes trùng webapp (12 phiếu chung); làm rõ chỉ đọc DB bản sao cục bộ, không đọc webapp thật |
| 10:05–10:15 | H0086–H0087: **dựng HERMES_PLATFORM** (kho riêng `hermes_platform.sqlite`, import 16.093 kết quả; `hermes_platform_models/update_results/cham`); **gửi 3 miền 17/12 lúc 10:09–10:10**; pause 13 cron cũ; dừng service `lottery` bản sao (H0113) |
| 10:11 | `hermes_results` nạp 16/12 (sau dự đoán 10:09) |
| 10:15–10:45 | H0088–H0093: kiểm chứng 16/12 (−7,9M); **backtest 60 ngày 5 AI +52,15M/834M (6,3%) < baseline +57,2M (6,9%)** → không đạt; rút lại việc áp live ngay; nhận vi phạm quy tắc đổi số |
| 10:45–12:00 | H0094–H0097: sàng lọc thêm 17 quy tắc, chạy thêm 2 cửa sổ → **5 cửa sổ 896 ô**: `maj3_base` +283,9M/4.162,8M (6,8%), hơn baseline 5/5 nhưng z≈1,21; webapp bản sao −90,65M; chỉ thị Claude Code soi webapp thật |
| 12:00–12:15 | H0098: đọc báo cáo Claude Code — **3 đính chính lớn** (RL-129 model_count 6–19; RL-130 W1 webapp không sạch; RL-131 maj3_base chọn sau khi quét ⇒ không phải bằng chứng; webapp thật W2–W5 −68,85M ≈ ngẫu nhiên z≈0,00) |
| 12:35–12:55 | H0101–H0102: **sửa thứ tự miền**: MN 07:05 · MT 16:36 (sau KQ MN) · MB 17:36 (sau KQ MT); thêm `same_day` vào prompt; preflight `_du_ket_qua_mien_truoc` |
| 13:00–15:00 | H0103–H0118: GitHub (MCP, token, PR merge); backup; đối chứng; **H0113: dừng service `lottery` bản sao; đăng ký live bổ sung (10→11 mục)** |
| 15:05–15:35 | H0120–H0122: **12 luồng chấm** (FINAL tạm MAJ3_BASE, SHADOW GPTOSS_BASE_MAJ, 10 luồng nội bộ/đối chứng) từ cùng 5 phiếu AI (không gọi thêm); bỏ khoá 60 ngày, **khoá từng kỳ đã chốt**; kỳ thiếu báo coverage riêng |
| 15:58–16:05 | H0123: **kế hoạch đo sống 2 tuần (17–31/12)**; cron one-shot 24/12 20:10 (tuần 1) & 31/12 20:10 (tổng kết) |
| 16:20–16:35 | H0124: **sandbox 3 càng** — hiện tại AI tự chọn 000–999 (H0060, prompt «KHÔNG bắt buộc đuôi trùng BT») ≠ webapp ghép BT (532/532); 60 ngày: A 12 · B 7 · C 8 · D 10 · E 10 · F 15 / nền 6,9 |
| 16:35–16:55 | H0125: 3 càng khi BT trúng — BT trúng 42,2%; khi trúng 86,8% có ≥1 chữ số ghép đúng nhưng chọn 1 con ≈9,9%; **cổng đủ kết quả**: MT/MB chặn đúng ✓; MN 07:05 không kiểm hôm qua ✗; retry dừng khi partial ✗ |
| 16:50–17:15 | H0126: «không nạp MN» — bundle MN tạo 10:09:27, 16/12 nạp 10:11:08; bỏ 1 ngày → BT đổi 33% MN; same_day A/B ≤ nhiễu; 17/12 MN +18,35M; webapp bản sao te tua |
| 17:15–17:25 | H0127: **số «đủ ngày» MN (sandbox)**: 57-12 · Xiên3 57-12-87 · 3 càng 039 (chỉ khác live ở Xiên3 25→87) |

## 2. Quyết định của anh (owner) hôm nay

- Bỏ **xiên 2** (tỷ lệ thật 17/34, cả 60 ngày chỉ +0,60M) — **chỉ chơi Song thủ 2 số (lô + đề)**.
- **Output giữ đủ 5 sản phẩm**; tiền tách riêng, chỉ tính Song thủ 2 số («output về tiền — âm dương tiền thôi»).
- Chấp nhận chuyển sang **nền tảng Hermes riêng**, không đọc DB webapp; webapp thật là đối chứng.
- Yêu cầu: **mọi thay đổi đổi số phải thực nghiệm trong sandbox trước, chưa áp dụng**; «đợi hết live hôm nay → kiểm lại toàn bộ → tổng kết → thực nghiệm lại → mới áp dụng sau».
- Đồng ý khung **đo sống 2 tuần**, 12 luồng, sàng lọc cuối tuần.
- Yêu cầu báo cáo tổng hợp ngày (báo cáo này).

## 3. Thay đổi mã / hạ tầng trong ngày

- **HERMES_PLATFORM** dựng mới: `hermes_platform_store.py`, `hermes_import_results.py`, `hermes_platform_guard.py`, `hermes_platform_models.py` (5 AI + baseline + tổng hợp), `hermes_platform_update_results.py`, `hermes_platform_cham.py`, wrappers `hermes_platform_mn/mt/mb.sh`, `_morning.sh`, `_evening.sh`.
- **Cron**: tách `91367e80688d` MN 07:05 · `793683fc6237` MT 16:36 · `57a1020945fc` MB 17:36 · `bd21bc4c28bf` chấm 19:42; pause cron ALL cũ `f18120380aff`; thêm 2 one-shot `ca5f6203ff52` (24/12 20:10) · `ce5ab03850bc` (31/12 20:10); 13 cron pipeline cũ bị pause (H0086); service `lottery` bản sao **inactive/disabled** (H0113).
- **Prompt**: thêm mục «Kết quả hôm nay đã có (miền trước)» (same_day) cho MT/MB; preflight `_du_ket_qua_mien_truoc`; 12 luồng chấm từ cùng phiếu.
- **Đăng ký**: `DANG_KY_THU_NGHIEM.json` 10 → 12 mục (thêm LIVE-DOSONG-17-12, LIVE-DA-LUONG-17-12 — đăng ký sau khi bật, ghi rõ không ghi lùi).
- **Output**: hoàn tác bỏ xiên/3 càng (H0082); `🎯 Chơi song thủ 2 số (lô+đề)` giữ.
- **GitHub**: push nhiều commit (PR #1 merged, main `9662aac`…).
- **Sandbox hôm nay**: `sandbox_3cang_ghep_bt.py`, `sandbox_3cang_dieu_kien_bt.py`, `sandbox_guard_ket_qua.py`, `sandbox_kiem_tong_hop_20261217.py`, `sandbox_same_day_ab_20261217.py`, `run_1ngay_2026-12-17_du_ngay/`.

## 4. Số liệu chính

### 4.1 Live 17/12 (ngày 1)
- **MN (10:09, thiếu 16/12): 57 · 12 · Xiên2 57-12 · Xiên3 57-12-25 · 3 càng 039** → BT ✅ (57 về cả 3 đài: 14157·157·465157 → 3 nháy) · Lô2 ✅ · Xiên2 ✅ · Xiên3 ❌ · 3 càng ❌
  → **Song thủ: cược 6,00M → thắng 24,35M → +18,35M** (57: 3 nháy lô 14,7M + đề TN 4,75M; 12: 1 nháy 4,90M)
- **MT (16:37, sau KQ MN): 87 · 76**; **MB 17:36 chưa chạy**; **chấm 19:42 chưa**.
- **Số «đủ ngày» MN (sandbox)**: 57-12 · Xiên3 **57-12-87** · 3c 039 → Xiên3 ✅ (khác live chỉ ở xiên3). Baseline thuần tần suất đủ ngày: 12-25-039.
- **Webapp bản sao 17/12 MN**: BT 66 ❌ · lô2 66-30 1/2 · 3c 766 ❌ · xiên2 30-74 ❌ · xiên3 30-74-21 ❌.

### 4.2 Backtest / kiểm chứng trong ngày
| phép đo | kết quả |
|---|---|
| 60 ngày 5 AI + tổng hợp (180 ô, 2026-10-18→12-16) | BT 73/180 40,6% · Lô2 WIN 27 · **+52,15M/834M (6,3%)** — thấp hơn baseline +57,2M (6,9%) → **không đạt** |
| baseline truyền thống 60 ngày (cùng ô) | BT 69/180 38,3% · Lô2 24 · +57,2M (6,9%) |
| 5 cửa sổ 896 ô | `maj3_base` +283,9M/4.162,8M (6,8%) · BT 332 (37,1%) · Lô2 131 · dương 4/5 · hơn baseline 5/5 · z≈1,21 |
| ngoài cửa sổ chọn (W1+W2) | +73,0M/~356 ô, z≈1,1 → chưa kết luận |
| webapp thật W2–W5 (720 ô sống sạch) | −68,85M/3.340M **ROI −2,06%** ≈ ngẫu nhiên (−2,07%, z≈0,00); BT 34,2% vs 33,9% |
| 3 càng ghép BT (180 ô in-sample) | hiện tại 12 (6,67%) · webapp-style 7 · C 8 · «0»+BT 10 · BT+«0» 10 · BT+đầu BT 15; nền 3,85% (6,9) |
| 3 càng khi BT trúng | BT trúng 76/180 = 42,2%; khi trúng 86,8% có ≥1 chữ số ghép đúng; chọn 1 chữ số ≈9,9% |
| thiếu 1 ngày (bỏ ngày gần nhất, 30 ngày) | BT đổi MN 10/30 (33%) · MT 4/29 · MB 3/29; phụ 63/66/52%; 3 càng 27/28/21% |
| same_day A/B (5 model, 17/12) | MT đổi 3/5 · MB 1/5 — nhưng gọi lại y hệt cũng đổi 3/5 ⇒ **≤ nhiễu, chưa kết luận** |

### 4.3 P/L Song thủ (tiền)
- 16/12: −7.900.000đ (cược 12.800.000đ).
- 17/12 MN: **+18.350.000đ**.
- Luỹ kế 2 ngày (tạm, chưa chấm đủ): **+10.450.000đ** (xem ledger 19:42 chốt).

## 5. Lỗi / thiếu sót phát hiện trong ngày

1. **Không có lịch gửi tin buổi sáng** (poll 13–17h + 7 cron `deliver=local`) → đã mở poll 05:00 (H0078).
2. **3 càng Hermes độc lập ≠ webapp ghép BT** — phát hiện 17/12; chưa sửa (chỉ tham khảo).
3. **MN 07:05 không kiểm tra kết quả hôm qua đủ đài** — chưa vá.
4. **`update_results` exit 0 khi total>0** → vòng lặp retry dừng khi mới cào được 1 phần → có thể mất dự đoán MT/MB cả ngày — chưa vá.
5. **Không cảnh báo khi dự đoán thiếu ngày**: MN 10:09 dùng dữ liệu đến 15/12 (16/12 nạp 10:11) — chưa vá.
6. **same_day** chưa đo được (nhiễu gọi lại); nền H0052: cross-region không tín hiệu.
7. Webapp thật ≈ ngẫu nhiên (RL-129/130/131 — đã rút lại 3 kết luận cũ).
8. 17/12 MN dự đoán trước khi nạp 16/12 → trúng là may, không kết luận.

## 6. Việc còn lại hôm nay & kế hoạch

- **17:36** — MB 17/12 tự chạy (sau KQ MT); **19:42** — chấm 12 luồng + P/L + Telegram.
- **Sau 19:42**: kiểm lại toàn bộ → tổng kết ngày 1 → thực nghiệm lại trong sandbox → **xin owner duyệt** trước khi vá 3 lỗ cổng.
- 18/12 07:05: MN (kỳ mới, cửa sổ dữ liệu sẽ đủ 16/12+17/12 nếu cào xong).
- **24/12 20:10** rà soát tuần 1; **31/12 20:10** tổng kết 2 tuần.
- Chờ quyết: vá 3 lỗ cổng · same_day (bỏ hay thí nghiệm lặp) · 3 càng (giữ nguyên hay đăng ký forward ghép BT).

## 7. Tệp & sổ liên quan

- Nhật ký: `NHAT_KY_HERMES.md` H0074→H0127 (54 mục); `SO_TUONG_TAC_OWNER_HERMES.md`; `TRANG_THAI_CHUAN_HERMES.md/.json`; `CHANGELOG_HERMES.md`.
- Báo cáo: `HERMES_PLATFORM/bao_cao/BACKTEST_60NGAY_5AI_SANDBOX_20261217.md`, `KET_QUA_5CUA_SO_VA_WEBAPP_20261217.md`, `KIEM_CHUNG_CUA_SO_3_VA_TONG_3CUA_SO_20261217.md`, `KIEM_CHUNG_16-12_VA_60NGAY_BASELINE_20261217.md`; `DU_DOAN_HERMES/bao_cao/SANDBOX_3CANG_*`, `SANDBOX_3CANG_DIEU_KIEN_VA_CONG_DU_DAI_20261217.md`, `SANDBOX_KIEM_TONG_HOP_20261217.md`.
- Sandbox: `/root/sandbox_hermes/runs/kiem_tong_hop_20261217/`, `HERMES_PLATFORM/sandbox/*.py`.
- DB: `HERMES_PLATFORM/data/hermes_platform.sqlite` (hermes_results, hermes_predictions, hermes_bundles, hermes_eval); ledger `data/pl_song_thu_theo_phuong_phap.jsonl`.
