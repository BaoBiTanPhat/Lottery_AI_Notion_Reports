# CONVERSATION_CONTEXT V11371 — tối 15/12/2026 (19:2x → 20:0x)

## Lời owner (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN |

Vẫn là tin của V11370, kèm bài TanPhatAI anh chuyển (chép nguyên văn ở `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`). Bản này làm hai chỉ thị,
nguyên văn khối «Chỉ thị đề xuất gửi agent code»:
- chỉ thị 2: tái hiện chạy đồng thời và các ca thiếu đài, lỗi nguồn, ghi dở trên bản sao; so nội dung dữ liệu và trạng thái chấm; chỉ báo «an toàn» khi kiểm
  được nội dung trước–sau, không chỉ đếm số dòng; kiểm cả ba miền;
- chỉ thị 4: bảng từng câu trước / sau và tác động; nhãn không hợp lệ xử ở cả prompt và bộ kiểm; tách sửa mâu thuẫn khỏi đổi dữ liệu / phép tính; thử cô lập;
  không cài.
Không có lời anh mới với phiên này kể từ 18:52:23.

## Agent đã làm gì

1. Nhận báo cáo tác tử con «bảng từng câu prompt»; thấy hai script của nó chỉ nằm ở thư mục nháp ⇒ chép vào kho (`prompt/thu_nhan_la.py` ·
   `prompt/kiem_bang_tung_cau.py`), đổi đường dẫn cứng sang đường tương đối, chạy lại — trùng kết quả.
2. Mở `scheduler.py` soát ca `verdict` dạng chuỗi: lỗi được bắt theo từng model ⇒ chỉ lượt model đó mất số. Ghi đính chính vào báo cáo.
3. Viết `prompt/do_nhan_hoa_thuong_1512.py`, đo nhãn nguyên chữ trên DB máy chủ (chỉ đọc) 01/08 → 14/12. Lần đầu thiếu mẫu số ⇒ thêm cột «có nhãn thô đọc
   được», đo lại: 0 / 2.007 · 0 / 5.313. Ghi một dòng kết quả vào bảng prompt.
4. Nhận báo cáo tác tử con «chạy đồng thời FU-539»; soát các dòng mã nó trích (`scheduler.py:1452-1490 · 1584-1592 · 2757 · 2823-2854` ·
   `database.py:2370`) — khớp. Đổi chữ một dòng gỡ về để bộ lọc công khai không che; thêm ghi chú đổi tên đề xuất E1–E3 thành K1–K3.
5. Đọc lượt tự nhiên 19:40 / 19:45 (hẹn giờ 19:51) bằng bộ đọc, rồi chạy đường đọc riêng lúc 19:51.
6. Hẹn số V11371 với phiên bàn giao Hermes (19:53) trước khi tạo tệp mang số — phiên Hermes trả «ok V11371».
7. Không cài gì, không sửa prompt, không gọi AI, không ghi gì lên máy chủ.

## Vấp ở đâu

- **Script của tác tử con nằm ngoài kho** ⇒ số không tái lập được (RM-11) cho tới khi chép vào kho.
- **Lần đo nhãn đầu báo «0 ca lạ» mà không có mẫu số** — chưa đủ để kết luận; thêm mẫu số rồi mới ghi.
- **Bốn model ML** ghi `verdict` dạng chuỗi vào `analysis_text` ⇒ lần đo đầu đếm 1.632 «nhãn thô lạ». Đó là bộ ghi ML, không đi qua đường đọc nhãn của lượt AI
  ⇒ tách riêng, ghi rõ trong tệp kết quả.
- **Trùng tên E1–E3** giữa bộ thử chạy đồng thời và FU-539 V11366 ⇒ đổi thành K1–K3.

## Kết quả cổng

| cổng | kết quả |
|---|---|
| `prompt/kiem_bang_tung_cau.py` | 67 dòng (A-1 33 · A-2 16 · B 6 · C 12) · 0 dòng lệch số dòng ghi · phụ lục exit 0 |
| `prompt/thu_nhan_la.py` | 24 ca — trùng kết quả tác tử con |
| `prompt/do_nhan_hoa_thuong_1512.py` | `NHAN_HOA_THUONG=XONG` · 0 / 5.313 · 0 / 2.007 |
| `fu539/thu_dong_thoi_539.py` (tác tử con chạy, 400 giây) | mã gốc 17 / 18 / 0 · mã vá thử 35/35 · hồi quy 15/15 · `VA_CHAN_DUOC=CO` |
| `fu539/doc_tu_nhien_539d.py` 19:51 | `TU_NHIEN_539D_1945=DAT` |
| `fu539/doi_chieu_tho_539_1512.py` 19:51 | cột số đổi 0 (hai bản chụp × hai bảng) · 6 dòng `[BO_SUNG_DAI_SKIP]` · PID 4045961 |
| ghi tài liệu `ghi_tai_lieu_v11371.py` | chạy khô đạt mọi phép · `--ghi`: «ghi đủ BỐN mặt cho V11371» · `governance_seq` → 683 · `GHI_TAI_LIEU_V11371=XONG` · 7 mục treo, 0 quá hạn |
| `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` · `_v20261214_kiem_qd101.py` · `kiem_qd104.py` | `NANG_VERSION_V11062=ĐẠT` · «Không mục nào biến mất · không điều mới nào thiếu mặt» · `KIEM_QD101=DAT` · `KIEM_QD104=DAT` · `_v10920`: không quyết định nào trôi (QD-056 chưa kết luận được vì DB máy dev cũ — RM-01) |
| stage sổ tương tác | diff chỉ có đúng một dòng mới của phiên này («15/12 18:52:23 (kết quả · V11371)»); các dòng phiên Hermes đã commit từ trước ⇒ `git add` thẳng, không phải xếp lại |
| bộ lọc công khai · `_v11085` · `_v11088` | lần chép đầu: bộ lọc che 1 dòng chú thích `thu_nhan_la.py` (chữ về kết nối máy chủ) và 1 dòng lệnh chép DB trong `thu_dong_thoi_539.py` ⇒ hai tệp mã bản công khai hỏng. Sửa: đổi chữ dòng chú thích (chạy lại, kết quả giống hệt bản cũ); `thu_dong_thoi_539.py` **chỉ để kho riêng** (không lách bộ lọc). Lần chép hai: `DAY_CONG_KHAI=SACH` · 11 tệp · `DIEU_HUONG_KHOP_THU_MUC=DAT` · lệch riêng↔công khai: 0 dòng ở 10 tệp, `BANG_TUNG_CAU` 1 dòng (đường dẫn máy dev rút về tương đối) · `_v11085` `PRJ_RETRACTION=SACH` 11/11 · `_v11088` `PRJ_WINDOW=SACH` 11/11 · dò tên máy / IP / đường máy chủ: 0 |
| cổng báo cáo ① toàn dải · ② `V11371` | ① 406/445 đạt + 39 bản nợ di sản miễn trừ, thoát 0 · ② 1/1 đạt, thoát 0 (kèm cảnh báo «không phải kết luận về toàn kho») |
| commit | kho riêng `9b86e8a` (40 tệp) · kho công khai `08693d7` · bản bổ sung này: commit riêng ghi bảng + đổi chữ chú thích `thu_nhan_la.py` |
