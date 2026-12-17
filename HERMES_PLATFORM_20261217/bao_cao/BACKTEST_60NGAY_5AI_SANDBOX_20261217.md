# SANDBOX 60 NGÀY — PHƯƠNG PHÁP LIVE 5 AI + BASELINE → GPT-OSS TỔNG HỢP (H0093 · 17/12/2026)

> Nguồn: `sandbox/run_60ngay_2026-12-16/`; 180/180 ô (60 ngày 2026-10-18→2026-12-16 × 3 miền), 5 AI + baseline → gpt-oss tổng hợp, 180/180 ô tổng hợp thành công (0 fallback); chỉ đọc `hermes_platform.sqlite`; **không ghi live, không Telegram, không tính tiền**.
> Chi phí thật đã đo: credit OpenRouter từ ~$13,01 xuống **$9,45** → **~$3,55** cho đủ 180 ô (toàn bộ các lần backtest ~$4,1).

## 1. Kết quả 60 ngày
| Miền | BT trúng | BT % | Lô2 WIN | Lô2 WIN % | Xiên2 | Xiên3 | 3 càng | P/L Song thủ | Cược | ROI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MN | 32/60 | 53,3% | 11 | 18,3% | 5 | 2 | 3 | 🟢 +4.550.000đ | 376.000.000đ | +1,2% |
| MT | 23/60 | 38,3% | 9 | 15,0% | 3 | 0 | 2 | 🔴 −11.900.000đ | 290.000.000đ | −4,1% |
| MB | 18/60 | 30,0% | 7 | 11,7% | 6 | 0 | 1 | 🟢 +59.500.000đ | 168.000.000đ | +35,4% |
| **Tổng** | **73/180** | **40,6%** | **27** | **15,0%** | **14** | **2** | **6** | **🟢 +52.150.000đ** | **834.000.000đ** | **+6,3%** |

## 2. So với baseline truyền thống Hermes (cùng 60 ngày, cùng luật cược)
| Chỉ số | Baseline (không AI) | 5 AI + baseline → gpt-oss | Chênh |
|---|---:|---:|---:|
| BT trúng | 69/180 (38,3%) | 73/180 (40,6%) | +4 ô |
| Lô2 WIN | 24/180 (13,3%) | 27/180 (15,0%) | +3 ô |
| Xiên2 | 13 | 14 | +1 |
| Xiên3 | 3 | 2 | −1 |
| 3 càng | 7 | 6 | −1 |
| P/L | **+57.200.000đ** | **+52.150.000đ** | **−5.050.000đ** |
| ROI | +6,9% | +6,3% | −0,6 điểm % |

- Paired BT: chỉ AI trúng 28 ô · chỉ baseline trúng 24 ô · cả hai 45 · không ai 83 ⇒ chênh không có ý nghĩa (z≈0,57).
- Paired Lô2 WIN: chỉ AI 9 · chỉ baseline 6 · cả hai 18 · không ai 147 ⇒ z≈0,77, không ý nghĩa.
- Lãi của cả hai phép gần như đến từ **MB +59,5M**; MT của bản 5 AI **−11,9M** (baseline +7,55M).

## 3. Kết luận
- **KHÔNG đạt chuẩn để chạy live / tính tiền:** bản 5 AI **thấp hơn baseline** (−5,05M, ROI 6,3% vs 6,9%), chưa vượt nền, chưa có ý nghĩa thống kê, lãi phụ thuộc MB; n=180.
- 128,65M (H0065) là phép cũ **không độc lập/in-sample** trên 10 phiếu webapp bản sao — không dùng so sánh để biện minh.
- **Đề xuất:** giữ live tắt; không đăng ký/lên official; nếu muốn cải tiến phải đăng ký trước + sandbox vòng mới.
- 3 tin 17/12 là bản thử chưa kiểm chứng, **không tính tiền/P&L**.
