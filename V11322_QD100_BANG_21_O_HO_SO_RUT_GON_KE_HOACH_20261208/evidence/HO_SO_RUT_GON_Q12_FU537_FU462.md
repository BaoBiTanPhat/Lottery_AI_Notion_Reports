# Hồ sơ rút gọn để anh quyết — Q12 · FU-537 · FU-462 (08/12/2026 · QD-100 điểm 3 · 5 · 6)

> Theo chỉ thị owner chuyển 08/12 ~11:32 (QD-100): không duyệt trọn gói bằng một câu; gom nhóm cho dễ hiểu nhưng **quyết và kiểm TỪNG mục** — A1 · D1–D6 trước.
> Không mục nào nhằm nâng tỉ lệ trúng (QD-085 G1); không mục nào được tuyên bố «trúng hơn».

## 1. Q12 — sửa prompt AI (22 mã · chi tiết từng mã: `docs/phien_20261206/fu525/Q12_BAN4.md`)

Giữ QD-094. Băm hiện tại KHÔNG chứng minh trọn yêu cầu gửi đi (RL-111) ⇒ kiểm sau mỗi đợt cài phải đối chiếu riêng câu đuôi theo hãng + tham số gọi.

| nhóm | mã | việc | tác động lên AI / máy | phép kiểm riêng | khuyến nghị |
|---|---|---|---|---|---|
| **0 — không đổi** | A5 · A13 · A15 · D7 | giữ câu GAN · giữ near_miss · KHÔNG thêm nhãn SKIP · giữ trần strength MB (ghi «mã ≠ chữ») | không | — | **giữ** |
| **1 — đầu vào máy** | **A1** (+ A7 câu P53) | chữ ra lệnh «CHỐT HẠ» → «CHỌN»; sửa ĐỒNG BỘ hằng + khuôn dựng ngưỡng 6/8 (sửa lẻ thì prompt rơi về 7/4) | có thể đổi tỉ lệ nhãn `decision` ⇒ bộ chặn + hệ số FINAL (CHOT_HA ×1,5 · SKIP ×0,7/×0,4) — hướng KHÔNG đoán trước | dump P51–53 đúng ngưỡng Cài đặt · tỉ lệ nhãn trước/sau (~9 câu AI/ngày ⇒ vài ngày đầu «chưa được phép kết luận») | **làm** — đợt riêng (2) |
| **2 — dữ kiện** | **D1** | «kết quả ngày trước» đủ đài + câu nhãn «cùng gốc với NGUỒN n» | thêm đài thiếu ở ô MN × CN; đổi chữ 3 miền | dump MN Chủ Nhật đủ đài | **(a)** — (b) bỏ khối cần đổi QD-094 |
| | **D2** | lịch sử đài lọc ĐÚNG thứ, ghi «cửa sổ chưa kiểm chứng» | đổi dữ kiện ở đài xổ 2 buổi/tuần | dump MN Thứ Hai / MT Chủ Nhật — mọi kỳ đúng thứ | **(a)** |
| | **D3** | sửa câu P47 cho đúng sự thật (tập giải do hệ chọn) | 1 câu | dump | **(b)** — (a) đủ giải chỉ đi cùng D4 |
| | **D4** | thang Strength 5 tiêu chí → tự chấm CHẤT LƯỢNG bằng chứng | **lớn nhất**: strength → calibrate → lọc nóng/lạnh → bộ chặn → FINAL; hệ số calibrate + ngưỡng 6/8 đang chỉnh trên thang cũ | phân bố strength + nhãn trước/sau | **(a)** — đợt riêng, SAU CÙNG |
| | **D5** | giữ câu chung anh duyệt (QD-094) + THÊM 1 dòng nhãn của chính ô: `NO_VERIFIED_WINDOW` | 1 dòng mỗi prompt | dump 3 miền có nhãn đúng ô — nguồn nhãn: bảng 21 ô (`fu525/MA_TRAN_21_O.md`, 21/21 `NO_VERIFIED_WINDOW`) | **(c)** — giữ được cả QD-094 lẫn A-10 câu 3 |
| | **D6** | bốn câu «đã đo»: ① ghi đủ thước + n + ngày hoặc bỏ số · ② giữ luật, bỏ «(đã đo riêng)» + câu lý giải · ③ trần MB theo nhãn «tối đa TRUNG BÌNH» · ④ bỏ «3-4 lần» | thêm/bớt câu thông tin, không thêm số dự đoán | dump | như từng vế |
| **3 — sửa chữ** | A2 · A3 · A4 · A6 · A7 (P309 · P237) · A8 · A9 · A10 (b) · A11 (+C5) · A12 · A14 | một thang confidence · ví dụ số phụ không biến thể · trỏ đúng trường · bỏ câu «số mạnh phổ biến» · «lập luận mạnh nhất» · thước nền · luật MB chỉ ở prompt MB · lý do vào `main_reason` · thêm «Giải nguồn» (thi hành QD-094) · «loại bằng chứng» · nhãn gói | có thể đổi CÁCH AI trả lời; không đổi bộ đọc / ngưỡng (A2 · A8 · A9 đi cùng D6) | dump 3 miền + diff chữ + độ dài + ma trận A-10 | **làm** — đợt 1 |
| **4 — trình riêng / ngoài prompt** | C3 (b) · C4 · C6 (b) | băm thêm câu đuôi · khoá cấu hình (gộp FU-500) · đặt thật tắt suy nghĩ Gemini | đổi nghĩa vết / quyền / hành vi Gemini | riêng từng mục | **trình riêng** |

Agent tự làm (không đổi hành vi AI): C1 (cổng nghĩa — sau A1 · A3 · D4) · C2 + C3 (a) (cài tối 08/12) · C6 (a) · C7 (đã).
Đợt cài: **1** nhóm 3 + D1 (a) · D2 (a) · D3 (b) · D5 (c) · D6 → **2** A1 + A7 (P53) → **3** D4 (a). Mỗi đợt: phiếu cài 6 mục, sau 18:45, một lần khởi động lại; báo
riêng **đã cài** / **đã chạy thật**.

**Cách trả lời gọn:** theo nhóm, có ngoại lệ thì ghi mã — ví dụ «nhóm 0 giữ · A1 làm · D1 a · D2 a · D3 b · D4 để sau · D5 c · D6 như đề xuất · nhóm 3 làm».

## 2. FU-537 — cổng rút lại (số đúng V11319 · RL-112)

| phương án | chỗ mới bị chặn (kho hiện có) | thiếu rút lại thật bắt được | báo động giả |
|---|---|---|---|
| a — giữ như nay | 0 | 0 | 0 |
| **e — chỉ «KHÔNG PHẢI» + «ĐÍNH CHÍNH» phải viết HOA** | 11 | 2 (nay đã ghi chú — không còn chặn) | 6 |
| b — siết toàn bộ | 26 | 2 | 19 |

Giới hạn còn lại ở mọi phương án: câu sai nói VỀ việc rút lại luôn đứng cạnh chữ «rút lại» ⇒ cổng không chặn được (bảo vệ bằng ghi chú tại chỗ gốc).
**Theo QD-100 điểm 5:** chạy phương án e ở **chế độ cảnh báo** song song cổng thật trong các lần đẩy công khai (chỉ in, không chặn), gom ca thật / ca giả ⇒ rồi
trình anh bật. Anh chưa cần quyết lúc này.

## 3. FU-462 — dời ảnh chụp DB cũ (phạm vi MỚI cần anh duyệt — QD-100 điểm 6)

| | kế hoạch đã duyệt (QD-091 câu 15) | phạm vi đề xuất |
|---|---|---|
| dời | 300,9 GB | 331 mốc · 162,2 GB (20/04 → 02/09/2026) |
| giữ | — | 263 mốc: 243 có tệp đã commit trỏ tới (dời đi thì tệp đó không chạy lại ra đúng số — RM-11) · 20 trong 14 ngày |

Trước khi xin duyệt (sáng 09/12, sau lượt đêm thứ 7): phép kiểm điều kiện 7/7 đêm · danh sách giữ / dời · kiểm băm SHA256 ở nơi nhận · thử mở một mốc đã dời trên
bản sao · các tham chiếu còn chạy · rủi ro: nguồn và đích **cùng một ổ đĩa trên cùng máy dev của anh** (ảnh chụp lịch sử; DB gốc ở máy chủ) — đây là DỜI cho
gọn, không phải thêm một bản dự phòng. Công cụ dời
đã bị chốt: không có mã QD duyệt phạm vi thì không dời (thử chặn 9/9).
