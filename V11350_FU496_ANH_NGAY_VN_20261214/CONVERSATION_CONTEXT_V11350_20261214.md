# CONVERSATION_CONTEXT V11350 — 14/12/2026 tối

## Lời owner (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của agent dán lại.
- **Agent hiểu:** làm tiếp các mục mẹ agent tự làm được, theo hạn. FU-496: V11348 tab «Hiệu quả» · V11349 a3b · bản này khung v2-11 (+ chỗ còn lại của v2-6).
- **Phạm vi QD-101:** dựng bộ ảnh nằm trong «ĐƯỢC LÀM». Cài giao diện khi chưa có ảnh duyệt nằm trong «CHƯA ĐƯỢC».
- Không có câu owner nào khác trong phiên sau 19:43.

## Agent đã làm gì

1. Đọc mã bốn chỗ kế hoạch ghi cho v2-11 (search · accuracy · pnl-tracker) và hai chỗ v2-6 (settings :926 · :1705).
2. Quét mọi chỗ gọi `toISOString` trong `web/frontend` ⇒ 9 chỗ: 7 sai, 2 đã đúng (`review-dashboard.html`, V10964 — có chú thích tả đúng lối sai cũ).
3. Soát `de_xuat_cai_dat.py`: chỉ sửa `settings.js:1705`, **sót `settings.js:926`** dù kế hoạch ghi đủ hai chỗ ⇒ bù vào đề xuất (nay 15 HTML + 9 JS).
4. `so_sha_trang.py` (chỉ đọc máy chủ): 5 tệp trang kho = máy chủ.
5. Viết `de_xuat_ngay_vn.py` (3 trang) + phép thử chạy nguyên văn mã trang trong Node, đồng hồ giả, 3 múi giờ máy × 8 mốc. Thử trước rằng Node trên máy dev nhận biến `TZ` (đổi đúng độ lệch ở 3 múi).
6. Dựng `anh_ngay_vn.py`: 5 khung TRƯỚC | SAU lúc 03:00 sáng 15/12 + bảng phép thử.
7. Tra sổ rút lại: RL-091 nói `/pnl-tracker` là nơi owner nhập **cược thật** ⇒ đọc tiếp luồng nạp của trang.
   - Thấy `reloadAll()` ghi đè ô «Ngày» bằng `snap.today` của máy chủ (`vn_now`) ⇒ lỗi pnl chỉ hiện lúc đang nạp / nạp lỗi.
   - Khung pnl trong ảnh lần đầu phóng đại ⇒ sửa ảnh, ghi cả hai trạng thái.
   - Tra lịch sử mã: bước ghi đè có ngay từ commit tạo trang (16c313c, 10/05/2026).
8. Đọc DB máy chủ, chỉ đọc (`doc_du_lieu_ngay_vn.py`, 21:51): sổ cược thật 28 lệnh; 3 lệnh khoá 00:00–07:00 mang ngày hôm trước; 17/28 lệnh nhập bù. Không quy cho lỗi, không sửa sổ.
9. Soát mọi nơi trỏ tới đoạn sẽ đổi (`todayVN` · `setQuickDate` · `accuracy.js?v=`): không cổng nào dò ⇒ đổi không làm vỡ cổng.
10. Cập nhật `KE_HOACH_BO_ANH.md`; `ghi_tai_lieu_v11350.py` chạy khô (6 mục treo, 0 quá hạn, K1 QD-101 đạt), rồi `--ghi`.

## Vấp ở đâu

- **Khung pnl lần đầu phóng đại lỗi** — chạy `todayVN()` mà chưa đọc phần nạp sau của trang. Sửa trước khi công bố (mục 3.3 báo cáo).
- **Sót `settings.js:926` trong đề xuất V11348 / V11349** — ghi đủ bốn phần ở mục 3.4 báo cáo.
- **Số dòng trích trong bản nháp báo cáo lệch 1** (`accuracy.js:520` thật ra là 519; `pnl_settlement.py:155` thật ra là 157) — kiểm bằng `grep -n` trước khi ghi tài liệu, đã sửa cả trong docstring đề xuất.

## Kết quả cổng (chạy 14/12 sau khi ghi tài liệu)

- `de_xuat_ngay_vn.py` ⇒ `DE_XUAT_NGAY_VN=AP_DUOC` (TRƯỚC sai 20 ca ở máy giờ VN · SAU sai 0 ca trên cả 3 múi giờ) · `de_xuat_cai_dat.py` ⇒ `DE_XUAT_CAI_DAT=AP_DUOC` (15/15 + 9/9).
- `so_sha_trang.py` ⇒ `SO_SHA_TRANG=KHOP` (5 tệp) · `anh_ngay_vn.py` ⇒ `ANH_NGAY_VN=XONG` (đã xem ảnh).
- `ghi_tai_lieu_v11350.py --ghi` ⇒ `GHI_TAI_LIEU_V11350=XONG` (governance_seq 662; 6 mục treo, 0 quá hạn).
- `_v11062_nang_version.py --kiem` ⇒ ĐẠT · `_v11027_so_muc_quan_tri.py` ⇒ không mục nào biến mất · `_v20261214_kiem_qd101.py` ⇒ `KIEM_QD101=DAT`.
- `_v11085_cong_rut_lai.py --tep` ⇒ SACH · `_v11088_cong_cua_so_chon.py --tep` ⇒ SACH.
- `_v10920_decision_ledger.py` ⇒ không quyết định nào trôi; 1 phép không kết luận được vì DB local cũ (như các lượt trước, RM-01).
- `_v10921_report_gate.py` ① trước khi đẩy công khai: thiếu đúng V11350 (đúng thứ tự — chưa đẩy).
- Bằng chứng công khai: `de_xuat_ngay_vn.py` · `de_xuat_cai_dat.py` · `thu_ngay_vn.txt` · `anh_ngay_vn.png`. `du_lieu_ngay_vn.json` (ngày giờ khoá từng lệnh cược thật) chỉ ở kho riêng — báo cáo mục 3.3 đã tóm đủ số.
- Sau khi đẩy công khai (653b4d1): ① toàn dải ⇒ **385/424 bản đạt** + 39 bản nợ di sản miễn trừ, mã thoát 0 · ② `V11350` ⇒ **ĐẠT**.
- Bản riêng ↔ bản công khai: REPORT · CONTEXT · 4 tệp bằng chứng giống nhau; dòng «TanPhatAI cần làm:» = 1.
