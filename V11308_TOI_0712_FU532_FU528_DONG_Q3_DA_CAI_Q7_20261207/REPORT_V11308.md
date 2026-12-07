# V11308 — Tối 07/12: FU-532 kiểm sống sau xổ ĐẠT (đóng) · FU-528 kiểm sống ĐẠT (đóng) · Q3 K1b ĐÃ CÀI 19:07 (chạy tự nhiên 08/12) · Q7 tối MT/MB (07/12/2026)

> Phiên: 07/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): FU-532 · FU-528 **RUNTIME_PROVEN** (tệp + DB máy chủ sau xổ) · Q3 **DEPLOYED**
> (chưa chạy tự nhiên — lượt đầu 08/12 05:00) · Q7 **REPORT_PROVEN** (phát lại bản chép, không gọi API, không chấm trúng/trượt).
> Căn cứ: QD-099 (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI).

## 1. Tóm tắt

- **FU-532 — kiểm sống SAU xổ ĐẠT ⇒ ĐÓNG.** Lúc 18:55 (đồng bộ DB máy chủ 18:55:17): trang `/choi` đang phục vụ đúng bản đã duyệt (sha `1f5d8252a3187fe3`);
  bảng lịch sử 90 dòng, dòng 07/12: MN «10 ✓» TRÚNG · MT «76 ✓ · 04 ✗» TRÚNG · MB «68 ✗ · 22 ✗» TRƯỢT — **khớp bộ dò độc lập** đọc thẳng giải thưởng máy chủ
  (lệch 0; bộ dò đọc đủ số đài đã xổ: MN 3 · MT 2 · MB 1). FU-532b: cờ «đã dò» máy chủ MN/MT/MB = 1 và API trả «đã xổ» đúng 3/3 — dấu ✓/✗ chỉ hiện khi hệ đã dò xong.
  Các trạng thái giữa chừng (một phần kết quả · đủ kết quả chưa dò · lỗi API · chuyển ngày) đã thử ở V11305 (mã mới 30/30, mã cũ 15/30).
- **FU-528 — kiểm sống ĐẠT ⇒ ĐÓNG.** Phát lại 05–07/12 bằng **mô-đun đang phục vụ** (tải từ máy chủ, sha `6b7d94ec5429ad07` = bản sửa đã cài 07/12 00:07):
  nhãn trang lúc 21:00 khác nhãn đã khoá **0/9** miền-ngày, mức vốn khác 0/9; ca gốc MT 05/12 (khoá CÂN NHẮC, trang cũ hiện NGHỈ) nay trang = khoá CÂN NHẮC.
- **Q3 (FU-530) — K1b ĐÃ CÀI 19:07** (owner duyệt nguyên tắc ở QD-099 (d)). Kiểm trước ĐẠT 18:59 (máy chủ = bản gốc `9dbf20941b62bb94`, diff đúng 2 dòng K1b,
  ngày 07/12 đủ smart-* 3 miền · MB ở lượt rerun_post_mt · bundle ACTIVE 3 miền · lượt đánh giá 18:45 đủ 3 miền). Sau cài: sha `520352c9c1fc068f` · PID 2915193 → 2962472
  · 19 job · 0 Traceback · khách 401 · **0 dòng dự đoán mới cho ngày 07/12** · nội dung dòng cũ 4 bảng khoá giữ nguyên. **Đã cài ≠ đã chạy tự nhiên:** lượt đầu
  dùng mã mới là MN · MT 05:00 ngày 08/12 và MB rerun_post_mt chiều 08/12 — kiểm riêng từng miền (`q3/kiem_tu_nhien_fu530.py`).
- **Q7 tối (FU-524):** lượt MT 16:42 và MB 17:30 07/12 trích được hệ số PHASE 6 + KW đúng lượt; bước 0 tái tạo FINAL đủ 5 thẻ **3/3 miền**. Tắt KW ⇒ combo + FINAL
  **không đổi ở cả 3 miền**; tắt PHASE 6 cũng không đổi; tắt lọc nóng/lạnh đổi số 2 của combo ở MN (51 → 10) và MT (46 → 04), FINAL chỉ đổi xiên 3 MN (đã báo sáng nay).
  Đây là **mức thay đổi**, không phải đánh giá có lợi/vô ích (chỉ thị: «số lượt thay đổi không tự chứng minh có lợi hay vô ích»).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị cho việc tối nay (nguyên văn, trích):

- FU-532: «Kiểm sống sau xổ FU-532 và FU-528; báo bằng chứng thực tế.»
- Q3: «… Chỉ áp dụng cho lượt mới; không thay FINAL đã khóa.» · «Kiểm tự nhiên từng miền; báo riêng đã cài và đã chạy thật.» (câu về phiếu cài / gỡ về / cửa sổ ở V11305)
- Q7: «Q7/Q6 tiếp tục đo theo kế hoạch; số lượt thay đổi không tự chứng minh có lợi hay vô ích.»

Không có lời mới của owner trong phiên tối.

## 3. Đào bới / phát hiện

- **FU-532:** `fu532/kiem_song_fu532.py --sau-xo` — tệp `/choi` đang phục vụ (sha) · payload 3 route gọi trên bản chép DB đồng bộ 18:55 đối chiếu DB máy chủ · bảng lịch sử
  90 dòng (chưa xổ 0) · bộ dò độc lập theo giải thưởng máy chủ · phép FU-532b (cờ `daily_stats.<miền>_verified` máy chủ = «đã xổ» của API). Ảnh panel: `evidence/anh_fu532_kiem_song_sau_xo_0712.png`.
- **FU-528:** `fu528/do_fu528.py 2026-12-05 2026-12-07 --tep-phuc-vu` — phát lại `compute_board` bằng mô-đun tải từ máy chủ (cắt dữ liệu sau ngày D ở 193 cặp bảng × cột ngày).
  Lời in ca chuẩn ở chế độ bản sửa từng ghi «TÁI HIỆN» (nghĩa: ca chuẩn ra đúng kỳ vọng của bản sửa) — dễ đọc thành «lỗi còn» ⇒ sửa lời in thành «ĐÚNG KỲ VỌNG (trang =
  khoá, lỗi KHÔNG còn)», chạy lại: cùng số.
- **Q3 trước cài:** 19 job máy chủ đang đăng ký (đọc nhật ký khởi động 11:29) — từ 18:45 đến 20:00 chỉ có nhịp watchdog 15 phút và phép kiểm khởi động +120 s; các job 19:xx
  trong mã (lane test, shadow) KHÔNG đăng ký ⇒ chọn cài 19:07 (ngoài phút :04–:06, trước khung 19:58–20:30 của lượt chấm 20:00 · 20:20).
- **Q3 kiem_code:** thêm K3 vào `web/backend/_v20261207_kiem_qd099.py` — mã cũ (trước cài) TRƯỢT đúng 4 dấu hiệu K3 (2 dòng K1b thiếu · 2 dòng `overlap = list(...)` còn);
  sau cài ĐẠT; thử chặn 15/15.
- **Q7:** `q7/trich_lw.py 2026-12-07` (nhật ký dịch vụ, chỉ đọc) + `q7/p2_q7.py 2026-12-07` (khung p2 V11291; mã bản chép khớp máy chủ 18/18 mô-đun). KW đã dùng ở lượt
  07/12 (nhật ký: luật tay TẮT ở cả 3 lượt — QD-095 C1 ⇒ số chỉ mang nguồn ML / AI): MN 0,25/0,45/0,30 ⇒ số chỉ-ML ×0,75 · có AI ×1,35 (lệch, đổi được thứ hạng) ·
  MT 0,55/0,15/0,30 ⇒ ×1,65 cho MỌI số (mệnh đề `combo_super.py:2244` cộng prompt×3 cả cho số chỉ-AI ⇒ nhân đều, không đổi thứ hạng — RL-107) · MB 0,35/0,35/0,30
  ⇒ 1,05, không vượt ngưỡng |m−1| > 0,05 (`:2249`) ⇒ không áp. KW MT tính lại trên ảnh chụp 18:55 là 0,45/0,25 (ai_slightly_penalized, `ai_accuracy_7d` 25,0) — prompt
  vẫn lớn hơn ai ⇒ cùng công thức vẫn nhân đều (×1,35). Hiện chỉ KW MN làm đổi được thứ hạng.

## 4. Hướng xử lý và vì sao chọn

- Đóng FU-532 · FU-528 chỉ sau khi kiểm trên **thứ đang phục vụ** (tệp tải từ máy chủ + DB máy chủ sau xổ), không trên bản trong kho (QD-097 mục 6).
- Q3 cài theo phiếu (`q3/phieu_cai.md`): việc đổi số ⇒ sau 18:45; bộ cài tự từ chối nếu ngày 07/12 chưa chốt xong phần smart-* hoặc diff khác đúng 2 dòng K1b (QD-099 (d)).
  Không hồi tố: phiếu smart-* và FINAL 07/12 đã khoá giữ nguyên (0 dòng dự đoán mới cho 07/12 sau khởi động lại).
- Q7: chỉ ghi **mức thay đổi**; MT (KW nhân đều mọi số) và MB (KW không áp) không phải lượt KW lệch ⇒ bộ đếm giữ 0/2 (MN 06/12 · 07/12) — ghi riêng hệ số đã dùng từng miền.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| FU-532 | DEPLOYED_PENDING_LIVE_VERIFY | CLOSED_PASS | V11308 | `kiem_song_fu532_sau_xo_out.txt` KIEM_SONG_FU532_SAU=DAT |
| FU-528 | DEPLOYED_PENDING_LIVE_VERIFY | CLOSED_PASS | V11308 | `do_fu528_song_0712_out.txt` DO_FU528=DAT |
| Q3 `web/backend/scheduler.py` (máy chủ + kho) | `overlap = list(set_a & set_b)` · `overlap = list(xgb_set & rf_set)` (thứ tự băm) | `sorted(…, key=(tổng hạng, hạng tốt nhất, số))` ×2 (K1b) | V11308 · cài 19:07:23 | `cai_fu530_cai_out.txt` CAI_FU530=DAT · `_v20261207_kiem_qd099.py` |
| QD-099 kiem_code | K1 FU-532b · K2 phép 10 | + K3 scheduler.py 2 dòng K1b, cấm 2 dòng cũ | V11308 | thử chặn 15/15 · mã cũ trượt K3 4/4 |
| Q7 07/12 | MN | MN · MT · MB | V11308 | `q7_tom_tat_2026-12-07.txt` P2_Q7=DAT |
| `fu528/do_fu528.py` (công cụ phiên) | lời in «TÁI HIỆN» ở chế độ bản sửa | «ĐÚNG KỲ VỌNG (trang = khoá, lỗi KHÔNG còn)» | V11308 | chạy lại cùng số |

## 6. Cổng kiểm

- Phiếu cài Q3 (PRJ-INSTALL-CHECKLIST-001 — trích): **quyền** đổi đúng 1 tệp, khách 401 trước/sau · **giờ** 19:07 (sau 18:45, ngoài :04–:06, ngoài 19:58–20:30) ·
  **phép kiểm riêng** K3 (mã mới ĐẠT, mã cũ TRƯỢT) + thử xác định K1b 0/180 (V11306) · **điểm dừng** Traceback / PID không đổi / job ≠ 19 / dòng dự đoán mới ngày D / 4 bảng
  khoá lệch · **gỡ về** `python docs/phien_20261206/q3/cai_fu530.py --go-ve` (bản cũ giữ trên máy chủ, so sha 520352c9c1fc068f → 9dbf20941b62bb94 + PID) · **kiểm sau cài** trên thứ
  đang phục vụ (sha máy chủ · PID · nhật ký 3 phút · route khách · DB máy chủ).
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Lời in ca chuẩn của `do_fu528.py` ở chế độ bản sửa dễ đọc ngược nghĩa (mục 3) — đã sửa lời in, chạy lại.
- Bản nháp báo cáo ghi «MT: số chỉ-AI ×0,45» — trùng kết luận ĐÃ RÚT RL-107 (bỏ sót mệnh đề `combo_super.py:2244`); cổng `_v11085` bắt trước khi commit ⇒ sửa thành
  «×1,65 cho MỌI số», kiểm thêm nhật ký 3 lượt (luật tay TẮT ⇒ không có số `rule_inject` nhận ×1,0).

## 8. Gỡ về

- Q3: `python docs/phien_20261206/q3/cai_fu530.py --go-ve` (trả bản cũ + khởi động lại + so sha/PID).
- FU-532 · FU-528: bộ cài của từng việc giữ `--go-ve` (V11301 · V11305). Tài liệu: `git revert`.

## 9. Theo dõi tiếp

- **FU-530 (Q3):** kiểm chạy tự nhiên 08/12 — MN · MT sau lượt 05:00 (`kiem_tu_nhien_fu530.py 2026-12-08 MN MT` ~05:05), MB sau lượt rerun_post_mt (~17:35); báo riêng từng miền.
  Q11 đợt 2 (mục 9 · 15 sửa cùng `scheduler.py`) chỉ làm sau khi Q3 chạy tự nhiên đủ 3 miền.
- **FU-524 (Q7):** đo tiếp sáng 08–10/12; chờ owner quyết (khuyến nghị cách ly KW giữ nguyên).
- **FU-536 (Q2):** chạy nhánh G/S trên bản chép 08/12 (máy dev). **FU-535 (Q11 đợt 1):** 08/12. **FU-531 (Q12):** sửa bảng bản 2 theo 14 điểm.
- **FU-534:** lượt cron phép 10 thứ Hai 14/12 08:10.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị (QD-099 (a)(d)) | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 |
| `CODE_DID` | trang /choi chấm ✓/✗ khớp bộ dò độc lập sau xổ; nhãn trang = nhãn khoá 9/9; scheduler.py máy chủ = bản K1b sha 520352c9c1fc068f (PID 2962472), 0 dòng dự đoán mới cho 07/12 | `evidence/kiem_song_fu532_sau_xo_out.txt` · `do_fu528_song_0712_out.txt` · `cai_fu530_cai_out.txt` |
| `DOC_SAID` | QD-099 ghi chú «Q3 (K1b) thêm kiem_code khi cài» ⇒ nay đã thêm K3; FU-530 «READY_NOT_DEPLOYED» ⇒ DEPLOYED_PENDING_LIVE_VERIFY | `docs/OWNER_DECISION_LEDGER.json` · `docs/FOLLOW_UP_TRACKER.md` |

TanPhatAI cần làm: ghi FU-532 ĐÓNG (kiểm sống sau xổ khớp bộ dò độc lập, chỉ chấm khi hệ dò xong) · FU-528 ĐÓNG (nhãn trang = nhãn khoá 9/9) · Q3 (FU-530) ĐÃ CÀI 19:07
07/12, CHƯA chạy tự nhiên — chờ kiểm từng miền 08/12 (MN · MT sáng, MB chiều) · Q7 07/12 tắt KW không đổi combo/FINAL ở cả 3 miền (mức thay đổi, không phải đánh giá
có lợi); FU-524 vẫn chờ anh quyết; không có mã đi trước tài liệu.
