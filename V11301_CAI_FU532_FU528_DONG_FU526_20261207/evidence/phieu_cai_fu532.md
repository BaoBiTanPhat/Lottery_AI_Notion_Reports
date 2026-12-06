# PHIẾU CÀI — FU-532 · bảng «Lịch sử /choi»: ngày chưa xổ hiện «⏳ CHỜ KẾT QUẢ» thay vì ✗ (chỉ đổi hiển thị)

> Luật `PRJ-INSTALL-CHECKLIST-001` (QD-097). Thiếu một mục = không cài. Phiếu này KHÔNG thay ảnh duyệt (QD-086 C4): chỉ cài sau khi owner duyệt
> `docs/phien_20261206/fu532/anh_fu532_lich_su_truoc_sau_1645.png`. Dựng sẵn 06/12/2026 23:20 — **CHƯA CÀI**.

| # | mục | nội dung |
|---|---|---|
| 1 | **Quyền** | Đổi đúng MỘT tệp tĩnh `web/frontend/choi.html` — bản đề xuất `docs/phien_20261206/fu532/choi_fu532_de_xuat.html` (sha bỏ CR `1f5d8252a3187fe3`; bản đang chạy `9788240ac71f83f6`), khác đúng **3 dòng** trong khối panel «Lịch sử /choi» (dấu từng số · ô KQ · ô Nháy/Đài). Không thêm lệnh gọi mạng nào, không đổi route, không ghi DB. Kiểm trước 06/12 23:15: khách chưa đăng nhập ⇒ `/choi` 401 · `/api/admin/money-board` 401 · `/api/admin/choi-history` 401. |
| 2 | **Giờ cấm (QD-086 C7)** | Không cài 05:00–06:30 và 15:00–18:45 giờ VN, tránh phút :04–:06 — `cai_fu532.py --cai` TỰ TỪ CHỐI (thử 8 mốc giờ: đúng). Không đổi số ⇒ không bắt buộc sau 18:45; nếu cài buổi tối thì đợi lượt đánh giá 18:45 ghi xong. |
| 3 | **Phép kiểm riêng từng thay đổi** | `de_xuat_fu532.py` ⇒ `FU532_DE_XUAT=DAT` trên dữ liệu thật đã lưu (15:27 · 16:45): bản đang chạy tái hiện lỗi 2 chỗ (MN «81 ✗» · MT «64 ✗ · 65 ✗» khi chưa xổ) · bản đề xuất 0 lỗi (dòng chưa xổ không còn ✓/✗; 175 dòng đã xổ giữ đúng dấu theo API) · lỗi mạng vẫn hiện «Chưa tải được (offline?)». Bộ cài `cai_fu532.py --thu-chan` ⇒ `THU_CHAN_CAI_FU532=DAT` (băm sạch hai lần 0 lệch · 4/4 bảng giả lập đổi nội dung bị bắt · giờ cấm đúng). |
| 4 | **Điểm dừng** | Dừng, không cài nếu: máy chủ không phải bản v2 `9788240a…` (có người sửa khác) · bản đề xuất đổi sau khi chụp ảnh duyệt (sha ≠ `1f5d8252…`) · khách không còn 401/403 ở một trong 3 đường. Dừng và gỡ ngay nếu: sha tệp máy chủ sau chép ≠ `1f5d8252…` · **NỘI DUNG dòng cũ** 4 bảng khoá đổi (predictions · final_bundles · lottery_results: băm mọi dòng rowid ≤ mốc trước cài; model_daily_eval: băm nội dung các ngày trước hôm nay) · trang owner mở ra trắng / khác ảnh duyệt. |
| 5 | **Gỡ về** | Bộ cài giữ lại bản v2 trên máy chủ TRƯỚC khi chép (tên có giờ cài). Gỡ: `python docs/phien_20261206/fu532/cai_fu532.py --go-ve` (chép bản v2 đã giữ về chỗ cũ, so sha = `9788240a…`) — dưới 1 phút, không khởi động lại; kho: `git revert`. |
| 6 | **Kiểm sau cài** | Trên thứ ĐANG PHỤC VỤ: sha `web/frontend/choi.html` máy chủ = `1f5d8252…` · khách vẫn 401 ở 3 đường · nội dung dòng cũ 4 bảng khoá giữ nguyên (bộ cài tự so) · dựng chính tệp đang phục vụ với payload thật lúc cài (`de_xuat_fu532.py` logic: dòng chưa xổ không ✓/✗) · owner mở /choi (đăng nhập) trước giờ xổ hôm sau: dòng hôm nay ở bảng lịch sử hiện «⏳ CHỜ KẾT QUẢ», sau giờ dò hiện ✓/✗. Báo riêng: **đã cài** · **đã kiểm trên trang thật** · **nghiệm thu**. |

**Không thuộc lần cài này:** phương án API báo «đủ đài theo lịch» (đổi mã máy chủ, cần khởi động lại) · FU-528 nhãn khuyến nghị tính lại sau giờ xổ (FU riêng).
