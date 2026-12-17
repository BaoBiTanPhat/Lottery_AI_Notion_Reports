# H0114-HERMES — TỔNG HỢP TOÀN BỘ HIỆN TRẠNG, VIỆC ĐÃ LÀM, CHƯA LÀM, KẾ HOẠCH & ĐỊNH HƯỚNG

**Ngày:** 17/12/2026 (14:27 VN) · **Người viết:** Hermes · **Hạ tầng:** Hermes (HERMES_PLATFORM) · **Mã:** H0114-HERMES
**Phạm vi:** toàn bộ hạ tầng Hermes trên VPS thử nghiệm — không phải webapp thật; không sửa webapp.
**Tầng bằng chứng:** `RUNTIME`/`CODE_DID`/`FILE`/`DOC_SAID`/`OWNER_SAID` tách riêng trong từng mục.

---

## 0. TÓM TẮT ĐIỀU HÀNH — 6 DÒNG

1. **Đã tách khỏi webapp bản sao:** Hermes tự dựng `HERMES_PLATFORM` (SQLite riêng `data/hermes_platform.sqlite` 7,3 MB, 16.093 dòng kết quả xổ 2020→16/12); không đọc `predictions`/`final_bundles` bản sao cho dự đoán.
2. **Đã bật chạy sống đo 17/12:** MN chạy 07:05 (thực tế phiếu lúc 10:09); MT 16:36 sau KQ MN; MB 17:36 sau KQ MN+MT; chấm 19:42; P/L là thước đo đầu tư (không phải nạp/rút tiền).
3. **Chưa có bằng chứng vượt ngẫu nhiên:** quét 5 cửa sổ 896 ô — `maj3_base` in-sample +283,9M nhưng ngoài cửa sổ chọn chỉ +73,0M (z≈1,1); webapp thật W2–W5 ROI −2,06% ≈ ngẫu nhiên −2,07% (z≈0,00); W1 webapp 92/144 bundle dựng sau giờ xổ → bỏ.
4. **Đã sửa các lỗi bị bắt 17/12:** thứ tự miền (H0101), preflight chặn thiếu KQ miền trước (H0102); **dừng/disable service bản sao `lottery`** đang gọi 5 AI lúc 05:15 (H0113); **đăng ký bổ sung live** (TN thứ 11, ghi rõ không ghi lùi, H0113).
5. **Báo cáo & phân vai đã lên GitHub `main`:** H/V conventions (`PHAN_VAI_BAO_CAO.md`), bảng H (`HERMES_REPORT_INDEX.md`), H0104-HERMES, H0106, H0110, H0112-CC, H0113.
6. **Còn mở lớn nhất:** **backup ngoài VPS chưa có**; usage/chi phí OpenRouter chưa đối soát; chưa có log thực 16:36/17:36/19:42 hôm nay; mã nguồn Hermes Platform chưa commit git nội bộ.

---

## 1. PHÂN VAI BÁO CÁO — H vs V (tránh nhầm lẫn)

| Dòng | Mã | Ai viết | Nội dung | Mục lục |
|---|---|---|---|---|
| Webapp | **`Vxxxxx`** | Claude Code / agent webapp | Hạ tầng **webapp** (kể cả khi nhắc Hermes) | `REPORT_INDEX.md` (webapp máy sinh — không sửa tay) |
| Claude Code → Hermes | **`Hxxxx-CC`** | Claude Code | Đánh giá/phân tích **hạ tầng Hermes** | `HERMES_REPORT_INDEX.md` |
| Hermes → Hermes | **`Hxxxx-HERMES`** | Hermes | Việc của chính Hermes | `HERMES_REPORT_INDEX.md` |

- Tài liệu gốc: `PHAN_VAI_BAO_CAO.md` trên `main`.
- Bản Claude Code đánh giá Hermes 17/12 (12:40–13:15) đã gán mã **H0112-CC**: `DANH_GIA_HERMES_20261217/REPORT_DANH_GIA_HERMES_20261217.md`.
- Ngày 17/12 đã đẩy lên `main`: `3dc9b30` (PR #1), `288bb8a` (H0110), `5e23eef`/`a440b8f` (H0113 + bảng H).

---

## 2. ĐANG LÀM GÌ HÔM NAY 17/12 (LIVE ĐO SỐNG)

### 2.1 Lịch chạy (giờ VN)
| Giờ | Job / ID | Việc | Trạng thái |
|---|---|---|---|
| 07:05 | `91367e80688d` | Cập nhật KQ hôm qua + dự đoán **MN** | Đã chạy sáng nay (phiếu 5 AI lúc 10:09) |
| 16:36 | `793683fc6237` | Cập nhật KQ MN (retry 5 lần) → dự đoán **MT** | Chờ tới giờ |
| 17:36 | `57a1020945fc` | Cập nhật KQ MT → dự đoán **MB** | Chờ tới giờ |
| 19:42 | `bd21bc4c28bf` | Cập nhật KQ cả 3 miền → chấm 5 sản phẩm → P/L luỹ kế | Chờ tới giờ |
| 03:25 hằng ngày | `fc69901b010e` | Backup local `HERMES_PLATFORM` (mới thêm) | Lần đầu 18/12 |
| CN 03:35 | `62f3a1ac976f` | Backup local state Hermes (mới thêm) | Lần đầu 20/12 |

### 2.2 Phương pháp & sản phẩm
- **5 AI:** claude-opus-4-6 · gemini-3-flash · gpt-oss-120b · gpt-5-mini · kimi-k2.5 + **baseline truyền thống** (tần suất 30 ngày).
- **Phương pháp chính: `MAJ3_BASE`** (≥3/5 AI cùng BT → BT đó + phụ đa số AI; không đủ → baseline). Lưu thêm `GPTOSS_BASE_MAJ` và `BASELINE` để đối chứng.
- **5 sản phẩm mỗi miền:** BT · Lô2/Song thủ · Xiên2 · Xiên3 · 3 càng (tham khảo). **P/L chính chỉ Song thủ 2 số [BT, phụ] lô+đề**; 3 càng không tính tiền; lô 3 số không chơi.
- **17/12 MN:** BT 57 · Song thủ 57-12 (đã sinh 10:09 trước giờ xổ). **MT/MB 10:09 cũ** đã đổi `TAM_SOM_1009_*` (giữ bằng chứng, không chấm); 16:36/17:36 chạy lại khi có KQ miền trước.
- **Preflight:** `_du_ket_qua_mien_truoc` — thiếu đủ đài MN/MT → in `LOI_CHUA_DU_KET_QUA_*` và không gọi model; prompt MT/MB có mục «Kết quả hôm nay đã có (miền trước)».

### 2.3 Việc đã xử lý hôm nay (17/12)
- **Dừng service bản sao `lottery`:** trước `active/enabled`, `.env` bản sao có khoá OpenRouter, journal 05:15 ghi 12 model predictions + FINAL → chạy `systemctl disable --now lottery`; nay **inactive/disabled** (chặn phí bản sao; không đụng webapp thật).
- **Đăng ký live bổ sung:** `DANG_KY_THU_NGHIEM.json` 10 → **11 mục**, thêm `TN-HERMES-2026-12-LIVE-DOSONG-17-12`; ghi rõ **đăng ký sau khi bật 12:46, không ghi lùi** (nhận thiếu sót QD-104).
- **Sửa trạng thái H0110:** “chờ merge” → “đã trên main commit `288bb8a`”.
- **Gán H0112-CC** cho bản Claude đánh giá Hermes.

---

## 3. NGHIÊN CỨU & SỐ LIỆU — CÓ GÌ, CHƯA CÓ GÌ

| Hạng mục | Kết quả | Tầng / nguồn |
|---|---|---|
| Backtest 60 ngày 5 AI + baseline → gpt-oss (180 ô) | BT **73/180 (40,6%)**, Lô2 WIN 27, Xiên2 **14**, Xiên3 **2**, 3 càng **6**, **+52,15M/834M (ROI +6,3%)** — thấp hơn baseline +57,2M (BT 69/180, Xiên2 13, Xiên3 3, 3 càng 7) | H0093, sandbox |
| Quét 17 phương pháp / 5 cửa sổ (896 ô) | `maj3_base` +283,9M (ROI 6,8%) in-sample; `gptoss_base_maj` +244,05M; `baseline` +49,6M; **paired z 1,21** | H0095–H0097 |
| Ngoài cửa sổ chọn (W1+W2 Claude = 356 ô) | `maj3_base` **+73,0M**; z≈1,1 — chưa đủ kết luận | RL-131 |
| Webapp thật W2–W5 (720 ô sống sạch) | **−68,85M/3.340M, ROI −2,06%**; ngẫu nhiên −2,07%, **z≈0,00** | Báo cáo Claude/CSV |
| Webapp W1 16/02–16/04 | 92/144 bundle tạo **sau giờ xổ** → loại; chỉ 52 ô sống +15,55M, z 0,57 | RL-130 |
| Bản sao vs webapp thật | Khớp **870/875 bundle đến hết 15/12**; khác từ 16/12 do H0059 (bản sao tự sinh) | RL-129 |
| Rủi ro rò rỉ AI backtest | Gọi 5 AI lùi ngày có thể biết kết quả xổ → `[CHƯA KIỂM]`; chỉ **chạy sống realtime** mới sạch | H0099/H0112-CC |
| Kết luận trung thực | **Chưa có phương pháp nào (Hermes hay webapp thật) vượt được chọn số ngẫu nhiên** | H0099 |

**Kế hoạch đo tiếp:** chạy sống 60 ngày (đọc sơ bộ, chưa kết luận); muốn phân biệt ROI +4,4% với nền −2,07% cần **~2.200 ô ≈ 2 năm**; không đổi quy tắc giữa kỳ; đối chứng **chọn ngẫu nhiên cùng ô**; mọi thay đổi phương pháp phải sandbox + đăng ký trước + owner duyệt.

---

## 4. BACKUP & KHÔI PHỤC — BÁO CÁO ĐẦY ĐỦ

### 4.1 Hiện có (đều TRÊN CÙNG VPS)
| Backup | Lịch | Vị trí / kích thước | Nội dung | Kiểm chứng |
|---|---|---|---|---|
| Bản sao webapp (DB + trace) | 03:20 hằng ngày (`_v11223_sao_luu_dem.py`, crontab) | `/root/Lottery_AI_Test/backups_db/` — DB gz ~104 MB/bản, trace ~5,3 MB/bản; giữ `GIU=3` bản | `lottery_ai.db` (1.087 MB gốc) + `prediction_trace.jsonl`; integrity ok; sha256; log `sao_luu_dem.jsonl` | Log 17/12 03:21 `ok=true`, integrity ok |
| Trạng thái Hermes | Mới: Chủ nhật 03:35 (`62f3a1ac976f`); vừa chạy tay 17/12 14:26 | `/root/backup_hermes_state/hermes_state_20261217_142620.tar.gz` — **7,0 MB**, 1.965 tệp; sha256 | SOUL, config.yaml, memories, skills, sessions, locales, cron jobs, docs/hermes, DANG_KY_THU_NGHIEM.json — **không gồm .env/credentials** | Restore checks 8/8 True |
| HERMES_PLATFORM DB | Mới: 03:25 hằng ngày (`fc69901b010e`); vừa chạy tay 17/12 14:26 | `/root/Lottery_AI_Test/backups_db/hermes_platform_20261217_142620.sqlite.gz` — **1,65 MB**, giữ 7 bản; sha256 `73b754…` | `hermes_platform.sqlite` (7,3 MB; 16.093 KQ xổ + phiếu Hermes) | `PRAGMA integrity_check=ok` |

### 4.2 Chưa có — RỦI RO CÒN MỞ
- **Chưa có bản backup nào ở NGOÀI VPS.** Tất cả bản trên nằm cùng ổ đĩa `/dev/sda1`; VPS/ổ đĩa hỏng hoặc mất máy → **mất cả dữ liệu sống và toàn bộ backup**.
- Chưa có `rclone`/`restic`/`borg`, chưa có mount/credentials kho ngoài; chưa có bản sao ở máy owner hay kho đám mây.
- Job `fe37223405ca` tên “Nhắc backup ngoài VPS (25 ngày)” chỉ là **lời nhắc Telegram** lúc **10/01/2027 09:00**, không tự upload gì.
- Chưa có **thử khôi phục định kỳ** từ bản ngoài VPS (mới thử restore local bản state Hermes).

### 4.3 Đề xuất & cần owner quyết
| Phương án | Ưu / nhược | Cần owner cấp gì |
|---|---|---|
| **A. Cloud object storage (Cloudflare R2 / Backblaze B2 / S3) + rclone + mã hoá client-side** (khuyên) | Chứa được cả DB bản sao ~104 MB/ngày; tự động, rẻ; cần cài rclone và key | Bucket/endpoint + access key (để trong `.env`, không dán chat); mã hoá `age`/GPG; retention 7 ngày/4 tuần; em tự bật cron sau 03:20 |
| **B. Repo GitHub PRIVATE** | Dễ dùng token sẵn có; chỉ phù hợp dữ liệu nhỏ (**HERMES_PLATFORM 1,65 MB + state 7 MB**); **không** đưa DB bản sao 104 MB/sessions nhạy cảm lên público | Owner tạo repo private + token chọn repo đó quyền Contents read/write; em đẩy bản mã hoá định kỳ |
| **C. Google Drive / Dropbox / máy owner / VPS khác** | Linh hoạt; cần OAuth hoặc SSH/rsync | Tài khoản/khoá hoặc đường SSH; em cấu hình rclone/rsync |

**Khuyến nghị của em:** chọn **A** cho toàn bộ (đặc biệt DB bản sao), hoặc **B cho gói nhỏ Hermes** + A cho DB bản sao. Trước khi có kho ngoài, giữ backup local (đã tự động) và **không tuyên bố đã an toàn**.

---

## 5. ĐÃ LÀM / ĐANG LÀM / CHƯA LÀM

### 5.1 Đã làm (bằng chứng)
- Tách HERMES_PLATFORM; nhập 16.093 dòng KQ xổ; 4 bảng riêng `hermes_predictions/hermes_bundles/hermes_eval`; guard `ok=true`.
- Phương pháp 5 AI + baseline; `MAJ3_BASE` chính + `GPTOSS_BASE_MAJ`/`BASELINE`; xuất/chấm đủ 5 sản phẩm.
- Live đo 17/12: MN 57-12; dừng MT/MB chạy sớm; preflight miền trước; prompt có KQ cùng ngày miền trước.
- Sửa service bản sao đang gọi AI (disable `lottery`); thêm đăng ký live bổ sung (11 mục TN).
- Backup local: Hermes Platform 03:25 hằng ngày, state Hermes CN 03:35; chạy thử restore.
- GitHub: MCP 47 tools; push `main` báo cáo H0104/H0106/H0110/H0112-CC/H0113/H0114; quy ước phân vai H/V rõ ràng.

### 5.2 Đang làm / chờ tới giờ
- 16:36 MT chạy sau KQ MN; 17:36 MB chạy sau KQ MN+MT; 19:42 chấm ngày 1 + P/L luỹ kế; đối chiếu chọn ngẫu nhiên.
- Theo dõi log thực, không mặc định cron đã đặt = thành công.
- Cập nhật bảng H khi có báo cáo mới; giữ `HERMES_REPORT_INDEX.md` là nguồn mục lục H.

### 5.3 Chưa làm / còn mở
- **Backup ngoài VPS** (mục 4.2–4.3) — cần owner chọn phương án.
- **Usage/chi phí OpenRouter** chưa đối soát đủ; cần xem dashboard sau khi dừng service bản sao; cảnh báo >$5/ngày vẫn áp dụng.
- **Mã nguồn Hermes Platform chưa commit git nội bộ** (repo `/root/Lottery_AI_Test` chưa có commit H cho code/docs Hermes); cần commit để truy vết (không đẩy lên GitHub code webapp).
- **Crontab bản sao còn 24 dòng** gồm backup 03:20 (cần giữ) + job phụ trợ; service `lottery` đã tắt nhưng chưa dọn toàn bộ crontab (cần rà từng job trước khi bỏ).
- Chưa có bằng chứng `VERIFIED_LEARNING`/vượt ngẫu nhiên; cần dữ liệu sống dài hạn.
- H0110/H0113 đã sửa trạng thái; các tài liệu cũ H0018–H0043 thuộc legacy (R5/combo/LSTM) không còn dùng — không mở lại.

---

## 6. KẾ HOẠCH & ĐỊNH HƯỚNG TIẾP

1. **Hôm nay 17/12:** 16:36 MT → 17:36 MB → 19:42 chấm ngày 1; kiểm log thật từng bước, lưu `hermes_bundles`/`hermes_eval`, gửi Telegram.
2. **Sau 19:42:** chốt báo cáo ngày 1: sản phẩm, P/L mô phỏng, so chọn ngẫu nhiên, ghi sổ; ghi H mới; đẩy bảng H nếu có báo cáo mới.
3. **Trong 24–48h:** chốt phương án backup ngoài VPS (owner chọn A/B/C); cấu hình + đẩy thử + **thử restore**; sau đó báo cáo trạng thái backup.
4. **Đối soát chi phí:** kiểm OpenRouter usage/credit; xác nhận service bản sao đã tắt hẳn; không để job cũ gọi AI.
5. **Truy vết mã:** commit git nội bộ mã Hermes Platform + docs thay đổi; giữ backup trước/sau; không đẩy code lên repo report public.
6. **Nghiên cứu gốc (trung hạn):** giữ 5 AI + baseline; thử prompt/dữ liệu/quy tắc sinh số **trong sandbox, đăng ký trước**; không mở thêm R cũ; không coi nhiều biến thể là bằng chứng; mục tiêu duy nhất là đo sạch so ngẫu nhiên.
7. **Kỷ luật:** mọi thay đổi số/phương pháp: sandbox → đăng ký trước → owner duyệt → live; mọi báo cáo H có mã H + hậu tố; không trộn V; không tự tuyên bố thắng.

---

## 7. NGUỒN & LIÊN KẾT
- Phân vai báo cáo: https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/main/PHAN_VAI_BAO_CAO.md
- Bảng mục lục H: https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports/blob/main/HERMES_REPORT_INDEX.md
- Gói H0104-HERMES: `HERMES_PLATFORM_20261217/`
- Bản Claude đánh giá (H0112-CC): `DANH_GIA_HERMES_20261217/REPORT_DANH_GIA_HERMES_20261217.md`
- H0113-HERMES: `HERMES_REPORTS/H0113-HERMES_DINH_CHINH/REPORT_H0113-HERMES.md`
- Nhật ký nội bộ: `docs/hermes/NHAT_KY_HERMES.md` (H0100–H0114), `docs/hermes/CHANGELOG_HERMES.md`
- Đăng ký thí nghiệm: `docs/DANG_KY_THU_NGHIEM.json` (11 mục; live bổ sung `TN-HERMES-2026-12-LIVE-DOSONG-17-12`)
- Backup: `docs/hermes/HERMES_PLATFORM/hermes_platform_backup.py`; `docs/hermes/DU_DOAN_HERMES/backup_trang_thai_hermes.py`; `/root/Lottery_AI_Test/backups_db/`; `/root/backup_hermes_state/`
