# FU-493 · QD-104 chỉ thị 3 — HỌC LẠI THẬT trên bản chép cô lập + học hỏng giữa chừng + phục hồi (15/12/2026 tối)

**Tầng (RM-12):** `REPORT_PROVEN` **trên bản chép** (thư mục tạm trên máy chủ, cô lập; đã xoá sau khi xong). **Không cài gì, không đổi cơ chế đang
chạy, không khởi động lại, không gọi AI.** Bộ học lại chạy là **bản thử D3** (staging V11366) kèm bộ kiểm vân tay **D4**. Cả hai **chưa cài**.

## 1. Việc là gì

Chỉ thị 3 của bài TanPhatAI anh chuyển (QD-104 c, đoạn B) viết: «phép thử hiện chưa thay thế được một lượt học lại thật đầy đủ trong môi trường cô
lập… cho agent thử đầy đủ trên bản sao: học lại, lưu model và các tệp đi kèm, giả lập model hỏng hoặc thiếu tệp, kiểm bản đang phục vụ và khả năng
phục hồi. Đưa hồ sơ riêng trước khi đổi cơ chế đang chạy.»

Lượt thử D3/D4 của V11366 chỉ dùng model giả. Lượt này **học thật** cả 12 model (meta-learning · xgboost · random-forest · LSTM × MN/MT/MB) trên
**bản chép DB đầy đủ** đọc từ DB đang phục vụ (kết nối chỉ đọc). Model và tệp dữ liệu học là bản chép của chính tệp đang phục vụ.

## 2. Cô lập — bằng gì, và chỗ nào chưa kín

| lớp | làm gì | bằng chứng |
|---|---|---|
| đường dẫn | mọi đường model / DB / checkpoint trong chuỗi học lại suy từ vị trí tệp ⇒ bản chép trỏ vào chính nó. Đã soát 11 tệp: 0 đường viết cứng tới cây đang phục vụ | bộ chạy tự `assert` thư mục model và kho checkpoint nằm trong bản chép |
| lớp chặn nạp vào **mọi** tiến trình python (`sitecustomize_hoc_that.py`) | chặn ghi tệp ngoài bản chép, mở DB ngoài bản chép, mạng, chạy chương trình khác ngoài python của dự án | nạp vào **7** tiến trình (bộ chạy · 3 lần bộ học lại · 3 lần `_retrain_all.py`) · **0** dòng `CHAN` (không có lần nào định ghi ra ngoài, gọi mạng hay chạy chương trình lạ) |
| tài nguyên | giới hạn bộ nhớ 1500 MB + 1 CPU + ưu tiên thấp nhất (CPU và đĩa) | bộ nhớ lớn nhất của tiến trình con: **437 MB** |
| **so trạng thái đang phục vụ trước / sau** | chụp băm 18 tệp model · danh sách checkpoint · PID tiến trình dịch vụ lúc dựng (21:45) và sau khi chạy xong | **không đổi cả bốn** (bảng mục 6) |

**Chỗ chưa kín, nêu thẳng:** `torch.save` (lưu LSTM) mở tệp bằng mã C++, **không đi qua** sự kiện mở tệp của Python. Lớp chặn vì vậy **không chặn được**
một lệnh lưu LSTM trỏ ra ngoài bản chép. Với LSTM, chứng cứ cô lập là (1) đường lưu suy từ vị trí tệp (đầu ra ghi «Model saved to <bản chép>/data/models/
lstm_MB.pt») và (2) băm 18 tệp model đang phục vụ không đổi trước / sau. Lớp chặn thì không chứng minh được điều này.

## 3. Các ca và kết quả

Đầu ra đầy đủ: `dien_tap_hoc_that_out.txt` (H0–H4) · `dien_tap_hoc_that_h3b_out.txt` (H3b). Lượt chính 21:49 → 22:04, H3b 22:07 → 22:13 giờ máy dev. Bản chép xoá lúc 22:13.

| ca | làm gì | thấy gì | phép |
|---|---|---|---|
| **H0** | nguyên trạng | kiểm vân tay `CHUA_CO_MOC` (chưa có bản chụp sau học nào) · nạp 18/18 | — |
| **H1** | **học lại thật** cả 12 model | mã thoát 0 · **316 giây** (1 CPU) · bản chụp trước học + sau học · 18/18 tệp đổi · bản chụp sau học khớp 18/18 tệp hiện tại · kiểm vân tay `KHOP` · nạp 18/18 · `training_history` +12 dòng OK (9 `_retrain_all` + 3 LSTM) · sổ bộ học lại `RETRAINED so_model_loi=0/12` | **7/7 đạt** |
| **H2** | giết `_retrain_all.py` đúng lúc nó **mở `xgboost_MT.joblib` để ghi** | xem mục 4 | **5/5 đạt** (phục hồi) |
| **H3** | định giết bộ học lại lúc ghi `lstm_MB.pt` | **KHÔNG giết được** (mục 2: `torch.save` ghi bằng C++). H3 thực chất là **một lượt học lại thành công nữa** (mã 0 · 312 giây), rồi phục hồi về trạng thái trước lượt đó: 18/18 = H1 · nạp 18/18 · `KHOP` | 5/5 đạt, nhưng chỉ chứng minh **phục hồi sau một lượt học thành công**, **không** phải ca «hỏng giữa lúc ghi LSTM» |
| **H3b** | chạy lại riêng H3, giết theo cách **theo dõi tệp đổi** (bắt được cả đường ghi C++) | giết được: `lstm_MB.pt` đang ghi dở (lúc giết 8.192 byte, cuối cùng 106.624 byte; bản cũ 920.719) ⇒ **không nạp được** (zip hỏng) · mã **137** · **không có bản chụp sau học** · **sổ bộ học lại không có dòng nào** · 17 tệp còn lại đã là bản mới của lượt chết · kiểm vân tay `NAP_LOI lstm_MB.pt` + lệch 18 · phục hồi từ bản chụp trước học (28 tệp, 0 lệch băm) ⇒ 18/18 = H1 · nạp 18/18 · `KHOP` | **6/6 đạt** (có phép `giet_xay_ra`) |
| **H4** | xoá `xgboost_MN_scaler.joblib` | kiểm vân tay `NAP_LOI` (đúng tệp đó) · trả **đúng 1 tệp** từ bản chụp mốc · `KHOP` · 18/18 = H1 | **4/4 đạt** |

Lượt chính: **21/21 phép đạt**. Con số này **không** đủ để nói «đã thử hỏng giữa lúc ghi LSTM»: H3 không giết được (ở trên).

## 4. Ca H2 — học hỏng giữa chừng: hệ báo gì, và báo sai ở đâu

Thứ tự học của `_retrain_all.py`: MN (meta · xgboost · RF) → MT (meta · xgboost · RF) → MB (meta · xgboost · RF). Bị giết ở xgboost MT. Bộ học lại
(tiến trình cha) **vẫn chạy tiếp** phần LSTM ba miền.

| thứ | sau khi hỏng |
|---|---|
| mã thoát bộ học lại | **1**. Sổ bộ học lại ghi `RETRAINED_PARTIAL` ⇒ **có tín hiệu**, không im lặng |
| tệp `xgboost_MT.joblib` | **0 byte** (bị giết ngay lúc mở để ghi: tệp đã bị cắt về rỗng, chưa kịp ghi dữ liệu) ⇒ không nạp được |
| trạng thái thư mục model | **trộn**: LSTM ×3 mới · MN mới đủ · meta MT mới · xgboost MT **rỗng** · scaler xgboost MT, RF MT, cả MB **vẫn là bản cũ**. 10 tệp khác H1 |
| bộ học lại đếm lỗi | **`so_model_loi=1/12`**, thật ra **5/12** không học được (1 rỗng + 4 chưa tới lượt) |
| chữ trong sổ bộ học lại | **`retrain_all so_model_loi=0`**, chữ này **sai**: đó là số của **lượt trước** |
| bản chụp sau học (D3) | `post_retrain_partial` **chứa luôn tệp rỗng** |
| kiểm vân tay (D4) | `NAP_LOI xgboost_MT.joblib`. So băm với bản chụp mới nhất thì **lệch 0**, vì bản chụp đó chụp đúng tệp hỏng. Chỉ **phép nạp thử** bắt được |
| phục hồi | trả bản chụp **trước học của chính lượt hỏng** (28 tệp, soát băm từng tệp, 0 lệch) + chụp mốc `post_manual` ⇒ 18/18 = H1 · nạp 18/18 · `KHOP` |

**Vì sao đếm sai (đọc mã, áp cho cả bộ học lại đang phục vụ, vì băm bản kho trùng bản đang phục vụ):**
`_retrain_all.py` chỉ ghi tệp kết quả **ở cuối lượt** (`_retrain_all.py:120`). Bị giết giữa chừng thì tệp đó vẫn là **của lượt trước**. Bộ học lại
đọc nó **không soát ngày** (`_v10646_retrain_guard.py:128` · `_v10952_training_journal.py:210-215`) rồi cộng `int(so_loi or 1)` ⇒ lượt trước 0 lỗi thì
cộng 1. Kết quả: sổ ghi «1/12» và chép «so_model_loi=0» của lượt cũ.

**Lưới còn lại (đọc mã, chưa thử trong lượt này):** khi chạy qua lịch (không gọi thẳng như ở đây), scheduler sau khi bộ học lại trả về sẽ ghi bù
`FAILED` cho mọi (miền, model) **chưa có dòng nào trong ngày** (`scheduler.py:8299-8316`, `dong_thieu_hom_nay`). Ngày thật thì 4 model chưa tới lượt
và xgboost MT (nếu `_retrain_all` chưa kịp ghi dòng của nó) sẽ được ghi `FAILED`. **Lượt này không thử được lưới đó.** Bộ chạy gọi thẳng bộ học lại,
và cùng ngày với H1 nên mọi dòng đã có sẵn. Bảng `training_history` giữ **một dòng mỗi (ngày, miền, model)**, ghi lại thì cập nhật tại chỗ
(`_v10952_training_journal.py:145-180`), nên con số «+0 dòng» ở H2 / H3 **không đo được gì**.

**Hệ quả cho bản đang phục vụ:** nếu chuyện này xảy ra thật, thư mục model đang phục vụ sẽ ở trạng thái trộn kèm một tệp rỗng, và **không có gì tự trả
về** (đúng thiết kế «không tự gỡ về, chờ owner quyết»). Sơ đồ phụ thuộc V11370 đã ghi: thiếu / hỏng tệp ML ở lượt ML buổi sáng (mã gọi là «lượt 04:00»; chạy thật 05:00 theo thiết lập — V11377) dừng cả lượt ML ba miền
(`scheduler.py:6805-6812`).

### Ca H3b — bộ học lại chết giữa lúc ghi LSTM MB

Bộ học lại bị giết khi đang lưu LSTM MB lần đầu (sau khi `_retrain_all` và LSTM MN / MT đã xong, 303 giây). Khác H2, **chính tiến trình bộ học lại
chết**, nên:

| thứ | sau khi hỏng |
|---|---|
| mã thoát | **137** |
| sổ bộ học lại (`ml_retrain_guard_log`) | **không có dòng nào**: tiến trình chết trước khi ghi sổ. Đầu ra in của tiến trình cũng mất |
| bản chụp sau học | **không có** (chỉ có bản chụp trước học của lượt này) |
| `lstm_MB.pt` | ghi dở 106.624 byte (bản cũ 920.719) ⇒ **không nạp được** (zip thiếu thư mục cuối) |
| 17 tệp còn lại | đã là bản **mới** của lượt chết, nhưng không có bản chụp nào giữ chúng |
| kiểm vân tay (D4) | `NAP_LOI lstm_MB.pt` + lệch 18 so với mốc gần nhất ⇒ **bắt được** |
| phục hồi | bản chụp trước học (28 tệp, 0 lệch băm) + mốc `post_manual` ⇒ 18/18 = H1 · nạp 18/18 · `KHOP` |

**Dấu vết khi chạy qua lịch (đọc mã, chưa thử):** scheduler ghi `❌ Retrain subprocess rc=137` vào nhật ký lịch, rồi ghi bù `FAILED` cho (miền,
model) chưa có dòng trong ngày (`scheduler.py:8286-8316`). Ngoài hai thứ đó, sổ của chính bộ học lại im lặng.

## 5. Rút ra cho D3 · D4 (chỉ là hồ sơ; không đổi cơ chế đang chạy)

1. **Phục hồi phải dùng bản chụp TRƯỚC học của lượt hỏng**, không dùng bản chụp sau học mới nhất. Bản `post_retrain_partial` chụp đúng trạng thái hỏng.
2. **D4 phải có phép nạp thử.** Ở H2, phép so băm báo khớp. Chỉ phép nạp thử bắt được tệp rỗng. Bản D4 đã thử có sẵn phép này.
3. **Bộ học lại đếm lỗi sai khi `_retrain_all` chết giữa chừng** (mục 4). Cách sửa có thể là: bỏ qua tệp kết quả cũ hơn lượt này, hoặc đếm theo dòng
   thiếu trong ngày. Đây là đổi hành vi đang chạy ⇒ **cần mã QD**. Em chưa sửa.
4. Sau một lần phục hồi phải **chụp mốc** (`post_manual`), nếu không thì sáng nào kiểm vân tay cũng báo `LECH` so với bản chụp của lượt hỏng. Ca H2,
   H3, H3b, H4 đều làm bước này và đều `KHOP`.
5. **Bộ học lại chết hẳn (H3b) thì sổ của nó không có dòng nào.** Khi đó D4 là nơi bắt được hỏng vào sáng hôm sau. Còn trên lịch thật thì chỉ còn dòng
   rc ≠ 0 của scheduler và các dòng `FAILED` ghi bù. Hai thứ này em chưa thử.

## 6. Trạng thái đang phục vụ — trước / sau

| | lúc dựng (21:45) | sau lượt chính (22:04) | sau H3b |
|---|---|---|---|
| băm 18 tệp model | `aa56fe90d3a22b64` | `aa56fe90d3a22b64` | `aa56fe90d3a22b64` |
| danh sách checkpoint (băm) · số lượng | `3641050f867d8d88` · 6 | `3641050f867d8d88` · 6 | `3641050f867d8d88` · 6 |
| PID tiến trình dịch vụ | không đổi | không đổi | không đổi |

Bộ học lại trong kho **trùng băm** bản đang phục vụ (soát lúc dựng). Phát hiện ở mục 4 vì thế áp cho bản đang chạy.

## 7. TRƯỚC / SAU (§60.4)

```
TRƯỚC:      D3/D4 chỉ thử với model giả (V11366, 12 ca); chưa có lượt học lại thật nào trên bản chép; «học hỏng giữa chừng» chưa thử.
SAU:        đã học lại thật 12 model trên bản chép DB đầy đủ; đã thử hỏng khi _retrain_all chết giữa lúc ghi (H2), mất tệp (H4) và bộ học lại chết giữa lúc ghi LSTM (H3b);
            phát hiện bộ học lại đếm lỗi sai khi _retrain_all chết giữa chừng. Mã đang chạy: KHÔNG đổi.
PHIÊN BẢN:  V11376 · 15/12/2026 tối · bộ học lại staging D3 (V11366) + van_tay D4 (V11366), chưa cài.
KIỂM:       dien_tap_hoc_that_out.txt «KET_QUA: 21/21 phép ĐẠT · đang phục vụ không đổi=True» · dien_tap_hoc_that_h3b_out.txt «KET_QUA: 6/6 phép ĐẠT · đang phục vụ không đổi=True».
```

## 8. Chưa thử (phạm vi)

- Ghi bù `FAILED` của scheduler sau lượt hỏng (mục 4). Bộ chạy gọi thẳng bộ học lại, không qua lịch.
- Mất điện thật, đĩa đầy thật: lượt này giết tiến trình, không cắt nguồn. Bộ nhớ đệm của hệ điều hành vẫn còn nên tệp ghi dở có thể khác lúc mất điện.
- Học lại trên **chính** thư mục đang phục vụ (đổi cơ chế): chưa làm, cần mã QD + phiếu cài.
- Hai cách giết đều là «đột tử» tiến trình. Model học xong mà **kém** (AUC tụt) thì không thuộc lượt này. Bộ học lại có cảnh báo AUC tụt riêng
  (`canh_bao_tut`), không tự gỡ về.
