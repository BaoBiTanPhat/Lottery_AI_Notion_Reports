# V10917 — Tắt 5 lớp ghi đè bạch thủ (01/08/2026)

**Kết quả chính:** 37% số ngày, bạch thủ công bố **không phải** số thắng phiếu bầu của các
model. 5 lớp ghi đè chạy sau khi cộng phiếu đã vứt đi những số tốt. Đã tắt 5 lớp, giữ 1 lớp.

**Con số:** 28,9% → **35,6%** trúng · −96,5tr → **−23,0tr** trên 60 ngày (đỡ **73,5 triệu**).
Miền Bắc từ lỗ 27,1tr thành **lãi 12,1tr**.

> ⚠ **RÚT LẠI — RL-072 (02/12/2026, V11234):** mọi số TIỀN của V10917 (bảng từng lớp · «−96,5tr → −23,0tr» · «MB từ lỗ 27,1tr thành lãi 12,1tr» · bootstrap «[+29,4tr, +122,5tr]» · chia tháng · «73,5 triệu») — SAI: `_v10916_significance.py` đếm trúng bằng `set()` đuôi mỗi đài ⇒ tối đa 1 nháy mỗi đài, trong khi lô trả THEO NHÁY (RL-053). Chạy lại đúng mã đó, đúng cửa sổ 02/06–31/07 (cách cũ ra lại ĐÚNG mọi số đã công bố ⇒ dữ liệu không đổi), tiền theo nháy: lớp MN **+24,5tr** (7 tốt / 4 xấu, p 0,549) · MT nt_consensus −39,2tr (2 / 5) · MB prior_region −49,0tr (2 / 9, p 0,065) · V10789 −4,9tr · V10790 −4,9tr (cũ −9,8) · gộp V10640 MT+MB 4 / 14, p 0,031 · hàng V10767 («±0,0tr») không tái lập bằng cách tách lớp tuần tự — để nguyên. Kịch bản (trúng % không đổi): hiện tại −72,0tr · **tắt 5 lớp, giữ MN +30,9tr** (MN −7,5 · MT +1,8 · MB +36,6) · tắt tất cả +6,4tr · KB1 −13,2 · KB4 −62,2 · KB5 −62,2 · KB6 −47,5 · KB7 −37,7tr; bootstrap thắng 100%, trung vị **+102,9tr**, khoảng 95% [+44,1; +166,6]; tháng 6 −32,1 → +21,8 · tháng 7 −39,9 → +9,2; McNemar 15 / 3, p 0,0075 không đổi (đếm trúng / trượt). Vẫn là số TRONG cửa sổ chọn (kịch bản 2 chọn sau khi xem 8 kịch bản trên cùng dữ liệu) ⇒ không phải dự báo lời. Tái lập: `docs/phien_20261202/rut_lai/do_lai_v10916_nhay.py` (DB máy chủ, chỉ đọc) · quyết định đã dựa vào: OD-20260801-A (owner 01/08: tắt 5 lớp, giữ V10640 MN) — theo nháy CÙNG chiều, căn cứ mạnh hơn ⇒ không đảo.

**Đo tiến 60 ngày live, từng lớp:**
- V10640·MN specialist: **+14,7tr** → GIỮ
- V10640·MT nt_consensus: −24,5tr → tắt
- V10640·MB prior_region: −29,4tr → tắt
- V10767·MB hôm trước: ±0 → tắt
- V10789·MB luồng test: −4,9tr → tắt
- V10790·MT luồng test: −9,8tr → tắt

**Chắc chắn:** mô phỏng chuỗi qua cổng kiểm 180/180 · McNemar p=0,0075 · bootstrap 20k thắng
99,9% · chia đôi thời gian cùng chiều cả hai nửa.

**Owner quyết:** *"Xử lý an toàn, cải tiến, cải thiện, tinh gọn, sạch sẽ cho cả 3 miền nha em."*

**Nói thẳng:** vẫn lỗ −23tr/60 ngày — đây là bớt chảy máu, chưa phải hệ có lãi. Lớp MN giữ lại
**chưa đạt chuẩn chắc chắn** (p=0,754), đã ghi ngưỡng: rà 31/08, âm tiền thì tắt nốt.

**Bài học:** V10655→V10672→V10677→V10753→V10789→V10790, lần nào cũng có backtest hứa +7 đến
+22pp rồi rữa. Luật mới ghi vào code: đừng bật lại bằng backtest, chỉ bằng đo tiến.

**Đã dựng:** panel `/monitoring` + `/api/admin/override-watch` đối chiếu phiếu bầu vs số công bố
mỗi ngày — lỗ hổng khiến lỗi này âm ỉ nhiều tháng.

**Deploy:** service `lottery`, PID 503462→547740, health 200, hash 4 bảng khoá giữ nguyên.
Gỡ về: `_v10917_deploy.py --rollback`.

**Theo dõi:** FU-183 (ngưỡng MN 31/08) · FU-184 (xác minh MT/MB 02/08) · FU-185 (tinh gọn lane).

**Báo cáo đầy đủ + bằng chứng:**
https://github.com/irissnss/Lottery_AI_Notion_Reports/tree/master/V10917_OVERRIDE_LAYERS_20260801
