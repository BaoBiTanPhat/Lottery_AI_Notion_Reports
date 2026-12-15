# REPORT V11368 — FU-496 giao diện: thử gỡ thật từng đợt trên bản chép · vá lệnh gỡ hai bộ cài (soát đủ bản giữ trước khi trả) · danh sách anh xem

**Ngày:** 15/12/2026 (15:1x → 15:3x) · **Tầng:** bài thử gỡ = `REPORT_PROVEN` trên bản chép (thư mục tạm máy chủ, đã xoá) · vá hai bộ cài = `CODE_PUSHED`
(công cụ trên máy dev, không chạy trên máy chủ) · **không cài gì, không khởi động lại** · **Căn cứ:** owner «Xem xử lý tiếp nha em» (15/12 ~13:3x) kèm bài
phân tích dán vào — chỉ thị 5.

## 1. Tóm tắt

- **Ba trạng thái FU-496 ghi tách riêng:**
  - đã cài: ✅ đợt 1 02:32 · ✅ đợt 2 11:13:39;
  - đã kiểm kỹ thuật: ✅ cả hai đợt, nay thêm **gỡ thử trên bản chép ĐẠT**;
  - **anh nghiệm thu: ⏳ chưa** — anh chưa xem trên trình duyệt.
- **Thử gỡ thật trên bản chép** (lần đầu trả tệp thật; bài V11363 chỉ thử nạp + chốt chặn):
  - 14/14 tệp đang phục vụ là bản đợt mới nhất;
  - bản giữ đủ và đúng sha (11/11 · 6/6);
  - gỡ đợt 2 rồi đợt 1 ⇒ mọi tệp về đúng bản cũ, 4 tệp `.py` đọc được;
  - gỡ đợt 1 trước ⇒ bị chặn đúng 3 tệp;
  - thư mục tạm đã xoá; bản đang phục vụ không đổi.
- **Một chỗ hở tìm ra và đã vá:**
  - lệnh gỡ cũ trả từng tệp một. Bản chép thiếu bản giữ của tệp cuối ⇒ lệnh dừng, nhưng **5/5 tệp trước đó đã bị trả** (tệp tĩnh có hiệu lực ngay ⇒ trang nửa cũ nửa mới);
  - vá ở **cả hai** bộ cài: soát đủ bản giữ trước khi trả tệp nào;
  - cùng bài thử, mã mới ⇒ **0/5 tệp bị trả**.
- **Danh sách anh xem** 7 dòng (trang · khung · thấy gì là đúng · ảnh duyệt), khoảng 5 phút. Trả lời gọn: «FU-496 xem xong, khớp» / «FU-496 lệch khung số …».

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 ~13:3x (giờ ước — tin IDE không mang giờ) | «Xem xử lý tiếp nha em» | YÊU_CẦU |

Kèm bài phân tích anh dán vào (không phải lời anh gõ). Chỉ thị 5, nguyên văn: *«UI: so với các khung đã duyệt; kiểm trong trình duyệt admin; thử gỡ từng
đợt trên bản chép; báo riêng đã cài / đã kiểm kỹ thuật / owner nghiệm thu.»* Không có lời anh mới với phiên này kể từ V11366. Bốn câu anh nói với phiên
Hermes trong buổi chiều thuộc phiên đó, ghi ở sổ tương tác bởi phiên đó.

## 3. Đào bới / phát hiện

1. **Bài thử V11363 chưa trả tệp thật.** `fu496_dot2/thu_go_ve_hai_dot.py` thử nạp bộ cài ở chế độ gỡ (G1), chốt chặn trên sha máy chủ (G2), ca giả (G3) và bản
   trước vá (G4). Nó chưa chạy chuỗi trả tệp lần nào.
2. **Hai bộ cài dùng cùng một mẫu chuỗi trả tệp** (`cai_fu496_dot1.py:211` · `cai_fu496_dot2.py:185` trước vá). Bài thử soát đúng mẫu đó trong mã nguồn rồi chạy
   nguyên văn.
3. **R0–R4 trên bản chép** (bảng đủ ở biên bản mục 2). Đợt 1 có `main.py` ⇒ gỡ đợt 1 cần khởi động lại; đợt 2 có hai mô-đun backend ⇒ gỡ riêng đợt 2 cũng cần.
4. **Chỗ hở trả nửa chừng** (R3b mã cũ): thiếu bản giữ của tệp thứ k ⇒ k−1 tệp đã về bản cũ. Hôm nay R1 đạt nên chưa gây hại, nhưng lệnh gỡ không được dựa vào
   việc người chạy nhớ soát trước.
5. **Route thật của 7 trang** tra trong `main.py`: `/settings` · `/search` · `/accuracy` · `/pnl-tracker` · `/` · `/du-doan-test` · `/monitoring` (RM-10).
6. **So ảnh tự động không làm được một cách có nghĩa:** các khung chỉ có dữ liệu khi đăng nhập admin. Chụp như khách thì khung rỗng; giả phiên admin là giả
   quyền — không làm.

## 4. Hướng xử lý và vì sao chọn

- **Gỡ thật trên bản chép, không gỡ trên máy chủ:** chưa có khung nào bị báo lệch; gỡ thật làm mất giao diện anh đã duyệt.
- **Chạy đúng chuỗi của bộ cài** (soát mẫu trong mã nguồn) thay vì viết lại lệnh — để bài thử chứng minh lệnh sẽ thật sự chạy lúc cần.
- **Vá ở cả hai bộ cài cùng lúc** (RM-07). Hàm mới tách ra để bài thử gọi đúng nó; chuỗi trả tệp giữ nguyên.
- **Giữ đầu ra mã cũ** để phép phân biệt được cũ / mới (RM-15).

## 5. Đã làm gì

| tệp | việc |
|---|---|
| `chi_thi_1512/fu496_go_ve/thu_go_ve_ban_chep_fu496.py` | bài thử R0–R4 trên bản chép; tự nhận bộ cài cũ / mới; script mở kết nối máy chủ ⇒ chỉ ở kho riêng |
| `…/thu_go_ve_ban_chep_fu496_ma_cu_out.txt` · `…_out.txt` | đầu ra mã cũ (15:14:55) · mã mới (15:17:26) |
| `chi_thi_1512/fu496_dot1/cai_fu496_dot1.py` · `fu496_dot2/cai_fu496_dot2.py` | thêm `lenh_tra_tep()` — soát đủ bản giữ trước khi trả; `go_ve()` gọi hàm này |
| `…/thu_go_ve_hai_dot_chay_lai_v11368_out.txt` | bài V11363 chạy lại với bộ cài đã vá: G1–G3 ĐẠT (tệp đầu ra V11363 bị chạy lại đè ⇒ trả về bản đã commit, kết quả chạy lại lưu riêng) |
| `chi_thi_1512/fu496_go_ve/THU_GO_VE_VA_DANH_SACH_XEM_FU496_20261215.md` | biên bản: ba trạng thái · R0–R4 · vá TRƯỚC / SAU / PHIÊN BẢN / KIỂM · danh sách anh xem 7 dòng |
| `chi_thi_1512/ghi_tai_lieu_v11368.py` | bốn mặt + khối FU-496 sổ theo dõi + dòng FU-496 bảng việc mở + một dòng sổ tương tác |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `thu_go_ve_ban_chep_fu496.py` mã cũ | `THU_GO_VE_BAN_CHEP_FU496=DAT` · R3b 5/5 tệp bị trả trước khi dừng (ghi nhận) |
| `thu_go_ve_ban_chep_fu496.py` mã mới | `THU_GO_VE_BAN_CHEP_FU496=DAT` · R3b 0/5 · bản đang phục vụ không đổi |
| `fu496_dot2/thu_go_ve_hai_dot.py` chạy lại | `THU_GO_VE_HAI_DOT=DAT` (G1–G3) |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `_v10920` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11368_20261215.md` sau khi chạy |

Phiếu cài: không áp dụng vì không cài gì lên máy chủ (bài thử ghi vào thư mục tạm rồi xoá; không đổi mã / tệp tĩnh / cấu hình / cron / DB đang phục vụ).

## 7. Vướng vấp

- **Hook giờ cấm chặn lệnh sửa tệp** vì chuỗi sửa có chữ «khởi động lại dịch vụ» dạng lệnh (hook đọc theo chữ). Đây là sửa tệp trên máy dev, không phải cài ⇒
  em chuyển sang công cụ sửa tệp, **không** đổi chữ để lọt.
- **Chạy lại bài V11363 đè tệp đầu ra đã commit** (mất dòng G4 vì không truyền đường bản trước vá) ⇒ trả tệp về bản đã commit, kết quả chạy lại lưu tên riêng.

## 8. Gỡ về

- **Máy chủ:** không có gì để gỡ.
- **Kho:** trả hai bộ cài về bản trước vá (bản giữ `.pre_v11368` ở máy dev, hoặc `git checkout 72ff949 -- <hai tệp>`); xoá thư mục `fu496_go_ve/`. Bốn mặt chỉ
  thêm khối mới.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| **FU-496 anh xem trên trình duyệt** (7 dòng ở biên bản mục 4) | **anh** | 17/12 |
| prompt: anh chọn P0–P3 · T · L (V11367) | **anh** | — |
| FU-493: anh chọn «D3 có · D4 bản chỉ báo có · D2 b» | **anh** | D3 trước 02:00 Chủ Nhật 20/12 |
| FU-539 E2 lịch nghỉ Tết cho cảnh báo cào | **anh** | trước 04/02/2027 |
| FU-539 đọc lượt tự nhiên 17:16 · 18:16 · 18:50 · 19:16 · 19:51 · 04:51 (16/12) + D7 · ảnh chụp số chốt 15:50 · 17:00 · 18:00 | agent, chờ giờ | 16/12 |
| câu phạm vi Hermes (QD-084 / QD-085 G1) | agent soạn trong tin cuối · anh trả lời | — |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem xử lý tiếp nha em» (15/12 ~13:3x); chỉ thị 5 nằm trong bài dán, không phải lời anh gõ | sổ tương tác |
| `CODE_DID` | lệnh gỡ cũ trả từng tệp một, thiếu bản giữ giữa chừng ⇒ trả nửa chừng (5/5); mã mới soát đủ trước ⇒ 0/5; gỡ đợt 2 rồi đợt 1 trên bản chép về đúng bản cũ | `thu_go_ve_ban_chep_fu496_ma_cu_out.txt` · `thu_go_ve_ban_chep_fu496_out.txt` |
| `DOC_SAID` | bảng việc mở V11363: «lệnh gỡ về hai đợt đã vá (`fu496_dot2/thu_go_ve_hai_dot_out.txt`)» | `BANG_VIEC_MO_20261215.md` dòng FU-496 |

**Lệch phải báo:** `DOC_SAID` («lệnh gỡ về hai đợt đã vá») ≠ `CODE_DID` một phần. V11363 vá lỗi nạp và thêm chốt thứ tự, nhưng chuỗi trả tệp vẫn có thể trả nửa
chừng khi thiếu bản giữ. Nay đã vá thêm và ghi vào dòng bảng việc mở.

TanPhatAI cần làm: (1) ghi V11368 vào «00 · Current Control» — FU-496 **đã cài** và **đã kiểm kỹ thuật** (kể cả gỡ thử trên bản chép), **chưa** được anh nghiệm thu; không gọi FINAL; (2) ghi nhận hai bộ cài FU-496 nay soát đủ bản giữ trước khi gỡ (công cụ máy dev, tầng `CODE_PUSHED`, không phải thay đổi máy chủ); (3) theo dõi câu trả lời «FU-496 xem xong, khớp / lệch khung số …» trước 17/12. Không có code đi trước tài liệu trong bản này.
