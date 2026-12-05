# CONVERSATION CONTEXT — V11041 · 2026-08-08 khuya *(owner gọi «phiên 09/08»)*

## Owner nói gì (NGUYÊN VĂN)

> **GĐ-2** — 57 mục không hạn: **PHÂN LOẠI 3 NHÓM rồi trình owner ký gộp — CẤM đóng hàng loạt
> mù, CẤM agent tự đặt hạn (RM-06)**.
>
> Nhóm A (hết hạn → đề nghị đóng) / Nhóm B (còn nghĩa → đề nghị hạn thật, **tránh 15/08 vì ngày
> đó đã có 12 mục**) / Nhóm C (chưa xác định). **Một bảng để owner ký gộp.**

## Agent làm gì

Không gán tay 57 mục — **viết script phân loại** để owner chạy lại được con số (RM-11).

Trước khi phân loại, đi tìm **thứ 57 mục đang chờ có còn tồn tại không**. Đây là chỗ vỡ ra tất
cả: 6 bảng shadow đứng im từ **05–06/05**, hai bảng **đã bị xoá**, và **crontab VPS thật không
còn một dòng nào ở giờ 23** — toàn bộ lane V67/V70/V73 đã bị cắt.

Kết quả: **A = 43 · B = 9 · C = 5 · D = 0**, cộng đúng 57.

## Hai chỗ agent tự sai, ghi hết

**1. Phép «cron chết theo giờ» — sai kiểu RM-10.**
Em xếp mọi mục nhắc `19:08/19:12/19:14` vào nhóm chết. Nhưng crontab thật cho thấy
`19:00/19:05/19:10` **vẫn còn** — chỉ là **script đời sau đã chiếm chỗ**. Giờ trùng **không**
chứng minh lane còn sống, mà lane cũ **vẫn** chết. Kết luận theo giờ là kết luận theo tên đoán.

**2. Nhóm B thành thùng rơi mặc định.**
Bản đầu cho B = 17 mục, trong đó `FU-136`/`FU-137` chờ cron 23:45/23:48 **đã chết** và `FU-117`
neo vào **04/05**. Nguyên nhân: soi **cả thân bài** thay vì soi **đúng câu `next_action`**.
Siết lại còn **9**.

Cả hai lần cùng một bệnh: **nhóm «còn nghĩa» nhận mọi thứ không khớp luật nào**. Đó là chỗ một
bộ phân loại nói dối êm nhất — nó không báo lỗi, chỉ **im lặng xếp nhầm về phía an toàn giả**.
Nếu em trình bảng đầu tiên, owner đã ký một danh sách có 8 mục không thể làm được.

## Điều agent nói thẳng với owner

**1. «57 mục không hạn» là cách gọi sai.** Chúng ghi rõ `hạn LX` — *cố ý không hạn*. Không ai
đánh mất hạn của chúng cả. Câu hỏi đúng là **«nó còn nghĩa không?»**, và câu trả lời cho 43/57
là **không**.

**2. Owner hình dung ba nhóm; thực tế có bốn.** Bật ra **5 mục ghi `due: liên tục`** — chúng là
**luật đứng**, không phải việc có hạn: cổng lợi thế `FU-208`, dừng tỉa model `FU-209`, không cắt
model bằng một thước `FU-206`, sáu mặt quy tắc `FU-190`, cưỡng chế A55 `FU-188b`. Nhét vào A là
**bỏ một cổng đang canh tiền thật**; nhét vào B là **đặt hạn cho thứ không bao giờ xong**.

**3. Nhóm D để rỗng có chủ ý.** Hai mục từng rơi vào đó đã tra ra bảng chúng đọc đứng im từ
05/05. Không đẩy sang owner câu mà agent tự trả lời được.

**4. Đóng 43 mục KHÔNG phải là làm xong 43 việc.** Vài mục trong đó có nội dung thật đáng tiếc:
`FU-164` đo được rò rỉ chéo miền MN→MT **+13,70pp** trên 30 ngày; `FU-174` phát hiện

> ⚠ **RÚT LẠI — RL-101 (05/12/2026, V11277 · FU-482 N10):** «Cross-region spillover CONFIRMED … 30d aggregate MN→MT +13.70pp, MN→MB +12.78pp, MT→MB +6.32pp» · «Cross-region next-day MN→MT 60d/90d +24.29/+21.61pp — edge mạnh nhất hệ thống» · «Strongest single edge in entire system» (V20.3.37.94 / V94.1, 08/05/2026; V66 «MN→MT next-day là edge mạnh nhất») — đo trong CHÍNH cửa sổ đã nhìn (30/60/90 ngày tới 08/05), nhóm nhỏ (~19–21 lượt), nền trung bình. Đo lại đúng định nghĩa (bạch thủ OFFICIAL trượt ở miền nguồn, chỉ dòng tạo trước hạn §55, nền từng ngày = |tập đuôi miền đích| / 100) trên DB dịch vụ: TRONG cửa sổ V94 (≤ 08/05) MN→MT cùng ngày n 21 · 52,4% vs nền 34,0% (+18,3, z +1,79) — tái hiện «lợi thế»; NGOÀI cửa sổ (09/05 → 04/12) **n 119 · 32,8% vs nền 35,1% (−2,4 điểm, z −0,54)**; MN(D)→MT(D+1) ngoài cửa sổ **n 118 · 34,7% vs nền 34,9% (−0,2, z −0,04)**; MN→MB ngoài cửa sổ n 119 · +1,3 điểm (z +0,34) ⇒ đúng mẫu PRJ-SELECTION-WINDOW-001: «lợi thế» chỉ có trong cửa sổ chọn. V11212 T8 (số đã xổ MN ⇒ MT cùng ngày, 2.392 ngày): −0,41% [−1,81%; +0,99%]. Số V94 gộp cả số bầy AI / no-token — đo lại bằng bạch thủ official (thước sạch nhất). Đo lại: `docs/phien_20261205/fu482/n10_spillover.py`. Quyết định đã dựa vào: V94.1 (08/05) dựng 3 bảng bóng spillover-aware + bộ theo dõi rò rỉ + tài liệu doctrine (CHỈ BÓNG) — job `v94_safe_batch` không đăng ký từ V11221 G4 (02/12); FU-164 (huỷ) · FU-165 · FU-167 (đề xuất đổi doctrine Anti-Trap — đóng, chưa thi hành); V98 C6 «CONFIRMED SHADOW_ONLY + HIGH_IMPACT_ON_ACCURACY». Không vào đường chính thức. Chi tiết: sổ rút lại (kho riêng) RL-101.

`combo_super` chọn voter bằng **win-rate**, trái `BT_NORTH_STAR`. Cả hai **không nghiệm thu được
bản cũ** — muốn biết câu trả lời thì phải **dựng phép đo mới**. Xin owner nêu tên mục muốn giữ.

**5. GĐ-3 đang bị chặn.** Dọn sổ tức là đóng mục, mà đóng mục là việc **owner ký**, không phải
agent làm. Nên phiên này dừng đúng ở bản trình ký — không đi tiếp để khỏi làm trước khi có chữ ký.
