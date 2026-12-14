# Học lại hằng tuần — trình anh trước lượt Chủ Nhật 20/12/2026 02:00

> Theo QD-102 (chỉ thị owner 15/12/2026 02:10:51): giữ nhịp học lại hằng tuần; trước lượt tiếp theo trình ngắn F1/F2 và D1–D5 — model hỏng, model sai
> nhưng vẫn chạy, dữ liệu / mốc cắt, bản tốt gần nhất, cách thay và trả về. **Học hằng tuần chưa từng được chứng minh làm tăng tỉ lệ trúng** — bản này
> chỉ nói về **an toàn** khi học lại.
>
> Mỗi câu ghi rõ nguồn: **[bản chép]** = đã thử trên bản chép F05 ngày 15/12 00:38–00:58 (không đụng hệ đang chạy) · **[máy chủ]** = đo trên DB máy
> chủ, chỉ đọc, 15/12 03:28 (`do_hien_trang_hoc_lai_out.txt`) · **[mã]** = đọc mã, chưa chạy thử. Chưa thứ gì ở đây là «đã chứng minh trên máy chủ».

## 1. Hiện nay mỗi Chủ Nhật 02:00 hệ làm gì

1. Chụp **toàn bộ 28 tệp model đang dùng** vào một thư mục mốc (checkpoint), kiểm từng tệp bằng mã băm; chụp không được thì **huỷ học lại** [mã].
2. Học lại 12 model (meta · xgboost · random-forest · LSTM × 3 miền) trên 300 ngày kết quả gần nhất (LSTM 500 ngày) rồi **ghi đè** model đang dùng [mã].
3. Giữ 6 checkpoint gần nhất, xoá bản cũ hơn [mã].

**Không có:** phép so model mới với model cũ trước khi dùng, và không tự trả về bản cũ khi model mới kém [mã]. Câu V11184 «không đạt thì tự động gỡ về»
đã rút lại (RL-080, 02/12/2026). Chỉ có một dòng ghi chú «AUC tụt» trong sổ huấn luyện — **không ai đọc** (không cảnh báo, không hiện trên trang) [mã].

**Tám Chủ Nhật gần nhất (18/10 → 13/12) [máy chủ]:** lượt nào cũng học xong 12/12 model, checkpoint chụp đủ. Ghi chú «AUC tụt» xuất hiện **12 lần**
(25/10 ×4 · 15/11 ×3 · 29/11 ×3 · 02/12 ×1 · 13/12 ×1). Ở các dòng đó AUC mới 0,47–0,51, cũ 0,50–0,55 — đều quanh 0,5 (mức đoán bừa). Theo ghi chú trong
mã `_v11184` (đo 13/09), AUC cũ và mới đo trên hai cửa sổ lệch nhau ⇒ con số «tụt» **không cho biết model mới thật sự kém hơn**.

## 2. F1 — model hỏng [bản chép]

| tình huống | hệ làm gì |
|---|---|
| tệp model **rỗng** | bước kiểm trước lượt sáng bắt được, nhưng **huỷ cả lượt sáng ba miền** (0/21 phiếu) — một tệp MT hỏng làm mất cả MN và MB |
| tệp model **rác, không rỗng** | **lọt** bước kiểm (bước này chỉ xem tệp có và khác rỗng); mất im lặng 1 phiếu (20/21); dòng tổng kết vẫn ghi «0 lỗi», chỉ có một cảnh báo mức WARNING «thiếu dòng» |
| chạy lại cả lượt sau khi sửa tệp | **không bù được** phiếu thiếu — lượt hai bỏ qua vì «đã có dự đoán» |
| trả tệp hỏng về checkpoint (`go_ve`) | chạy được, kiểm mã băm đạt, **không cần khởi động lại**; nhưng ra **model tuần trước** (checkpoint chụp TRƯỚC lượt học) |
| gọi riêng model thiếu sau khi trả tệp | bù được phiếu, đúng tham số lượt sáng — **ứng viên lệnh, chưa được duyệt**; dòng bù thiếu `run_id` |

## 3. F2 — model sai nhưng vẫn chạy [bản chép]

Thay 6 tệp model MN bằng model cũ 4 tuần: bước kiểm báo xanh 27/27, lượt chạy đủ 21/21, cả 7 số MN đổi so với bình thường. **Không phép kiểm nào hiện
có bắt được** model sai mà vẫn nạp được, vì không có bảng mã băm chụp ngay sau lượt học để so.

## 4. Dữ liệu và mốc cắt

- Học lại lấy **mọi ngày đang có** trong bảng kết quả lúc chạy (02:00 Chủ Nhật ⇒ tới hết thứ Bảy); **không có phép kiểm dữ liệu riêng** trước khi học [mã].
- Đo [máy chủ]: 300 ngày gần nhất MN, MT **không thiếu ngày nào**; MB thiếu 15 → 20/02 (4 ngày, nghỉ Tết). **Không có dòng kết quả nào** của ngày ≤ 12/12
  được ghi sau giờ học 13/12 02:00 ⇒ lượt 13/12 học trên dữ liệu đã đủ tới thứ Bảy.
- **Chưa kiểm:** kết quả bị sửa tại chỗ (bảng kết quả không có cột giờ sửa nên không truy được), và việc đặc trưng lúc học chỉ dùng dữ liệu trước ngày đích.

## 5. Bản tốt gần nhất [máy chủ]

- Đang giữ 6 checkpoint: 15/11 · 22/11 · 29/11 · 02/12 (trước lần sửa LSTM) · 06/12 · 13/12 — **đều chụp TRƯỚC lượt học**.
- Model đang phục vụ (ghi 13/12 02:00–02:03): **0/28 tệp trùng mã băm với bất kỳ checkpoint nào** ⇒ model tuần này **không có bản thứ hai**. Một tệp
  hỏng hôm nay thì bản gần nhất trả về được là **model học ngày 06/12** (checkpoint 13/12 chứa tệp ghi 06/12 02:00–02:03 — đã đo).

## 6. Cách thay và trả về đang có

- Trả từng tệp về checkpoint bằng `go_ve` — làm bằng tay; đã thử trên bản chép, **chưa thử trên máy chủ**.
- **Chưa có lệnh chuẩn** để bù phiếu thiếu trong ngày (sổ xử lý sự cố F05 mục 6 ghi «không tự chế lệnh»).

## 7. D1–D5 — mỗi đề xuất đổi gì, nguy cơ, cách trả về

| # | đổi gì | nguy cơ | trả về | cần anh |
|---|---|---|---|---|
| **D1** | bước kiểm trước lượt sáng **thử nạp** từng model (tệp rác bị bắt như tệp rỗng); dòng tổng kết đếm model lỗi | thêm thời gian trước lượt sáng (chưa đo); đi cùng luật hiện tại thì một tệp rác cũng huỷ cả lượt ba miền — nên quyết cùng D2 | trả `scheduler.py` bản trước + khởi động lại dịch vụ, so PID | duyệt → phiếu cài 6 mục |
| **D2** | một tệp hỏng **chỉ bỏ model / miền đó**, không huỷ cả lượt ba miền | đổi nguyên tắc «hỏng thì dừng hẳn» (cố ý an toàn); chạy thiếu model nên phải có cảnh báo rõ | như D1 | **anh quyết**: giữ dừng hẳn hay chỉ bỏ model hỏng |
| **D3** | chụp thêm một checkpoint **SAU** mỗi lượt học ⇒ model tuần này có bản thứ hai | thêm ~50 MB mỗi tuần (đo: mỗi checkpoint 48,7–50,2 MB); giữ 6 thư mục thì chỉ lùi được 3 tuần, muốn giữ 6 tuần phải tăng lên 12 (~600 MB) | trả `_v10646_retrain_guard.py` bản trước; không cần khởi động lại (chạy tiến trình riêng) | duyệt → phiếu cài |
| **D4** | bảng mã băm chụp ngay sau lượt học; bước kiểm trước lượt sáng so với bảng đó ⇒ bắt được model bị thay / sai như F2 | mỗi lần thay model bằng tay (kể cả trả về) phải cập nhật bảng, quên thì bước kiểm chặn lượt sáng | trả hai tệp bản trước + khởi động lại, so PID | duyệt → phiếu cài; làm cùng D3 |
| **D5** | đưa lệnh **gọi riêng model ML thiếu** vào sổ xử lý F05 mục 6, có đặt `run_id` | là lượt chạy tay — chỉ dùng khi một model ML mất phiếu vì tệp hỏng, không dùng để chạy lại lấy số khác; chỉ ML, không gọi AI (bù AI là D8, cần mã QD mới) | gỡ dòng lệnh khỏi sổ | **duyệt lệnh** (F05 cấm tự chế lệnh) |

Ngoài D1–D5: **D6** (lưới đỡ MB 17:55 tính thời gian) cần trình riêng; **D7** (cảnh báo khi lượt AI chết giữa chừng) được QD-102 cho dựng + thử trên bản chép
rồi cài theo phiếu; **D8** (lượt chạy lại gọi riêng model AI chưa có dòng) cần **mã QD mới** vì đụng hợp đồng «không chạy bù».
Không đề xuất nào đổi số, prompt, roster hay nhằm nâng tỉ lệ trúng (QD-085 G1).

## 8. Khuyến nghị của em

**D3 + D4 trước** — đây là hai chỗ bảo vệ model đang thiếu thật (model tuần này không có bản thứ hai; model sai không ai bắt). Cài trước 02:00 Chủ Nhật
20/12 thì lượt 20/12 đã có bản thứ hai và bảng mã băm. **D1** kèm theo nếu anh chọn D2. **D2** là lựa chọn nguyên tắc của anh. **D5** chờ anh duyệt lệnh.
Mọi thứ cài ngoài khung cấm, mỗi lần một phiếu 6 mục, thử trên bản chép trước.
