# H0147-HERMES — BỔ SUNG: PROMPT TỪNG NGÀY · «THÁNG 5 MT/MN THẮNG NHIỀU» · XÂY ML CHO HERMES (T12)

**Ngày:** 17/12/2026 22:05 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0147-HERMES

---

# H0147-HERMES — BỔ SUNG: PROMPT TỪNG NGÀY · «THÁNG 5 MT/MN THẮNG NHIỀU» · XÂY ML CHO HERMES (T12)

> Owner 17/12 ~22:05 (voice): «Prompt chắc chắn các ngày đó có thể sẽ khác nhau — chi tiết prompt từng ngày luôn.
> Anh nhớ có một khoảng thời gian tháng 5 hay sao đó MT và MN thắng nhiều lắm… sau đó fix gì thêm rồi từ đó giảm sút
> hẳn — đưa vào tìm hiểu lý do. Còn ML Hermes chứ có đang kế thừa — cần xây dựng cho mình đi nhưng cần kiểm chứng sandbox.»

## 1. PROMPT TỪNG NGÀY — thêm câu hỏi cho Claude Code

Đã bổ sung vào bộ câu hỏi H0146:
- **Q10.** Với **30 ngày–miền xấu nhất** (H0056: MN 05-08, 05-09, 02-24, 11-27, 05-10, 03-15, 04-01, 02-23, 03-25, 02-16 · MT 06-16, 06-24, 04-11, 03-20, 02-25, 03-24, 10-06, 10-14, 11-27, 11-13 · MB 05-24, 06-02, 07-03, 05-19, 06-29, 07-20, 07-27, 07-28, 08-22, 04-20): **prompt từng ngày một** — mã băm (hash), version, nội dung khác nhau chỗ nào (nếu có).
- **Q11.** Lịch sử **prompt webapp** theo ngày (từ khi có versioning → nay): ngày đổi · khác gì.
- **Q12.** Prompt webapp ngày **01/05, 15/05, 01/06, 01/07** (đại diện «tháng 5») để đối chiếu.
- Ghi chú phía Hermes: prompt dựng lại cho ngày cũ (H0056) lấy DB 16/12 → dòng «Trạng thái bằng chứng» có mốc 29/11/2026 — **không giống y bản chạy khi đó** (đã cảnh báo ở H0057). Vì vậy prompt từng ngày (nguyên văn) mới trả lời được câu «prompt lúc đó khác gì».

## 2. «THÁNG 5 MT/MN THẮNG NHIỀU» — BẢNG THÁNG THẬT (bản sao DB, nền miền–ngày đúng)

Tỷ lệ **bạch thủ** của `final_bundles` (ACTIVE) theo tháng, z so nền `b = |đuôi 2 số mọi giải cả miền|/100`:

| tháng | MN | MT | MB |
|---|---|---|---|
| 03 | 13/31 z −0,10 | **17/31 z +2,30** | 12/31 z +1,91 |
| 04 | 16/30 z +1,04 | 12/30 z +0,52 | 7/30 z −0,03 |
| **05** | **12/31 z −0,42** | **12/31 z +0,39** | 3/31 z −1,83 |
| 06 | 14/30 z +0,42 | 10/30 z −0,15 | 6/30 z −0,51 |
| 07 | 11/31 z −0,80 | 8/31 z −1,12 | 5/31 z −0,95 |
| 08 | 13/31 z −0,15 | 11/31 z +0,05 | 7/31 z −0,16 |
| 09 | 15/30 z +0,80 | 5/30 z −2,08 | 8/30 z +0,41 |
| 10 | 16/31 z +0,97 | 12/31 z +0,25 | **15/31 z +3,17** |
| 11 | 11/30 z −0,73 | 12/30 z +0,55 | 7/30 z −0,07 |

⇒ **Tháng 5 KHÔNG phải đỉnh**: MN z −0,42 (dưới nền), MT z +0,39 (nhiễu); không có «thắng nhiều».
**Nguồn ký ức «MT từ tháng 2 đến tháng 5 hơn đánh bừa +9,57pp, z 3,74» là V10947 (01/08) — ĐÃ RÚT LẠI (RL-083, 02/12/2026):** nền 16,49 % là nền của **một đài**, nền thật miền–ngày ≈ 35,1 % → đo lại z +1,78 (đo trong cửa sổ chọn) → **chưa chứng minh**.
**Cái thật đã xảy ra tháng 5:** **retrain ML chết 7 Chủ nhật 17/05 → 12/07** (lỗi `I/O operation on closed file`, 12/12 model chết trong 1 giây); sửa 15/07 (V10800/V10952). Ngoài ra, tháng 6 trở đi MT giảm (6: −0,15 · 7: −1,12) — nhưng chưa đủ mạnh để nói «giảm sút hẳn» (z −1,12).

**Cần điều tra thêm (đưa vào câu hỏi Claude):** ngày nào đổi gì từ gốc (prompt/model/tham số/quy tắc) quanh 15/05–15/07; có phải retrain chết làm ML kém đi → total kém đi? Đây là **giả thuyết**, chưa kiểm.

## 3. ML CHO HERMES — T12 (sandbox, đăng ký trước)

Hermes hiện **không có ML** (chỉ 5 AI + baseline). Webapp có 4 ML + 2 smart. Đề xuất xây cho Hermes:

- **T12a — dựng lại 3-4 ML trên `hermes_platform.sqlite`** (16k kết quả xổ): Random Forest · XGBoost · LSTM · Meta-Learning (nhập khẩu ý tưởng, viết mới — không đọc DB webapp).
- **T12b — chống leak:** walk-forward — train chỉ dữ liệu quá khứ, test phần sau; chuẩn hoá fit trên train; ghi hash/version.
- **T12c — so sánh:** cùng 180 ô 60 ngày (18/10→16/12) với 5 AI + baseline; nếu hơn thì mới tính chuyện đưa vào luồng shadow.
- **T12d — retrain cadence:** test hàng tuần vs hàng tháng.
- **Đăng ký trước** vào `DANG_KY_THU_NGHIEM.json` trước khi chạy; chưa đụng live 18–31/12.

## 4. Bổ sung vào bộ câu hỏi H0146 (gửi Claude Code)
Q10 prompt từng ngày (30 ngày xấu nhất) · Q11 lịch sử prompt webapp theo ngày · Q12 prompt 01/05, 15/05, 01/06, 01/07 ·
Q13 ngày nào đổi gì quanh 15/05–15/07 (retrain chết) · Q14 ML webapp chạy khi nào, chết khi nào, sau 15/07 có ổn không ·
Q15 trước/sau 15/07 tỷ lệ trúng MT/MN có khác nhau không (số của webapp).
