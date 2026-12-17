# H0124-HERMES — SANDBOX 3 CÀNG: CƠ SỞ HIỆN TẠI + KIỂM CHỨNG «GHÉP BẠCH THỦ» · KHÔNG SỬA GÌ

**Ngày:** 17/12/2026 · **Người viết:** Hermes · **Hạ tầng:** Hermes · **Mã:** H0124-HERMES

---

# SANDBOX — 3 CÀNG: CƠ SỞ HIỆN TẠI VÀ KIỂM CHỨNG «GHÉP BẠCH THỦ» (17/12/2026)

> **Owner (17/12 16:2x):** «Em xem dùm anh 3 càng thử nhé sao nó lạ lạ, nếu bạch thủ là số tiềm năng nhất
> thì 3 càng phải là số ghép của bạch thủ chứ … em dựa vào điều gì chỗ nào để làm 3 càng vậy có hợp
> lý không? Đừng sửa đổi gì cả phải thực nghiệm trong sandbox kiểm chứng xem nào.»
> **Phạm vi:** CHỈ ĐỌC. Không sửa mã/prompt/output/DB. Không gửi Telegram.
> **Cấp bằng chứng:** phân tích mô tả quá khứ (in-sample) — **đã xem kết quả trước khi viết**
> ⇒ KHÔNG phải thí nghiệm đăng ký trước; không dùng để kết luận hay đổi luật (SANDBOX_PROTOCOL §2).

## 1. Hermes đang làm 3 càng dựa vào đâu? (CODE_DID + DOC_SAID)

| nguồn | nội dung |
|---|---|
| `hermes_shadow_matrix.py` `_system_T` (H0060) | prompt buộc «`ba_cang` (đúng 3 chữ số 000–999)… **KHÔNG bắt buộc 2 chữ số cuối trùng bạch thủ** và **KHÔNG tự ghép đầu số vào bạch thủ**. Chọn theo bằng chứng phiếu» |
| `HERMES_PLATFORM/hermes_platform_models.py` `prompt_ai` (~dòng 206–210) | nền tảng mới có thêm «Tần suất 3 số cuối» 30 ngày (top 6) nhưng quy ước chỉ là «ba_cang 3 chữ số» — vẫn không nối BT |
| `docs/hermes/H0060_...md` (lý do chọn) | dẫn `docs/THREE_CANG_STATUS.md §4` («3 càng phải có prompt/sinh riêng… nền 1/1000; AI có thể bịa số») + audit Claude Code 04 (webapp sinh prefix tần suất ≠ chấm 3 số cuối) ⇒ chọn **3 chữ số độc lập** cho khỏi lặp lỗi «sinh ≠ chấm» |
| **webapp** `web/backend/main.py:10803` `_generate_lo3_frequency` | **ngược lại: GHÉP** — đuôi = bạch thủ, hàng trăm = chữ số hay đứng ngay trước BT trong 180 ngày (substring, tie-break đuôi giải) |
| `docs/AS_IS_OUTPUT_ALGORITHMS_20260824.md` §0 | webapp: **532/532** dòng `lo3` có 2 chữ số cuối = đúng `bach_thu` |
| `CHANGELOG.md` dòng 5537 (owner 03/09 09:00) | «3 càng anh đang xây dựng với **số đuôi bạch thủ**» |
| `docs/CURRENT_TRUTH_SSOT.md` V11289 | chấm 3 càng = «3 số cuối bất kỳ giải nào, mọi đài» (owner 26/06 00:45); 05/11–05/12: 7/93 |

**Kết luận phần 1:** «lạ lạ» của anh **có cơ sở** — từ H0060 Hermes cố tình KHÔNG ghép bạch thủ, trong khi
webapp (532/532) và ý anh (03/09) đều ghép. **Điểm yếu lớn nhất của cách hiện tại:** phiếu đầu vào toàn số
**2 chữ số** (T1-OSS), không có bằng chứng 3 chữ số nào đỡ → 3 càng là AI tự nghĩ ra (nền tảng mới chỉ thêm
bảng tần suất 3 số cuối 30 ngày).

## 2. Kiểm chứng sandbox — 60 ngày (cohort GĐ1, T1-OSS, 2026-09-26 → 2026-12-14, 180 ô)

- Script: `sandbox_3cang_ghep_bt.py` · kết quả: `bao_cao/sandbox_3cang_ghep_bt_20261217.json`
- Chấm: «3 chữ số cuối của bất kỳ giải nào (≥3 chữ số), mọi đài» — đúng `_tails3` Hermes đang dùng.
- Nền ngẫu nhiên (1 số 3 chữ số bất kỳ): **3,85 %** = 6,9 hit/180 (tính từng ô: 1−∏(1−|S_đài|/1000)).

| # | Cách chọn 3 càng | Hit/180 | % | z so nền | p (một phía) |
|---|---|---:|---:|---:|---:|
| **A** | **Hiện tại** — AI tổng hợp tự chọn 000–999 (T1-OSS) | **12** | 6,67 % | +1,96 | 0,039 |
| B | Ghép kiểu webapp: hàng trăm = tần suất substring 180 ngày + đuôi BT | 7 | 3,89 % | +0,02 | 0,57 |
| C | Ghép: hàng trăm = tần suất **đuôi giải** 180 ngày + đuôi BT | 8 | 4,44 % | +0,41 | 0,41 |
| D | Ghép cứng «0» + BT | 10 | 5,56 % | +1,19 | 0,16 |
| E | Ghép cứng BT + «0» | 10 | 5,56 % | +1,19 | 0,16 |
| F | Ghép BT + chữ số đầu của BT (vd 66 → 666) | **15** | 8,33 % | +3,12 | 0,0017 |
| G | Nền ngẫu nhiên (kỳ vọng) | 6,9 | 3,85 % | — | — |

- Theo miền (A / F): MN 3/60 · 3/60 — MT 4/60 · **9/60** — MB 5/60 · 3/60.
- Ba_cang hiện tại **có đuôi = BT ở 61/180 (33,9 %)** (AI thực tế vẫn ghép 1/3 lần): hit 5/61 nhóm này · 7/119 nhóm không trùng đuôi → không khác nhau.
- Riêng «đề 3 càng» (chỉ 3 số cuối giải ĐB): **1 hit/180** (cả A); các kiểu ghép < 2 hit.

## 3. Kết luận

1. **«Ghép bạch thủ» hợp lý hơn về logic** so với AI tự chọn 000–999: chỉ 2 chữ số cuối BT mới có bằng chứng từ phiếu; hàng trăm là phần không có thông tin → chọn theo tần suất như webapp.
2. **Nhưng 60 ngày chưa chứng minh được cách nào hơn:** 7–15 hit so với nền 6,9. Chỉ F vượt ngưỡng thô
   (p 0,0017) nhưng F là 1 trong 6 phương án xem sau, in-sample → **KHÔNG được kết luận** (RM-04; chọn sau = cherry-pick). A (12) cũng chỉ p 0,039 — không có gì chắc.
3. **Không sửa gì** (đúng lời anh): mã, prompt, output giữ nguyên; 3 càng vẫn chỉ «tham khảo», không tính tiền.

## 4. Đề xuất bước sau (chờ anh duyệt)

- (a) **Giữ nguyên** như hiện tại — đơn giản, 3 càng chỉ tham khảo.
- (b) **Đăng ký trước** một thí nghiệm forward: luật «3 càng = ghép bạch thủ» (hàng trăm theo tần suất
  kiểu webapp, hoặc F), chấm 60 ngày tới, ngưỡng đọc công bố trước — rồi mới bàn đổi.
- Em khuyên: **(a) trước mắt**; nếu anh muốn 3 càng «có lý» thì chọn (b) — em lo phần đăng ký + script đo.
