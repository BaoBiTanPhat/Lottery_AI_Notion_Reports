# V10789 — Ký "cả 3" + xử lý ngay hôm nay + tháo Cohere (09/07/2026)

**Kết quả chính**
- Forensic MB: 07/07 bầy **17/17 AI có 62** (về thật) mà official 87✗; 08/07 **14/17 có 77/81** (về thật) mà official 44✗ — doctrine dom≤10 vứt toàn bộ phiếu AI. Owner đúng 100%.
- **K11a LIVE từ tối 09/07** (đôn từ 11/07 theo lệnh owner): BT+lô-2 MB official = MB_OUTPUT_V1 (top-8 kể cả shadow). Giả lập đúng-thời-điểm 2 ngày lịch sử: chọn 62✓/77✓. Kill-switch + log audit.
- **K10/K13 selector shadow** chạy song song 14 ngày (cron chốt trước giờ quay): backfill 60d — MB 18/20/**22**% (off 15) · MT 33/**37/37** (off 30) · MN 45/45/**47** (recency dương duy nhất +2.3M).

> ⚠ **RÚT LẠI — RL-062 (29/11/2026, V11217):** khuôn «MN 45% / 45% / 47%» và kết luận K13 recency (MN/MT) là «lớp lấy được tín hiệu tốt» — SAI: số giữa của MN là official, K10 MN thật 23/60 = 38,3%; số backfill K13 đúng (bộ chọn duy nhất dương tiền ở MN: BASE −2,6 · K10 −27,1 · K13 +2,3tr) nhưng nằm TRONG cửa sổ chọn và chỉ so với official — «37%>30%» (MT) chỉ hơn nền +2,3 điểm % (z +0,37), ra ngoài cửa sổ K13 MT còn 30,8% (nền 35,5%) ⇒ kết luận không đứng. Đo tiến 09/07→28/11: `KHONG_CO_NGUONG` · quyết định đã dựa vào: không có — shadow K10/K13 được owner ký 13:0x ngày 09/07 trước khi backfill chạy (deploy 14:30–14:33); không đổi official · tái lập: kho riêng `docs/g2_20261129/dot2b/scripts/pb_v10789.py`.

- **K12**: /choi hiện "Số này ở đâu ra?" cho từng số (echo đòi nợ / cầu chéo / vote…).
- **THÁO Cohere**: 247 mẫu/83 ngày×3 miền helped=0 hurt=0 → flag removed, bảng đo giữ làm bằng chứng.

**Quyết định owner**
- Ký "OK cả 3: K12 + K10/K13 shadow + K11a"; escalate "xử lý ngay trong hôm nay" → đôn K11a start 09/07; pre-approve tháo Cohere ("không giúp thì tháo luôn").

**An toàn**: sandbox PASS → backup 2 phía → restart guard SAFE 14:30 → health 200/admin 401 → hash 4 bảng IDENTICAL (efebca79/2e85228e/76af5ec6/4fc6e4a0).

**Mốc verify**: tối nay 17:35 log `[V10789-K11a]` · 21:30 settle forward ngày 1 · 23/07 tổng kết 14 ngày selector.

**Chi tiết đầy đủ**: GitHub `Lottery_AI_Notion_Reports/V10789_OWNER_SIGN_ALL3_COHERE_REMOVE_20260709_PUBLIC_SAFE/BAO_CAO_V10789.md`
