# CONVERSATION_CONTEXT V11356 — đêm 14→15/12/2026

## Lời owner (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của agent dán lại.
- **Agent hiểu:** làm tiếp các mục mẹ agent tự làm được, theo thứ tự hạn.
  - FU-539: chờ phép kiểm tự nhiên sau 18:45 ngày 15/12.
  - FU-496: 7 bộ ảnh chờ duyệt (V11354).
  - FU-493: xong phần agent ở V11355, chờ owner chọn D1–D8.
  - ⇒ Mục kế tiếp là **FU-501 — chuẩn bị G6** cho lượt cron 01/01.
- **Phạm vi QD-101:** «chuẩn bị G6» nằm trong «ĐƯỢC LÀM». Hai script G6 là công cụ đo chạy bằng cron (chỉ đọc DB), không phải cấu hình máy chủ. Không đổi số / prompt / roster / crontab.
- Không có câu owner nào khác trong phiên sau 19:43.

## Agent đã làm gì

1. Đóng V11355: kho riêng 3 commit, kho công khai 2 lượt đẩy; cổng ① 390/429 + 39 miễn trừ · ② 1/1. Sau đó vào FU-501.
2. Đọc mục FU-501 / FU-327 / FU-478 trong sổ, hai script G6, `_v11033_cong_nguon_rong.py`, `save_final_bundle` (`database.py`), job `t10_chot` và `_v10945_edge_gate.py`.
3. Đo hiện trạng trên máy chủ (chỉ đọc, `fu501/do_hien_trang_g6.py`):
   - tệp cổng nguồn rỗng không có trên máy chủ;
   - khoá /choi MN thứ Bảy vắng theo luật;
   - không tháng nào có bundle lệch ảnh chụp lúc chốt;
   - cổng lợi thế đóng cả 3 miền.
4. Sửa ba tệp `web/backend/`: chỉ thêm hàm mới, không đổi hàm thư viện cũ.
5. Viết `fu501/thu_chan_g6.py` (máy dev, DB mini, bản cũ lấy từ git) ⇒ 17/17.
6. Viết `fu501/chay_tren_may_chu_g6.py` (máy chủ, thư mục tạm, DB chỉ đọc) ⇒ 6/6; thư mục tạm đã xoá.
7. Viết phiếu cài 6 mục và bộ cài `cai_g6_fu501.py`: kiểm trước cài 01:38 ⇒ cài 01:39 ⇒ kiểm sau cài 01:45. Cả ba ĐẠT; PID không đổi; crontab không đổi.
8. Quét ngược §60 bằng máy (`fu501/quet_nguoc_g6.py`) + thử chặn. Bổ sung ghi chú vào PLAYBOOK (dòng 20:30 / 20:40) và THIET_KE_HE_FINAL (tiêu chí tháng). Chạy lại bộ thử đầu phiên V11226 ⇒ 4/4.
9. Viết báo cáo; `ghi_tai_lieu_v11356.py` chạy khô rồi `--ghi`.

## Vấp ở đâu

- **Gắn DB chỉ đọc trên Windows:** `ATTACH 'file:<đường dẫn máy dev>'` lỗi ⇒ đổi sang `Path.as_uri()` + `uri=True`.
- **Ký tự xuống dòng:** ca SS3 trượt chỉ vì tiến trình con in `\r\n` ⇒ bỏ `\r` trước khi so.
- **Phép so cũ ↔ mới:** dòng `XONG` cuối nằm ở mục khác nhau giữa hai bản ([7] cũ, [9] mới), cộng một dòng trống trước khối [0] ⇒ tách riêng hai dòng đó; mọi mục khác vẫn so từng chữ.
- **Suýt đặt cổng 1 ngày:** khoá /choi MN thứ Bảy vắng theo luật owner (V10781 E5) ⇒ cửa sổ 3 ngày lịch.
- **Suýt sót bước đọc lượt 01/01:** công cụ `_v11220_g6_doc.py` viết cứng tệp 20261201, không dùng lại được ⇒ ghi bước đọc 01/01 vào mục FU-501.
- **Cổng cửa sổ chọn bắt báo cáo nháp:** dòng soát bundle có chữ «bạch thủ» nằm gần «cửa sổ 90 ngày» của cổng lợi thế.
  - Chỗ đáng lưu ý thật là bảng cổng lợi thế: đó là tỉ lệ bạch thủ so với chọn bừa, chỉ trên một cửa sổ.
  - Đã ghi rõ đây là cửa sổ cố định của QD-013, cố ý trích một cửa sổ, không phải tuyên bố hiệu quả, và trỏ tới đủ bộ cửa sổ 14 ngày · 30 ngày · 90 ngày · 180 ngày (TW-001, V11084 / V11086).
  - Không sửa cổng, không đổi chữ dòng bị bắt.

## Kết quả cổng (chạy 15/12 sau khi ghi tài liệu)

| phép | kết quả |
|---|---|
| `thu_chan_g6.py` | `THU_CHAN_G6=DAT 17/17` |
| `chay_tren_may_chu_g6.py` | `MAY_CHU_G6=DAT 6/6` · thư mục tạm đã xoá |
| `cai_g6_fu501.py` (kiểm trước 01:38 · cài 01:39 · sau cài 01:45) | `KIEM_TRUOC_G6_FU501=DAT` · `CAI_G6_FU501=DAT` · `SAU_CAI_G6_FU501=DAT` |
| `quet_nguoc_g6.py` | trước khi ghi: 31 tệp, 0 chưa phân loại · sau khi ghi: 32 tệp (thêm báo cáo của chính bản này), 0 chưa phân loại · thử chặn: tệp lạ ⇒ thoát 1 |
| `thu_chan_dau_phien.py` (V11226) | `THU_CHAN_DAU_PHIEN_V11226=DAT` 4/4 |
| `ghi_tai_lieu_v11356.py --ghi` (01:52) | `GHI_TAI_LIEU_V11356=XONG` · ghi đủ bốn mặt · `governance_seq` → 668 · sổ treo 6 mục, 0 quá hạn, 0 mồ côi |
| `_v11062_nang_version.py --kiem` | `NANG_VERSION_V11062=ĐẠT` (K1–K4) |
| `_v11027_so_muc_quan_tri.py` | không mục nào mất |
| `KIEM_QD101` (trong `ghi_tai_lieu`) | `DAT` |
| `_v10920_decision_ledger.py` | không quyết định nào trôi; 1 phép không kết luận được — DB local cũ hơn 6 giờ (RM-01), không phải trôi |
| `_v11085` · `_v11088 --tep` | `SACH` trên báo cáo (sau khi thêm ghi chú cửa sổ ở mục 3.4) |
| bộ lọc công khai | `DAY_CONG_KHAI=SACH` · 5 tệp; REPORT bỏ đúng 2 dòng dự kiến (dòng vận hành / an toàn máy chủ ở mục 2 · mục 8) + che 1 đường dẫn máy dev; CONTEXT che 1 đường dẫn máy dev; 3 tệp bằng chứng khớp kho riêng từng chữ (bỏ qua ký tự CR) · `_v11085` · `_v11088` `SACH` trên bản công khai |
| cổng báo cáo ① toàn dải | `391/430 BẢN ĐẠT` + 39 bản nợ di sản miễn trừ (QD-075 k7 · QD-086 C8) |
| cổng báo cáo ② `V11356` | `1/1 BẢN ĐƯỢC CHỈ ĐỊNH ĐẠT` |
| commit | kho riêng `beedfa8` (nhánh `fu438/admin-only-p0a`) · kho công khai `fcd61f0` (`main`) — cả hai đã đẩy |

**Bằng chứng công khai:** `thu_chan_g6.py` · `thu_chan_g6_out.txt` · `quet_nguoc_g6_out.txt`.

**Chỉ ở kho riêng:** các script chạy trên máy chủ (đo hiện trạng, chạy thử, bộ cài), kết quả thô `ket_qua_may_chu_g6.json`, phiếu cài đầy đủ, `quet_nguoc_g6.py` (danh sách thư mục bỏ qua chứa tên thư mục mà bộ lọc công khai cắt).

TanPhatAI cần làm: cập nhật «00 Current Control» lên V11356 — FU-501 đã cài 15/12 01:39 (tầng DEPLOYED), chờ đọc lượt cron G6 ngày 01/01/2027 (FU-501 hạn 02/01/2027); dòng cuối phải là `TONG_KET_V11212=XONG`, còn `CHAN_NGUON_RONG` / `KHONG_DO_DUOC` nghĩa là tháng đó không có số để đọc.
