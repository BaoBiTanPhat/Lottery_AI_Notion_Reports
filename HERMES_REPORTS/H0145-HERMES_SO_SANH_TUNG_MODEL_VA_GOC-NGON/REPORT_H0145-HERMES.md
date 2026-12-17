# H0145-HERMES — SO SÁNH TỪNG MODEL HERMES vs WEBBAPP (17/12) + BẢN ĐỒ ĐO GỐC–NGỌN MỌI THỨ RA SỐ

**Ngày:** 17/12/2026 21:25 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0145-HERMES

---

# SO SÁNH TỪNG MODEL: HERMES vs WEBBAPP (17/12) + BẢN ĐỒ ĐO GỐC–NGỌN MỌI THỨ RA SỐ

> Owner 17/12 21:25 (voice): «Có theo dõi đo lường hết từ prompt, từ cơ chế tổng hợp dữ liệu, từ retrain, từ các
> phương pháp, quy tắc quy luật soi cầu, từ ngóc nghách mọi thứ từ sức mạnh của model… gốc rễ những thứ ra số…
> Đến ngọn là total nữa. Hiện webapp có 1 số model giống em cả AI và ML… so sánh sự khác biệt ra số như nào,
> năng lực ra sao, lý do là gì. Cái này là lợi thế mà sao không học được. Em ra số sai webapp ra số đúng —
> câu hỏi đặt ra là gì?… Từng model đối chiếu so sánh chứ em?»

## 1. So từng model 17/12 — webapp (ảnh) vs Hermes (sqlite)

**Model trùng tên (so được trực tiếp):**

| model | miền | webapp (DĐ Sau KQ) | Hermes | ai trúng? |
|---|---|---|---|---|
| gpt-oss-120b | MN | 97 ✗ | **57 ✓** | Hermes |
| gpt-oss-120b | MT | **44 ✓** | 87 ✗ | webapp |
| gpt-oss-120b | MB | **06 ✓** | 04 ✗ | webapp |
| claude-opus-4-6 | MN | 06 ✓ | 57 ✓ | cả hai |
| claude-opus-4-6 | MT | **44 ✓** | 87 ✗ | webapp |
| claude-opus-4-6 | MB | 44 ✗ | 04 ✗ | không ai |

- **gpt-oss-120b: webapp 2/3 · Hermes 1/3** — **0/3 miền trùng số**.
- **claude-opus-4-6: webapp 2/3 · Hermes 1/3** — **0/3 miền trùng số** (MN khác số cùng trúng).
- Gemini: webapp **2.5 Flash** vs Hermes **3 Flash** (khác bản) → không so trực tiếp: webapp 2/3 · Hermes 1/3.
- ML (Random Forest · XGBoost · LSTM · Meta-Learning · Smart XGB+RF · Smart Meta+LSTM · COMBO Super): **Hermes không có** — Hermes chỉ 5 AI + baseline tần suất (`hermes-truyen-thong`). Muốn so ML phải dựng sandbox ML riêng (chưa làm).

**Vì sao cùng model tên mà ra số khác 0/3 miền? 5 khả năng (chưa cái nào kiểm được nếu chưa đọc prompt webapp):**
1. **Prompt khác** — Hermes dùng prompt riêng PB-22.2 (tần suất 30 ngày: 2 số cuối ĐB, 2 số cuối mọi giải, 3 số cuối; 8 kỳ gần nhất). Webapp prompt của họ — chưa có.
2. **Dữ liệu đưa vào khác** — Hermes phiếu MN 10:09 lập khi **thiếu kết quả 16/12** (nạp 10:11); webapp hiện cột «DĐ Sau KQ» = chạy theo nguồn sau khi có KQ.
3. **Bản model** — Gemini 2.5 vs 3 Flash (khác); Claude/GPT-OSS cùng tên nhưng có thể khác tham số.
4. **Tham số** — Hermes temperature 0; webapp không rõ.
5. **Thời điểm / số lần gọi** — webapp có «ĐB ban đầu» và «DĐ Sau KQ»; Hermes gọi 1 lần/ngày.
→ **Cần Claude Code đọc prompt + data webapp** (đúng vai trò) rồi Hermes **test trong sandbox** (T11, đăng ký trước) — không sửa live.

**Trả lời «lợi thế sao không học»:** đây là lợi thế thật — cùng model, hai prompt/data → **ca đối chứng tự nhiên**. Nhưng muốn «học» phải có: (a) prompt/inputs webapp (Claude cung cấp), (b) chạy lại cùng model cùng snapshot trong sandbox, (c) đăng ký trước — nếu không sẽ thành chọn theo may. **Đã đưa vào kế hoạch: bảng đối chiếu từng model hằng ngày** (mục 3).

## 2. BẢN ĐỒ ĐO GỐC–NGỌN «MỌI THỨ RA SỐ» (kế hoạch đo trong 14 ngày + sandbox)

| tầng | đo gì hằng ngày | hiện có? | kế hoạch |
|---|---|---|---|
| **1. Dữ liệu** | đủ đài/giải? độ trễ? ngày thiếu? «dữ liệu mới nhất lúc sinh phiếu»; lịch sử 16k kết quả | có `hermes_results`; ngày 17/12 MN nạp muộn 2 phút | **T8** (thiếu đài, thiếu giải, muộn, trùng, sửa) |
| **2. Prompt** | phiên bản prompt, raw response, token, lỗi, thời gian | có `prompt_version` trong `hermes_predictions` | **T11** A/B prompt cùng model cùng snapshot |
| **3. Model (sức mạnh)** | từng model: trúng/tổng, `strength` có hiệu chuẩn không (strength cao → trúng nhiều?), so 5 AI + baseline | có cột `strength` từng phiếu; 60 ngày 180 ô (gpt-oss 41,1%, kimi 41,7%…) | báo cáo per-model mỗi ngày; hiệu chuẩn strength; **T11** thử model khác |
| **4. Cơ chế tổng hợp (total)** | 12 luồng × 3 miền × 5 sản phẩm; đồng thuận 3/5·4/5·5/5 | `hermes_eval` 36 dòng/ngày (17/12) | **T9** ngưỡng đồng thuận (896 ô) |
| **5. Phương pháp / quy tắc / quy luật soi cầu** | webapp: `pattern_rules`, `cau_registry`…; Hermes: **chưa có module quy luật** (chỉ tần suất + AI) | — | sandbox thử phương pháp truyền thống (đầu–đuôi, cầu, chu kỳ…) đăng ký trước — **chưa làm** |
| **6. Retrain** | webapp có retrain ML (`retrain_guard`…); Hermes **không có ML** → không có retrain | — | nếu muốn so ML: dựng sandbox ML riêng (T11), chưa làm |
| **7. Ngọn — TOTAL & 5 sản phẩm** | BT · Lô2 · Xiên2 · Xiên3 · 3 càng — cờ riêng; P/L Song thủ 2 số; oracle gap nền đúng (k khác nhau) | có | E0 hằng ngày |
| **8. Chi phí / lỗi / coverage** | số lượt gọi, token, lỗi, độ trễ, đủ 5 sản phẩm | có log | E0 hằng ngày |

## 3. Bảng «đối chiếu từng model» — thêm vào đo hằng ngày

Mỗi ngày, với model trùng tên (gpt-oss-120b, claude-opus-4-6, gemini 2.5 vs 3):
- số Hermes · số webapp (từ ảnh owner/Claude) · trúng? · trùng/khác
- **ô «một bên đúng — một bên sai»** → ghi lại, cuối tuần tra prompt/data để tìm nguyên nhân
- đếm: Hermes đúng ≠ webapp đúng (lợi thế tiềm năng), webapp đúng ≠ Hermes đúng (chỗ cần học).

## 4. Chưa làm (chờ)

- Chưa có prompt/data webapp → **nhờ Claude Code** (đúng vai trò) báo: prompt đưa gì, cửa sổ dữ liệu, temperature, bản model, ý nghĩa «DĐ Sau KQ».
- Chưa dựng sandbox ML (RF/XGB/LSTM) — Hermes hiện không có ML.
