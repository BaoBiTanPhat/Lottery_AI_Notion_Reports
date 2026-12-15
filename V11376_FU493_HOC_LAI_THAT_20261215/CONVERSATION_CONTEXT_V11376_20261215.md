# CONVERSATION_CONTEXT V11376 — tối 15/12/2026 (21:4x–22:3x)

## Lời owner (nguyên văn)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN |

Vẫn là tin của V11370 → V11375, kèm bài TanPhatAI anh chuyển. Bản này làm chỉ thị 3 (QD-104 c, đoạn B): «cho agent thử đầy đủ trên bản sao: học lại, lưu
model và các tệp đi kèm, giả lập model hỏng hoặc thiếu tệp, kiểm bản đang phục vụ và khả năng phục hồi. Đưa hồ sơ riêng trước khi đổi cơ chế đang
chạy.» Bản này cũng làm 6 trong 12 mục chưa xác minh của sơ đồ phụ thuộc (V11370). Không có lời owner nào khác trong khoảng này.

## Agent đã làm gì

1. Đọc chuỗi học lại (`_v10646_retrain_guard.py` bản thử D3 · `_retrain_all.py` · `lstm_model.py` · `_v11184_retrain_an_toan.py` · bộ vân tay D4):
   mọi đường model / DB / checkpoint suy từ vị trí tệp, 0 đường viết cứng. Đọc chỉ đọc tài nguyên máy chủ, lịch job và lượt học lại thật 13/12
   (khoảng 3 phút 16 giây).
2. Viết ba tệp: bộ điều khiển ở máy dev (kho riêng), bộ chạy trong bản chép, lớp chặn nạp vào mọi tiến trình python.
3. Dựng bản chép (21:45): model khớp đang phục vụ · giới hạn tài nguyên chạy được · DB chép đủ dòng 4 bảng · bộ học lại kho trùng băm bản đang phục vụ.
4. Chạy lượt chính H0–H4 (21:49 → 22:04): 21/21 phép đạt · đang phục vụ không đổi.
5. Soát kỹ thay vì nhận 21/21: nhật ký lớp chặn chỉ có **một** lần giết (H2) ⇒ H3 không giết được (`torch.save` ghi bằng C++). Phép đếm
   `training_history` +0 là do bảng cập nhật tại chỗ theo ngày. Bộ học lại đếm 1/12 khi thật 5/12, do đọc tệp kết quả của lượt trước.
6. Thêm cách giết theo dõi tệp đổi + phép `giet_xay_ra`, chạy riêng H3b (22:07 → 22:13), kết quả ghi tệp tên riêng.
7. Trong lúc chờ: đọc mã 6 mục chưa xác minh (6 · 7 · 8 · 9 · 10 · 11) ⇒ `hoc_lai/XAC_MINH_MA_6_MUC_20261215.md`.
8. Nhắn phiên Hermes xin số; nhận «ok V11376 — phiên Hermes không giữ và chưa định dùng số này» rồi mới tạo tệp mang số. Hermes nhắc: nếu bản chép nằm
   trên máy Hermes thì phải báo trước. Em trả lời bản chép nằm ở thư mục tạm trên máy chủ thật, không đụng máy Hermes.
9. Xoá bản chép: `DON_BAN_CHEP_HOC_THAT=XONG` (22:13) · còn 0 thư mục bản chép học lại.

## Vấp ở đâu

- **H3 không giết được.** Móc giết bám vào sự kiện mở tệp của Python. `torch.save` mở tệp trong C++. Bộ chạy không có phép «đã giết thật chưa» nên H3
  vẫn báo 5/5. Chỉ đọc nhật ký lớp chặn mới thấy. Đã thêm phép `giet_xay_ra` ở H3b.
- **H2 giết sớm hơn dự định.** Lúc mở tệp, móc đọc kích thước tệp **cũ** (chưa bị cắt) nên giết ngay khi tệp vừa bị cắt về rỗng. Đây vẫn là một ca
  hỏng thật, ghi đúng như vậy trong biên bản.
- **Phép đếm `training_history` đặt sai** (cùng ngày ⇒ cập nhật tại chỗ).
- In tệp `latest_manifest.json` ra màn hình để biết tuổi DB local. Tệp có thông tin máy chủ. Thông tin đó chỉ nằm trong phiên, **không** chép vào tài
  liệu nào.

## Kết quả cổng

| phép | kết quả |
|---|---|
| lượt chính | `KET_QUA: 21/21 phép ĐẠT · đang phục vụ không đổi=True` · `CHAN 0` · 7 tiến trình nạp lớp chặn |
| H3b | `KET_QUA: 6/6 phép ĐẠT · đang phục vụ không đổi=True` · phép `giet_xay_ra` ĐẠT · `CHAN 0` |
| ghi tài liệu `ghi_tai_lieu_v11376.py` | chạy khô đạt · `GHI_TAI_LIEU_V11376=XONG` · governance_seq 688 · 7 mục mở, 0 quá hạn |
| `_v11062_nang_version.py --kiem` · `_v11027_so_muc_quan_tri.py` · `_v20261214_kiem_qd101.py` · `kiem_qd104.py` | `_v11062` ĐẠT · `_v11027` «Không mục nào biến mất» · `KIEM_QD101=DAT` · `KIEM_QD104=DAT` · `_v10920` không mục trôi, 1 mục chưa kết luận được (DB cũ) |
| stage sổ tương tác | diff `docs/SO_TUONG_TAC_OWNER.md` chỉ có một dòng V11376 · `AUTOMATION_HISTORY.jsonl` chỉ một dòng V11376 |
| bộ lọc công khai · `_v11085` · `_v11088` | 8 tệp, lệch riêng↔công khai chỉ ở chỗ che đường dẫn tạm (0 dòng bị bỏ) · `PRJ_RETRACTION=SACH` ×6 · `PRJ_WINDOW=SACH` ×6 · `DIEU_HUONG_KHOP=DAT` · không tên máy, không địa chỉ · bộ điều khiển chỉ kho riêng |
| cổng báo cáo ① toàn dải · ② `V11376` | ① 411/450 bản đạt (+ 39 bản nợ di sản miễn trừ), thoát 0 · ② 1/1, thoát 0 |
| commit | kho riêng `391742d` · kho công khai `504505f` |
