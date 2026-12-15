# REPORT V11377 — tối 15/12: FU-493 — xác minh chỉ đọc trên máy chủ 6 mục còn lại của sơ đồ phụ thuộc model (đủ 12/12) · sửa nhãn «lượt 04:00» (không cài)

**Ngày:** 15/12/2026 (22:1x–22:4x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 3 của bài TanPhatAI anh chuyển (QD-104 c):
«Trước khi đề xuất bỏ một model hỏng, lập sơ đồ phụ thuộc…». **Không cài gì, không đổi cơ chế đang chạy, không khởi động lại, không đổi số, không gọi AI.**
Máy chủ chỉ bị đọc: băm tệp mã · bảng thiết lập · crontab · DB mở chế độ chỉ đọc. Không ghi tệp nào trên máy chủ.

**Tầng (RM-12):** đọc trực tiếp thứ đang phục vụ (`RUNTIME_READ`), chỉ cho đúng 6 câu hỏi dưới đây. Tầng của D3 / D4 không đổi: vẫn **chưa cài**,
bằng chứng vẫn là `REPORT_PROVEN` trên bản chép (V11366 · V11376).

## 1. Tóm tắt

- Sơ đồ phụ thuộc model (V11370) có **12 mục «chưa xác minh»** ở §5. V11376 đã trả lời 6 mục bằng đọc mã kho. Bản này trả lời 6 mục còn lại
  (1 · 2 · 3 · 4 · 5 · 12) bằng đọc máy chủ, chỉ đọc. **Đủ 12/12.**
- **Mục 1:** 20/20 tệp mã trên máy chủ **trùng băm** bản trong kho (so sau khi bỏ CR). Mọi kết luận đọc mã của sơ đồ V11370, của V11376 và của biên
  bản học lại thật **áp được cho bản đang chạy**.
- **Mục 2:** bộ nối official V10883 **tắt** ở cả ba miền. Bảng thiết lập không có dòng nào của nó, nên công tắc đọc ra `OFF`.
- **Mục 3:** giờ thật theo thiết lập là:
  - lượt ML buổi sáng **05:00** · combo-super MN **05:15**;
  - AI MT 16:42 · AI MB 17:42;
  - học lại Chủ Nhật 02:00 · chấm 20:00.
  Giờ thật **khác giá trị mặc định trong mã** (04:00 / 04:15).
- **Mục 4:** 15/15 ngày (01/12 → 15/12), combo-super MN chạy **sau** dòng ML MN cuối cùng, cách khoảng 15 phút.
- **Mục 5:** bộ học lại có trong cron lúc 06:30 mỗi ngày, **không** `--force`. Job tuần 07:00 đã tắt (QD-095 A).
- **Mục 12:** 10 tuần có 11 khung học lại. Trong các khung đó **không có** dòng `predictions` hay `final_bundles` nào được tạo. Không lượt dự đoán nào
  đọc tệp model đúng lúc nó đang bị ghi.
- **Sửa nhãn:** sơ đồ V11370 và biên bản V11376 gọi lượt ML buổi sáng là «lượt 04:00». Đó là **tên đặt trong mã**; giờ chạy thật là **05:00**. Em đã
  chèn ghi chú **ngay tại chỗ đã công bố** (cả kho riêng lẫn kho công khai). Cơ chế không đổi. Không quyết định nào dựa trên giờ 04:00.
- **Không mục nào đổi khuyến nghị D3 + D4.**

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN | chỉ thị 3 (QD-104 c): làm nốt 6/12 mục chưa xác minh của sơ đồ phụ thuộc model, đọc chỉ đọc trên máy chủ |

Chỉ thị 3, nguyên văn (bài TanPhatAI, `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`): «thử D3/D4 và phục hồi khi học hỏng trên bản sao. Trước khi
đề xuất bỏ một model hỏng, lập sơ đồ phụ thuộc…». Từ 18:52:23 tới giờ anh chưa nói thêm lời nào. Tin của phiên Hermes («ok V11377 — phiên Hermes không
giữ và chưa định dùng số này») chỉ là chốt số V, không phải lời duyệt.

## 3. Đào bới / phát hiện

| # | soát | kết quả |
|---|---|---|
| 1 | mục 1 — băm 20 tệp mã máy chủ ↔ kho (bỏ CR hai bên) | 11 tệp sơ đồ nêu + 8 tệp em dẫn khi xác minh + `du-doan.html`: **20/20 khớp · 0 lệch** |
| 2 | mục 2 — bảng thiết lập, nhóm `official_connector` | 0 dòng ⇒ `read_switch` trả `OFF` cả ba miền (`_v10883_official_connector.py:119-127`) ⇒ nhánh `_apply_connector` (`main.py:10404`) không đổi xếp hạng |
| 3 | mục 3 — 8 giá trị giờ trong bảng thiết lập | `free_predict_time 05:00` · `ai_predict_mn_time 05:15` · `ai_predict_mt_time 16:42` · `ai_predict_mb_time 17:42` · `retrain_day sun` · `retrain_time 02:00` · `weight_optimizer_time 03:00` · `daily_eval_time 20:00` |
| 4 | mục 4 — giờ tạo dòng MN 15 ngày (`predictions`, không shadow) | ML MN 05:00:08 → 05:00:16 · smart-ml / smart-ensemble 05:00:06 → 05:00:13 · combo-super MN 05:15:39 → 05:17:18 · `combo_truoc_ML_cuoi` = False cả 15 ngày |
| 5 | mục 5 — crontab, dòng gọi bộ học lại / guard | `30 6 * * *` chạy `_v10646_retrain_guard.py` không `--force` · dòng job tuần 07:00 đã ghi chú tắt (QD-095 A, 04/12) · 25 dòng đang chạy |
| 6 | mục 12 — khung học lại lấy từ `training_history` | 11 khung: 10 khung Chủ Nhật 01:55 → 02:03 (12 dòng học mỗi khung) + 1 khung chỉ-LSTM 02/12 09:25 → 09:31 (3 dòng). Mọi dòng đều có `nguon` ⇒ đã là giờ VN, **không** cộng 7 (§55) |
| 7 | mục 12 — đếm dòng tạo trong khung (mở rộng 5 phút về trước) | `predictions` 0 · `final_bundles` 0 ở cả 11 khung |
| 8 | lưới 06:30 có từng học lại không | không: 11 khung đều là Chủ Nhật 02:00 hoặc lượt tay 02/12, không khung nào lúc 06:30 |
| 9 | nhãn «04:00» trong mã | nhật ký «ABORTING 04:00 batch» (`scheduler.py:6805-6812`) · khung `04:00_all_regions` trong sổ model · mặc định `'04:00'` (`scheduler.py:8657`) ⇒ «lượt 04:00» là **tên**, giờ chạy lấy từ thiết lập |
| 10 | các chỗ đã công bố dùng «04:00» như giờ thật | sơ đồ V11370 (nhiều chỗ, kể cả «mặc định 04:15» cho combo MN) · biên bản V11376 §4: «thiếu / hỏng tệp ML lúc 04:00 dừng cả lượt ML ba miền» |

**Giới hạn của phép đo:**

- Mục 4 chỉ đo **15 ngày**. Trong 15 ngày đó lượt ML không bị huỷ lần nào, nên chưa có ngày nào cho thấy combo MN chạy khi thiếu dòng ML. Ca đó sơ đồ §3
  đã mô tả bằng mã: combo vẫn chạy lúc 05:15, chỉ với AI.
- Mục 12 chỉ đo **10 tuần**, và chỉ đếm dòng **được tạo** trong khung. Lượt dự đoán đọc tệp model mà không ghi dòng thì phép này không thấy. Khoảng
  cách giờ (học lại xong 02:03, lượt ML 05:00) mới là lý do chính để coi hai việc không chồng nhau.

## 4. Hướng xử lý và vì sao chọn

**Chỉ đọc, chạy một lần, không để lại gì trên máy chủ.** Cả 6 câu hỏi đều trả lời được bằng cách đọc: băm tệp, đọc bảng thiết lập, đọc crontab, truy
vấn DB. DB mở chế độ chỉ đọc (`mode=ro`). Bộ đọc không ghi tệp trên máy chủ và không khởi động lại gì. Đường dẫn trong đầu ra được che thành `<GOC>`
trước khi ghi ra tệp ở máy dev.

**Đọc thẳng DB máy chủ, không dùng bản local.** Bản local là ảnh chụp có tuổi (RM-01). Câu hỏi ở đây là «máy chủ đang làm gì», nên nguồn phải là
máy chủ (RM-13).

**Băm bỏ CR hai bên.** Bản trong kho trên máy dev có thể mang CRLF; bản máy chủ là LF. So nguyên byte sẽ báo lệch giả.

**Nhãn «04:00»: chèn ghi chú tại chỗ, không mở mục rút lại trong sổ cổng.** Bốn phần của `PRJ-RETRACTION-001`:

| phần | nội dung |
|---|---|
| chỗ gốc | `hoc_lai/SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` (V11370, 15/12) · `hoc_lai/that/HOC_LAI_THAT_BAN_CHEP_20261215.md` §4 (V11376, 15/12) — cả bản kho riêng lẫn bản kho công khai |
| nguyên văn câu sai | biên bản V11376: «thiếu / hỏng tệp ML lúc 04:00 dừng cả lượt ML ba miền» — **sai giờ**. Sơ đồ V11370 không sai theo nghĩa đen: «lượt 04:00» là tên trong mã, «Combo-super MN (chuỗi AI MN, mặc định 04:15)» là giá trị mặc định thật. Nhưng người đọc dễ hiểu đó là giờ chạy, nên vẫn chèn ghi chú |
| điều đúng + phép đo | lượt ML buổi sáng chạy thật **05:00**, combo-super MN **05:15** — `xac_minh_may_chu_6_muc_out.txt` mục [3] (thiết lập) + mục [4] (giờ tạo dòng 15 ngày) |
| quyết định nào dựa trên số sai | **không có.** Khuyến nghị «D3 + D4 trước Chủ Nhật 20/12 02:00» dựa trên giờ học lại 02:00, mà giờ đó đúng (mục [3]). Sơ đồ tự đánh dấu giờ thật là «chưa xác minh» (§5 mục 3 · 4) |

Em không thêm mục vào sổ rút lại của cổng `_v11085`. Lý do: chuỗi «lượt 04:00» là **tên đúng trong mã** (nhật ký, sổ model), xuất hiện hợp lệ ở rất
nhiều tài liệu khác. Một dấu hiệu dò chuỗi đó sẽ bắt nhầm các chỗ dùng đúng. Sửa câu trong biên bản V11376 thành «ở lượt ML buổi sáng (mã gọi là «lượt
04:00»; chạy thật 05:00 theo thiết lập — V11377)», và chèn một đoạn cập nhật ở đầu sơ đồ V11370.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | bộ đọc máy chủ chỉ đọc 6 mục — **chỉ kho riêng** (mở kết nối máy chủ) | `chi_thi_1512/hoc_lai/xac_minh_may_chu_6_muc.py` |
| 2 | đầu ra máy (đường dẫn đã che) | `chi_thi_1512/hoc_lai/xac_minh_may_chu_6_muc_out.txt` |
| 3 | biên bản 6 mục + ghi chú «04:00» + tổng hợp 12/12 | `chi_thi_1512/hoc_lai/XAC_MINH_MAY_CHU_6_MUC_20261215.md` |
| 4 | ghi chú cập nhật ở đầu sơ đồ phụ thuộc (kho riêng + bản công khai V11370) | `chi_thi_1512/hoc_lai/SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` |
| 5 | sửa một câu «lúc 04:00» trong biên bản học lại thật (kho riêng + đăng lại bản công khai V11376) | `chi_thi_1512/hoc_lai/that/HOC_LAI_THAT_BAN_CHEP_20261215.md` |
| 6 | bốn mặt + sổ theo dõi (khối FU-493) + bảng việc mở + một dòng sổ tương tác | `chi_thi_1512/ghi_tai_lieu_v11377.py` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| bộ đọc máy chủ | mã thoát 0 · `⇒ 20/20 khớp · 0 lệch` · 11/11 khung học lại `predictions 0 · final_bundles 0` |
| ghi chú sơ đồ: kho riêng ↔ bản công khai V11370 | trùng nhau (diff bỏ CR rỗng) |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11377_20261215.md` sau khi chạy |

## 7. Vướng vấp

- **Nhãn giờ lấy từ mã thay vì từ thiết lập.** Sơ đồ V11370 và biên bản V11376 đọc «04:00» trong tên nhật ký và giá trị mặc định rồi dùng như giờ chạy.
  Sơ đồ có đánh dấu «chưa xác minh», nhưng biên bản V11376 viết «lúc 04:00» như đã biết. Phải đọc bảng thiết lập mới thấy giờ thật là 05:00. Đã sửa
  tại chỗ (mục 4).
- **Đầu ra crontab có đường dẫn máy chủ.** Bộ đọc che gốc đường dẫn thành `<GOC>` trước khi ghi tệp. Đầu ra công khai vẫn phải qua bộ lọc và soát tay.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ: bộ đọc chỉ đọc. Ở máy dev, bản này thêm ba tệp mới, chèn một đoạn vào sơ đồ V11370, sửa một câu trong biên bản V11376
và thêm khối / dòng vào tài liệu ⇒ `git revert` commit bản này. Ở kho công khai, hai tệp đã đăng (sơ đồ V11370, biên bản V11376) đổi theo ⇒
`git revert` commit công khai tương ứng.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-493: «D3 có · D4 bản chỉ báo có · D2 b» (hoặc khác) | **anh** | trước Chủ Nhật 20/12 02:00 |
| FU-493: sửa bộ học lại đếm lỗi sai khi `_retrain_all` chết giữa chừng | **anh** — cần mã QD | — |
| FU-493: MB_WATCHDOG không sửa được bundle MB thiếu (ngưỡng 8 · chặn trùng) | **anh** — cần mã QD | — |
| FU-493: chưa thử ghi bù `FAILED` của scheduler sau lượt hỏng · mất điện / đĩa đầy thật | agent | — |
| FU-539 lượt bổ sung 04:40 + cảnh báo 04:45 sáng 16/12 (hẹn đọc 04:51 đang chạy nền) | agent | 16/12 |
| FU-539 K1–K3 · E2 | **anh** — cần mã QD | E2 trước 04/02/2027 |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |
| FU-544 (Hermes) | phiên Hermes | 18/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23) · chỉ thị 3: «Trước khi đề xuất bỏ một model hỏng, lập sơ đồ phụ thuộc…» | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` · QD-104 (c) |
| `CODE_DID` | mã máy chủ = mã kho 20/20 · V10883 tắt · lượt ML buổi sáng chạy 05:00, combo MN 05:15 · combo MN sau ML MN 15/15 ngày · guard 06:30 trong cron · 0 dòng dự đoán / bundle trong 11 khung học lại | `hoc_lai/xac_minh_may_chu_6_muc_out.txt` mục [1]–[5] · [12] |
| `DOC_SAID` | sơ đồ V11370: «lượt 04:00», «mặc định 04:15» · biên bản V11376 §4: «thiếu / hỏng tệp ML lúc 04:00 dừng cả lượt ML ba miền» · sơ đồ §5: 12 mục chưa xác minh | `SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` §3 · §5 · `HOC_LAI_THAT_BAN_CHEP_20261215.md` §4 |

**Lệch phải báo:** `DOC_SAID` ≠ `CODE_DID` ở **nhãn giờ**. Tài liệu ghi 04:00 / 04:15; máy chủ chạy 05:00 / 05:15. Đã sửa tại chỗ ở cả hai tài liệu,
cả kho riêng lẫn kho công khai (mục 4). Cơ chế mô tả trong tài liệu khớp mã đang chạy (mục 1: 20/20 khớp).

TanPhatAI cần làm: (1) ghi V11377 vào «00 · Current Control»: FU-493 — 12/12 mục chưa xác minh của sơ đồ phụ thuộc model đã có câu trả lời; mã máy chủ trùng mã kho 20/20; lượt ML buổi sáng chạy thật 05:00, combo-super MN 05:15; 10 tuần không có lượt dự đoán nào chạy trong lúc học lại; **không** ghi D3 / D4 là đã cài hay đã duyệt; (2) khi trích sơ đồ V11370 hay biên bản V11376, đọc «lượt 04:00» là tên trong mã, giờ thật 05:00; (3) vẫn theo dõi: anh chọn D3 / D4 trước Chủ Nhật 20/12 02:00 · hai phát hiện cần mã QD (bộ học lại đếm lỗi sai · MB_WATCHDOG). Không có code đi trước tài liệu trong bản này.
