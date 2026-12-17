# H0135-HERMES — GHI NHẬN ẢNH WEBBAPP 17/12: NHIỀU MODEL CON TRÚNG MÀ TOTAL TRƯỢT · ĐẶT VẤN ĐỀ CLAUDE SOI · THEO DÕI ORACLE GAP

**Ngày:** 17/12/2026 18:15 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0135-HERMES

---

# GHI NHẬN — DANH SÁCH DỰ ĐOÁN TỪNG MODEL WEBBAPP 17/12 (ảnh owner 18:11) · «TOTAL KHÔNG BỐC ĐƯỢC SỐ TRÚNG»

> **Owner (17/12 ~18:11):** «nhìn list dự đoán của webapp thì cũng tiếc thật sự khi total lại có không bốc được
> số trúng ah em… vấn đề này em cũng cần theo dõi cho bản thân và đặt vấn đề để claude tự soi webapp theo
> đúng vai trò của nó nhé em. tiếp tục ghi nhận những thông tin này để tổng hợp lại toàn bộ nhé em».
> Nguồn: 2 ảnh chụp màn hình `xs.io.vn/app` — «Lịch Sử Dự Đoán» MN & MT, 17/12/2026 (lưu trong
> `/root/.hermes/cache/documents/native-inputs/.../dashboard_20261217_1811*.png`). OWNER_SAID + ảnh.

## 1. MN 17/12 — 10 model (webapp, từ ảnh)

| model | ĐB ban đầu | ĐB sau KO | strength | kết quả | phán quyết | hit |
|---|---|---|---|---|---|---|
| COMBO Super | – | **30** ✅ (phụ 54) | 3,0 | PARTIAL/PHỤ | Bỏ Qua | 30 = 1 nháy |
| GPT-OSS 120B | – | 97 ❌ (phụ 30 ✅) | 10,0 | PARTIAL/PHỤ | Chốt Hạ | 30 = 1 nháy |
| Gemini 2.5 Flash | – | **30** ✅ (phụ 54) | 8,7 | PARTIAL/PHỤ | Chốt Hạ | 30 = 1 nháy |
| Claude Opus 4.6 | – | **06** ✅ | 3,5 | WIN | Bỏ Qua | 06 = 1 nháy |
| Random Forest | **66** (phụ 70 ✅) | 66 ❌ (= trước) | 5,3 | PARTIAL/PHỤ | Chốt Hạ | 70 = 1 nháy |
| XGBoost | **66** (phụ 43) | 66 ❌ (= trước) | 6,1 | LOSE | Chốt Hạ | – |
| LSTM | **02** (phụ 87 ✅) | **02** ✅ (= trước) | 5,2 | WIN | Chốt Hạ | 02 = 2 nháy · 87 = 1 nháy |
| Meta-Learning | **66** (phụ 38 ✅) | 66 ❌ (= trước) | 6,2 | PARTIAL/PHỤ | Chốt Hạ | 38 = 2 nháy |
| Smart XGB+RF | – | 66 ❌ (phụ 70 ✅) | 7,0 | PARTIAL/PHỤ | Chốt Hạ | 70 = 1 nháy |
| Smart Meta+LSTM | – | **02** ✅ (phụ 66) | 5,2 | PARTIAL/PHỤ | Bỏ Qua | 02 = 2 nháy |

- **5/10 dòng có BT trúng**: 30 (COMBO Super, Gemini) · 06 (Claude) · 02 (LSTM, Smart Meta+LSTM).
- Phụ trúng: 70 (RF, Smart XGB+RF) · 87 (LSTM) · 38 (Meta-Learning).
- Nhóm ML giữ số ban đầu: 66, 66, 02, 66 → chỉ **1/4** trúng (02, LSTM).

## 2. MT 17/12 — 10 model (webapp, từ ảnh)

| model | ĐB ban đầu | ĐB sau KO | strength | kết quả | phán quyết | hit |
|---|---|---|---|---|---|---|
| COMBO Super | – | 09 ❌ (phụ 44 ✅) | 4,7 | PARTIAL/PHỤ | Bỏ Qua | 44 = 1 nháy |
| GPT-OSS 120B | – | **44** ✅ (phụ 84 ✅) | 3,9 | WIN | Bỏ Qua | 44 = 1 nháy · 84 = 1 nháy |
| Gemini 2.5 Flash | – | **44** ✅ (phụ 45) | 8,5 | PARTIAL/PHỤ | Chốt Hạ | 44 = 1 nháy |
| Claude Opus 4.6 | – | **44** ✅ (phụ 12 ✅) | 5,7 | WIN | Chốt Hạ | 44 = 1 nháy · 12 = 2 nháy |
| Random Forest | 09 (phụ 25) | (trống) | 5,9 | LOSE | Chốt Hạ | – |
| XGBoost | 51 (phụ 09) | (trống) | 7,3 | LOSE | Chốt Hạ | – |
| LSTM | 11 (phụ 89) | (trống) | 5,2 | LOSE | Chốt Hạ | – |
| Meta-Learning | 51 (phụ 09) | (trống) | 7,4 | LOSE | Chốt Hạ | – |
| Smart XGB+RF | 09 (phụ 51) | (trống) | 4,6 | LOSE | Chốt Hạ | – |
| Smart Meta+LSTM | 09 (phụ 51) | (trống) | 5,6 | LOSE | Chốt Hạ | – |

- **3/10 dòng có BT trúng 44** (GPT-OSS, Gemini, Claude) — cả 3 là model API «đoán lại sau KQ MN» (ĐB sau KO).
- 6 model ML/không-API giữ số cũ (09, 51, 11, 51, 09, 09) → **0/6 trúng** (đúng thiết kế V10766: không đoán lại sau KQ MN — ghi chú trên trang).
- Trong khi đó **total của webapp trượt** (MN bundle 66 trượt; MT trượt — OWNER_SAID).

## 3. Phía Hermes — «total bỏ sót» có xảy ra không?

- **17/12:** MN 5 AI đều 57 → trúng (không gap); MT 5 AI: 87·87·87·49·87 → không model nào trúng (không gap).
  MB: 04·04·04·04·04 → chưa có kết quả.
- **60 ngày 5 AI (180 ô, sandbox `run_60ngay_2026-12-16`):** final BT trúng **73/180 = 40,6 %**;
  **có ít nhất 1 AI trúng = 116/180 = 64,4 %** → **gap 43 ô = 23,9 %** (MN 16 · MT 16 · MB 11) final trượt dù có model con trúng.
- Phân bố số model trúng BT mỗi ô: 0 → 64 ô · 1 → 24 · 2 → 22 · 3 → 18 · 4 → 31 · 5 → 21.

## 4. Câu hỏi cho Claude Code (đúng vai trò: chỉ soi webapp, chỉ đọc — không sửa)

1. Vì sao **TOTAL** webapp không bốc được số trúng khi nhiều model con trúng (MN 17/12: 5/10 dòng trúng BT; MT: 3/10 dòng trúng 44)?
   — soi `weighted_voting_wr`: trọng số, tie-break, có bỏ qua số đa số không, có cổng nào gạt số trúng?
2. Cơ chế «ĐB sau KO» (đoán lại sau KQ miền trước): vì sao 3/4 model API MT đổi sang 44 trúng mà total vẫn trượt?
3. Đo lịch sử: **oracle gap** của webapp bao nhiêu % (số ngày nhiều model con trúng mà total trượt)?
4. Có nên/không nên đưa cơ chế bốc «trúng model con» vào total? — chỉ đề xuất, không sửa.

## 5. Hermes tự theo dõi từ nay (đã ghi vào kế hoạch E0)

- Mỗi ngày sau chấm: thêm cột **oracle gap** — số model con trúng BT / final trúng / gap, cho 5 AI + 12 luồng.
- Đã có số nền: 60 ngày 40,6 % final vs 64,4 % 「có model trúng」 → gap 23,9 %.
