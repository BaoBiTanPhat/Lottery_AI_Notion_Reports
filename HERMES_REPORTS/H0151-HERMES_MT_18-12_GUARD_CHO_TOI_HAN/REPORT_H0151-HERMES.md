# H0151-HERMES — MT 18/12 CHẬM: GUARD BỎ CUỘC SỚM → ĐÃ ĐẨY 16:57 + VÁ VÒNG CHỜ

**Ngày:** 18/12/2026 17:05 · **Mã:** H0151-HERMES

- 16:36 cron MT chạy 16:38; cào MN 18/12 cả 3 nguồn trống 16:37–16:38 → guard từ chối (exit 1).
- 16:56 chạy tay: minhngoc có MN 18/12 (3 đài) → sinh MT: BT 87 · Lô2 87-76 · Xiên2 76-80 · Xiên3 76-80-87 · 3 càng 780 → Telegram sent=True 16:57 (trong hạn 16:58).
- Vá `mt.sh`/`mb.sh`: chờ tới hạn 16:56/17:56 (thử lại mỗi 30 s) thay vì bỏ cuộc sau ~100 s; backup + bash -n OK; không đổi luật sinh số.
