# H0136-HERMES — TỔNG KẾT NGÀY 1 (LIVE 17/12) · ẢNH WEBBAPP MB · GPT-OSS LÀ MODEL GÌ · KIỂM «GPT-OSS ỔN»

**Ngày:** 17/12/2026 18:40 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0136-HERMES
**Căn cứ:** owner 17/12 ~18:37: «xong chu kỳ live hôm nay rồi, miền bắc cũng tanh bành… xem luôn webapp nha em, tín hiệu GPT-OSS có vẻ ổn đó… riêng model GPT-OSS là model dạng gì có model nào tương tự không? … theo đúng vai trò đặt vấn đề và kiểm tra tất cả mọi thứ… ghi nhận tổng hợp lên báo cáo».

---

## BỔ SUNG 18:40 — MB 17/12 (ảnh thứ 3 của owner) + TỔNG KẾT NGÀY 1

**MB 17/12 — 10 model (webapp, từ ảnh `dashboard_20261217_183415...png`):**

| model | ĐB ban đầu | ĐB sau KO | strength | kết quả | phán quyết | hit |
|---|---|---|---|---|---|---|
| COMBO Super | – | 44 ❌ (phụ 47) | 3,4 | LOSE | Bỏ Qua | – |
| GPT-OSS 120B | – | **06** ✅ (phụ 44) | 6,0 | PARTIAL/PHỤ | Chốt Hạ | 06 = 1 nháy |
| Gemini 2.5 Flash | – | 47 ❌ | 6,0 | LOSE | Chốt Hạ | – |
| Claude Opus 4.6 | – | 44 ❌ | 6,0 | LOSE | Bỏ Qua | – |
| Random Forest | 61 (phụ 81) | 81 ❌ (phụ 61) | 5,3 | LOSE | Chốt Hạ | – |
| XGBoost | 61 (phụ 28) | 61 ❌ (phụ 81) | 6,0 | LOSE | Chốt Hạ | – |
| LSTM | 57 (phụ 06) | 27 ❌ (phụ 37 ✅) | 5,3 | PARTIAL/PHỤ | Chốt Hạ | 37 = 1 nháy |
| Meta-Learning | 61 (phụ 81) | 61 ❌ (phụ 45) | 6,0 | LOSE | Chốt Hạ | – |
| Smart XGB+RF | 61 (phụ 81) | 61 ❌ | 6,0 | LOSE | Bỏ Qua | – |
| Smart Meta+LSTM | 57 (phụ 61) | 27 ❌ (phụ 81) | 2,9 | LOSE | Bỏ Qua | – |

- MB: chỉ **GPT-OSS 06** trúng BT (1 nháy) + LSTM phụ 37; còn lại trượt.
- MB hôm nay: ĐB Hà Nội `92737` → đuôi 2 số: 00,01,03,06,08,15,16,29,33,37,40,48,54,62,64,67,69,71,72,84,87,89,92,94,97 (25 số).

**TỔNG KẾT NGÀY 1 — HERMES FINAL (MAJ3_BASE):**
| miền | dự đoán | kết quả | P/L Song thủ |
|---|---|---|---:|
| MN | 57-12 | BT 57 ✅ 3 nháy · Lô2 ✅ · X2 ✅ · X3 ❌ · 3c ❌ | **+18,35M** |
| MT | 87-76 | ❌ cả 2 → 5 sản phẩm ❌ | **−6,00M** |
| MB | 04-19 | ❌ cả 2 (04,19 không về; 92 có về nhưng chỉ là X2 04-92 → ❌) | **−2,80M** |
| **Tổng** | | cược 14,8M → thắng 24,35M | **+9,55M (ROI +64,5 %)** |

- Webapp: total trượt cả 3 miền (theo owner); model con trúng: MN 5/10 · MT 3/10 · MB 1/10 (GPT-OSS).
- Chưa chấm 12 luồng (19:42 tự chạy).

## BỔ SUNG 18:40 — GPT-OSS LÀ MODEL GÌ · CÓ MODEL NÀO TƯƠNG TỰ · «CÓ ỔN KHÔNG»

**GPT-OSS-120B (OpenAI, 5/8/2025, giấy phép Apache 2.0):** transformer **Mixture-of-Experts** (MoE) — 117 tỷ tham số tổng, **5,1 tỷ tham số hoạt động mỗi token** (36 lớp, 128 expert, chọn top-4), ngữ cảnh 128k, lượng tử hoá MXFP4 → chạy trên 1 GPU 80GB. Bản nhỏ: **gpt-oss-20b** (21B tổng / 3,6B hoạt động, 32 expert). Nguồn: arXiv 2508.10925 (model card), openai.com/index/introducing-gpt-oss.

**Model tương tự (cùng họ mở, MoE ít tham số hoạt động):**
- **gpt-oss-20b** (OpenAI — bản nhỏ cùng họ)
- **Llama 4 Maverick / Scout** (Meta, MoE, 17B hoạt động — Maverick 400B tổng, Scout 109B)
- **Qwen3-235B-A22B** & **Qwen3-30B-A3B** (Alibaba, MoE ~22B/3,3B hoạt động)
- **DeepSeek-R1-0528** (671B / 37B hoạt động) · **Kimi K2** (1T / 32B hoạt động) · **GLM-4.7/4.5** (Zhipu, ~355B / 32B) · **Mistral Large 3 / Mixtral** (MoE) — đều là MoE mở cùng thời, cùng hạng "bậc trung".
- Điểm chung: **mở trọng số · MoE · suy luận (reasoning) theo chuỗi (chain-of-thought) · lời khuyên "để ghim mức cao" (reasoning effort)**.

**Kiểm «GPT-OSS có vẻ ổn» bằng số (kho bản sao `predictions`, `date<=2026-12-15`, chấm đuôi 2 số mọi giải mọi đài):**
| model | n | trúng BT | % |
|---|---:|---:|---:|
| lstm | 923 | 195 | **21,1** |
| claude-opus-4-6 | 501 | 105 | **21,0** |
| smart-ml | 923 | 192 | 20,8 |
| smart-ensemble | 925 | 190 | 20,5 |
| combo-no-token | 929 | 190 | 20,5 |
| **gpt-oss-120b** | **700** | **139** | **19,9** |
| combo-super | 938 | 179 | 19,1 |
| gemini-2.5-flash | 888 | 156 | 17,6 |
| xgboost | 921 | 157 | 17,0 |
| **TRUNG BÌNH TẤT CẢ** | 17.926 | 3.315 | **18,5** |

- GPT-OSS **19,9 %** — trên trung bình 18,5 % một chút, nhưng **dưới LSTM/Claude/smart-ml**; chênh ~1,4 pp với trung bình, n≈700 → **trong nhiễu** (z≈0,95) → chưa thể nói GPT-OSS tốt hơn.
- 3 khung gần: 09→15/12: 19,0 % (306) · 10→15/12: 18,3 % (218) · 11→15/12: 18,1 % (127) — đều dưới trung bình cùng kỳ (~19–20 %).
- **Hôm nay 17/12:** webapp GPT-OSS: MN 97 ✗ · MT 44 ✓ · MB 06 ✓ → **2/3 trúng** (n=3 — không kết luận).
- **Hermes 60 ngày (180 ô, 5 AI):** gpt-oss-120b **74/180 = 41,1 %** (kimi 41,7 · claude 37,8 · gemini 37,2 · gpt-5-mini 37,2) — nhóm trên nhưng trong nhiễu (n=180).

⇒ «GPT-OSS có vẻ ổn» **chưa có cơ sở thống kê**; theo dõi tiếp (thêm cột theo model hằng ngày).


---

## CÂU HỎI THÊM CHO CLAUDE CODE (đúng vai trò: chỉ soi webapp, chỉ đọc)

- GPT-OSS trong webapp: dùng model/slug nào (gpt-oss-120b? reasoning effort?), có khác bản Hermes dùng không; vì sao webapp GPT-OSS có vẻ trúng nhiều hôm nay (2/3) — có phải do prompt/cách chọn số riêng?
- Webapp có cơ chế «GPT-OSS làm tổng hợp» hay chỉ là 1 phiếu ngang hàng?
