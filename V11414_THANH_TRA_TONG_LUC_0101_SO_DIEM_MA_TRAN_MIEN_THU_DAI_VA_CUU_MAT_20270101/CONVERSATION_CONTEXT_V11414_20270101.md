# CONVERSATION_CONTEXT — `V11414` (`QD-111`, `2027-01-01 19:07 VN`)

- **Yêu cầu Owner (`2027-01-01 18:55:11+07:00`):** chốt biên nhận cuối ngày `01/01` (`MB` + `Pilot`), sửa dò `Top-30`, mổ sổ điểm `số × phiếu`, mổ `MT 7/7` trượt + `MB B3` cứu `79`, lập ma trận `miền × thứ × đài` kèm kiểm bỏ miền/thứ tốt nhất, và chạy các phép thử đơn biến cứu/mất trên bản sao (không sửa live).
- **Kết quả chính (`PASS_WITH_NOTES`, `hard_data_contradictions=[]`):**
  1. `Hermes v3.1 MN 01/01`: `BT A 16` trúng vs `Shadow 52` trượt, `ST` không tính (`n=0`). **`ML Top-30 ∩ Stat prompt Top-30 = 9/30`**: `16` (`Stat #75`) & `13` (`Stat #99`) không có mặt trong `Stat prompt Top-30` đưa vào `4` AI lõi. Sổ điểm `Decimal` khớp `5,25 / 2,75 / 2,50 / 1,75`.
  2. `B-WAVE1 01/01`: `11/45` hợp lệ + `1` cách ly `MN` (lỗi `nv_v` `int` vs `list[str]` ở `chay_ung_vien_b_song_song.py:318`). `MT`: `24/28` đuôi trúng không model nào sinh; `MB`: `21/24` không sinh, `B3` cứu `79`.
  3. `Pilot v2.1b REGIME_1`: `11` cặp Opus (`GOC BT 6/11, ST 6/11` vs `C1 BT 4/11, ST 7/11`, `\$3,212386 / \$22,50`), `0` chạy kép cả ngày. `FU-501` hẹn kiểm `20:45 VN`.
  4. Thí nghiệm đơn biến: `V10640` **`ĐO TIẾP`**, `EXP_1_AI_CLUSTER_DAMP` **`BỎ`**, `EXP_2_ML_TOP3_HALF_VOTE` **`BỎ`** (rơi `13` trúng), `EXP_3_SLOT2_MULTI_ML_GUARD` **`ĐO TIẾP`**.
- **Hermes hết hạn 15/01/2027 — anh Tân xử lý gia hạn.**
