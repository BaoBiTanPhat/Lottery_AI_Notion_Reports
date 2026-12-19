# H0158-HERMES — SO SÁNH FINAL vs STRENGTH-HIỆU CHUẨN + KIỂM «3 NGÀY TRÙNG SỐ»

**Ngày:** 19/12/2026 21:00 · **Mã:** H0158-HERMES

## 1. FINAL (MAJ3_BASE) so với STRENGTH_CALIB trên 3 ngày đã chạy — có khác không?

| ngày | miền | FINAL MAJ3 | D STRENGTH | E STRENGTH_CALIB |
|---|---|---|---|---|
| 17/12 | MN | 57-12 | 57-12 | 57-12 |
| 17/12 | MT | 87-76 | 87-76 | 87-76 |
| 17/12 | MB | 04-19 | 04-19 | 04-19 |
| 18/12 | MN | 57-12 | 57-12 | 57-12 |
| 18/12 | MT | 87-76 | 87-76 | 87-76 |
| 18/12 | MB | 04-92 | 04-92 | 04-92 |
| 19/12 | MN | 57-12 | 57-12 | 57-12 |
| 19/12 | MT | 87-49 | 87-49 | 87-49 |
| 19/12 | MB | 04-19 | 04-19 | 04-19 |

**Kết luận:** BT không đổi — vì cả 5 model AI đều chọn cùng một số (bầy đàn), cách tổng hợp nào cũng ra cùng số. Strength chỉ phát huy khi model bất đồng. Vì vậy em KHÔNG đổi FINAL vội: đổi giờ cũng không đổi được số.

## 2. «3 ngày liên tục 3 miền cùng số» — kiểm trong sandbox

- 60 ngày 180 ô: BT trùng ngày liền kề = MN 74,6 % · MT 64,4 % · MB 79,7 % → lặp là tính chất của phương pháp tần suất (số dẫn đầu ít đổi).
- **Thử luật chống lặp** (BT trùng hôm trước → lấy số 2): 63/180 (z +0,28) vs MAJ3 gốc 74/180 (z +2,01) → **ép đổi số làm TỆ hơn**. Không áp dụng.
- **Nguyên nhân gốc:** các model đọc chung bảng tần suất 30 ngày → đồng loạt chọn số đứng đầu.

## 3. Tính trước cho ngày mai (20/12) — sandbox

TOP tần suất 30 ngày tính đến hết 19/12 (thứ model sẽ thấy sáng mai):

| miền | hạng 1 | hạng 2 | hạng 3 |
|---|---|---|---|
| MN | **79** (11) | 12 (9) | 57 (9) |
| MT | **57** (11) | 80 (9) | 88 (9) |
| MB | **04** (14) | 19 (12) | 61 (12) |

→ Sáng mai bảng tần suất đã đổi: MN dẫn đầu là 79 (57 rớt hạng 2-3), MT dẫn đầu là 57 (87 rớt khỏi top 5), MB vẫn 04. Số dự đoán MN/MT khả năng tự đổi — chờ model đọc bảng mới.

## 4. Việc tiếp

- Giữ FINAL MAJ3_BASE; D/E chạy shadow từ 20/12 (đã đăng ký).
- Đã ghi 2 script sandbox: `h0158_chong_lap_va_top5.py` · `h0158b_chong_lap_maj3.py`.
