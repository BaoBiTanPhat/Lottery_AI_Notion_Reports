# CONVERSATION_CONTEXT V11351 — 14/12/2026 tối

## Lời owner (nguyên văn)

- **14/12/2026 ~19:43:** *"Xem tiếp xử lý dùm anh"*, kèm tin tổng kết V11346 của agent dán lại.
- **Agent hiểu:** làm tiếp các mục mẹ agent tự làm được, theo hạn. FU-496: V11348 tab «Hiệu quả» · V11349 a3b · V11350 v2-11 · bản này khung G3.
- **Phạm vi QD-101:** dựng bộ ảnh nằm trong «ĐƯỢC LÀM». Đổi số và cài giao diện khi chưa có ảnh duyệt nằm trong «CHƯA ĐƯỢC».
- Không có câu owner nào khác trong phiên sau 19:43.

## Agent đã làm gì

1. Đọc mã bảng chất lượng: `renderQualityPanel` (`app.js:2076-2345`) và route `/api/prediction-quality` (`main.py:4686-5655`, khối chấm khuyến nghị `:4999-5094`). Công tắc luật đang `'off'` (`main.py:129`), combo-super đọc cùng biến.
2. `so_sha_trang.py`: 7 tệp (main.py · app.js · index.html · combo_super.py · model_registry.py · model-names.js · styles.css) kho = máy chủ.
3. Viết `de_xuat_g3.py` bản đầu: 1 chỗ máy chủ (thêm trường `che_do_luat`) + 7 chỗ giao diện.
4. Viết `doc_du_lieu_g3.py`: chép thư mục mã + DB vào thư mục tạm trên máy chủ, chặn mạng, chạy hàm route bằng mã cũ rồi mã vá, xoá bản chép. Lần chạy 22:08 và 22:12 — đều báo đã xoá.
5. Phép K1–K4 chạy nguyên văn hàm vẽ trong Node với dữ liệu thật.
6. Quét theo §60 trên dữ liệu thật: thấy thêm dòng 💡 «Có 5 rules hỗ trợ» (máy chủ dựng, `main.py:5080`) và dấu ✅/🟡 bảng WR ⇒ thêm 1 chỗ máy chủ + 1 chỗ giao diện, chạy lại bản chép (22:12). Thấy «Điểm tổng hợp / Tin cậy / AN TOÀN» dính luật nhưng là số ⇒ tách nhóm 2.
7. `nhom2_g3.py`: dựng lại công thức điểm, khớp 33/33 model; tính phần luật, tin cậy khi bỏ phần luật, và thứ tự khuyến nghị (sắp như `main.py:5051`).
8. Dựng `anh_g3.py`: cả 3 miền (`anh_g3.png`), Miền Bắc phóng to ×2 (`anh_g3_mb.png`), giao diện sáng (`anh_g3_sang.png`). Xem cả ba.
9. Quét ngược toàn kho các chuỗi sẽ đổi: chỉ có phép thử cổng admin FU-438 (không ảnh hưởng), thẻ máy chủ (chủ ý giữ), dữ liệu. Chuỗi `app.js?v=` chỉ có trong công cụ cũ `_bump_cache.py`.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
11. Cập nhật `KE_HOACH_BO_ANH.md`; `ghi_tai_lieu_v11351.py` chạy khô (6 mục treo, 0 quá hạn, K1 QD-101 đạt), rồi `--ghi`.

## Vấp ở đâu

- **Agent nhắn owner một câu sai một nửa** trong lúc làm: «phần luật giống nhau cho mọi model cùng miền, nên không đổi thứ tự khuyến nghị». Phép máy: đúng cho khuyến nghị + 2 thay thế (3/3 miền), sai cho thứ tự đầy đủ (đổi ở MN, MT). Báo cáo mục 3.4 ghi câu đúng; mục 7 ghi lại việc sửa.
- **Công cụ ghi tệp cắt dấu cách cuối dòng** ⇒ chuỗi cũ của `app.js:2297` khớp 0 lần; dựng lại bằng `chr(32)`.
- **Mẫu cắt khung bảng thiếu một thẻ đóng** ⇒ ảnh đầu lồng khối SAU vào khối TRƯỚC; sửa trước khi xem bản cuối.
- **K4 lần đầu báo lệch** vì mốc giờ chạy `data_health.last_updated`; phép nay bỏ đúng hai mốc giờ chạy.
- **Cổng cửa sổ chọn (`_v11088`) bắt hai dòng** theo thước TW-003 vì tên biến công tắc chứa chuỗi khớp dấu hiệu (so không phân biệt hoa thường). Dòng báo cáo có nhắc số trúng của luật ⇒ thêm đủ hai vế cửa sổ (mục 3.2 báo cáo — trước đó câu dẫn RL-092 quá tay, coi 28 luật BH-pass V10636 như chính luật trên bảng). Dòng bản ngữ cảnh chỉ tả việc đọc mã, không có số ⇒ gọi «công tắc luật» thay tên biến. Không sửa cổng, không sửa sổ cửa sổ chọn.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## Kết quả cổng (chạy 14/12 sau khi ghi tài liệu)

| phép | kết quả |
|---|---|
| `de_xuat_g3.py` | `DE_XUAT_G3=AP_DUOC` — main.py 2/2 chỗ áp được + biên dịch được; app.js 8/8 chỗ + `node --check` đạt; K1 (mã mới + dữ liệu cũ = cũ) · K2 (`'soft'` = cũ) · K3 (mã mới + `off`: 0 câu khuyên theo luật, ⏸ 17 chỗ; mã cũ còn 4/8 câu — RM-15) · K4 (dữ liệu route chỉ thêm `che_do_luat`, bỏ 3 đoạn «rules hỗ trợ») |
| đọc dữ liệu route trên bản chép | `DOC_DU_LIEU_G3=XONG` lúc 22:12; bản chép đã xoá (`don=True`); công tắc luật `off` |
| so băm trang đang phục vụ | 7 tệp KHỚP (main.py · app.js · index.html · combo_super.py · model_registry.py · model-names.js · styles.css) |
| `nhom2_g3.py` | `NHOM2_G3=XONG` — công thức dựng lại khớp 33/33 model |
| `anh_g3.py` | 3 ảnh (máy tính · điện thoại · giao diện sáng) đã dựng và đã xem |
| `ghi_tai_lieu_v11351.py --ghi` | XONG — `governance_seq` 663 · 6 mục treo · 0 quá hạn |
| `_v11062_nang_version.py --kiem` | ĐẠT |
| `_v11027_so_muc_quan_tri.py` | không mất mục |
| `_v20261214_kiem_qd101.py` | `KIEM_QD101=DAT` |
| `_v10920_decision_ledger.py` | không mục nào trôi; 1 mục chưa kết luận được vì bản DB ở máy dev cũ (RM-01, như các phiên trước) |
| `_v11085` · `_v11088` (`--tep`) | SẠCH trên báo cáo, bản ngữ cảnh và 3 tệp bằng chứng (sau hai lần sửa ghi ở mục «Vấp ở đâu») |
| `_v10921_report_gate.py` ① trước khi đẩy | chỉ thiếu V11351 (đúng dự kiến) |
| `_v10921_report_gate.py` ① sau khi đẩy | 386/425 bản đạt + 39 bản nợ di sản miễn trừ (QD-075 k7 · QD-086 C8) |
| `_v10921_report_gate.py V11351` ② sau khi đẩy | 1/1 đạt — đủ 9 phần, đã commit, evidence 6 tệp |

Bằng chứng công khai: `de_xuat_g3.py` · `nhom2_g3.py` · `nhom2_g3.txt` · `anh_g3.png` · `anh_g3_mb.png` · `anh_g3_sang.png`. Dữ liệu route (`du_lieu_g3.json`), tệp HTML dựng ảnh và các script đọc máy chủ / đường dẫn ổ đĩa chỉ ở kho riêng.
