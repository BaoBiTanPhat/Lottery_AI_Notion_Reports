# V11222 — Câu D «sửa cho đúng» đã cài theo QD-089: combo-super chỉ gộp câu trả lời chính thức · prompt AI gỡ Knowledge Base cũ · LSTM hết rò đáp án · meta/xgb/rf hết lệch đặc trưng · smart-ensemble đúng nhãn · trọng số thống kê theo luồng (FU-506)

> **Phiên bản:** V11222 (kho riêng `d9df0ee`) · **Ngày:** 02/12/2026 09:13 → ~10:00 ICT · **governance_seq:** 536 ·
> **Tầng (RM-12):** Câu D `CODE_PUSHED` + `DEPLOYED` (restart 09:31:03) — `RUNTIME_PROVEN` CHƯA (chờ lượt thật: miền Trung 16:42 · miền Bắc ~17:30
> / 17:42 ngày 02/12 · 05:00 ngày 03/12) · số đo `REPORT_PROVEN` (bản sao tách rời dịch vụ + DB máy chủ chỉ đọc, có script).
> **Bằng chứng:** `evidence/` (bản lọc).

## 1. Tóm tắt

- **Câu D đã chạy thật** (owner duyệt 01/12 23:46:12 — QD-089 (3): «làm gói sửa cho đúng sau G4, mỗi phần chạy khô trước»). Năm phần, mục đích
  là hệ **làm đúng điều mã viết** — KHÔNG nhằm trúng hơn (QD-085: nguồn xổ không có quy luật khai thác được):
  **D-1** combo-super chỉ gộp **câu trả lời chính thức đã lưu** của 3 model được chọn (hết tự gọi lại AI, hết tự chạy lại ML, bỏ chèn số «luật đào») ·
  **D-2** prompt AI gỡ khối Knowledge Base 26/04 + mục «RULE TAILS» + ngưỡng tự mâu thuẫn (prompt ngắn đi ~14,5%) ·
  **D-3** LSTM hết **rò đáp án** (lúc học đọc kết quả của chính ngày đích) · meta/xgb/rf dựng đặc trưng **đúng như lúc học** · smart-ensemble so
  đúng nhãn model · **D-4** trọng số thống kê ghi đè **theo luồng** (hết rò giữa các miền — FU-506).
- **Chạy khô tích hợp cả gói trên bản sao: 10/10 phép đạt** (09:15 → 09:20) — gồm hai phép thử hai chiều: rò LSTM (mã cũ RÒ · mã mới SẠCH) và đua luồng
  FU-506 (mã cũ TRƯỢT · mã mới ĐẠT); combo phát lại 0 lượt gọi hãng; prompt dump từ hàm phục vụ quét 4 thứ SẠCH.
- **Cài 09:29 → 09:34, một restart 09:31:03**, 24 job, 0 Traceback, học lại **chỉ LSTM**, 4 bảng khoá dòng cũ nguyên vẹn. Cài ở **khung hợp lệ gần
  nhất** thay vì 19:30 agent tự hẹn — theo lời owner 01/12 18:42:34 «tiến hành xử lý luôn nếu đã quyết».
- **Số official sẽ khác bản cũ ở một số ngày** (đo trên tháng 11, so với số chạy thật đã lưu): phần ML bạch thủ đổi 38/90 miền-ngày · phần combo 8/90 —
  hai phép riêng, không cộng. Đây là **tính đúng**, không phải trúng hơn.
- **Đóng 2 mục đến hạn hôm nay** bằng dữ liệu thật sáng 02/12: FU-487 (hết báo đỏ giả 05:05) `CLOSED_PASS` · FU-483 (combo gọi được model OpenRouter)
  `CLOSED`. FU-484 (cổng phiếu miền Bắc) kiểm sau lượt 17:58 tối nay.

## 2. Owner yêu cầu gì (nguyên văn)

Giờ là **giờ máy lúc gửi** (bản chép phiên Claude Code). Đủ ở `docs/SO_TUONG_TAC_OWNER.md` (kho riêng).

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 01/12 23:46:12 | *"ok em làm theo khuyến nghị nha em , duyệt nhé em"* (⇒ QD-089 — phần Câu D thi hành ở bản này) | XÁC_NHẬN | Câu D ĐÃ CÀI 09:31 02/12 |
| 02/12 09:13:33 | *"em tiến hành tới đâu rồi ?"* | HỎI | ĐÃ trả lời + làm |

Cách đọc 09:13:33: agent báo G4 xong ~07:45 rồi **dừng**, chưa bắt đầu chạy khô Câu D như đã hứa ⇒ owner phải hỏi. Trả lời thật (G4 sạch, Câu D chưa bắt
đầu) rồi làm ngay. Lời owner 01/12 18:42:34 (*«Vấn đề anh cần em xem thật kỹ và tiến hành xử lý luôn nếu đã quyết , kéo dài làm gì cho mất thời gian và
mệt mỏi»* — QD-088) là căn cứ để cài ở khung gần nhất thay vì hẹn 19:30.

## 3. Đào bới / phát hiện

1. **G4 lúc 09:14 (chỉ đọc):** dịch vụ giữ PID từ restart G4 07:22:31 · 0 Traceback · watchdog đúng nhịp · bảng lane / đo bóng không dòng mới sau 05:20 (máy
   dừng đúng).
2. **Chạy khô tích hợp 10 phép** (bản sao tách rời dịch vụ, nền = mã G4): K0 sha 9 tệp · K1 đăng ký 24 job (cũ = mới) · K2 nạp `main` với DB bản sao · K3 rò
   LSTM: mã cũ lệch ô [16, 22, 23, 24, 25] khi đổi kết quả ngày đích, mã mới 0 ô · K4 đua luồng: mã cũ 9/13 lượt miền Nam tính điểm bẩn khi backtest miền
   Trung chạy song song, mã mới 0/14 · K5 học lại chỉ LSTM ~30 s/miền · K6 4 ML × 3 miền ra đủ số · K7 combo 01/12: 0 lượt gọi AI, 0 lượt ra mạng, thử chặn
   đạt · K8 prompt 9 bản (3 miền × 3 AI) dump từ hàm phục vụ: 451.287 → 386.037 ký tự (−14,5%), dấu vết thứ đã gỡ 44 lần / 31 loại → 0, mệnh lệnh treo
   «📊 KNOWLEDGE BASE» · «🎯 RULE TAILS» → không còn · K9 sinh lại bundle 01/12 ba miền không lỗi.
3. **AUC LSTM tụt sau học lại là ĐÚNG:** miền Trung 0,5474 → 0,5132 (bộ nhật ký học cảnh báo «AUC tụt» ở ngưỡng −0,02). AUC cũ phồng vì lúc học các ô
   16 và 22–25 đọc kết quả của chính ngày đích; ghi chú này đã ghi kèm vào nhật ký học để người đọc sau không báo động nhầm. Mọi AUC quanh 0,50 — không
   model nào hơn ngẫu nhiên (V11206 · V11212).
4. **Sáu mặt luật có câu sẽ thành SAI sau D-1** (§60 — soi trước sau): khối «Cơ chế thật» của §59 ghi «Cả 4 ML LUÔN CHẠY ở Phase 1 để theo dõi shadow» ·
   «Chỉ model được chọn mới bị gọi API» · «MIN_MAU_DU_TUYEN … mới được dự tuyển». Khối này giống hệt ở 4 mặt sửa tay ⇒ sửa cùng lượt, sinh lại 2 mặt
   máy sinh.
5. **Bảy phép máy mới cho QD-089 (Câu D) phải thử hai chiều (RM-15):** trên mã mới 7/7 ĐẠT, trên mã đang chạy trước cài 7/7 TRƯỢT. Lần chạy đầu một phép
   trượt **sai lý do** (thư mục thử thiếu khoá phiên nên nạp module lỗi) — sửa cho cả hai bên cùng khoá giả, chạy lại thì trượt đúng lý do (thiếu hàm).
6. **Nhật ký prompt cho thấy combo cũ tự gọi lại hãng:** mỗi miền-ngày có 4–5 lượt AI thay vì 3 (ví dụ miền Nam 02/12: 3 lượt chính thức + 1 lượt
   gpt-oss-120b lúc 05:16 của combo). Nhật ký không ghi «ai gọi» ⇒ phép kiểm sống dùng **số lượt AI mỗi miền-ngày phải đúng bằng roster (3)**.
7. **Sau D-3, điểm thống kê mà meta/xgb/rf dùng tính bằng hàm dựng chung, trọng số MẶC ĐỊNH như lúc học** — không còn dùng trọng số học theo miền ⇒
   rò FU-506 không còn chạm được số ML; D-4 giữ đúng các chỗ còn gọi `run_full_analysis` (khối thống kê trong prompt AI). ⇒ Phép kiểm FU-506 ghi ở báo
   cáo V11221 mục 9 («điểm thống kê lượt 05:00 khớp trọng số đúng miền») **không còn là phép đúng** — thay bằng «điểm lưu = điểm tính lại bằng hàm dựng
   chung». Thử phép mới trên dòng do mã cũ tạo: trượt cả 3 model (lệch 7,9 / 9,7 / 1052) ⇒ phép phân biệt được.
8. **Ba mục đến hạn 02/12** (từ V11220): FU-487 — nhật ký bộ sức khoẻ mỗi giờ in một dòng tổng; dòng CRITICAL cuối là lượt 05:05 ngày 01/12 (trước sửa),
   28 lượt sau đó đều «ALL OK» (gồm 05:05 sáng nay) · FU-483 — combo miền Nam 02/12 05:16 chọn gpt-oss-120b và nhận số, không lỗi; miền Trung / Bắc chạy
   sau Câu D-1 nên không còn đường gọi để đo · FU-484 — lượt miền Bắc đầu tiên tắt cổng phiếu là 17:42 tối nay.
9. **Số hiệu V11222:** cổng cấp số báo «đã dùng» — nơi khai duy nhất là các tệp công cụ `_v11222_*.py` của chính Câu D (số giữ chỗ từ V11220/V11221);
   CHANGELOG / sổ theo dõi / kho công khai / git log chưa có ⇒ không va chạm.
10. **FU-495 (khung đầu /monitoring) không đi cùng:** bản V11221 ghi «đi cùng lần restart của Câu D», nhưng gói đã chạy khô không gồm `main.py` ⇒ thêm
    vào là cài bản chưa chạy khô. Làm riêng trước hạn 09/12.

## 4. Hướng xử lý và vì sao chọn

- **Một gói, một restart, đúng bản đã chạy khô:** công cụ cài từ chối nếu sha tệp local khác manifest chạy khô, hoặc tệp trên máy chủ không phải bản cũ đã soát.
- **Học lại CHỈ LSTM:** đặc trưng LSTM đổi ⇒ bắt buộc học lại; dữ liệu học của meta/xgb/rf không đổi ⇒ không học lại giữa tuần (không dùng lệnh học lại
  cả 4 model).
- **Cài ở khung gần nhất (09:29), không đợi 19:30:** mốc 19:30 là agent tự đặt để «xem G4 qua chuỗi miền Trung / Bắc trước»; kiểm hôm sau của G4 (bảng
  lane không dòng mới · guard 18:05 · nhãn ngày) không bị Câu D che, còn owner đã nói rõ không muốn kéo dài việc đã quyết.
- **Sổ quyết định ghi SAU cài:** phép máy của QD-089 chạy trên mã đang phục vụ — ghi trước cài sẽ báo TRÔI giả.

## 5. Đã làm gì (CODE_DID)

| phần | TRƯỚC | SAU | KIỂM |
|---|---|---|---|
| D-1 `combo_super.py` | tự hỏi lại AI (phần AI khác câu chính thức 136/150) · tự chạy lại 4 ML không có dữ liệu cùng ngày (miền Bắc lệch 195/244) · đọc sai khoá xác suất meta/lstm · ép chèn số luật đào · sàn 5 lượt không áp ở nhánh chọn thật | đọc dòng chính thức đã lưu (cùng ngày, cùng miền, không shadow, không trễ hạn) của 3 model được chọn; nhóm đủ 5 lượt xếp trước | phát lại 02/11 → 01/12 (toàn bộ 90 miền-ngày, không chọn cửa sổ — PRJ-SELECTION-WINDOW; số ngày ĐỔI SỐ, không phải tỉ lệ trúng): số combo đổi 87/90 · bạch thủ official đổi 8/90 · 0 lượt gọi hãng |
| D-2 `gpt_analyzer.py` | SP-4.4 · RR-16.5 · PB-20.1 · Knowledge Base 26/04 (gán nhầm 229 dòng đài miền Trung thành miền Nam) · mục 11 trỏ vào khối có mặt 0/180 lượt | SP-4.5 · RR-16.6 · PB-20.2 | quét 4 thứ SẠCH (01/12 và 02/12) · cổng prompt mồ côi CHẶN → ĐẠT |
| D-3 LSTM (`lstm_data_builder.py` · `lstm_predict.py`) | ô 16 và 22–25 lúc học đọc kết quả ngày đích · lúc dự đoán ô 16 = 0 ⇒ «#1 trùng hôm qua» miền Nam 69% · miền Trung 52% số ngày | một hàm dựng đặc trưng cho cả học lẫn dự đoán, chỉ ngày trước ngày đích | phép rò hai chiều · học lại 3 miền |
| D-3 meta/xgb/rf (`meta_data_collector.py` · `meta_predict.py`) | lúc dự đoán dựng lại đặc trưng khác lúc học (lệch 15 cột) | một hàm dùng chung | lệch 15 → 0 cột |
| D-3 `scheduler.py` (smart-ensemble) | luật «WR trội» so nhãn cứng ⇒ áp ngược 19 lần từ 01/09 | khoá thật của cặp đang chọn | vá +5/−2 dòng trên bản G4 · 24 job |
| D-4 `statistical_analyzer.py` · `weight_optimizer.py` | backtest thay hàm tính điểm của cả tiến trình | ghi đè theo luồng | đua luồng hai chiều |
| học lại | — | chỉ LSTM: miền Nam 0,5081 → 0,5057 · miền Trung 0,5474 → 0,5132 · miền Bắc 0,5072 → 0,5097 | checkpoint trước học (gỡ về được) |
| sổ + luật | — | QD-089 += 7 phép máy + `thi_hanh_cau_d` · §59 khối «Cơ chế thật» đủ 6 mặt · bốn mặt version (seq 536) · sổ theo dõi · sổ tương tác | bộ kiểm sổ: không mục nào trôi (QD-089 10/10) · cổng sổ mục: không mục nào mất |

Cài (`_v11222_cai_cau_d.py --cai`): bước 0 kiểm trước ĐẠT → tải 9 tệp (sha từng tệp = manifest) → học lại chỉ LSTM → **một** restart 09:31:03 → PID mới ·
24 job · 0 Traceback · trang quản trị chưa đăng nhập ⇒ 401 · dòng log G4 còn → sha 9 tệp trên máy chủ = bản mới · 4 ML × 3 miền dự đoán thử 03/12 (không
lưu) 12/12 · bộ sức khoẻ 13/13 OK · cổng sống QD-027 ĐẠT → 4 bảng khoá: predictions 17.743 · final_bundles 832 · lottery_results 15.995 · model_daily_eval
17.582 dòng, sha dòng cũ trước = sau, không dòng mới. Xong 09:34.

## 6. Cổng kiểm

Chạy khô tích hợp 10/10 · kiểm trước bộ cài ĐẠT · lượt cài bước 0 → 5 ĐẠT (`evidence/cai_cau_d_dau_ra.txt`) · 7 phép máy QD-089 thử hai chiều 7/7 + 7/7
(`evidence/thu_kiem_code_cau_d_out.txt`) · bộ kiểm sổ quyết định: không mục nào trôi · cổng số hiệu KHỚP · cổng bốn mặt version ĐẠT · cổng sổ mục quản trị
ĐẠT · đồng bộ sáu mặt ĐẠT · cổng commit kho riêng ĐẠT ngay lần đầu · phép kiểm sống mới (`_v11222_kiem_song_cau_d.py`) thử trên dòng mã cũ: A/B/C trượt
đúng · cổng báo cáo ① toàn dải + ② V11222.

## 7. Vướng vấp

1. **Báo G4 xong (~07:45) rồi dừng**, không bắt đầu chạy khô Câu D như đã hứa trong cùng tin ⇒ owner phải hỏi «tiến hành tới đâu rồi» lúc 09:13. Bài học:
   tin «xong việc A, tiếp theo việc B» thì phải bắt đầu B ngay trong lượt, không kết thúc lượt ở đó.
2. **Một phép máy mới trượt sai lý do** ở lần thử đầu (thiếu khoá phiên ở thư mục thử ⇒ lỗi nạp module, không phải lỗi thiếu hàm) — đã sửa để cả hai bên
   cùng điều kiện; RM-15 đòi trượt ĐÚNG lý do, không chỉ trượt.
3. **Tiến trình con trên Windows in theo bảng mã console** ⇒ lỗi giải mã — ép UTF-8 hai chiều.
4. **Phép kiểm FU-506 đã công bố ở V11221 mục 9 là phép sai sau D-3** (xem §3 mục 7) — ghi lại ở đây và ở sổ theo dõi FU-506; không phải số sai nên
   không mở mục rút lại.
5. **Một công cụ đếm ký tự xuống dòng báo 0 trên tệp có CRLF** (`grep` trong Git Bash) — không dựa vào nó; băm bỏ-CR mới là phép so.

## 8. Gỡ về

Chép lại bản cũ của 9 tệp (giữ sẵn trên máy chủ, đuôi `.pre_v11222`) rồi restart · model LSTM về checkpoint chụp ngay trước khi học lại · lệnh đủ in ở
cuối đầu ra lượt cài (chi tiết vận hành chỉ ở kho riêng). Sổ: hoàn lại commit V11222.

## 9. Theo dõi tiếp

- **FU-506** (hạn 03/12) — kiểm sống CẢ gói Câu D trên lượt thật, chỉ dòng tạo sau restart: miền Trung 16:42 (prompt + combo) · miền Bắc ~17:30 ML
  official + 17:42 (prompt + combo) · sáng 03/12 MT → MN 05:00 ML + MN 05:15 AI. Phép (`_v11222_kiem_song_cau_d.py`): A điểm thống kê ML = hàm dựng chung ·
  B combo trỏ đúng dòng chính thức + số lượt AI = 3 · C prompt PB-20.2 · D bundle 10 phiếu · E LSTM «trùng hôm qua» (ghi nhận). Đạt thì đóng FU-506 +
  FU-485 · 486 · 489 · 490 · 491 · 492 · 217 · 265.
- **FU-484** (hạn 02/12) cổng phiếu miền Bắc — kiểm bundle miền Bắc sau 17:58 tối nay.
- **FU-475** kiểm hôm sau G4 (guard 18:05 · bảng lane · nhãn ngày) — hạn 03/12.
- **FU-495** khung đầu /monitoring (sửa ở `main.py`) — làm riêng, chạy khô riêng, hạn 09/12 · **FU-496 → FU-505** như sổ theo dõi.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 23:46:12 «ok em làm theo khuyến nghị nha em , duyệt nhé em» (QD-089 (3) Câu D) · 02/12 09:13:33 «em tiến hành tới đâu rồi ?» · 01/12 18:42:34 «tiến hành xử lý luôn nếu đã quyết» (QD-088) | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` QD-088 · QD-089 |
| `CODE_DID` | 9 tệp Câu D (sha = manifest chạy khô) · học lại chỉ LSTM · một restart 09:31:03 (PID mới, 24 job, 0 Traceback) · 4 bảng khoá nguyên vẹn | `cai_cau_d_dau_ra.txt` · `v11222_manifest.json` · `chay_out.txt` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11222 · QD-089 (+7 phép máy) · §59 sáu mặt | `CHANGELOG.md` · `docs/CURRENT_TRUTH_SSOT.md` · `docs/FOLLOW_UP_TRACKER.md` · `CLAUDE.md` §59 |

**Lệch giữa các lớp (finding bắt buộc báo):** `DOC_SAID` ≠ `CODE_DID` — (1) §59 sáu mặt mô tả combo «chỉ model được chọn mới bị gọi API» trong khi từ D-1
combo không gọi hãng nào ⇒ đã sửa cùng lượt; (2) báo cáo V11221 mục 9 ghi phép kiểm FU-506 «khớp trọng số đúng miền» trong khi sau D-3 điểm ML dùng trọng
số mặc định ⇒ phép đúng là «khớp hàm dựng chung» (FU-506 ghi lại); (3) sổ theo dõi V11221 ghi FU-486 học lại bằng lệnh học cả 4 model, FU-495 «đi cùng
Câu D» — cả hai không đúng với lượt cài thật ⇒ ghi lại ở mục V11222 của từng FU.

TanPhatAI cần làm: đồng bộ V11222 (QD-089 Câu D đã thi hành · FU-506 SC0312 · FU-483 CLOSED · FU-487 CLOSED_PASS · FU-485/486/489/490/491/492/217/265
DEPLOYED_PENDING_LIVE_VERIFY) vào sổ của TanPhatAI; theo dõi kiểm sống Câu D chiều 02/12 + sáng 03/12 (FU-506) và FU-484 sau 17:58 tối 02/12.
