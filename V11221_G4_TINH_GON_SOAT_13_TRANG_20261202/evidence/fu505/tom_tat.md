# FU-505 · DO1012 — vì sao phát lại mã ML cũ không ra số đã lưu · và FU-506 (lỗi thật) — tóm tắt

**Ngày đo:** 02/12/2026, 05:40–06:06 · **cách đo:** chỉ đọc DB VPS (`mode=ro` + `query_only`), mọi phát lại chạy trên bản sao trong `/tmp`
(đã xoá sau khi đo) · **tầng (RM-12):** `REPORT_PROVEN` cho phần đo · FU-506 sửa ở `CODE_READY` (Câu D-4, chưa cài).

## Câu hỏi

Lượt chạy khô Câu D-3 phát lại mã ML đang chạy (mã cũ) trên 30 ngày (02/11 → 01/12). Kết quả không khớp số đã lưu: 3 model bảng khớp MN 75/90 ·
MT 23/90 · MB 4/90; LSTM khớp MN 12/30 · MT 16/30 · MB 25/30. Lúc đó còn hai nghi vấn: (a) có ngày tệp model đang phục vụ không phải checkpoint của tuần;
(b) lượt dự đoán lại MB 17:30 đọc kết quả MT khi bộ cào còn đang ghi. Nếu (b) đúng thì đường số official MB có lỗi thật.

## Kết quả

| phép | tệp | kết quả |
|---|---|---|
| (b) đua dữ liệu MB 17:30 | `p1_hash_doc_lai.py` → `p1_out.txt` | mỗi lượt dự đoán lại ghi băm đuôi MT nó đọc; tính lại từ bản cuối: **khớp 151/151** (04/07 → 01/12), sau KQ MN cũng 151/151 ⇒ **SAI** |
| ai ghi dòng ML official | `p2_ai_ghi_dong_ml.py` → `p2_out.txt` | MN/MT: `auto_daily` 05:00 · MB: `rerun_post_mt` ~17:30 (nguồn MT,MN, `clean`) |
| (a) sai tệp model | `p3_auc_model_phuc_vu.py` → `p3_out.txt` | AUC lưu trong từng dòng xgboost/rf **khớp tệp đã nạp 180/180** ⇒ **SAI** |
| phát lại cắt DB đúng giờ chạy | `p4_phat_lai_asof.py` → `p4_out.txt` · `pl_asof_cu.jsonl` | 10 ngày: LSTM MB 10/10 · MT 9/10 · MN 7/10; MT bảng 13/20; MN bảng 10/20; MB bảng 0/20 |
| so ứng viên MN 30/11 | `p7_so_ung_vien.py` → `p7_out_MN_20261130_xgb.txt` | cùng thứ tự ứng viên, khác **độ lớn điểm thống kê** (54: lưu 80,7 · tính lại 87,3) |
| thứ tự gọi trong tiến trình · bộ trọng số | `p8_trang_thai_tien_trinh.py` → `p8_out.txt` | thứ tự gọi không đổi gì; MN tính bằng **trọng số học của MT** ra đúng 80,7 · 75,3 · 78,0 · 72,3 |
| bộ trọng số nào, nhiều ngày | `p9_trong_so_nhieu_ngay.py` → `p9_out.txt` | khớp **0,0** với đúng một bộ: 03/11 · 12/11 · 20/11 cả 3 miền dùng trọng số **MN**; 25/11 MN, MT đúng miền, MB (17:30) dùng trọng số MN; 30/11 – 01/12 MN, MT, MB dùng trọng số **MT**; 02/12 05:00 đúng miền (tiến trình mới khởi động 01/12 19:30) |
| thử đua luồng (RM-15) | `thu_dua_luong.py` → `thu_dua_luong_out.txt` | mã cũ **TRƯỢT** (8/12 lượt MN bẩn khi backtest MT chạy song song; hai backtest chồng nhau ⇒ hàm bị thay, điểm bẩn sau khi xong) · mã mới **ĐẠT** |
| mã mới có phụ thuộc kết quả ngày đích không | `p5_moi_asof_tab.py` → `p5_out.txt` · `pl_moi_asof_tab.jsonl` | 3 model bảng: cắt DB đúng giờ chạy = DB đủ (`pl_moi.jsonl`) **90/90, đủ 5 số** |
| số official đổi so với SỐ CHẠY THẬT | `p10_bundle_a0_b.py` → `p10_out.txt` · `p10_kq_A0.txt` · `p10_kq_B.txt` | bạch thủ MN 13/30 · MT 13/30 · MB 12/30 = **38/90**; song thủ 22 · 22 · 17 = **61/90**. Độ tin công cụ: A0 sinh lại = bundle lưu, bạch thủ MN 27/30 · MT 27/30 · MB 14/30 (luật bundle đổi 01/12: QD-087 · FU-484) |
| dòng thời gian một ngày | `p6_dong_thoi_gian_log.py` → `p6_out_20261130.txt` | 05:00 chạy MT → MN → MB; 17:30 dự đoán lại MB sau KQ MT |

## Gốc (ba, đều đo được)

1. **Phát lại dùng DB đủ kết quả.** Mã cũ đọc cả kết quả của ngày đang đoán khi DB đã có (đúng lỗi rò FU-486 sửa). Lúc chạy thật kết quả chưa có ⇒ số khác.
2. **FU-506 — lỗi thật trên đường official.** `weight_optimizer.backtest_with_weights` thay `statistical_analyzer.calculate_stat_score` cho **cả tiến
   trình** trong lúc backtest. Backtest này chạy **mỗi lần dựng prompt AI** (`format_condensed_stats`, dòng «ĐỘ TIN CẬY WEIGHTS»); 3 AI một miền dựng prompt
   cùng lúc ⇒ luồng khác tính bằng trọng số backtest, và hai backtest chồng nhau làm bản vá **dính lại** tới lần khởi động lại. Nhật ký vẫn in
   «Using LEARNED weights for <miền>» đúng miền vì bản vá đè trọng số **sau** bước nạp. Nguồn kích hoạt là dựng prompt AI.
3. **Luật bundle đã đổi 01/12** (đội AI QD-087 · tắt cổng phiếu MB FU-484) ⇒ sinh lại bundle tháng 11 bằng luật hiện hành không ra đúng bản lưu, nhất là MB.

## Sửa FU-506 (Câu D-4, chưa cài)

Ghi đè trọng số **theo luồng** (`statistical_analyzer._TRONG_SO_LUONG`, thread-local) thay vì thay hàm của cả tiến trình — `statistical_analyzer.py`
(sha bỏ-CR ea489fec984dc8e9) · `weight_optimizer.py` (c15efe4f56b89b24; thử đua luồng chạy trên bản 3dca0f98…, khác đúng chuỗi mô tả — chạy lại trên
bản cuối trong lượt chạy khô tích hợp Câu D). Mục tiêu **đúng**, không kỳ vọng trúng hơn (QD-085): trọng số nào cũng không tạo lợi thế, nhưng đường official
phải làm đúng điều mã viết và đo lại phải tái lập được.

## Tái lập

trong `<tệp tạm>` và có lệnh `xoa`. Bản số đầu ra nằm cùng thư mục.
