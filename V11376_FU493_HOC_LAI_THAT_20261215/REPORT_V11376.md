# REPORT V11376 — tối 15/12: FU-493 — học lại thật trên bản chép + học hỏng giữa chừng + phục hồi · xác minh bằng mã 6/12 mục sơ đồ phụ thuộc (không cài)

**Ngày:** 15/12/2026 (21:4x–22:3x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 3 của bài TanPhatAI anh chuyển (QD-104 c) ·
**Không cài gì, không đổi cơ chế đang chạy, không khởi động lại, không đổi số, không gọi AI.** Máy chủ chỉ bị đọc. Riêng một thư mục tạm cô lập
được dựng rồi xoá sau khi xong.

**Tầng (RM-12):** `REPORT_PROVEN` **trên bản chép**. Bộ học lại chạy là bản thử D3 + bộ kiểm vân tay D4 (V11366), **chưa cài**. Phần xác minh sơ đồ
phụ thuộc là `CODE_READ` trên **mã kho**. Mã máy chủ có trùng mã kho không vẫn là mục 1, chưa xác minh.

## 1. Tóm tắt

- **Học lại thật** 12 model (meta · xgboost · RF · LSTM × ba miền) trên **bản chép DB đầy đủ**, đọc chỉ đọc từ DB đang phục vụ. Lượt học chạy trong
  thư mục tạm cô lập, giới hạn 1500 MB + 1 CPU. Kết quả: mã 0 · 316 giây · có bản chụp trước và sau học · kiểm vân tay `KHOP` · nạp 18/18 · 12 dòng
  `training_history` OK.
- **Học hỏng giữa chừng (H2):** giết `_retrain_all.py` đúng lúc nó mở `xgboost_MT.joblib` để ghi.
  - Có tín hiệu: mã 1, sổ ghi `RETRAINED_PARTIAL`.
  - Nhưng **bộ học lại đếm sai**: ghi `so_model_loi=1/12`, thật ra **5/12**. Nó còn chép `so_model_loi=0` của **lượt trước**.
  - Bản chụp sau học chứa luôn tệp rỗng. Kiểm vân tay so băm thì báo khớp; **chỉ phép nạp thử** bắt được tệp rỗng.
  - Phục hồi từ bản chụp **trước** học của lượt hỏng: 18/18 về đúng model của H1, `KHOP`.
- **H3** (giết lúc ghi LSTM) **không giết được**, vì `torch.save` ghi bằng C++. Em nêu thẳng và chạy lại thành **H3b** bằng cách theo dõi tệp đổi:
  tệp LSTM MB ghi dở (106.624 byte), không nạp được · mã 137 · **sổ bộ học lại không có dòng nào, không có bản chụp sau học** · kiểm vân tay `NAP_LOI` · phục hồi ⇒ 18/18 = H1, `KHOP`.
- **H4** (mất một tệp scaler): kiểm vân tay báo `NAP_LOI` · trả đúng 1 tệp · `KHOP`.
- **Đang phục vụ không đổi** ở cả bốn mục so: băm 18 model · danh sách checkpoint · số checkpoint · PID. Bộ học lại trong kho **trùng băm** bản
  đang phục vụ, nên chỗ đếm sai ở trên **có trong bản đang chạy**.
- **Xác minh bằng mã 6/12 mục** sơ đồ phụ thuộc. Phát hiện mới:
  - MB_WATCHDOG **không sửa được** bundle MB thiếu: nhánh sửa đòi 8 dòng `ai_chain`, MB chỉ có 4; nhánh chạy lại thì bị chặn trùng, thoát trước khi
    dựng bundle.
  - Một model hỏng mà vẫn ra số, nếu đang là «chuyên gia» MN, **đổi được bạch thủ MN**.
  - Đổi `status` trong sổ model **không dừng** được ML.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN | chỉ thị 3 (QD-104 c): học lại thật + giả lập hỏng / thiếu tệp + kiểm bản đang phục vụ + phục hồi trên bản sao; 12 mục chưa xác minh của sơ đồ phụ thuộc |

Nguyên văn chỉ thị 3, đoạn B (bài TanPhatAI, `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`): «phép thử hiện chưa thay thế được một lượt học lại
thật đầy đủ trong môi trường cô lập… cho agent thử đầy đủ trên bản sao: học lại, lưu model và các tệp đi kèm, giả lập model hỏng hoặc thiếu tệp, kiểm
bản đang phục vụ và khả năng phục hồi. Đưa hồ sơ riêng trước khi đổi cơ chế đang chạy.» Không có lời owner nào khác trong khoảng này.

## 3. Đào bới / phát hiện

| # | soát | kết quả |
|---|---|---|
| 1 | 11 tệp của chuỗi học lại có đường viết cứng tới cây đang phục vụ không | 0. Đường model / DB / checkpoint đều suy từ vị trí tệp |
| 2 | tài nguyên máy chủ trước khi chạy (chỉ đọc) | 2 CPU · còn ~2,7 GB RAM · 17,6 GB đĩa trống · DB ~1,1 GB chế độ WAL · tối 21:45–22:55 không có job |
| 3 | H1 học lại thật | 7/7 phép đạt · 316 giây · bộ nhớ lớn nhất 437 MB |
| 4 | H2 giết `_retrain_all` lúc mở `xgboost_MT.joblib` | tệp rỗng · 10 tệp khác H1 (trộn mới / cũ) · mã 1 · `RETRAINED_PARTIAL` · đếm 1/12 (thật 5/12) · chép số lượt trước · bản chụp sau học chứa tệp rỗng · D4 so băm lệch 0, phép nạp thử bắt được · phục hồi 5/5 |
| 5 | vì sao đếm sai | `_retrain_all.py:120` chỉ ghi tệp kết quả ở cuối lượt · `_v10646_retrain_guard.py:128` đọc tệp đó không soát ngày, cộng `int(so_loi or 1)` |
| 6 | lưới ghi bù `FAILED` của scheduler (`scheduler.py:8299-8316`) | có trong mã: ghi `FAILED` cho (miền, model) chưa có dòng trong ngày. **Chưa thử**: bộ chạy gọi thẳng bộ học lại, cùng ngày với H1 |
| 7 | `training_history` +0 dòng ở H2 / H3 | không phải mất dòng: bảng giữ một dòng mỗi (ngày, miền, model), ghi lại thì cập nhật tại chỗ (`_v10952_training_journal.py:145-180`) ⇒ phép đếm này không đo được gì |
| 8 | H3 không giết được | `torch.save` mở tệp trong C++, không phát sự kiện mở tệp của Python ⇒ móc giết không bắt được. Cũng vì vậy lớp chặn **không chặn được** một lệnh lưu LSTM trỏ ra ngoài; chứng cứ cô lập LSTM là đường lưu + băm đang phục vụ không đổi |
| 9 | H3b (giết theo dõi tệp đổi) | giết lúc `lstm_MB.pt` có 8.192 byte (cuối 106.624, bản cũ 920.719) · zip hỏng, không nạp được · mã 137 · sổ bộ học lại 0 dòng mới · 0 bản chụp sau học · 17 tệp khác đã là bản mới · D4 `NAP_LOI` + lệch 18 · phục hồi 6/6 |
| 10 | H4 mất tệp | 4/4 phép đạt |
| 11 | lớp chặn | nạp vào 7 tiến trình · 0 lần chặn (không ghi ra ngoài, không gọi mạng, không chạy chương trình lạ) |
| 12 | đang phục vụ trước / sau | băm 18 model `aa56fe90d3a22b64` · danh sách checkpoint `3641050f867d8d88` · 6 checkpoint · PID: không đổi (cả sau H3b: không đổi) |
| 13 | mục 6 sơ đồ: `get_model_bt_rates` / `get_model_win_rates` | đọc `predictions`, không lọc `run_source`; model vắng hẳn ⇒ WR mặc định 50% |
| 14 | mục 7: MB_WATCHDOG | nhánh sửa bundle đòi ≥ 8 dòng `ai_chain`; MB có 4/ngày (bản DB đồng bộ 12/12, 06–12/12) ⇒ không bao giờ tới; nhánh chạy lại bị chặn trùng thoát trước `generate_final_bundle` |
| 15 | mục 8: trang `/du-doan` | HTML tĩnh đọc `/api/final-bundle`; DEGRADED khi số dòng ra số < kỳ vọng ⇒ model hỏng mà vẫn ra số được đếm là có |
| 16 | mục 9: `_ti_le_bach_thu` | vắng ≥ 7 ngày ⇒ n = 0 < 5 ⇒ rớt nhóm dự tuyển, chỉ còn được bù khi thiếu |
| 17 | mục 10: `_choose_specialist` (chỉ bật MN) | chuyên gia vắng ⇒ giữ top-1 (vô hại); chuyên gia hỏng mà vẫn ra số ⇒ đổi được bạch thủ MN; truy vấn chuyên gia không lọc shadow / lượt rỗng |
| 18 | mục 11: `_run_free_model_prediction` | không đọc sổ model; 4 danh sách ML viết cứng (`scheduler.py:3104 · 3796 · 6547`, gọi thẳng `:3471 · :3493`) |

## 4. Hướng xử lý và vì sao chọn

**Bản chép ở thư mục tạm trên máy chủ, không ở máy dev:** máy dev không có đủ thư viện học như máy chủ. Học trên máy chủ thì dùng đúng môi trường,
đúng phiên bản thư viện. Đổi lại phải cô lập. Em dùng bốn lớp (biên bản mục 2): đường dẫn suy từ vị trí tệp · lớp chặn trong mọi tiến trình python ·
giới hạn bộ nhớ / CPU · so trạng thái đang phục vụ trước / sau. Riêng lớp chặn có một chỗ hở với đường ghi C++. Em nêu thẳng chỗ hở đó, không tính
lớp chặn là bằng chứng cho LSTM.

**DB lấy bằng API chép trực tuyến của sqlite từ kết nối chỉ đọc:** DB chạy chế độ WAL nên việc chép không chặn ghi của dịch vụ. Đếm 4 bảng
nguồn = bản chép.

**Giết tiến trình đúng lúc ghi tệp:** đây là cách gần nhất với «học hỏng giữa chừng» mà không đụng máy thật. Nó không giống hệt mất điện (mục 8).

**H3 không giết được thì chạy lại riêng H3b, không xoá kết quả H3:** kết quả H3 vẫn có giá trị là «phục hồi sau một lượt học thành công». Ghi lại
đúng cái nó chứng minh tốt hơn xoá đi. Tệp `_out` của H3b mang tên riêng, nên kết quả lượt chính không bị đè.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | bộ điều khiển (dựng · chạy · chạy riêng H3b · xoá) — **chỉ kho riêng** | `chi_thi_1512/hoc_lai/that/dien_tap_hoc_that.py` |
| 2 | bộ chạy trong bản chép (H0–H4, H3b) | `chi_thi_1512/hoc_lai/that/hoc_that_ban_chep_chay.py` |
| 3 | lớp chặn nạp vào mọi tiến trình python (kèm hai cách giết) | `chi_thi_1512/hoc_lai/that/sitecustomize_hoc_that.py` |
| 4 | kết quả lượt chính · H3b | `hoc_lai/that/dien_tap_hoc_that_out.txt` · `dien_tap_hoc_that_h3b_out.txt` (+ `.json` kho riêng) |
| 5 | biên bản | `chi_thi_1512/hoc_lai/that/HOC_LAI_THAT_BAN_CHEP_20261215.md` |
| 6 | xác minh bằng mã 6/12 mục sơ đồ phụ thuộc | `chi_thi_1512/hoc_lai/XAC_MINH_MA_6_MUC_20261215.md` |
| 7 | bốn mặt + sổ theo dõi (khối FU-493) + bảng việc mở + một dòng sổ tương tác | `chi_thi_1512/ghi_tai_lieu_v11376.py` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| lượt chính | `KET_QUA: 21/21 phép ĐẠT · đang phục vụ không đổi=True` · lớp chặn `CHAN 0` |
| H3b | `KET_QUA: 6/6 phép ĐẠT · đang phục vụ không đổi=True` · phép `giet_xay_ra` ĐẠT · `CHAN 0` |
| bản chép đã xoá | `DON_BAN_CHEP_HOC_THAT=XONG` (22:13) · còn 0 thư mục bản chép học lại |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11376_20261215.md` sau khi chạy |

## 7. Vướng vấp

- **H3 không giết được.** Móc giết bám vào sự kiện mở tệp của Python. `torch.save` mở tệp trong C++ nên không phát sự kiện đó. Em chỉ thấy khi đọc
  nhật ký lớp chặn: một dòng `GIET_GIA` duy nhất, của H2. Bộ chạy không có phép «đã giết thật chưa», nên H3 vẫn báo 5/5 đạt. H3b thêm phép
  `giet_xay_ra`.
- **H2 giết sớm hơn dự định.** Móc chờ «tệp có dữ liệu» nhưng đọc kích thước ngay lúc mở, khi tệp cũ chưa bị cắt (829.867 byte). Vì vậy tiến trình chết
  ngay sau khi tệp bị cắt về rỗng. Đây vẫn là một ca hỏng thật (tệp rỗng), nhưng là thời điểm sớm nhất của việc ghi, không phải «ghi dở một nửa».
- **Phép đếm `training_history` đặt sai** (mục 3 dòng 7): bảng cập nhật tại chỗ theo ngày, nên chạy lại cùng ngày không thêm dòng.

## 8. Gỡ về

Không có gì trên máy chủ để gỡ: thư mục tạm của bản chép đã xoá (mục 6), cây đang phục vụ chỉ bị đọc. Bản này chỉ thêm tệp mới ở máy dev và thêm
khối / dòng vào tài liệu ⇒ `git revert` commit bản này.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-493: «D3 có · D4 bản chỉ báo có · D2 b» (hoặc khác) | **anh** | trước Chủ Nhật 20/12 02:00 |
| FU-493: sửa bộ học lại đếm lỗi sai khi `_retrain_all` chết giữa chừng (bỏ qua tệp kết quả cũ / đếm theo dòng thiếu trong ngày) | **anh** — cần mã QD | — |
| FU-493: MB_WATCHDOG không sửa được bundle MB thiếu (ngưỡng 8 · chặn trùng) | **anh** — cần mã QD | — |
| FU-493: 6 mục chưa xác minh còn lại (1 so sha mã máy chủ · 2 công tắc V10883 · 3 giờ thiết lập · 4 thứ tự 04:00 / 04:15 · 5 cron 06:30 · 12 dự đoán trong lúc học lại) | agent — đọc máy chủ / DB chỉ đọc | trước 20/12 |
| FU-493: chưa thử ghi bù `FAILED` của scheduler sau lượt hỏng · mất điện / đĩa đầy thật | agent | — |
| FU-539 lượt bổ sung 04:40 + cảnh báo 04:45 sáng 16/12 (hẹn đọc 04:51) | agent | 16/12 |
| FU-539 K1–K3 · E2 | **anh** — cần mã QD | E2 trước 04/02/2027 |
| FU-496: anh xem 7 dòng trên trình duyệt | **anh** | 17/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23) · chỉ thị 3: học lại thật, giả lập hỏng / thiếu tệp, kiểm bản đang phục vụ và khả năng phục hồi trên bản sao; đưa hồ sơ riêng trước khi đổi cơ chế | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` · QD-104 (c) |
| `CODE_DID` | học lại thật 21/21 phép · đang phục vụ không đổi · H3b 6/6 (giết được lúc ghi LSTM; sổ bộ học lại không có dòng nào) · bộ học lại đếm 1/12 khi thật 5/12 | `hoc_lai/that/dien_tap_hoc_that_out.txt` · `_h3b_out.txt` · `_v10646_retrain_guard.py:128` · `_retrain_all.py:120` |
| `DOC_SAID` | V11370: «thử học lại hỏng + hồi phục trên bản chép» là việc của agent · sơ đồ §5 «12 mục CHUA_XAC_MINH» · V10952 docstring bộ học lại: đọc tệp kết quả «để biết lỗi mấy cái» | `BANG_VIEC_MO_20261215.md` dòng FU-493 · `SO_DO_PHU_THUOC_MODEL_FINAL_20261215.md` §5 · `_v10646_retrain_guard.py:127` |

**Lệch phải báo:** `DOC_SAID` ≠ `CODE_DID`. Chú thích của bộ học lại (`_v10646_retrain_guard.py:127`) nói đọc tệp kết quả «để biết lỗi mấy cái», nhưng
khi `_retrain_all` chết giữa chừng tệp đó là **của lượt trước**. Bộ học lại vì vậy ghi số lỗi sai (1/12 thay vì 5/12) và chép số cũ. Chưa sửa, cần mã QD.

TanPhatAI cần làm: (1) ghi V11376 vào «00 · Current Control»: FU-493 — học lại thật 12 model trên bản chép DB đầy đủ, học hỏng giữa chừng, mất tệp và phục hồi đều đạt trên bản chép; đang phục vụ không đổi; **không** ghi D3 / D4 là đã cài hay đã duyệt; (2) theo dõi hai phát hiện chờ anh (cần mã QD): bộ học lại đang phục vụ đếm lỗi sai khi học chết giữa chừng · MB_WATCHDOG không sửa được bundle MB thiếu; (3) 6 mục chưa xác minh còn lại của sơ đồ phụ thuộc cần đọc máy chủ; (4) anh chọn D3 / D4 trước Chủ Nhật 20/12 02:00. Không có code đi trước tài liệu trong bản này.
