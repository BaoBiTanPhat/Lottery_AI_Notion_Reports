# V11276 — FU-482 đợt K: rút lại tại chỗ gốc RL-100 — sổ kiểm kê 21/08 «424 job · 16 bảng · 21 bảng / 6,5 MB» (05/12/2026)

> Phiên: 05/12/2026 ~07:59 → ~08:10 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu, không đổi gì trên máy chủ)

## 1. Tóm tắt

Sổ kiểm kê dọn dẹp 21/08 ghi «424 job khác nhau», «16 bảng ngừng ghi còn người đọc», «21 bảng / 6,5 MB không ai đọc». «424» thật ra là số LƯỢT chạy mỗi
ngày (nhật ký 24–28/11: 420–425 lượt của 38–43 job). Hai số bảng của 21/08 — và cả bộ số thay thế ghi ngày 26/11 («27 bảng · 131,1 MB · 8,17 MB») — không
có phép đo hay kết quả nào đã commit nên không tái lập được ⇒ rút cả hai bộ (RM-17). Số tái lập được gần nhất (29/11, cùng định nghĩa «ngừng ghi >90
ngày»): 72 bảng — 43 còn mã sống đọc (144,5 MB), 29 không ai đọc (28,0 MB). Không quyết định nào dựa vào các số này (kiểm kê chỉ đọc, chưa cắt bảng nào).
Rút lại tại 13 chỗ gốc (RL-100).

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
| RL-100 | N9 | (21/08) «Nhịp chạy: **91 dòng crontab** trên máy chủ + **424 job** khác nhau trong tiến trình» · «thật sự không ai đọc chỉ có **21 bảng, tổng 6,5 MB — bằng 0,9%**» · «Nhóm 2 — 16 bảng NGỪNG GHI >90 ngày NHƯNG CÒN NGƯỜI ĐỌC» · (26/11, bộ số thay thế) «đúng là 27 bảng (131,1 MB), có 13 bảng bị sót» · «đúng là 8,17 MB khi tính cả chỉ mục» | «424» là **lượt chạy mỗi ngày**: nhật ký 24–28/11 425 · 424 · 425 · 424 · 420 lượt của 43 · 42 · 43 · 42 · 38 job. Số bảng 21/08 và bộ số 26/11 **không tái lập được** (không có kết quả đã commit) — rút cả hai (RM-17). Số tái lập được gần nhất 29/11, cùng định nghĩa >90 ngày: **72 bảng — còn đọc 43 (144,5 MB) · không ai đọc 29 (28,0 MB)**; thước 7 ngày 47 (144,7 MB) · 33 (28,2 MB) — `docs/phien_20261205/fu482/n9_dem_lai.py` | không có — QD-070 (21/08) mục (2) «kiểm kê read-only, không cắt gì»; chưa bảng nào bị xoá theo các số này |

1. `c_journal.json` (đúc kết 29/11, từ `journalctl -u lottery` 23/11 20:10 → 29/11 19:40): ngày đủ 24 giờ 24/11 425 lượt / 43 job · 25/11 424 / 42 · 26/11
   425 / 43 · 27/11 424 / 42 · 28/11 420 / 38 ⇒ «424» trùng số lượt, không phải số job. Nhật ký 21/08 không còn (journal giữ ~6 ngày) — không đếm lại được ngày đó.
2. `d_tong_hop.json` (260 bảng 29/11): thước 7 ngày của chính bản 29/11 — ghi trong 7 ngày 165 (725,0 MB) · khoá 4 (216,3 MB) · ngừng ghi còn đọc 47 (144,7 MB) ·
   ngừng ghi không ai đọc 33 (28,2 MB) · rỗng 11. Thước >90 ngày (lần ghi cuối trước 31/08) cùng định nghĩa sổ 21/08: 72 bảng — còn đọc 43 (144,5 MB) · không
   ai đọc 29 (28,0 MB).
3. Trạng thái 21/08: không có kết quả đã commit — bản 29/11 so với nền `nen_2108.json` ở scratchpad (chưa commit). Bộ số thay thế 26/11 chỉ có câu khẳng định ở
   `KE_HOACH_DON_DEP_20261126.md` mục 0a (rà IV.b: «KHÔNG TÌM THẤY trong tệp kết quả nào đã commit»).
4. QD-070 (21/08) mục (2): «Kiểm kê ĐÃ LÀM read-only, không cắt gì»; từ 26/11 không có commit xoá bảng ⇒ không quyết định nào dựa vào.
5. Chỗ gốc (`git grep` hai kho): kho riêng KIEM_KE_DON_DEP_20260821 (tóm tắt · bảng + «424 job» · Nhóm 2 · tổng thu về · bảng câu hỏi) · CAT_GIAM_… (bảng tài liệu) ·
   KE_HOACH_DON_DEP_20261126 mục 0a; kho công khai V11098 REPORT (Nhóm 2 · bảng nguồn «21 bảng/6,5 MB · 424 job APScheduler» · bảng câu hỏi · đoạn kết) ·
   CONTEXT (sau khối số) · V11200 evidence KE_HOACH bản công khai. Các chỗ đã đính chính đúng («424 lượt của 42 job» — KE_HOACH:104 · V11196) giữ nguyên.

## 4. Hướng xử lý và vì sao chọn

Rút cả số 21/08 lẫn bộ số thay thế 26/11 vì cả hai đều không tái lập được — thay một số không tái lập bằng một số không tái lập khác là đúng lỗi RM-17.
Đưa số tái lập được gần nhất (29/11) và ghi rõ khác ngày / khác số bảng để không ai đọc nó thành «số đúng của 21/08».

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261205/fu482/n9_dem_lai.py` (+ `n9_dem_lai_out.txt`) — đếm lại từ kết quả đã commit, chỉ đọc.
- `docs/phien_20261205/fu482/rut_lai_n9.py` — RL-100: 7 ghi chú kho riêng + 6 kho công khai, sổ rút lại 99 → 100.
- `docs/phien_20261205/fu482/thu_chan_n9.py` (+ `thu_chan_n9_out.txt`) — thử hai chiều cổng `_v11085`.
- Không đổi gì trên máy chủ.

## 6. Cổng kiểm

    n9_dem_lai.py           KQ_N9: 424 = lượt/ngày (420–425 lượt · 38–43 job) | 29/11 >90 ngày: 72 bảng · còn đọc 43 (144.5 MB) · không ai đọc 29 (28.0 MB) | 29/11 7 ngày: còn đọc 47 (144.7 MB) · không ai đọc 33 (28.2 MB) | 21/08 + 26/11 = KHÔNG TÁI LẬP
    thu_chan_n9.py          THU_CHAN_N9=DAT · bản HEAD chưa chèn bị chặn 2 chỗ (thoát 1) · bản đã chèn thoát 0
    _v11085 (quét kho)      PRJ_RETRACTION=SACH
    _v11088 (quét kho)      PRJ_WINDOW=SACH · miễn trừ hẹp FU-511 (a) cho 3 tệp cũ

Cổng báo cáo ① ② và `_v11062 --kiem` chạy sau khi ghi — đầu ra ở `docs/phien_20261205/cong_bao_cao_v11276_*.txt`.

## 7. Vướng vấp

- Chạy phép thử hai chiều TRƯỚC khi ghi ⇒ chiều 2 báo hỏng (tệp chưa chèn) — chạy lại sau khi ghi: đạt.
- Nhật ký 21/08 không còn — «424 = lượt» khẳng định bằng nhật ký 24–28/11 (lịch chạy cố định mỗi ngày), ghi rõ.

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu).

## 9. Theo dõi tiếp

- **FU-482** (hạn 06/12): NOT_READY N10 («next-day MN→MT +24,29 / +21,61pp» chưa đo lại đúng định nghĩa V94).
- **FU-486** 17:45 hôm nay · **FU-520** lượt tối 20:35 hôm nay · **FU-521** chờ owner duyệt ảnh.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01/12 10:02:06 · 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` · QD-086 |
| `CODE_DID` | 424 lượt/ngày của ~42 job; 29/11 >90 ngày 72 bảng (43 còn đọc · 29 không ai đọc) | `evidence/n9_dem_lai_out.txt` |
| `DOC_SAID` | «424 job khác nhau» · «16 bảng» · «21 bảng / 6,5 MB» · «27 bảng · 131,1 MB · 8,17 MB» | KIEM_KE_DON_DEP_20260821 · KE_HOACH_DON_DEP_20261126 · kho công khai V11098 / V11200 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã rút lại tại chỗ gốc (RL-100).

TanPhatAI cần làm: thêm RL-100 vào sổ rút lại của TanPhatAI (100 mục); theo dõi FU-482 phần còn lại N10 (hạn 06/12).
