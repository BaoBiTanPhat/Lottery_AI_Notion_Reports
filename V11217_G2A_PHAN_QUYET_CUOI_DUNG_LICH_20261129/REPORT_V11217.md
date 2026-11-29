# V11217 — G2a: ghi phán quyết cuối 10 phép đo TRƯỚC, rồi dừng 15 script / 23 dòng cron thử nghiệm · rút lại 12 số đã công bố · cài tổng kết tháng G6

> **Phiên bản:** V11217 (commit phán quyết `d87baf6` trước giờ cài · commit cài đặt `0ce2678`) · **Ngày:** 29/11/2026 ~15:40 → ~23:20 ICT ·
> **governance_seq:** 531 · **Quyết định:** thi hành QD-085 G2 · **Tầng (RM-12):** phán quyết `REPORT_PROVEN` (script đo + phản biện độc lập trên DB
> production chỉ đọc, dữ liệu tới 28/11) · crontab `RUNTIME_PROVEN` lúc cài (đọc lại khớp từng byte) · việc 15 job đã dừng không ghi thêm dòng nào chờ kiểm sống 30/11.

## 1. Tóm tắt

- **Phán quyết cuối 10 phép đo (Đợt 2b): không phép nào ĐẠT.** KHÔNG ĐẠT ×6 · KHÔNG CÓ NGƯỠNG ×2 (chưa từng đăng ký ngưỡng số) · CHƯA ĐƯỢC PHÉP KẾT LUẬN
  ×2 (mẫu quá nhỏ so với n cần). Mỗi phép một agent đo + một phản biện tính lại độc lập bằng script riêng ⇒ **10/10 đồng ý nhãn**.
- **Dừng lịch G2a lúc 22:49** (lượt 22:47 dừng ở bước 1 vì tệp tải lên sai sha — sửa rồi cài lại): 15 script / 23 dòng cron (nhóm A) — sau khi phán quyết đã vào sổ và sau lượt chạy cuối của ngày (22:45). Crontab đọc lại
  khớp từng byte: dòng đang chạy **73 → 52** (gồm 2 dòng tổng kết G6). Vá guard `_v10647` cùng lượt (bỏ 2 phép độ tươi của bảng đã dừng). Không restart,
  không xoá bảng/tệp/log. `_v10829` (nhóm B) còn chạy tới G4.
- **Rút lại 12 số đã công bố sai (RL-054…RL-065)** — ghi ngay dưới câu gốc trong kho riêng VÀ trong 18 báo cáo công khai cũ, kèm sổ rút lại để cổng
  chặn mọi báo cáo sau trích lại. Không quyết định official nào dựa trên các số này; 3 số là luồng số chơi/khuyến cáo lúc anh còn đặt tiền thật (tới 01/08) —
  trong kho không có bằng chứng anh đã đặt theo chúng.
- **Lời rút lại qua 3 lượt kiểm chéo** (5 + 3 + 3 agent): lượt 1 bắt 22 chỗ, lượt 2 bắt 37 chỗ (nặng nhất: ghép nhầm số đo tiến của phòng thí nghiệm Output
  Lab; một mục rút nhầm câu ĐÚNG), lượt 3 bắt 21 chỗ (phần lớn THIẾU — chỗ gốc, cảnh báo, vế đăng ký — không sai số). Sau đó máy đối chiếu từng câu
  trích «» với nguồn: lượt đầu 164/180 có trong cùng một tệp nguồn, sửa 16 chỗ ⇒ 169/169. Rút lại mà sai số thì chính nó lại phải rút lại — nên không ghi khi
  chưa sạch.
- **Kết quả ngày 29/11** (anh hỏi lúc ~18:53): cả 3 miền trượt bạch thủ + song thủ official; số khoá `/choi` MB 55 về 1 nháy.

> **ĐÍNH CHÍNH (29/11 ~23:20):** lượt 2 CHƯA đẩy — mới gắn **17/22** ghi chú rút lại trong **15/18** báo cáo cũ. 5 ghi chú trong 3 tệp (payload V10803 · REPORT + CONVERSATION_CONTEXT V11009) bị cổng cửa sổ chọn chặn vì chữ CŨ của chính các tệp đó; việc nới miễn trừ của cổng để owner quyết (kho riêng FU-480). Lời rút lại RL-058 và RL-063 vẫn đầy đủ ở `evidence/rut_lai_RL054_RL065_V11217.md`.

## 2. Owner yêu cầu gì (nguyên văn)

Prompt chính của bản này là lời duyệt 12:06; các câu còn lại anh nói trực tiếp trong phiên (đủ, theo `PRJ-INTERACTION-LEDGER-001`).

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 29/11 ~12:06 | *«Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em»* (QD-085 — G2: dừng bộ máy thử nghiệm sau khi soát) | XÁC_NHẬN + YÊU_CẦU | G2a thi hành ở bản này |
| 29/11 ~13:26 | *«ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»* | YÊU_CẦU | báo cáo này |
| 29/11 ~13:46 | *«… Đợi sau 15h a mới quyết định nha em chờ có đầy đủ kết quả đã»* | ĐỔI_ƯU_TIÊN | Câu 1 vẫn chờ anh — bản này không động tới `/choi` |
| 29/11 ~18:53 | *«Xong hết chưa tới đâu rồi sao im lặng vậy? hôm nay dự đoán ra sao ?»* | HỎI | trả lời ngay (mục 3.4) |
| 29/11 ~19:10 | *«ủa em đang làm gì ? mục tiêu cuối cùng là xử lý cái gì? cho một hệ đo lường khá lâu đốt token , đôt thời gian , v.v...»* | HỎI + CHIA_SẺ | trả lời: mục tiêu cuối là dừng hẳn bộ máy đo — bản này là bước dừng lịch |
| 29/11 ~19:15 | *«Trong suốt quá trình vận hành hệ thống từ lúc cài đặt đến nay, đã thử bao nhiu phương pháp, prompt, cơ chế, quy luật soi cầu  v.v... tất tần tật , tất cả mọi thứ không sót chỗ nào, model nào chuẩn nhất v.v... em cần kiểm tra phân tích cặn kẻ cụ thể chi tiết và viết bài bảng lại thật chi tiết đầu đủ  không bỏ sót điểm này. ⏎ Sau đó phân tích đánh giá và đề xuất điều chỉnh , fix như thế nào phương án gì để ra một hệ thống final cuối cùng đây . Đo lường miết mà chả được ích lợi gì quá tệ , quá chán, quá tốn kém .»* | YÊU_CẦU | ĐANG_LÀM — bản tổng kết riêng V11218 |
| 29/11 ~19:23 | *«Một số tiêu chí, cơ chế, học tập retrain mà anh không thể nhớ nổi nữa em cần tìm hiểu thêm , đọc thêm tài liệu notion liên quan , làm sao để rà soát lại toàn bộ từng ngóc nghách , không bỏ sót điểm nào để tổng kết toàn bộ , toàn lực hơn , cấm làm bừa làm cẩu thả nha em . hệ thống đã quá cũ kỹ rất rất nhiều thông tin cần xem xét đó em .»* | YÊU_CẦU | ĐANG_LÀM — V11218 (Notion chỉ đọc) |
| 29/11 ~19:28 | *«Còn nữa em sao em lại cứ thụ động vậy em? các luận điệm , các yêu cầu điều chỉnh code fix , test , thử nghiệm, các kế hoạch, lịch mà trước đây anh và em cùng nhau nghiên cứu và xử lý ở từng giai đoạn thực nghiện , chạy thử landtesst cấc thứ nữa em sao em lại bỏ qua chỗ này?»* | YÊU_CẦU + CHIA_SẺ | ĐANG_LÀM — V11218 (dòng thời gian 10 giai đoạn) |

> **ĐÍNH CHÍNH GIỜ (30/11 ~04:00):** giờ máy lúc anh gửi (bản chép phiên Claude Code): «Trong suốt quá trình…» 19:18:11 · «Một số tiêu chí…» 19:22:46 · «Còn nữa em sao em lại cứ thụ động…» **19:31:49** (bảng trên ghi ~19:15 / ~19:23 / ~19:28 — dòng ~19:28 sai, em suy từ giờ lệnh chứ không đọc timestamp) · «Câu 1: …» 12:39:17. Sổ tương tác đã thêm dòng đính chính.

Giờ hai dòng cuối trong sổ tương tác ghi nhầm «~19:30» / «~19:40»; đã thêm một dòng đính chính ngay dưới (sổ chỉ thêm, không sửa dòng cũ). Bốn câu anh
quyết (Câu 1 · theo dõi giấy MT_HYBRID_V1 · FU-453 · G5) và một việc vận hành máy chủ (ghi ở kho riêng) vẫn chờ anh — bản này không động tới.

## 3. Đào bới / phát hiện

### 3.1 Mười phép đo — phán quyết theo ngưỡng đăng ký trước

Lọc chung: bỏ dòng tạo sau hạn chốt §55 (MN 15:45 · MT 16:58 · MB 17:58) · bỏ chạy lại/backfill · tách TRONG / NGOÀI cửa sổ chọn và báo cả hai · nền theo
đúng định nghĩa trúng của chính module · «may nhất trong K» (mô phỏng max-null). Dữ liệu tới hết **28/11/2026**, DB production chỉ đọc.

| phép đo | ngưỡng đăng ký trước | kết quả cuối (NGOÀI cửa sổ chọn) | phán quyết |
|---|---|---|---|
| `_v10789` bộ chọn K10/K13 | «14 ngày (23/07): … thắng cả SEL_BASE + official thật → trình owner» — không có ngưỡng số | bạch thủ K10/K13 MN 43,8/46,3% (nền 43,0) · MT 34,3/30,8% (35,5) · MB 28,0/27,3% (23,7); z −1,18…+1,19 | **KHÔNG CÓ NGƯỠNG** |
| `_v10801` mốc ML D-1 vs cùng ngày | ≥ 28 ngày: MT meta+xgb B−A ≥ +8pp bền ⇒ trình; ≤ 0 ⇒ đóng | mốc 12/08: −6,9pp (nhánh «đóng» đã kích hoạt, chưa ai ghi) · 137 ngày: +1,8pp (z +0,73) | **KHÔNG ĐẠT** — giữ D-1 |
| `_v10803` đuổi số vừa nổ | ≥ 30 ngày + mỗi nhánh ≥ 30: ≤ −10pp ⇒ trình; ≥ 0 ⇒ đóng | 136 ngày: −0,7pp (z −0,17); nhánh không đuổi 24/25/29 < 30; sức mạnh 38% | **CHƯA ĐƯỢC PHÉP KẾT LUẬN** |
| `_v10821` TOTAL-V2 | M2s − M0 bạch thủ ≥ +5pp và any không giảm ⇒ trình; ≤ +2pp ⇒ đóng | lane trước hạn, n 381: −0,26pp (KTC95 −6,3…+5,8) | **KHÔNG ĐẠT** — giữ M0 |
| `_v10844` what-if /choi MB | lane − /choi ≥ +15pp bền | V2 −17,9pp · V3 −19,6pp; so nền −2,0 / −3,7pp | **KHÔNG ĐẠT** |
| `_v10730` P&L tiến 6 cách | không có ngưỡng số | EV-gate −136,2tr · song thủ official −91,8tr · 1 số −92,5tr · song thủ lane +19,7tr (z +0,58) | **KHÔNG CÓ NGƯỠNG** |
| `_v10733` consensus + free-shadow | MN: song ≥ 70% / BT ≥ 48% «bền» | MN cả 4 ô dưới mức (cần 607 / 2.256 ngày); MT 38,0% vs nền 35,4% | **CHƯA ĐƯỢC PHÉP KẾT LUẬN** (MN) |
| `_v10737` Output Final Lab | định tính: «MN remains positive without leakage symptoms; MB candidate beats official; MT remains official» | MN −75,1tr · MT −59,1tr · MB +19,6tr (n cần ~790); 54 cách z max +0,70 | **KHÔNG ĐẠT** |
| `_v10744` model lẻ cứu official | định tính: «If rescue models are stable by region×weekday and money-positive, design a gated rescue layer» | cứu 466 vs nền 460,4 (z +0,31) · ROI −2,13% = ngẫu nhiên −2% | **KHÔNG ĐẠT** |
| `_v10829` điều kiện luật (nhóm B) | A−RAW ≥ +5pp & placebo **và** B−M0 ≥ +5pp | A−RAW +1,78 · B−M0 +0,65pp; T2–T6 sạch −1,56 / −2,24pp | **KHÔNG ĐẠT** — đóng H |

Chi tiết từng vế (giá trị · n · nền · z · cửa sổ chọn · «may nhất trong K» · phản biện): `evidence/phan_quyet_dot2b_V11217.md`.

### 3.2 Phản biện nêu thêm — không đổi nhãn nào

1. **`final_bundles.created_at` là giờ tạo LẦN ĐẦU** — lệnh ghi bundle cập nhật nội dung mà không đổi giờ tạo, nên lọc «giờ tạo ≤ hạn» một mình không chứng
   minh nội dung đã có trước hạn. Bằng chứng đúng: cổng freeze (từ 05/07) + `bundle_version` + log chốt `t10_chot`. Kiểm bù: ngoài cửa sổ chọn không bundle nào
   bị ghi đè sau giờ xổ. Thước tiền `_v11212.bundle()` có cùng lỗ ⇒ **FU-478** (không đổi kết luận V11212/V11214: lỗ này chỉ có thể làm official đẹp hơn).
2. **`_v10730`:** hiệu ghép cặp mạnh nhất (song thủ lane − trộn 2 đầu, MT) z +3,13 nhưng p đã hiệu chỉnh cho cả họ phép so 0,05 và không lặp lại ⇒ không phải điểm sáng.
3. **`_v10733`:** ô MN CONS_OFF_GPTOSS song đạt 15/21 ở cửa sổ đọc 21 ngày — thước đếm cửa sổ đạt ngưỡng không tách được ngẫu nhiên (26–45% cách ngẫu nhiên vẫn qua).
4. **`_v10803`:** trang xem còn 8 khối đo khác (V10804…V10819) do route tính trực tiếp — không thuộc dòng cron đã dừng, không thuộc phán quyết này.
5. **`training_history.created_at` có HAI quy ước giờ** (bộ ghi cũ UTC tới 26/07 · bộ ghi V10952 giờ VN) ⇒ **FU-479** (bổ sung bảng §55).

### 3.3 Soát người đọc trước khi dừng (RM-20)

- **Mọi người đọc của 16 bảng nhóm A** (quét mã sống bằng ripgrep + bản soát V11216): chỉ route admin + panel `/monitoring` (đăng nhập), vài script đo chạy
  tay, và các tệp nhóm B còn `import` (giữ tệp, không xoá). Trang `/du-doan` công khai có mã hai hàm hiển thị «sức khoẻ đài» / «khuyến nghị cường độ»
  nhưng **không chỗ nào gọi** chúng (gỡ lời gọi từ V10753.3) — xác nhận lại bằng tìm kiếm.
- **Sổ quyết định:** không mục nào đòi các dòng nhóm A còn chạy — OD-20260801-B chỉ đòi 5 dòng nhóm B / guard; OD-20260801-A kiểm một tệp khác; QD-083 kiểm
  nội dung mã. QD-058 (anti-trap) và QD-063 (độ trễ) có vế «cron» ⇒ ghi quan hệ «thay một phần» bởi QD-085 (RM-19).
- **Guard:** chỉ `_v10647` (mỗi giờ) kiểm độ tươi 2 bảng nhóm A ⇒ vá cùng lượt; `_v10900` (18:05) không phép nào đòi dòng nhóm A.
- **Một lệch có sẵn, không do G2a:** `_v10900` lượt 18:05 ngày 29/11 (trước khi cài) báo C25 — bản ghi trace của gpt-oss-120b/MB thiếu 3 trường pha, dù bản
  dự đoán MB 17:31:39 vẫn có. Theo dõi lượt 30/11.

### 3.4 Kết quả 29/11

Đọc thẳng DB production (chỉ đọc) lúc ~18:55, đuôi 2 số mọi giải mọi đài:

| miền | bạch thủ / song thủ official | số khoá `/choi` | bạch thủ model trúng |
|---|---|---|---|
| MN (Kiên Giang · Tiền Giang · Đà Lạt) | 47 trượt · 47–46 trượt | 47 trượt | 2/12 (claude-opus-4-6 · meta-learning) |
| MT (Khánh Hòa · Kon Tum · Huế) | 27 trượt · 27–10 trượt | 79–27 trượt | 3/12 (gpt-oss-120b · lstm · random-forest) |
| MB (Thái Bình) | 48 trượt · 48–60 trượt | 55–27: **55 về 1 nháy** | 3/11 (combo-super · smart-ml · gemini-2.5-flash) |

Một ngày như vậy nằm trong dao động ngẫu nhiên — đúng với kết luận kiểm nguồn 7 năm (V11212).

## 4. Hướng xử lý và vì sao chọn

- **Ghi phán quyết TRƯỚC, dừng SAU** (luật V11197: mất phán quyết là mất công đo). Phán quyết + rút lại vào sổ và đẩy lên GitHub ở commit `d87baf6`
  trước giờ cài; câu «lịch đã dừng» chỉ ghi SAU khi crontab đọc lại khớp — không ghi trước chuyện chưa xảy ra (RM-12, kiểm chéo lượt 1 bắt đúng chỗ này).
- **Nhóm A2 (9 phép đo) dừng cùng A1 (6 script)** vì phán quyết đã có và 10/10 phản biện đồng ý; **`_v10829` giữ tới G4** theo kế hoạch V11216 (phải đóng
  mục theo dõi trong archive cùng chỉnh trần C26 của guard, làm chung một lượt với nhóm B).
- **Giờ cài 22:47–23:30:** sau lượt chạy cuối của ngày (22:45) để mọi lượt chốt tối 29/11 chạy trọn; trước chuỗi job đêm 23:35; tránh phút :04–:06 (guard
  `_v10647` chạy mỗi giờ :05). Công cụ tự từ chối trong khung cấm 05:00–06:30 / 15:00–18:45 (hai lớp).
- **Rút lại tại CHỖ GỐC, không sửa chữ cũ:** chỉ chèn một dòng trích dẫn `⚠ RÚT LẠI — RL-xxx` ngay dưới câu sai (tiền lệ RL-053 ở báo cáo V10945); máy kiểm
  *bản cũ = bản mới bỏ dòng chèn*. Thêm 12 mục vào sổ rút lại để cổng `_v11085` chặn báo cáo sau trích lại các số đã chết.

## 5. Đã làm gì — kèm mục Rút lại

### 5.1 Trình tự thật

| bước | giờ | việc | kết quả |
|---|---|---|---|
| 1 | 19:38–19:47 | ghép lượt sửa 3 + đối chiếu MÁY từng câu trích với nguồn | 164/180 → sửa 16 → 169/169 |
| 2 | 19:47 | ghi 47 ghi chú rút lại tại chỗ gốc (kho riêng) + 12 mục sổ rút lại (53 → 65) | chạy lại = 0 thay đổi (máy kiểm) |
| 3 | 19:49 | commit `d87baf6` — phán quyết + rút lại vào sổ TRƯỚC giờ cài (luật V11197) | đẩy lên GitHub |
| 4 | 19:50 | kiểm trước cài trên VPS (chỉ đọc) | ĐẠT |
| 5 | 22:47 | cài G2a lượt 1 | DỪNG ở bước 1 — tệp tải lên sai sha (xem mục 7); không động gì máy chủ |
| 6 | 22:48 | sửa đường tải lên + thử trên thư mục tạm | bản sửa khớp sha 3/3, bản cũ tái hiện đúng lỗi |
| 7 | 22:49 | cài G2a lượt 2 — 8 bước | 8/8 ĐẠT: crontab 73 → 52 dòng chạy, đọc lại khớp từng byte, md5 `2c6d55d7` → `261cbbdb` |
| 8 | 22:50–22:57 | 30 ghi chú «đã dừng» + 20 dòng PLAYBOOK · sổ quyết định (QD-058 / QD-063 «thay một phần» bởi QD-085) · bốn mặt version (seq 530 → 531) · 6 mục theo dõi | `_v11062 --kiem` ĐẠT · không quyết định nào TRÔI |
| 9 | 23:01 | commit `0ce2678` | đẩy lên GitHub |
| 10 | 23:0x | 22 ghi chú rút lại trong 18 báo cáo công khai cũ (mỗi tệp qua cổng rút lại trên bản tạm trước khi ghi) + báo cáo này | mục 6 |

> **ĐÍNH CHÍNH (29/11 ~23:20):** lượt 2 CHƯA đẩy — mới gắn **17/22** ghi chú rút lại trong **15/18** báo cáo cũ. 5 ghi chú trong 3 tệp (payload V10803 · REPORT + CONVERSATION_CONTEXT V11009) bị cổng cửa sổ chọn chặn vì chữ CŨ của chính các tệp đó; việc nới miễn trừ của cổng để owner quyết (kho riêng FU-480). Lời rút lại RL-058 và RL-063 vẫn đầy đủ ở `evidence/rut_lai_RL054_RL065_V11217.md`.

**Kiểm sau cài (đầu ra thật):** `_v10647` bản đã deploy 13 phép · 13 OK · `_v10900` 26 phép, lệch 1 = C25 (có từ lượt 18:05, trước khi cài) ·
service không restart (PID 1516954 trước = sau, `/api/health` 200) · mốc ghi cuối của 15 log đã ghi để sáng/chiều 30/11 kiểm không có dòng mới (FU-469).

### 5.2 Rút lại (PRJ-RETRACTION-001) — `RL-054…RL-065`, ghi TẠI CHỖ GỐC + `docs/SO_RUT_LAI.json`

| RL | chỗ gốc | câu đã công bố | đúng là (đo tiến, dữ liệu tới 28/11) |
|---|---|---|---|
| 054 | `KE_HOACH_DON_DEP_20261126.md:20` (V11200) | «bộ chọn K10/K13 MB cộng phiếu thô 31% vs official 24%» | 31% là SEL_BASE, 24% gộp cửa sổ khác; cùng ngày official = K10 = 28,0% |
| 055 | `DAO_SAU_LICH_SU_20260821.md` §B1 (V11101) | «… Chưa từng chạm +5pp ⇒ đóng H» | vế B ĐÃ vượt +5pp ở hai mốc (thước đăng ký); vế A không đạt ⇒ mốc là «chưa được phép kết luận» |
| 056 | như trên | «/choi 22,9 % · laneV2 28,6 % · laneV3 17,1 % · AE 8,6 %» | chia 35 cho mọi vế; n hợp lệ ⇒ 24,2 / 30,3 / 23,1 / 10,0% |
| 057 | CHANGELOG + SSOT §V10733 + §V10732 (19/06) + archive | «MN (edge bền) … CONS_FREESHADOW BT 48.2% / song 72.7% (+8.2pp)» · `REAL_EDGE_MN` · «cạnh THẬT bền» | số trong cửa sổ chọn; chạy thật 4 ô dưới mức |
| 058 | CHANGELOG + SSOT §V10803 (15/07) | «BIAS THẬT phát hiện … đuổi số vừa nổ hôm trước» | z −0,66, không lặp lại (−0,7pp) ⇒ nghi vấn, không phải «thật» |
| 059 | CHANGELOG §V10737 (+ §V10737.1) + §V10736 + SSOT + archive (23/06) | «MT … +109.8M, ROI +21.6%» · «MN … +84.3M» · «MN … +83.4M» · «MB … +35.45M» · «+35.5M» · «MB … +47.65M» | cùng ứng viên lúc công bố (lane NỘI BỘ), đo tiến 158 ngày: MT −59,1tr (bác z −3,65) · MN cap 2 −45,7tr · MN top 3 −16,5tr (hai ứng viên MN: ≥112/124 ngày chơi chỉ còn card — lane MN_ADAPTIVE ngừng 05/07) · MB top 3 −82,6tr (vế «hơn OFF_LO2 (+15.1M)» sai chiều) · MB cap 2 −8,2tr (so cạnh z −1,88, n 158 < n cần 350 ⇒ chưa được phép kết luận; vẫn rút vì là số trong cửa sổ chọn) |
| 060 | CHANGELOG + SSOT §V10730-PB (18/06, `LIVE_PROVEN`) | «EV-gate net +30M / max-lose-streak 3 / sạch (tốt nhất)» | đo tiến −136,2tr; chuỗi lỗ 3 do ngày nghỉ; cỡ ROI +18,6% bị bác |
| 061 | SSOT §V10744 (24/06) | «Rescue patterns … MN rescue: LSTM/Gemini Flash/…» | 42% lượt «cứu» không nhân quả; đo tiến = ngẫu nhiên |
| 062 | CHANGELOG + SSOT §V10789 (09/07) + công khai V10789 | kết luận K13 recency (MN/MT) là «lớp lấy được tín hiệu tốt» · khuôn «MN 45/45/47%» | số backfill đúng nhưng trong cửa sổ chọn, chỉ so official («37%>30%» = nền +2,3 điểm %); ra ngoài cửa sổ K13 MT 30,8% < nền; số giữa là official — K10 MN 38,3% |
| 063 | CHANGELOG + SSOT §V11009 (06/08) + archive FU-297 + công khai V11009 | «mới 21/28 ngày forward, và `v10801_ml_mark_ab_daily` **đứt 05–06/08**» · «bảng đứt 2 ngày» · «Thiếu 05/08 và 06/08» | không đứt ngày nào, tới 06/08 đủ 23/28 liên tục; đính chính ở V11010–V11011 nhưng chưa gắn tại chỗ gốc |
| 064 | SSOT §V10821 + CHANGELOG §V10821/§V10822 (18/07) + archive + công khai V10821–V10824 | «THẮNG BUNDLE +5.7→+11.6pp» · «(60d GẦN: +10/+8.3/+15pp)» · «leak-safe» | union MRE sau giờ xổ (V10874: thổi phồng ~+12pp); lane trước giờ xổ −0,26pp |
| 065 | CHANGELOG + SSOT §V10730-PA / PA.1 (18/06, `LIVE_PROVEN`) + archive + công khai V10730 | «MT T2 phụ +151% … CN→song thủ(+318%)» · «Live T5» | n ~13/thứ; đo tiến: ngày khuyến song thủ số phụ −12,6% vs ngày không khuyến +11,1% — ngược chiều luật |

Không quyết định official nào dựa trên 12 số này (kiểm trình tự thời gian từng mục — RM-17). Ba số là luồng số CHƠI / khuyến cáo cho owner lúc owner
còn đặt tiền thật (tới 01/08, V10945; dừng từ 01/08 — QD-013): lane TOTAL-V2 (RL-064), BẢNG NÊN CHƠI song thủ (RL-065), panel «số để chơi» (RL-057)
— trong kho không có bằng chứng owner đã đặt theo chúng. Nhãn còn trong mã/giao diện
(`main.py:13376` «Edge bền: MN» · `monitoring.html:2398/4840/4854` · docstring `_v10803:10`) ⇒ gỡ ở G4 qua demo (FU-475). Ghi bằng `_v11217_rut_lai.py`
(chỉ CHÈN, không sửa chữ cũ — bản cũ = bản mới bỏ dòng chèn, máy kiểm): 77 ghi chú tại chỗ gốc (47 trước cài — commit `d87baf6` 19:49 — + 30 «đã dừng» sau cài 22:49) + 20 dòng PLAYBOOK + 12 mục sổ rút lại. Kiểm chéo BA lượt, chỉ đọc: lượt 1
(5 agent) bắt 22 chỗ — sai trình tự mệnh đề «quyết định đã dựa vào» (V10789 · V10730), trích chưa đúng nguyên văn (V10789 · V10733 · V10737/V10736 —
MN mục V10736 là «+83.4M» chứ không phải «+84.3M»), ghi *đã dừng lịch* khi crontab CHƯA đổi (RM-12), ngày «đứng ở 28/11» (lượt 22:30 tối nay vẫn
chạy), V10801 dẫn sai bản đính chính (V11010, không phải V11011), lý do `_v10829` còn chạy — đã sửa hết và tách ghi chú «đã dừng» sang lượt SAU khi
cài; lượt 2 (3 agent) bắt 37 chỗ — chủ yếu RL-059: số đo tiến ghép nhầm ứng viên (bản lane hiển thị thay cho lane NỘI BỘ lúc công bố — MN −75,1/−48,6 → −45,7/−16,5tr · MB −32,0/+19,6 → −82,6/−8,2tr), thiếu chỗ gốc (bản công khai V11200/V11009, archive, tiêu đề §V10821), mệnh đề «quyết định đã dựa vào» ghi *không có quyết định tiền thật* trong khi QD-013 có SAU câu sai (V10730 · V10730-PA · RL-060/065), dấu hiệu thiếu (+35.5M · phụ+151% · +318%); lượt 3 (3 agent) bắt 21 chỗ — phần lớn THIẾU chứ không sai số: vế đăng ký «MB candidate beats official», cảnh báo lane MN_ADAPTIVE ngừng 05/07, số dòng neo vào commit `7b756c0`, mệnh đề quyết định thiếu FINAL_REGION_PRESET, chỗ gốc archive / `AUTOMATION_STATE.json` / §V10823–24 / V11009 công khai, dấu hiệu RL-063; ba câu trích lệch (gạch nối «2-3» · cụm K13 phải là «lớp lấy được tín hiệu tốt» · *mục này* ở bản chèn SSOT); câu nháp *không có bằng chứng owner có hay không đánh song thủ* đổi thành điều kho có ghi (V10938 owner đánh bạch thủ · V10777). Sau lượt 3 không chạy thêm vòng agent — thay bằng phép đối chiếu MÁY: `_v11217_kiem_trich.py` — lượt đầu 164/180 câu trích có trong cùng một tệp nguồn, 16 không thấy (8 trích lệch chữ · 1 nguồn ngoài vùng quét · 7 chữ của agent đặt nhầm trong ngoặc trích) ⇒ sửa hết ⇒ lượt hai 169/169 (máy chỉ xác nhận câu có trong cùng một tệp nguồn, KHÔNG xác nhận đúng vị trí); bản công khai chạy thử qua cổng `_v11085 --tep` trên bản tạm: 18 tệp · 22 ghi chú · SẠCH (kho riêng ghi nhầm «17 tệp» — đã đính chính tại chỗ).

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| thử chặn RM-15 `THU_CHAN_V11217` (A–D) | ĐẠT (19:03) — nhưng KHÔNG phủ bước tải lên tệp (lỗ đã nêu ở mục 7) |
| kiểm trước cài (bước 0, chỉ đọc) | ĐẠT 19:50 và 22:49 |
| 8 bước cài | ĐẠT 22:49 (lượt 22:47 dừng đúng ở phép kiểm sha) |
| `_v10647` sau cài | 13/13 OK |
| `_v10900` sau cài | 26 phép · lệch 1 (C25 — có từ trước G2a) |
| sổ quyết định `_v10920` | không mục nào TRÔI · 1 «không kết luận được» do DB local cũ (RM-01), không phải trôi |
| kiểm chéo quyết định × quyết định `_v11034` | SẠCH (87 mục) |
| bốn mặt version `_v11062 --kiem` | ĐẠT |
| cổng rút lại `_v11085 --tep` | SẠCH — trên bản đã chèn của 18 báo cáo cũ (trước khi ghi) và trên các tệp của báo cáo này |
| cổng cửa sổ chọn `_v11088 --tep` | trên các tệp của báo cáo này (kết quả ở `CONVERSATION_CONTEXT` mục 4) |
| đối chiếu MÁY câu trích (`_v11217_kiem_trich.py`) | kho riêng 170/170 · báo cáo này: ở `CONVERSATION_CONTEXT` mục 4 |
| quét lộ thông tin (IP · đường dẫn máy chủ · ssh · bảng quản trị máy chủ · email · khoá) | 0 chỗ (ở `CONVERSATION_CONTEXT` mục 4) |
| cổng báo cáo `_v10921` ① toàn dải · ② V11217 | chạy SAU khi đẩy — kết quả ở `CONVERSATION_CONTEXT` mục 4 |

> **ĐÍNH CHÍNH (29/11 ~23:20):** lượt 2 CHƯA đẩy — mới gắn **17/22** ghi chú rút lại trong **15/18** báo cáo cũ. 5 ghi chú trong 3 tệp (payload V10803 · REPORT + CONVERSATION_CONTEXT V11009) bị cổng cửa sổ chọn chặn vì chữ CŨ của chính các tệp đó; việc nới miễn trừ của cổng để owner quyết (kho riêng FU-480). Lời rút lại RL-058 và RL-063 vẫn đầy đủ ở `evidence/rut_lai_RL054_RL065_V11217.md`.

## 7. Vướng vấp

- **Lời rút lại sai ở lượt viết đầu** — 22 chỗ (lượt 1) rồi 37 chỗ (lượt 2). Nặng nhất: số công bố của Output Lab ngày 23/06 tính bằng lane NỘI BỘ, em ghép
  với hàng cùng tên trong bảng đo dùng lane HIỂN THỊ (từ V10737.3) ⇒ 4/5 số «đúng là» sai, có số còn trông như vẫn lời (MB +19,6tr thay vì −8,2tr); và một mục
  rút nhầm câu ĐÚNG («dương duy nhất tại MN +2.3M» đúng — phần sai là khuôn «MN 45/45/47%» và kết luận «lớp tín hiệu»). Đã sửa hết trước khi ghi.
- **Lượt kiểm 3 vẫn bắt 21 chỗ** — phần lớn là THIẾU (chỗ gốc trong archive / `AUTOMATION_STATE.json` / bản công khai V11009, vế đăng ký «MB candidate
  beats official», cảnh báo lane MN_ADAPTIVE ngừng 05/07 nên hai ứng viên MN gần như chỉ còn card), cộng 3 câu trích lệch chữ. Em dừng vòng agent ở lượt 3
  (anh đã phàn nàn phần rút lại kéo dài) và thay bằng phép đối chiếu MÁY: còn 16 câu «» không có nguyên văn trong nguồn — 8 trích lệch chữ (vd *Đóng H* thay
  vì «đóng H», hai ngưỡng đăng ký em tự dịch sang tiếng Việt thay vì giữ nguyên văn tiếng Anh), 1 tệp nguồn nằm ngoài vùng quét, 7 là chữ của chính em đặt
  nhầm trong «» như thể trích. Sửa hết ⇒ 169/169. Máy chỉ xác nhận câu CÓ trong cùng một tệp nguồn, không xác nhận đúng vị trí.
- **Dẫn sai mốc tiền thật:** em viết *không có quyết định tiền thật (QD-013)* cho các số tháng 6–7, nhưng QD-013 chỉ dừng tiền thật từ 01/08 — trước đó anh vẫn
  đặt. Đã viết lại thành: trong kho không có bằng chứng anh đã đặt theo các số đó.
- **Ghi *đã dừng lịch* khi crontab chưa đổi** — bắt ở lượt kiểm 1; tách ghi chú thành hai lượt (trước cài / sau cài).
- **Im lặng lâu với anh** trong lúc sửa lời rút lại — anh phải hỏi lúc 18:53. Từ đó báo 20–30 phút một lần.
- Cổng ghi an toàn `_v11019` bắt 8 chỗ `open(...).write(...)` trong script thử chặn ⇒ sửa sang `with open`, chạy lại thử chặn RM-15 trên bản cuối (19:03: ĐẠT).
- Heredoc làm hỏng `\n` **hai lần** trong ngày (đúng bẫy đã ghi bộ nhớ — lần hai lúc ~19:45 trong một script vá phụ) — cả hai lần phép kiểm/biên dịch chặn
  trước khi ghi, không hỏng tệp; sửa lại bằng công cụ sửa tệp.
- Chạy lại công cụ chèn sau khi đã ghi thì báo `neo … gặp 2 dòng` (chính ghi chú vừa chèn trích lại câu neo) — sửa phép đếm neo bỏ qua dòng ghi chú V11217;
  chạy lại = 0 thay đổi (máy kiểm).
- Tìm chuỗi thô ra nhiều chỗ trùng ngẫu nhiên («2.3M» khớp «+22.3M», «leak-safe» nghĩa khác) — phân loại từng chỗ bằng mắt trước khi chèn (RM-09).

## 8. Gỡ về

- **Crontab:** chạy công cụ khôi phục `_v11213_crontab_g2.py --khoi-phuc <bản sao lưu 22:49:04> --ghi` (đường dẫn bản sao lưu ghi ở kho riêng
  `CHANGELOG § V11217`) — đưa về đúng 73 dòng chạy cũ; công cụ tự kiểm đọc lại.
- **Guard:** chép lại `_v10647_system_health.py` từ bản sao lưu `.pre_v11217` (kho riêng ghi đường dẫn).
- **Ghi chú rút lại:** chỉ CHÈN, không sửa chữ cũ ⇒ gỡ = bỏ đúng các dòng chèn (máy đã kiểm «bản cũ = bản mới bỏ dòng chèn»); sổ rút lại: bỏ 12 mục
  RL-054…065 — KHÔNG khuyến nghị (các số đó sai thật).
- Không bảng / tệp / log nào bị xoá ⇒ không cần khôi phục dữ liệu.

## 9. Theo dõi tiếp

| việc | ai chặn | ở đâu / hạn |
|---|---|---|
| **FU-469** — kiểm SỐNG sau cài: 15 log không có dòng mới · `system_health` 13 phép không WARN giả · `_v10900` 30/11 không lệch MỚI · sổ quyết định 0 TRÔI | agent | kho riêng `docs/FOLLOW_UP_TRACKER.md` · 01/12 |
| **FU-475** — G4 + G2b: nhóm B 12 script (gồm `_v10829`) + 17 job trong service + nhãn «đã dừng» panel + gỡ nhãn đã rút lại trong mã/giao diện (qua demo) | **owner** (Câu 1) rồi agent | như trên · 06/12 |
| **FU-477** — kết quả tổng kết tháng G6 chưa có người đọc: nối vào briefing đầu phiên trước lượt đầu 01/12 20:30 | agent | như trên · 01/12 |
| **FU-478** — thước `_v11212.bundle()` chỉ lọc giờ tạo bundle | agent | như trên · LX |
| **FU-479** — `training_history` hai quy ước giờ ⇒ bổ sung §55 | agent | như trên · LX |
| **FU-273** — nơi 1 (`_v10737`) đã dừng; nơi 2–3 cùng G4 | agent | như trên · 06/12 |
| C25 `_v10900` (gpt-oss-120b/MB thiếu trace) — có từ trước G2a | agent | đọc lượt 18:05 ngày 30/11 |
| **Tổng kết TOÀN BỘ hệ thống từ lúc cài đặt + đề xuất hệ thống cuối** (lời anh 19:15 · 19:23 · 19:28) — kiểm kê 8 lĩnh vực + 5 lĩnh vực bổ sung (học lại · tiêu chí/cơ chế · Notion chỉ đọc · mã/job/bảng · tài liệu/luật) + dòng thời gian 10 giai đoạn, rồi phản biện độ đủ | agent (đang chạy) | bản riêng V11218, báo cáo công khai riêng |
| Câu 1 · theo dõi giấy · FU-453 · G5 · một việc vận hành máy chủ (kho riêng) | **owner** | như V11216 mục 4.3 |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | duyệt gói GỌN (QD-085, 12:06 — nguyên văn ở mục 2); đòi báo cáo chi tiết trên GitHub (13:26); hỏi tiến độ + kết quả hôm nay (18:53); hỏi mục tiêu cuối (19:10); đòi tổng kết TOÀN BỘ từ lúc cài đặt — phương pháp · prompt · cơ chế · luật soi cầu · model · học lại · tranh luận · thử nghiệm · lịch · lane test theo từng giai đoạn — rồi đề xuất hệ thống cuối (19:15 · 19:23 · 19:28) | kho riêng `docs/SO_TUONG_TAC_OWNER.md` (dòng 29/11 ~12:06 · ~13:26 · ~18:53 · ~19:10 · ~19:15 · ~19:23 · ~19:28 + dòng đính chính giờ) |
| `CODE_DID` | 10 phán quyết (không phép nào ĐẠT); crontab 73 → 52 dòng chạy lúc 22:49; guard `_v10647` 13 phép; 12 số rút lại | `evidence/phan_quyet_dot2b_V11217.md` · `evidence/rut_lai_RL054_RL065_V11217.md` · kho riêng `docs/g2_20261129/dot2b/` |
| `DOC_SAID` | 12 câu đã công bố (6/2026–11/2026) nói có lợi thế / có tín hiệu / «tốt nhất» — đo tiến bác | chỗ gốc từng câu ở `evidence/rut_lai_RL054_RL065_V11217.md` |

**Lệch:** `DOC_SAID` (12 câu) ≠ `CODE_DID` (đo tiến) ⇒ đã rút lại tại chỗ gốc. `OWNER_SAID` (QD-085 G2) = `CODE_DID` sau lượt cài — trừ `_v10829` giữ tới G4
theo kế hoạch V11216.

**TanPhatAI cần làm:** ghi nhận G2a ĐÃ CÀI 22:49 29/11 (15 script / 23 dòng cron nhóm A dừng · 52 dòng còn chạy · G6 tổng kết tháng + kiểm nguồn năm đã cài) và 12 mục rút lại RL-054…065 — mọi trang/tài liệu còn trích các số đó phải đọc kèm sổ rút lại; theo dõi FU-469 (kiểm sống 30/11: 15 log không có dòng mới · `_v10900` lượt 18:05 không lệch MỚI), FU-477 (kết quả G6 phải có người đọc trước 01/12 20:30), FU-475 (G4 / G2b chờ Câu 1). Code đi trước tài liệu ở MỘT chỗ: đường tải lên của `_v11217_cai_g2a.py` sửa lúc 22:48 ngay trong lượt cài — đã ghi ở mục 7 và kho riêng `CHANGELOG § V11217`; không có lời owner mới sau 19:28 nên sổ tương tác không thêm dòng.
