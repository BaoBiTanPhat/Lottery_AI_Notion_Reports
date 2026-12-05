# V10753.2 — Backtest oracle-gap P&L + Khuyến nghị chơi per-miền (admin /du-doan)

**Thời điểm:** 2026-06-26T19:50:00+07:00 · **Bối cảnh:** owner bực "tín hiệu có total tào lao" (26/06 cả 3 miền BT trật) → yêu cầu backtest khai thác oracle-gap.

## Backtest P&L nhân-quả 119 ngày

Model tiền: 50 điểm/số/đài, 98k/điểm/nháy, cộng mọi đài. Chiến lược suy từ pool ứng viên tiền-xổ (causal). Head-to-head chooser ĐANG LIVE vs plurality vs official cũ:

| Miền | Chiến lược tốt nhất | Net 119d | ROI | 30d gần |
|---|---|---|---|---|
| **MN** | specialist **1 số** (live) | **+45.6M** | +13.5% | +10.7M |
| MN | song-thủ 2 số | −36.2M | −5.4% | −17.8M |
| **MT** | nt_consensus **song-thủ** (live) | **+102.1M** | +19.6% | +31.6M |
| **MB** | prior_region **1 số** (live) | **+30.4M** | +19.0% | +16.9M |
| MB | song-thủ 2 số | +16.8M | +5.2% | +9.4M |

> ⚠ **RÚT LẠI — RL-098 (05/12/2026, V11274 · FU-482 N13):** «MB prior_region 31.2% vs 23.7% (+7.5pp) · bền 30/60/90/full» · «MN specialist 52.7% vs 44.9%» · «Net 119d: MN specialist 1 số +45.6M · MT nt_consensus song-thủ +102.1M · MB prior_region 1 số +30.4M» · «bảo vệ cỗ máy song-thủ +105.7M» · «tối ưu gần hết phần ăn được (+45M/+102M/+30M)» (V10753 → V10753.4, 26/06/2026) — đều là số TRONG MẪU (chọn cách tốt nhất trên chính cửa sổ đo — PRJ-SELECTION-WINDOW-001). Đo tiến theo nhãn ghi đè official (`docs/tong_ket_20261129/phuong_phap/pp04_tinh.py` → `out_pp04.txt`): **MB prior_region 36 ngày (06/06 → 11/07) 13,9% vs nền 23,8%, z −1,40, −24,1tr** · MN specialist 175 ngày 45,1% vs nền 43,0%, z +0,58, −14,8tr · MT nt_consensus 61 ngày 29,5% vs nền 35,1%, z −0,93, −45,0tr; song thủ official MT 24/06 → 28/11 (158 ngày) **−59,1tr, ROI −8,6%** (RL-059 · `docs/g2_20261129/dot2b/scripts/pq_v10737.py`). Quyết định đã dựa vào: V10753 đổi bộ chọn bạch thủ OFFICIAL — MB prior_region (tắt 01/08) · MN specialist (CÒN BẬT — không có lợi thế đo được; FU-183 đọc lại 26/02/2027) · MT giữ nt_consensus (tắt 01/08); V10753.2 `PLAY_RECOMMENDATION` + khung «🎯 KHUYẾN NGHỊ CHƠI» trên /du-doan — khung thôi gọi từ V11221 G4 (QD-089, 01/12), chuỗi «MT song-thủ là cỗ máy lời (+102M)» còn trong `main.py` nhưng không hiển thị (gỡ ở cửa sổ bảo trì — QD-086 C12). Chi tiết: sổ rút lại (kho riêng) RL-098.

## 2 kết luận

1. **BT chooser deploy V10753 hôm nay là ĐÚNG — tiền xác nhận** (thắng cả official cũ lẫn plurality cả 3 miền). Hôm nay cả 3 trật chỉ là **1 ngày xui** (xác suất ~24%), không phải hệ thống hỏng.
2. **Số lượng chơi tối ưu khác nhau theo miền: MN 1 số · MT song-thủ · MB 1 số.** Đánh song-thủ ở MN/MB **lỗ dài hạn** (nhiều đài, phủ 2 số tốn hơn tiền trúng).

## Thay đổi (additive, admin-only, KHÔNG đổi số dự đoán)

- Backend: config `PLAY_RECOMMENDATION` + endpoint `GET /api/admin/play-recommendation` (require_admin, no-store).
- Frontend `/du-doan`: banner "🎯 KHUYẾN NGHỊ CHƠI" per-miền, **chỉ admin thấy** (public nhận 401 → ẩn).
- Verify: diff thuần thêm; compile OK; health 200; admin endpoint unauth=401; /du-doan=200; **4 bảng official IDENTICAL trong deploy** (không regen). Rollback: gỡ endpoint + banner.

## Hôm nay 26/06 (ngày live đầu logic mới)

MN BT53/đề21 · MT BT80/đề73 · MB BT18/đề04 — cả 3 trật lô. MN song-thủ `00` trúng lô. Tín hiệu rank-2 (`00`,`13`,`45`) trúng nhưng phủ rank-1+2 ở MN/MB lỗ dài hạn → giữ 1 số.
