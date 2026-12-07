# V11313 — sáng 08/12: Q3 K1b chạy tự nhiên MN · MT ĐẠT · Q11 đợt 1a + 1b chạy tự nhiên MN ĐẠT · Q12 C7 rút lại RL-110 (08/12/2026)

> Phiên: 08/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): Q3 MN · MT và Q11 MN — **RUNTIME_PROVEN** trên lượt thật sáng 08/12 (mã đang phục vụ =
> kho 4/4, PID 2990981); Q3 MB · Q11 MT · MB — **chưa chạy** (chiều 08/12). RL-110 — **REPORT_PROVEN** (tài liệu + sổ, không đụng máy chủ).
> Căn cứ: QD-099 (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI). **Không cài gì, không ghi gì lên máy chủ** trong bản này.

## 1. Tóm tắt

- **Neo «đang phục vụ»** (`kiem_song/sha_dang_phuc_vu.py`, 05:21): scheduler.py `520352c9c1fc068f` · gpt_analyzer.py `cd6cd51e9d393f52` · combo_super.py
  `6d609660a47ac218` · main.py `245d0219cacf240e` — **máy chủ = kho 4/4** · PID 2990981 (lên 07/12 21:50:23).
- **Q3 K1b (FU-530) — ĐÃ CHẠY TỰ NHIÊN MN · MT: ĐẠT.** Lượt 05:00 có đủ 4 dòng smart-ml / smart-ensemble của MN · MT; `overlap` đã lưu = vùng giao tính lại theo khoá K1b
  ở cả 4 dòng, 3 dòng có vùng giao ≥ 2 số (bằng chứng mạnh). **MB chưa chạy** (lượt `rerun_post_mt` ~17:35) ⇒ FU-530 giữ `DEPLOYED_PENDING_LIVE_VERIFY`.
- **Q11 đợt 1a (FU-535) — ĐÃ CHẠY TỰ NHIÊN MN: ĐẠT.** Nhật ký từ 00:00: «lane=official» 3 · «lane=shadow» 0 · «[OFFICIAL] Injected» 3 · «AI_wt_bang=» 1 + «PHASE 3d AI weight
  THẬT» 1 · 0 Traceback · 0 lỗi vết. 3 dòng vết MN không mang `strength_truoc_tran_mb` (đúng — trần chỉ cắt MB). Combo SKIP không mang ghi chú «ngưỡng > nguồn»
  (đúng — hôm nay ngưỡng 3 phiếu ≤ 3 nguồn).
- **Q11 đợt 1b (FU-535) — ĐÃ CHẠY TỰ NHIÊN MN: ĐẠT.** Bundle 1394 MN 2026-12-08 05:15:41 (ACTIVE): BT 62 · hạng 1 62 · hệ số làn {'1.0': 10} · nguồn giải «AGGREGATED_7_PRIZES_FROM_4_MODELS» — tổng số phiếu theo hệ số làn = model_count 10; ngày thường (bạch thủ = hạng 1) ⇒ vết KHÔNG mang «GHI
  ĐÈ» (đúng). **Nhánh ghi đè chưa gặp ngày thật** — mới được chứng minh bằng phát lại 3 ngày MN cũ (V11312); FU-429 chỉ đóng khi gặp một ngày ghi đè thật.
- **Q12 C7 (FU-531) — RÚT LẠI RL-110:** V11166 (05/09) ghi mệnh lệnh E «REGION_WEEKDAY_WINDOW_MATRIX 21 o — PARTIAL». Đo lại: ma trận theo yêu cầu (21 ô miền × thứ,
  mỗi ô một cửa sổ ĐÃ KIỂM hoặc NO_VERIFIED_WINDOW) **chưa dựng — 0/21 ô**. Rút lại tại chỗ gốc (tệp artifact V11166 mục E, khoá `rut_lai_RL110`, giữ nguyên văn
  trạng thái cũ) + sổ `docs/SO_RUT_LAI.json` (110 mục); thử chặn cổng `_v11085` ĐẠT.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị dùng trong bản này (nguyên văn — `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md` dòng 154 · 178):

- Q3: «Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.»
- Q12: «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn bộ bản Q12.»

Không có lời mới của owner trong phiên sáng 08/12.

## 3. Đào bới / phát hiện

- **Q3 — bốn dòng thật** (`kiem_tu_nhien_fu530.py 2026-12-08 MN MT`, 05:05):
  - `MT smart-ensemble  auto_daily     05:00:07 main ["76", "14"] · overlap ['76', '14']`
  - `MT smart-ml        auto_daily     05:00:08 main ["76", "14"] · overlap ['76', '14']`
  - `MN smart-ensemble  auto_daily     05:00:11 main ["62", "98"] · overlap []`
  - `MN smart-ml        auto_daily     05:00:13 main ["62", "66"] · overlap ['62', '66', '10']`
- **Q11 đợt 1a — combo MN:** SKIP (auto_daily): ghi chú mục 14 không · ngưỡng > nguồn: không · lý do: ⚡ SUPER: Chỉ 2/3 models đồng thuận, strength=5.2 — không đủ tín hiệu [need ≥3votes+≥5.5str].
- **Q12 C7 — câu nháp đầu của agent SAI, bắt được trước khi ghi:** bản nháp ghi «ma trận không có trong mã lẫn dữ liệu». Phép đo phân loại bảng DB cho thấy
  DB CÓ bảng cùng hạt miền × thứ: 43 bảng có hạt miền × thứ hoặc cột «verified» — 32 không có chiều cửa sổ · 5 đo nhiều cửa sổ mỗi ô (không chọn) · 2 cửa sổ cố định (weekday_blackspot_shadow [30] ngày · weekday_rule_strength_daily [60] ngày) · 4 không có hạt miền × thứ · 0 cần đọc tay ⇒ 0 bảng gán cửa sổ đã kiểm cho từng ô ⇒ kết luận đúng là «chưa dựng ma trận (0/21 ô); có nguyên liệu đo».
  Lần đầu phân loại theo cột «verified» báo 4 bảng «đọc tay» — đọc tay: cả 4 không có hạt miền × thứ (cột verified là cờ dò kết quả / đếm ngày) ⇒ thêm luật máy
  «không có hạt miền × thứ thì không thể là ô ma trận». Mốc «mới nhất» đổi từ dấu giờ đầy đủ sang NGÀY (dấu giờ đầy đủ chia một lượt ghi thành nhiều mốc).
- **Chỗ gốc của câu sai:** chỉ `artifacts/v11166_s3_ke_hoach.json` dòng 145-146 (thư mục artifacts/ không theo dõi git). Báo cáo công khai V11166 KHÔNG chép danh
  sách A–I (0 dòng «WINDOW_MATRIX» trong thư mục công khai V11166); tổng kết 29/11 đã ghi đúng «không dựng». V11166 kết luận Prompt 43 R1 PARTIAL theo 12 điều kiện
  Definition of Done, không theo A–I ⇒ không quyết định nào dựa trên trạng thái sai.
- **Sổ quyết định** (`_v10920`, 05:09): 0 TRÔI · 1 phép không kết luận được vì DB máy dev cũ (RM-01) — chạy lại sau đồng bộ DB.

## 4. Hướng xử lý và vì sao chọn

- Kiểm chạy tự nhiên **từng miền, ngay sau lượt thật** (chỉ thị Q3) và tách «đã cài» (V11308 · V11311 · V11312) khỏi «đã chạy thật» (bản này).
- Thêm **neo sha mã đang phục vụ** cho cả 4 tệp: hai lần khởi động lại của Q11 (21:18 · 21:50) không đụng scheduler.py — phép neo chứng minh K1b vẫn là bản đang phục vụ.
- RL-110 rút lại **ngay tại tệp gốc** bằng chèn theo dòng (không dựng lại JSON — tệp lẫn ký tự thoát và ký tự thật; kiểm: JSON đọc được, mọi giá trị khác giống hệt,
  chỉ thêm đúng 1 khoá) và ghi **đủ 4 phần** PRJ-RETRACTION-001 trong sổ; dấu hiệu chọn theo cụm của trạng thái sai («… 21 o — PARTIAL» · «… 21 ô — PARTIAL» ·
  «ma trận 21 ô — PARTIAL»), không chặn câu trích trong ngoặc.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| FU-530 (Q3 K1b) | đã cài, chưa chạy tự nhiên | **chạy tự nhiên MN · MT ĐẠT**; MB chờ ~17:35 | V11313 | `kiem_tu_nhien_fu530_2026-12-08_MN_MT_out.txt` |
| FU-535 (Q11 đợt 1a + 1b) | đã cài, chưa chạy tự nhiên | **chạy tự nhiên MN ĐẠT**; MT · MB chờ chiều | V11313 | `kiem_tu_nhien_q11_dot1_2026-12-08_MN_out.txt` · `kiem_tu_nhien_q11_dot1b_2026-12-08_out.txt` |
| neo mã đang phục vụ | — | `sha_dang_phuc_vu.py` 4/4 máy chủ = kho | V11313 | `sha_dang_phuc_vu_2026-12-08_0521_out.txt` |
| mục E tệp artifact V11166 | «PARTIAL — SC-08 …» | giữ nguyên văn + khoá `rut_lai_RL110` | V11313 | `rut_lai_rl110.py` (chèn theo dòng, kiểm JSON) |
| `docs/SO_RUT_LAI.json` | 109 mục | 110 mục (RL-110) | V11313 | `thu_chan_rl110_out.txt` THU_CHAN_RL110=DAT |

## 6. Cổng kiểm

- Thử chặn RL-110 (RM-15): câu khẳng định «… 21 ô — PARTIAL» (3 biến thể) bị chặn 3/3; câu trích trong ngoặc / câu kèm nhãn rút lại / câu đúng sạch 3/3; 5 tệp kho
  công khai đang nhắc cụm này (trong ngoặc trích) sạch 5/5.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.
- Phiếu cài: **không áp dụng** — bản này không cài gì.

## 7. Vướng vấp

- Câu nháp «không có trong mã lẫn dữ liệu» của chính agent nói quá (mục 3) — bắt được bằng phép phân loại bảng DB trước khi ghi sổ; không có chữ sai nào được công bố.
- Phép đo bản đầu in chữ có từ khoá mà bộ lọc công khai bỏ nguyên dòng ⇒ đổi chữ trong dòng đó trước khi đẩy công khai (không đổi số).

## 8. Gỡ về

- Không cài gì trên máy chủ ⇒ không có gỡ về máy chủ.
- RL-110: bỏ mục RL-110 khỏi `docs/SO_RUT_LAI.json` (git) + xoá khoá `rut_lai_RL110` khỏi mục E của tệp artifact (bản trước khi chèn giữ ở thư mục tạm máy dev).

## 9. Theo dõi tiếp

- **FU-530 (Q3):** `kiem_tu_nhien_fu530.py 2026-12-08 MB` sau lượt `rerun_post_mt` (~17:35) ⇒ đủ 3 miền mới đóng.
- **FU-535 (Q11):** đợt 1a `kiem_tu_nhien_q11_dot1.py 2026-12-08 MT MB` sau ~17:42 · đợt 1b `kiem_tu_nhien_q11_dot1b.py 2026-12-08 --tu "2026-12-08 05:20:00"` sau
  bundle MT · MB; nhánh ghi đè FU-429 chờ ngày ghi đè thật; đợt 2 mục 9 · 15 (`scheduler.py`) chỉ sau khi Q3 chạy tự nhiên đủ 3 miền; mục 6 ngày 09/12.
- **FU-536 (Q2, hạn hôm nay 08/12):** đồng bộ DB mới (RM-01) rồi `q2_hoc_lai_ban_sao.py --chay` trên máy dev.
- **FU-531 (Q12):** C1 · C2 · C3 (a) (kèm rút lại «vân tay phủ trọn payload» ở chỗ gốc) còn làm được theo nguyên tắc; A/D chờ anh trả lời phiếu quyết (`Q12_BAN4.md` mục 7).
- **FU-524 (Q7):** trích lượt sáng 08/12 sau đồng bộ DB.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q3 «Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.» + Q12 «Đồng ý **nguyên tắc** sửa các thiếu sót, mâu thuẫn đã xác minh theo A-10 và quyết định Owner; không coi đó là duyệt toàn bộ bản Q12.» | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | máy chủ = kho 4/4 (PID 2990981); lượt thật 05:00 MN · MT: overlap = K1b 4/4; AI + combo MN nhật ký đúng mục 8; bundle MN 1394 có `so_phieu_theo_he_so_lan` | `evidence/` (5 tệp kết quả) |
| `DOC_SAID` | V11166 «REGION_WEEKDAY_WINDOW_MATRIX 21 o — PARTIAL» ≠ mã/dữ liệu (0/21 ô) ⇒ RL-110; MA_TRAN_A10 «không có trong mã/dữ liệu» đúng cho MA TRẬN nhưng DB có nguyên liệu cùng hạt — ghi rõ ở RL-110 | `docs/SO_RUT_LAI.json` RL-110 |

TanPhatAI cần làm: ghi FU-530 (Q3) đã chạy tự nhiên MN · MT ĐẠT (MB chờ ~17:35); FU-535 (Q11 đợt 1a + 1b) đã chạy tự nhiên MN ĐẠT (MT · MB chờ chiều; nhánh ghi đè
FU-429 chưa gặp ngày thật); RL-110 rút lại trạng thái «PARTIAL» của ma trận 21 ô (V11166) — đúng là chưa dựng 0/21 ô; FU-536 (Q2) đến hạn hôm nay; không có mã đi
trước tài liệu.
