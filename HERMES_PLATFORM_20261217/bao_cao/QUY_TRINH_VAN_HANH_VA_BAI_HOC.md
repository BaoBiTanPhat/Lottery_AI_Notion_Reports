# QUY TRÌNH VẬN HÀNH & BÀI HỌC HERMES PLATFORM (H0102 · 17/12/2026)

> Đúc kết từ tài liệu dự án + báo cáo Claude Code 17/12 + các lỗi vận hành 16–17/12. Mọi phiên sau đọc file này TRƯỚC khi sửa Hermes Platform.

## 1. Thiết kế đúng — thứ tự miền & dữ liệu
| Miền | Giờ chạy | Dữ liệu bắt buộc | Không được làm |
|---|---|---|---|
| **MN** | 07:05 | Lịch sử kết quả xổ đến hôm trước | Không cần kết quả hôm nay |
| **MT** | 16:36 | **Đủ kết quả MN cùng ngày** (≥ số đài theo thứ) | Không gọi 5 AI khi chưa có KQ MN |
| **MB** | 17:36 | **Đủ kết quả MN + MT cùng ngày** | Không gọi 5 AI khi chưa có đủ KQ MN+MT |
| Chấm | 19:42 | Cập nhật KQ cả 3 miền → chấm 5 sản phẩm → P/L luỹ kế | Không chấm khi thiếu KQ |

- `hermes_platform_models.py` có **preflight** `_du_ket_qua_mien_truoc`: thiếu đài → in `LOI_CHUA_DU_KET_QUA_*` và **không gọi model**.
- Prompt MT/MB bổ sung mục **«Kết quả hôm nay đã có (miền trước)»** (MT ← MN; MB ← MN+MT).
- Wrapper MT/MB retry cập nhật KQ 5 lần; fail → không chạy.

## 2. Biên dữ liệu
- Chỉ đọc `HERMES_PLATFORM/data/hermes_platform.sqlite` (16.093 dòng kết quả xổ + phiếu Hermes tự sinh).
- **Không đọc** `predictions`/`final_bundles` của webapp bản sao.
- Webapp thật chỉ dùng **CSV read-only** (`final_bundles_5cua_so.csv` do Claude xuất) làm benchmark lịch sử; không dùng làm đầu vào dự đoán; bản sao khớp thật 870/875 đến 15/12, khác từ 16/12 (H0059).

## 3. Kiểm chứng đúng chuẩn
- **Sandbox trước — đăng ký trước — owner duyệt — mới đổi live** (QD-104, PRJ-EXPERIMENT-GATE-001).
- **Tách trong/ngoài cửa sổ chọn**: không dùng kết quả trong cửa sổ đã quét để chứng minh.
- **Đối chứng bắt buộc:** chọn số ngẫu nhiên trên cùng ô; không chỉ so baseline tần suất.
- **Bỏ W1 webapp 16/02–16/04** (92/144 bundle dựng sau giờ xổ); dùng **W2–W5 (720 ô)** cho sống sạch.
- **Backtest 5 AI lùi ngày có rủi ro rò rỉ kiến thức** (`[CHƯA KIỂM]`): không dùng làm bằng chứng tuyệt đối; chỉ **chạy sống realtime** mới sạch.
- Hiệu quả: webapp thật W2–W5 ≈ ngẫu nhiên (ROI −2,06% vs −2,07%, z≈0,00); Hermes chưa chứng minh hơn ngẫu nhiên; cần ~2.200 ô ≈ 2 năm mới phân biệt +4,4% với nền.

## 4. Vận hành chuẩn (cron Hermes)
| Job | ID | Giờ | Việc |
|---|---|---|---|
| Hermes Platform MN | `91367e80688d` | 07:05 | Cập nhật KQ hôm qua + dự đoán MN |
| Hermes Platform MT | `793683fc6237` | 16:36 | Cập nhật KQ MN + dự đoán MT |
| Hermes Platform MB | `57a1020945fc` | 17:36 | Cập nhật KQ MT + dự đoán MB |
| Hermes Platform chấm | `bd21bc4c28bf` | 19:42 | Cập nhật KQ + chấm + P/L luỹ kế + Telegram |
- Ngoài ra: nhắc backup `fe37223405ca`, watchdog cào KQ `dc8894a3014e`. Các cron cũ đã pause — không bật lại.
- Ghi DB `hermes_bundles` (chính `HERMES-PLATFORM-1.0` = MAJ3_BASE; đối chứng `GPTOSS_BASE_MAJ`, `BASELINE`), `hermes_predictions`, `hermes_eval`, ledger `pl_song_thu_hermes.jsonl`.
- Telegram nhãn **ĐO SỐNG**; chống gửi trùng bằng `tele_sent_<date>.jsonl` / `summary_sent_<date>.jsonl`.
- P/L là **thước đo rủi ro/đầu tư**, không phải tiền nạp/rút; không bàn «vô tiền».

## 5. Bài học đã vấp (không lặp lại)
1. **Thứ tự miền:** đã gọi 5 AI cho MT/MB lúc 10:09 khi chưa có KQ MN/MT — lãng phí + sai thiết kế. Nay preflight chặn; MT 16:36, MB 17:36.
2. **Live/measure:** "live" là **chạy sống realtime trước giờ xổ**; không đồng nghĩa đặt tiền; không tự ý tắt vì hiểu nhầm «vô tiền».
3. **Số liệu copy vs thật:** bản sao model_count 6–15 KHÔNG phải khác thật — thật 6–19; bản sao khớp 870/875 đến 15/12.
4. **W1 webapp:** 92/144 bundle dựng sau ngày → không dùng.
5. **Selection window:** `maj3_base` +283,9M là in-sample; ngoài cửa sổ +73M, z≈1,1.
6. **AI backtest lùi ngày:** có thể biết kết quả xổ; chỉ forward mới sạch.
7. **Một nguồn sự thật:** chỉ `TRANG_THAI_CHUAN_HERMES` + `HERMES_PLATFORM`; mọi thay đổi ghi H + backup; không đọc DB bản sao; không sửa webapp.
8. **Không hỏi owner việc thuộc hạ tầng webapp/Claude**; Hermes tự kiểm, tự đề xuất trên hạ tầng Hermes.
