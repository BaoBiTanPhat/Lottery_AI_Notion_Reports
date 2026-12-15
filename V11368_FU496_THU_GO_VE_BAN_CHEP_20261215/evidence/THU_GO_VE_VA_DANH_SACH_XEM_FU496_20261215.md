# FU-496 · UI1012 — thử gỡ thật từng đợt trên bản chép + danh sách anh xem trên trình duyệt (15/12/2026 chiều, V11368)

**Căn cứ:** owner 15/12 ~13:3x «Xem xử lý tiếp nha em», kèm bài phân tích dán vào (không phải lời anh gõ). Chỉ thị 5 trong bài, nguyên văn: *«UI: so với các
khung đã duyệt; kiểm trong trình duyệt admin; thử gỡ từng đợt trên bản chép; báo riêng đã cài / đã kiểm kỹ thuật / owner nghiệm thu.»*

**Không cài gì lên máy chủ.** Bài thử chỉ ghi vào một thư mục tạm của máy chủ rồi xoá; không khởi động lại; bản đang phục vụ giữ nguyên (14 tệp, so sha
trước và sau). Chỗ vá duy nhất nằm ở **hai bộ cài trên máy dev** — đó là công cụ, không phải mã chạy trên máy chủ.

## 1. Ba trạng thái — tách riêng, không gộp

| đợt | đã cài | đã kiểm kỹ thuật | anh nghiệm thu |
|---|---|---|---|
| **đợt 1** — a3b · v2-11 ngày VN (+ v2-6) · G3 chữ · v2-3 (11 tệp) | ✅ 15/12 02:32 (V11357) | ✅ sha trang + JS khớp · khách bị chặn · 4 bảng khoá giữ (02:35) · ✅ **gỡ thử trên bản chép ĐẠT** (mục 2) | ⏳ **chưa** — anh chưa xem trên trình duyệt |
| **đợt 2** — «Hiệu quả» B · F A · v2-5 A (6 tệp, QD-103) | ✅ 15/12 11:13:39 (V11363) | ✅ PID đổi · 19 job · 0 Traceback · `/settings` + `settings.js` trả sha mới · hàm dựng bảng V87 / V98 trên máy chủ ĐẠT · 4 bảng khoá giữ · ✅ **gỡ thử trên bản chép ĐẠT** (mục 2) | ⏳ **chưa** |

«Đã kiểm kỹ thuật» **không** có nghĩa là trang trông đúng như ảnh duyệt. Các khung cần dữ liệu admin để hiện ra, nên so bằng mắt phải có người đăng nhập
admin. Em không giữ (và không nên giữ) đăng nhập admin ⇒ phần nghiệm thu là của anh (mục 4).

## 2. Thử gỡ thật trên bản chép (`thu_go_ve_ban_chep_fu496.py`)

Bài thử V11363 (`fu496_dot2/thu_go_ve_hai_dot.py`) mới chứng minh lệnh gỡ **nạp được** và **chốt chặn đúng**, chưa lần nào trả tệp thật. Bài này chép 14 tệp
(hợp hai đợt) cùng bản giữ của hai đợt vào thư mục tạm máy chủ, rồi chạy **đúng chuỗi trả tệp** của từng bộ cài (bỏ vế khởi động lại).

| phép | mã cũ (trước vá) 15:14:55 | mã mới (sau vá) 15:17:26 |
|---|---|---|
| R0 — 14 tệp đang phục vụ là bản đợt mới nhất | 14/14 ĐẠT | 14/14 ĐẠT |
| R1 — bản giữ mỗi tên đúng 1 tệp, sha = bản «cũ» của bộ cài | đợt 1 11/11 · đợt 2 6/6 ĐẠT | như cũ |
| R2a — gỡ đợt 2 | 6/6 về bản trước đợt 2 · 8/8 tệp khác giữ nguyên | như cũ |
| R2b — chốt đợt 1 sau khi gỡ đợt 2 | chặn 0 tệp | như cũ |
| R2c — gỡ đợt 1 tiếp | 11/11 về bản trước đợt 1 · 3/3 tệp chỉ-đợt-2 giữ bản trước đợt 2 | như cũ |
| R2d — 4 tệp `.py` sau hai lần gỡ đọc được (ast.parse, python của máy chủ) | 4/4 | 4/4 |
| R3a — gỡ đợt 1 **trước** đợt 2 | chặn đúng 3 tệp đợt 2 đã đổi ⇒ phải gỡ đợt 2 trước | như cũ |
| R3b — bản chép **thiếu** bản giữ của tệp cuối danh sách đợt 2 | dừng (mã 1), **nhưng 5/5 tệp trước đó ĐÃ bị trả** | dừng (mã 2), **0/5 tệp bị trả** |
| R4 — xoá thư mục tạm | còn 0 | còn 0 |
| bản đang phục vụ sau bài thử | không đổi | không đổi |

Đầu ra: `thu_go_ve_ban_chep_fu496_ma_cu_out.txt` (mã cũ) · `thu_go_ve_ban_chep_fu496_out.txt` (mã mới). Thứ tự gỡ đúng: **đợt 2 trước, đợt 1 sau**. Gỡ đợt
2 xong thì chỉ cần khởi động lại một lần nếu gỡ luôn đợt 1 (đợt 1 có `main.py`); gỡ riêng đợt 2 cũng cần khởi động lại (có hai mô-đun backend).

## 3. Vá lệnh gỡ của hai bộ cài (RM-07 — vá cả họ)

| | |
|---|---|
| **TRƯỚC** | `go_ve()` trả từng tệp một theo chuỗi «tìm bản giữ → chép → đổi tên», nối bằng `&&`. Thiếu bản giữ ở tệp thứ k ⇒ dừng ở tệp k, nhưng k−1 tệp trước đó **đã** về bản cũ. Tệp tĩnh (html / js) có hiệu lực ngay, không cần khởi động lại ⇒ trang có thể chạy nửa cũ nửa mới. |
| **SAU** | thêm hàm `lenh_tra_tep()` ở **cả hai** bộ cài (`fu496_dot1/cai_fu496_dot1.py` · `fu496_dot2/cai_fu496_dot2.py`): soát **đủ** bản giữ của mọi tệp **trước**, thiếu một bản ⇒ dừng trước khi chép tệp nào; mã ≠ 0 ⇒ `go_ve()` không khởi động lại. `go_ve()` gọi hàm này; chuỗi trả tệp giữ nguyên. |
| **PHIÊN BẢN** | V11368 · 15/12/2026 chiều · bản giữ hai bộ cài trước khi sửa ở thư mục bản giữ của máy dev, đuôi `.pre_v11368` |
| **KIỂM** | `python docs/phien_20261206/chi_thi_1512/fu496_go_ve/thu_go_ve_ban_chep_fu496.py` ⇒ `THU_GO_VE_BAN_CHEP_FU496=DAT`, R3b «0/5 tệp bị trả». Mã cũ cùng bài ⇒ R3b «5/5» (phép phân biệt được cũ / mới — RM-15). Bài V11363 chạy lại với bộ cài đã vá: G1–G3 ĐẠT (`thu_go_ve_hai_dot_chay_lai_v11368_out.txt`; không truyền đường bản trước vá nên không có G4 — G4 đã ĐẠT ở V11363). |

**Không đổi:** máy chủ · số · quyền · giờ chạy · chuỗi trả tệp · chốt chặn thứ tự. Phép kiểm sau cài và nhánh `--cai` của hai bộ cài không đụng tới.

## 4. Danh sách anh xem trên trình duyệt (đăng nhập admin) — khoảng 5 phút

Mỗi dòng: mở trang → nhìn khung → so với ảnh đã duyệt (các ảnh nằm ở `docs/phien_20261206/chi_thi_1412/fu496/`). Khác ảnh ở đâu thì anh nói «khung … lệch»,
em sửa (cài lại phải có phiếu cài + ảnh duyệt mới).

| # | trang | khung | thấy gì là đúng | ảnh đã duyệt |
|---|---|---|---|---|
| 1 | `/settings` | «Hiệu quả» (B) | 4 thẻ % hiện «—» kèm «chưa đủ cơ sở hiển thị» · thẻ 5 đọc công tắc thật · nhãn giờ 05:15 | `anh_cai_dat.png` |
| 2 | `/settings` | a3b | 6 chỗ chữ trước tô bằng màu nhấn (màu nền nút) nay dùng màu chữ nhãn — đọc rõ trên nền tối | `anh_a3b.png` |
| 3 | `/settings` · `/search` · `/accuracy` · `/pnl-tracker` | v2-11 (+ v2-6) ngày VN | «hôm nay» / nút ngày nhanh / khoảng 30 ngày theo **ngày giờ VN** — rõ nhất nếu mở trong khoảng 00:00–07:00 sáng | `anh_ngay_vn.png` |
| 4 | `/` | G3 chữ | khi luật TẮT: nhãn «⏸ luật đang TẮT» thay chữ khuyến nghị rules; bảng WR không còn dấu Rules-Model | `anh_g3.png` · `anh_g3_mb.png` · `anh_g3_sang.png` |
| 5 | `/du-doan-test` | v2-3 | thẻ «🧭 Luật → Prompt» ghi trạng thái thật (ĐÃ DỪNG / ĐANG CHẠY / KHÔNG XÁC ĐỊNH) | `anh_v2_3.png` |
| 6 | `/monitoring` | F (A) | không còn 3 tab chết (phase checkpoints · findings · một tab vận hành) | `anh_f.png` |
| 7 | `/monitoring` | v2-5 (A) | bảng «Nguồn từng bảng» ba trạng thái nằm trên đầu; 10 bảng cũ vào mục gập, ghi «ảnh chụp 09/05/2026 — không cập nhật» | `anh_v2_5.png` |

Trả lời gọn: «FU-496 xem xong, khớp» hoặc «FU-496 lệch khung số …». Hạn xem lại mục theo dõi: 17/12.

## 5. Điều chưa làm và vì sao

- **So ảnh tự động:** các khung chỉ có dữ liệu khi đăng nhập admin; chụp như khách thì khung rỗng, so vô nghĩa. Em không giả phiên admin (giả quyền là
  không được) ⇒ để anh xem (mục 4).
- **Gỡ thật trên máy chủ:** không có lý do gỡ — chưa có khung nào bị báo lệch.
