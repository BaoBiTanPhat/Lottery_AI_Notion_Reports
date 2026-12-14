# CONVERSATION_CONTEXT V11360 — đêm 15/12/2026 (03:45 → 04:2x)

## Lời owner (nguyên văn)

- **15/12/2026 02:10:51:** *"xem và xử lý tiếp nha em"*, kèm bài TanPhatAI dán nguyên khối (chép nguyên văn:
  `docs/phien_20261206/chi_thi_1512/BAI_TANPHATAI_1512_NGUYEN_VAN.md`).
- **Agent hiểu:** bản này làm mục «kiểm nội dung prompt thật gửi từng hãng» của QD-102 — chỉ đọc (mục D bài TanPhatAI, dòng 66–68 · 89). Mọi thay đổi
  prompt thuộc nhóm «phải trình riêng trước» ⇒ không sửa. Làm ngay sau khi đóng V11359, cùng đêm.
- Không có câu owner nào khác trong phiên sau 02:10:51.

## Agent đã làm gì

1. Đọc lại ma trận A-10 06/12 (`fu525/MA_TRAN_A10.md`) + chú thích phản biện V11297; tra sổ: FU-525 đóng («gói sửa chuyển FU-531»), FU-531 đóng theo
   QD-101 («Giữ như QD-094 … Bảng từng mục A/D không lập») ⇒ không có mục theo dõi mở cho các lệch A-10.
2. Đọc mã tầng gọi hãng: câu đuôi từng hãng, điều hướng, tham số, nhánh sửa prompt (tắt), đường thay gemini (không có cho gemini-2.5-flash).
3. `prompt/doc_nguon_db_1512.py` (kho riêng): đọc kết quả xổ 01/11 → 14/12 từ DB máy chủ chỉ đọc (289 dòng).
4. Dump thêm prompt 12 · 13 · 14/12 bằng `fu525/dump_khop_bam.py` (bản sao mã đang chạy, chặn mạng) — để thấy lỗi theo dữ liệu (Chủ Nhật MN · đài xổ
   hai thứ) trên **mã hiện hành**, không chỉ mã 06/12. Ba lượt khớp băm 9/9.
5. `prompt/kiem_payload_1512.py` (máy dev, không kết nối): K0–K14 trên 60 payload; `prompt/thu_chan_kiem_payload_1512.py`: 10 ca làm hỏng + 1 bản sạch.
6. Viết báo cáo; `ghi_tai_lieu_v11360.py` ghi bốn mặt + một dòng kết quả sổ tương tác (không đổi khối nào trong sổ theo dõi).

## Vấp ở đâu

- **Đoán tên bảng:** bản nháp script đọc `MODEL_CONTEXT_MODE` (không tồn tại) ⇒ in `None`; tên thật `MODEL_DISTRIBUTION_POLICY`, chỉ là nhãn ghi vào vết
  (RM-10). Đúng chỗ chỉ thị nhắc: nhãn không chứng minh nội dung.
- **Đếm sai phạm vi:** bản nháp K13 đếm «luật riêng MB» trên cả payload MB ⇒ giới hạn về MN/MT; thêm phép kiểm thẳng nội dung khối ĐIỀU KIỆN.
- **Số trong bản nháp báo cáo:** ghi «khoảng cách 9–60 giây» và «42/42 · 18/18» theo lần chạy 51 payload ⇒ đo lại trên 60 payload: MT ← MN(D) 9–11 giây,
  MB ← MT(D) 9–13 giây, MB ← MN(D) 49–52 phút; 39/39 MN/MT · 21/21 MB. Sửa báo cáo theo số đo.
- **Giờ chạy dump:** bắt đầu 03:54:17, sớm hơn mốc 03:55 tự đặt khoảng 1 phút; chỉ đọc + chép vào thư mục tạm, ba lượt DAT.
- **Ghi chú làm việc ghi lệch:** ghi chú agent mang từ phiên trước nói FU-531 đóng với nội dung «giữ như QD-094; bảng từng mục A/D không lập» — đối chiếu sổ: tiêu đề khối
  mới nhất là «Q12 nhãn CHOT_1_SO — ĐÓNG: giữ nhãn như nay», hai câu kia nằm trong thân khối. Báo cáo trích đúng thân khối.

## Kết quả cổng

| cổng | kết quả |
|---|---|
| dump 12 · 13 · 14/12 | `DUMP_KHOP_BAM=DAT` ×3 |
| `kiem_payload_1512.py` | `KIEM_PAYLOAD_1512=DAT` (60 payload) |
| `thu_chan_kiem_payload_1512.py` | `THU_CHAN_KIEM_PAYLOAD=DAT 11/11` |
| `ghi_tai_lieu_v11360.py` chạy khô → `--ghi` | `GHI_TAI_LIEU_V11360=XONG` · governance_seq 672 · 6 mục treo · quá hạn 0 · sổ theo dõi không đổi |
| `_v11062_nang_version.py --kiem` | `NANG_VERSION_V11062=ĐẠT` |
| `_v11027_so_muc_quan_tri.py` | không mục nào biến mất |
| `_v20261214_kiem_qd101.py` | `KIEM_QD101=DAT` |
| `_v10920_decision_ledger.py` | không quyết định nào trôi; 1 phép không kết luận được (DB local cũ — RM-01) |
| bộ lọc công khai (`day_cong_khai.py`) | `DAY_CONG_KHAI=SACH`, 6 tệp; diff riêng ↔ công khai (bỏ CR) = 0 ở cả 6; tệp điều hướng sinh lại, `DIEU_HUONG_KHOP_THU_MUC=DAT` |
| `_v11085` / `_v11088` trên bản công khai (REPORT + CONTEXT + 2 tệp kết quả) | `PRJ_RETRACTION=SACH` · `PRJ_WINDOW=SACH` |
| cổng báo cáo ① toàn dải · ② V11360 | ① 395/434 đạt + 39 bản nợ di sản miễn trừ · ② 1/1 |
| commit | kho riêng `78b934c` · công khai `94d312d` |

**Bằng chứng công khai:** `kiem_payload_1512.py` · `kiem_payload_1512_out.txt` · `thu_chan_kiem_payload_1512.py` · `thu_chan_kiem_payload_1512_out.txt`.

**Chỉ ở kho riêng:** `doc_nguon_db_1512.py` (chạy từ xa) · `nguon_db_1512.json` · bản dump đầy đủ `fu525/dump/` + tệp kết quả dump.

TanPhatAI cần làm: dùng `REPORT_V11360` mục 3 (payload thật 60/60 khớp băm trace + câu đuôi từng hãng + 1.306 số nguồn đúng DB) thay cho nhãn
`FULL_CONTEXT` / dấu ô nhiễm 0 khi nói «prompt đạt thuần ngữ cảnh»; ghi 20 lệch A-10 còn nguyên và đang giữ theo QD-101 vào «00 · Current Control».
