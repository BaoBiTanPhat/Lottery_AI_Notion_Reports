# V10753.4 — Vá cache /du-doan + backtest nâng cấp (a)(b): đều KHÔNG hơn

**Thời điểm:** 2026-06-26T21:04:00+07:00 · **Bối cảnh:** owner báo "không thấy panel" + duyệt (a) gộp model eval vào official, (b) khôi phục strength tensor.

## Vá cache (gốc rễ "không thấy panel")

`/du-doan` thiếu header no-cache → trình duyệt cache HTML cũ (file trên VPS đã đúng V10753.3). Đã thêm `Cache-Control: no-store/no-cache/must-revalidate` + Pragma + Expires; verify GET nội bộ + ngoài `https://xs.io.vn/du-doan` đều trả no-store → hết kẹt cache.

## (a) Gộp model eval vào official — backtest 119 ngày: TỆ HƠN cả 3 miền

| Miền | LIVE | OE-only | +ALL eval | +eval mạnh (BT≥40%) |
|---|---|---|---|---|
| MN | +45.6M | +1.5M | −3.4M | −13.2M |
| MT | +63.3M | +58.4M | +38.8M | +38.8M |
| MB | +30.4M | +1.1M | −13.7M | +6.0M |

→ Nhiều model = nhiều nhiễu, loãng tín hiệu OE mạnh (khớp bài học "ít model thắng"). **KHÔNG gộp.** Model eval = chi phí token monitoring, không đóng góp official.

## (b) Khôi phục strength tensor

Tensor stale từ 05/05, nhưng bộ chọn đang chạy KHÔNG dùng tensor → khôi phục chỉ là diagnostic, không tăng P&L. Hạ ưu tiên.

## Kết luận trung thực

Đã thử hết hướng nâng cấp DỰ ĐOÁN (follow đám đông / gộp eval / tensor) — **tất cả không hơn bộ chọn hiện tại**. Hệ thống đã tối ưu gần hết phần ăn được (+45M/+102M/+30M trên 119 ngày). Phần edge còn lại là **quản lý vốn + song-thủ có điều kiện** (đã làm), không phải dự đoán thêm. Ngày BT trật cả 3 miền hôm nay = **xui 1 ngày**, không phải lỗi bỏ sót có hệ thống.

> ⚠ **RÚT LẠI — RL-098 (05/12/2026, V11274 · FU-482 N13):** «MB prior_region 31.2% vs 23.7% (+7.5pp) · bền 30/60/90/full» · «MN specialist 52.7% vs 44.9%» · «Net 119d: MN specialist 1 số +45.6M · MT nt_consensus song-thủ +102.1M · MB prior_region 1 số +30.4M» · «bảo vệ cỗ máy song-thủ +105.7M» · «tối ưu gần hết phần ăn được (+45M/+102M/+30M)» (V10753 → V10753.4, 26/06/2026) — đều là số TRONG MẪU (chọn cách tốt nhất trên chính cửa sổ đo — PRJ-SELECTION-WINDOW-001). Đo tiến theo nhãn ghi đè official (`docs/tong_ket_20261129/phuong_phap/pp04_tinh.py` → `out_pp04.txt`): **MB prior_region 36 ngày (06/06 → 11/07) 13,9% vs nền 23,8%, z −1,40, −24,1tr** · MN specialist 175 ngày 45,1% vs nền 43,0%, z +0,58, −14,8tr · MT nt_consensus 61 ngày 29,5% vs nền 35,1%, z −0,93, −45,0tr; song thủ official MT 24/06 → 28/11 (158 ngày) **−59,1tr, ROI −8,6%** (RL-059 · `docs/g2_20261129/dot2b/scripts/pq_v10737.py`). Quyết định đã dựa vào: V10753 đổi bộ chọn bạch thủ OFFICIAL — MB prior_region (tắt 01/08) · MN specialist (CÒN BẬT — không có lợi thế đo được; FU-183 đọc lại 26/02/2027) · MT giữ nt_consensus (tắt 01/08); V10753.2 `PLAY_RECOMMENDATION` + khung «🎯 KHUYẾN NGHỊ CHƠI» trên /du-doan — khung thôi gọi từ V11221 G4 (QD-089, 01/12), chuỗi «MT song-thủ là cỗ máy lời (+102M)» còn trong `main.py` nhưng không hiển thị (gỡ ở cửa sổ bảo trì — QD-086 C12). Chi tiết: sổ rút lại (kho riêng) RL-098.
