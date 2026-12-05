# V11273 — FU-482 đợt H: rút lại tại chỗ gốc RL-096 «edge thật duy nhất» MB số nóng · RL-097 câu «không tái lập» của tổng kết V11218 (05/12/2026)

> Phiên: 05/12/2026 ~07:05 → ~07:45 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu, không đổi gì trên máy chủ)

## 1. Tóm tắt

Cuối tháng 5 hệ công bố «edge thật duy nhất có ý nghĩa thống kê: MB số nóng» (p 0,0034 rồi 0,0044, sau đó 0,0089) và «+15,7 điểm so với official».
Kiểm lại từ chính các tệp đã công bố: p nhỏ nhất đó là phép **tốt nhất trong 28 phép** chạy cùng tối trên cùng 91 ngày — hiệu chỉnh cho 28 phép thì
**0/28 đạt**; cùng một cấu hình tính ba lần ra ba p khác nhau (0,0044 · 0,0089 · 0,0138); «+15,7 điểm» chính V10641 đã gọi là ARTIFACT; và phép đo
7 năm đăng ký trước (V11212 T5, MB) cho **+1,59%, khoảng [−3,01%; +6,19%]** — không có dấu hiệu. Rút lại tại 24 chỗ gốc (RL-096).
Đồng thời rút lại câu của CHÍNH bản tổng kết V11218 «MB freq_hot không tái lập» (RL-097): con số trong chat CÓ tái lập được từ tệp 29/05 đã công bố —
số khác (0,0138) là của một bản chạy lại 30/05 cùng tên tệp, chưa từng commit (nay đã chép vào kho). Kết luận chính không đổi.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 10:02:06 | *"8 việc phụ — em đề nghị đồng ý hết (không đổi số dự đoán, không tốn tiền): ==> đồng ý khuyến nghi hết"* (QD-086; C8 duyệt miễn trừ hẹp cho ghi chú rút lại) | XÁC_NHẬN |
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"… LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

Không có lời owner mới từ 04/12 19:48:32 (QD-095) tới lúc ghi bản này. Việc theo FU-482 (hạn 06/12).

## 3. Đào bới / phát hiện

| RL | N | câu sai (nguyên văn) | điều đúng + phép đo | quyết định đã dựa vào |
|---|---|---|---|---|
| RL-096 | N5 | «Edge thật duy nhất có ý nghĩa thống kê: MB "số nóng" (frequency)» · «+~0.4 hít/ngày (p≈0.004) ĐẠT» · «p=0.0089» · «Edge token-free thật: MB freq_hot (p~0.009)» · «+15.7pp» (V106.38-R8 → R8F, 29–31/05/2026) · «only MB-frequency a borderline edge (p~0.004)» (SSOT) | p nhỏ nhất là phép TỐT NHẤT trong **28 phép cùng tối 29/05** trên cùng 91 ngày (9 phép dàn + 20 cấu hình quét, trùng 1): ngưỡng 0,05/28 = 0,0018 ⇒ **0/28**; riêng 20 cấu hình quét 0/20 ở bản 29/05 lẫn bản chạy lại 30/05; cùng cấu hình 30·10 tính ba lần p 0,0044 · 0,0089 · 0,0138. «+15.7pp» = ARTIFACT (V10641: so với official đang lạnh; lift cấu trúc toàn lịch sử ~0, W30 +0,5 điểm p 0,30). Đo dài hạn đăng ký trước V11212 T5 MB (10 số nóng 30 ngày, 2.443 ngày): **+1,59% [−3,01%; +6,19%]**, hai nửa p 0,53 / 0,21 — `docs/phien_20261205/fu482/n5_mb_freq.py` | cùng họ số nóng MB: V10656 (31/05, owner duyệt) lớp đè bạch thủ MB hot30 vào official → V10677 (02/06 22:50) thay bằng d_w06 sau chuỗi thua 11 ngày; lane bóng A1 MB freq chỉ chạy bóng |
| RL-097 | N5 (câu của chính tổng kết) | «MB freq_hot “p 0,0034” **không tái lập**» · «MB freq_hot không tái lập được (RM-11)» · «DOC_SAID — **không tái lập** từ tệp lưu» · dòng IV.b trích tên tệp `V10638R8_MB_FREQ_PROTOTYPE_20260529.json` với số p 0,0138 | p 0,0034 có trong tệp dàn 29/05 (MB freq_hot) · p 0,0044 có trong bản 29/05 20:20 của tệp quét (30·10) — cả hai công bố từ 29/05; số 0,0138 / 0,012 / 3/20 là của bản CHẠY LẠI 30/05 08:04, tệp CÙNG TÊN chưa từng commit (nay chép nguyên vào `docs/phien_20261205/fu482/evidence/ban_30_05_0804/`) — dòng `TAI_LAP_SO_CHAT` | không có (câu chỉ dẫn tới đề nghị rút lại N5) |

1. `n5_mb_freq.py` (chỉ đọc): bản 29/05 20:20 (công bố `f77f814` 29/05 20:57) — 20 cấu hình cửa sổ {15, 20, 30, 45, 60} × cỡ dàn {8, 10, 12, 15}, p nhỏ
   nhất 0,0044 (30·10), p < 0,05: 2/20, p < 0,0025: 0/20. Bản chạy lại 30/05 08:04 (cùng tên, chưa commit) — p nhỏ nhất 0,012 (30·12), 3/20, 0/20.
2. Tệp dàn 29/05 20:04: 9 phép (3 cách chọn × 3 miền) — chỉ MB freq_hot p 0,0034 (z 2,93) dưới 0,05; riêng tệp này ngưỡng 0,0056 thì 0,0034 ĐẠT —
   nhưng cùng tối, cùng 91 ngày còn 20 cấu hình quét ⇒ họ 28 phép (trùng 1: dàn 10 số nóng ≈ cấu hình 30·10, hít/ngày 2,79 vs 2,78), ngưỡng 0,0018 ⇒ 0/28.
3. Bản đêm R8E (30/05 09:30): cùng cấu hình p 0,0089 ⇒ một cấu hình, ba lần tính, ba p — số không ổn định.
4. V10641 (30/05, kho công khai) đã bác «+15.7pp»: so với official đang lạnh (18,6% = trailing-70d, thấp hơn nền 5,1 điểm); lift cấu trúc toàn lịch sử ~0.
5. V11212 T5 (đăng ký trước, 2020 → 11/2026): MB 10 số nóng 30 ngày 2.443 ngày, tỉ lệ 0,2743 vs 0,27 ⇒ +1,59% [−3,01%; +6,19%], hai nửa p 0,53 / 0,21.
6. Quyết định đã dựa vào: V10655 → V10656 (31/05 20:25, owner duyệt) đưa lớp đè bạch thủ MB hot30 vào official; V10677 (02/06 22:50) thay bằng d_w06 —
   backtest 92 ngày hot30 23%, 30 ngày gần 10%, chuỗi thua 11 ngày. Lane bóng A1 MB freq (roadmap G0-3) chỉ chạy bóng. Sổ quyết định hiện hành: không mục nào dựa vào.
7. Câu «không tái lập» (tổng kết V11218) SAI — dòng `TAI_LAP_SO_CHAT` của phép đo: 0,0044 = bản 29/05 cấu hình 30·10 · 0,0034 = tệp dàn MB freq_hot.
8. `git grep` hai kho: chỗ gốc RL-096 — kho công khai R8 ×3 · R8D · R8E ×2 · R8F · REPORT_INDEX_VIET_TAY ×3; kho riêng SSOT · ACTIVE_ROADMAP ×2 · MASTER_REGISTER.
   RL-097 — tổng kết kho công khai ×2 · kho riêng bản chính `docs/TONG_KET_…` ×3 · bản trong `tong_ket_20261129/` ×3 · bản bù chat ×2. Bản nháp chương /
   script sinh trong `tong_ket_20261129/` — không gắn (đã gộp vào bản cuối). Dòng mở FU-482 trong sổ theo dõi — lịch sử sổ, không sửa.
9. Dấu hiệu sổ: «Edge thật duy nhất» · «only MB-frequency a borderline edge» · «Edge token-free thật» · «p=0.0089» · «Only statistically significant edge =
   MB frequency» (RL-096) · «MB freq_hot không tái lập» (RL-097). Không dùng «+15.7pp» — có trần trong `CHANGELOG_PUBLIC.md:154` (tệp sinh lại mỗi lần đẩy).
10. Câu RM-21 ở 6 tệp luật — phần «câu luật» của FU-482 — đã sửa 03/12 (QD-091 câu 22): 6/6 tệp có «590–775».

## 4. Hướng xử lý và vì sao chọn

Rút nguyên văn tại chỗ gốc, kèm phép đo đọc thẳng tệp đã công bố (không chạy lại tính toán cũ — chạy lại chỉ thêm một p thứ tư). Ngưỡng hiệu chỉnh
tính trên HỌ phép thật đã chạy cùng tối (28), không chỉ trên tệp có p đẹp nhất (9) — và ghi rõ sắc thái đó để không nói quá. Số đúng dài hạn lấy từ
phép đăng ký trước V11212 (7 năm), không dựng phép mới (QD-085 G1). Câu sai của chính bản tổng kết rút cùng đợt để người đọc tổng kết không tin
«không tái lập».

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261205/fu482/n5_mb_freq.py` (+ `n5_mb_freq_out.txt`) — phép đo tái lập, chỉ đọc.
- `docs/phien_20261205/fu482/evidence/ban_30_05_0804/V10638R8_MB_FREQ_PROTOTYPE_20260529.json` — bản chép nguyên nội dung bản chạy lại 30/05 (sha nội dung bỏ CR `24b0b44f…`; hai kho bật autocrlf nên kho lưu LF).
- `docs/phien_20261205/fu482/rut_lai_n5.py` — RL-096 · RL-097: 12 ghi chú kho riêng + 12 kho công khai, sổ rút lại 95 → 97.
- `docs/phien_20261205/fu482/thu_chan_n5.py` (+ `thu_chan_n5_out.txt`) — thử hai chiều cổng `_v11085` với dấu hiệu mới.
- Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    n5_mb_freq.py           KQ_N5: bản 29/05 p nhỏ nhất 0.0044 (30·10) · đạt ngưỡng 0.0025: 0/20 · p<0,05: 2/20 | bản 30/05 p nhỏ nhất 0.012 (30·12) · đạt: 0/20 · p<0,05: 3/20 | dàn 9 phép p nhỏ nhất 0.0034 | họ cùng tối 28 phép ngưỡng 0.0018 đạt 0/28 | cùng cấu hình 30·10 ba lần tính: 0.0044 · 0.0089 · 0.0138 | chat «không tái lập» = SAI
    thu_chan_n5.py          THU_CHAN_N5=DAT · bản HEAD chưa chèn bị chặn 5 chỗ (thoát 1) · bản đã chèn thoát 0
    _v11085 (quét kho)      PRJ_RETRACTION=SACH · 6 tệp
    _v11088 (quét kho)      PRJ_WINDOW=SACH · miễn trừ hẹp FU-511 (a) cho 6 tệp cũ (chỉ thêm dòng «RÚT LẠI — RL-»)

Cổng báo cáo ① ② và `_v11062 --kiem` chạy sau khi ghi — đầu ra ở `docs/phien_20261205/cong_bao_cao_v11273_*.txt`.

## 7. Vướng vấp

- Lượt gắn đầu SÓT bản tổng kết CHÍNH ở gốc `docs/` (FU-482 dẫn tới bản này; V11234 từng gắn RL ở đó) vì chỉ quét `docs/tong_ket_20261129/`; phát hiện
  khi đối chiếu dòng mở FU-482 ⇒ thêm 3 ghi chú + cập nhật `cho_goc` của RL-097 (mục của chính đợt này, chưa commit — script chỉ cho sửa mục cùng ngày +
  cùng báo cáo).
- Sắc thái ngưỡng: riêng tệp dàn (9 phép) thì 0,0034 ĐẠT ngưỡng 0,0056 — ghi thẳng, không giấu; câu sai vì họ phép thật là 28.
- «+15.7pp» không dùng làm dấu hiệu sổ (lý do mục 3 ý 9).

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu + bằng chứng).

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): N13-V10753 (chưa có số đúng dẫn được; câu «MT song-thủ là cỗ máy lời (+102M)» còn trong chuỗi giao diện `main.py` PLAY_RECOMMENDATION — phần mã chờ owner duyệt ảnh theo QD-086 C4) · N15-B8 (chưa có kết quả đúng 9 ô đã đăng ký — phải đo riêng) · N9 (số «27 bảng · 131,1 MB · 13 bảng sót · 8,17 MB» chưa có kết quả đã commit) · NOT_READY N10 («next-day MN→MT +24,29 / +21,61pp» chưa đo lại đúng định nghĩa V94).
- **FU-486** (hạn 06/12): đọc sau dòng LSTM MB 17:31 hôm nay — hẹn giờ 17:45 05/12.
- **FU-520** (hạn 05/12): kiểm sống lượt sáng 07:05 ĐẠT 6/6; lượt tối hẹn giờ 20:35 05/12 rồi đóng.
- **FU-521**: chờ owner duyệt ảnh giao diện QD-095.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 10:02:06 · 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-086 |
| `CODE_DID` | 28 phép cùng tối 0/28 qua ngưỡng; V11212 T5 MB +1,59% [−3,01%; +6,19%]; 0,0034 / 0,0044 có trong tệp 29/05 | `evidence/n5_mb_freq_out.txt` |
| `DOC_SAID` | «Edge thật duy nhất có ý nghĩa thống kê» (R8) · «+15.7pp» (R8F) · «MB freq_hot không tái lập» (tổng kết V11218) | kho công khai V106.38-R8 / R8D / R8E / R8F · V11218 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` hai chỗ — đã rút lại tại chỗ gốc (RL-096 · RL-097).

TanPhatAI cần làm: thêm RL-096 · RL-097 vào sổ rút lại của TanPhatAI (97 mục); theo dõi FU-482 phần còn lại N13-V10753 · N15-B8 · N9 · N10 (hạn 06/12).
