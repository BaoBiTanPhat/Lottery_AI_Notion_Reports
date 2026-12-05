# V10753.3 — Song-thủ CÓ ĐIỀU KIỆN (động) + tinh gọn UI

**Thời điểm:** 2026-06-26T20:38:00+07:00 · **Owner:** duyệt khai thác số phụ + "hệ thống quá rối rắm, nhiều cảnh báo, nhiều thông tin quá → tinh gọn".

## Khai thác số phụ (backtest 119 ngày)

- Đánh SP **mỗi ngày** thì LỖ (giá trị biên: MN −81.8M, MB −13.7M; chỉ MT +38.8M).
- **Song-thủ CÓ ĐIỀU KIỆN** (chỉ đánh con thứ 2 khi nhiều model đồng thuận) thắng rõ, xu hướng đơn điệu theo ngưỡng vote:
  - **MB: SP ≥5 model → +37.3M (VƯỢT chơi 1 số +30.4M)**
  - **MT: SP ≥3 model → +108M** (> song-thủ thường +102M)

> ⚠ **RÚT LẠI — RL-098 (05/12/2026, V11274 · FU-482 N13):** «MB prior_region 31.2% vs 23.7% (+7.5pp) · bền 30/60/90/full» · «MN specialist 52.7% vs 44.9%» · «Net 119d: MN specialist 1 số +45.6M · MT nt_consensus song-thủ +102.1M · MB prior_region 1 số +30.4M» · «bảo vệ cỗ máy song-thủ +105.7M» · «tối ưu gần hết phần ăn được (+45M/+102M/+30M)» (V10753 → V10753.4, 26/06/2026) — đều là số TRONG MẪU (chọn cách tốt nhất trên chính cửa sổ đo — PRJ-SELECTION-WINDOW-001). Đo tiến theo nhãn ghi đè official (`docs/tong_ket_20261129/phuong_phap/pp04_tinh.py` → `out_pp04.txt`): **MB prior_region 36 ngày (06/06 → 11/07) 13,9% vs nền 23,8%, z −1,40, −24,1tr** · MN specialist 175 ngày 45,1% vs nền 43,0%, z +0,58, −14,8tr · MT nt_consensus 61 ngày 29,5% vs nền 35,1%, z −0,93, −45,0tr; song thủ official MT 24/06 → 28/11 (158 ngày) **−59,1tr, ROI −8,6%** (RL-059 · `docs/g2_20261129/dot2b/scripts/pq_v10737.py`). Quyết định đã dựa vào: V10753 đổi bộ chọn bạch thủ OFFICIAL — MB prior_region (tắt 01/08) · MN specialist (CÒN BẬT — không có lợi thế đo được; FU-183 đọc lại 26/02/2027) · MT giữ nt_consensus (tắt 01/08); V10753.2 `PLAY_RECOMMENDATION` + khung «🎯 KHUYẾN NGHỊ CHƠI» trên /du-doan — khung thôi gọi từ V11221 G4 (QD-089, 01/12), chuỗi «MT song-thủ là cỗ máy lời (+102M)» còn trong `main.py` nhưng không hiển thị (gỡ ở cửa sổ bảo trì — QD-086 C12). Chi tiết: sổ rút lại (kho riêng) RL-098.

  - **MN: không ngưỡng nào thắng 1 số → luôn 1 số**
- SP cứu ngày BT-miss: MN 31% · MT 40% · MB 22% — nhưng đánh đại không bù chi phí → phải có điều kiện.

## Đã triển khai (admin-only, KHÔNG đổi số dự đoán)

- **Panel động "🎯 HÔM NAY NÊN: [1 SỐ / SONG-THỦ] → số"** trên /du-doan: tự đọc độ đồng thuận SP hôm nay rồi quyết (ngưỡng MN none / MT 3 / MB 5).
- **Tinh gọn UI:** gộp 3 badge khuyến nghị chồng nhau → 1 panel duy nhất; **ẩn 2 badge trùng lặp** (cường độ đài + sức khỏe đài); bảng kỹ thuật admin vốn đã thu gọn trong `<details>`.

Preview 26/06: MN→1 SỐ 53 · MT→SONG-THỦ 80-91 (SP 5 model) · MB→SONG-THỦ 18-30 (SP 5 model).

## Verify

diff main +50/-9, du-doan +19/-10; compile OK; health 200; admin endpoint unauth=401; /du-doan=200; **4 bảng official IDENTICAL trong deploy** (không regen). Rollback: trả endpoint về tĩnh + bỏ ẩn 2 badge.
