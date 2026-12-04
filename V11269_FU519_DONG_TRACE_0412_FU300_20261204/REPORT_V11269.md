# V11269 — FU-519 ĐÓNG: prompt AI chính thức thuần ngữ cảnh chạy thật cả ba miền 04/12 · FU-300: điều kiện đóng ĐẠT, còn 3 nhánh dự phòng (RM-07)

> Phiên: 04/12/2026 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): FU-519 **RUNTIME_PROVEN** (trace lượt thật + dòng dự đoán đã lưu, DB máy chủ,
> chỉ đọc) · FU-300 phía prompt **RUNTIME_PROVEN** gián tiếp (payload không lưu nguyên văn ⇒ mã đang chạy + chặn độ dài) · phía số
> **RUNTIME_PROVEN** (DB + journal dịch vụ, có đối chứng độ nhạy) · 3 nhánh dự phòng: **READY_NOT_DEPLOYED** (chạy khô ĐẠT, cài tối nay).
> Không đổi mã production trong bản này, không ghi DB.

## 1. Tóm tắt

FU-519 ĐÓNG — trace lượt AI chính thức 04/12: MN 3 lượt 05:15 · MT 3 lượt 16:38 / 16:39 · MB 3 lượt 17:30 / 17:31, mọi lượt prompt thuần (CONTEXT_ONLY_V2 · PB-22.0 · nhiễm 0); FU-300 điều kiện đóng ĐẠT (MB không có khối luật đào · phía số không cộng điểm luật), còn 3 nhánh dự phòng 'shadow' — cài tối nay.

- **FU-519 — CLOSED_PASS.** MN 3 lượt 05:15 · MT 3 lượt 16:38 / 16:39 · MB 3 lượt 17:30 / 17:31: mọi lượt AI chính thức chạy prompt thuần — `CONTEXT_ONLY_V2` · `PB-22.0` · nhiễm 0 · lane all; mỗi lượt lưu
  được dòng dự đoán chính thức có số. Payload thật MN 14.869 · MT 15.181 · MB 15.360 ký tự mỗi lượt (đối
  chiếu — dump 02/12 có .env, tổng 9 lượt: bản trước đợt tối 03/12 402.438 · bản cũ sau đợt tối 203.361 ký tự;
  `docs/phien_20261203/fu519/ket_luan_dump_vps_out.txt`).
- **FU-300 — điều kiện đóng ĐẠT, giữ mở.** Lượt AI MB không có khối «MB RULE STACK» (gói ngữ cảnh 692 ký tự — nhỏ hơn riêng phần giáo điều
  1.095 ký tự luôn đi cùng khối); phía số: bộ máy luật **không chạy lần nào** trong dịch vụ sau 14b (0 dòng journal, trước
  đó 254 dòng trong 3 ngày). Soi cùng họ (RM-07): 3 nhánh dự phòng còn 'shadow' — vô hại về số, chưa từng kích hoạt; sửa 'off' cài
  khung 18:46–19:55 tối nay rồi đóng.

## 2. Owner yêu cầu gì (nguyên văn)

Không có lời owner mới trong phiên về việc này — đây là lượt kiểm đã hẹn khi cài (V11266: FU-519 «ĐÓNG khi trace production lượt AI chính thức
đầu tiên của CẢ BA miền 04/12 … đạt» · FU-300 «ĐÓNG khi trace lượt AI MB chính thức đầu tiên 04/12 không có khối MB RULE STACK»). Lời owner gốc:
03/12/2026 14:52:41 — *«Bước 2 thuần ngữ cảnh: anh nhắn «ok bước 2» nếu theo đúng bảng trên, hoặc ghi dòng nào cần sửa, hoặc «để sau».
==>ok em làm đi em»* (QD-094) · câu 14b (QD-091, 02/12 23:38:43). Ghi ở `docs/SO_TUONG_TAC_OWNER.md`.

## 3. Đào bới / phát hiện

1. **Trace production 04/12** (`docs/phien_20261204/fu519_fu300/kiem_dong_0412.py` — lượt «sang» 05:50 · lượt «chieu»
   17:50): MN 3 lượt 05:15 · MT 3 lượt 16:38 / 16:39 · MB 3 lượt 17:30 / 17:31; mọi lượt `CONTEXT_ONLY_V2` · `PB-22.0` · nhiễm 0 · lane all. Gói ngữ cảnh MN 585 · MT
   585 · MB 692 ký tự. Dòng dự đoán chính thức (run_source MN `auto_daily` · MT `ai_chain` · MB `ai_chain` · late 0): MN #37770 claude-opus-4-6 ["54"] · #37771 gemini-2.5-flash ["54", "71"] · #37772 gpt-oss-120b ["54"] · MT #37791 claude-opus-4-6 ["07"] · #37792 gemini-2.5-flash ["43", "34"] · #37793 gpt-oss-120b ["64"] · MB #37812 claude-opus-4-6 ["57"] · #37813 gemini-2.5-flash ["53"] · #37814 gpt-oss-120b ["57", "27"].
2. **5 dấu ô nhiễm không phủ khối MB RULE STACK.** `runtime_prompt_contam_hits` đếm «HIỆU SUẤT THEO MODEL» · «win_rate» · «SỐ ĐÃ TRÚNG GẦN ĐÂY» ·
   «ưu tiên patterns từ models» · «THAM KHẢO hiệu suất gần đây» (`gpt_analyzer.py` ~6067) — không có dấu nào của khối luật MB; payload không lưu
   nguyên văn ở đâu (chỉ mã băm + độ dài). ⇒ phép đọc sáng viết tối qua (`kiem_trace_sang_0412.py`) chỉ đủ cho FU-519; FU-300 cần phép riêng.
3. **Chứng minh khối MB vắng mặt bằng mã + độ dài:** khối chỉ sinh ở mục 7.9 trong `build_context_pack` (một chỗ gọi `_build_mb_layered_section`,
   một chỗ `sections.append(MB_EXPERT_DOCTRINE)`, sau cổng `and not _GO_MB_RULE_STACK_14B`); nhánh thuần `return _goi_ngu_canh_thuan(...)` trả về
   trước mục 7.9; `context_pack_chars` = độ dài đúng gói đã nối vào prompt. Hằng `MB_EXPERT_DOCTRINE` dài 1.095 ký tự; cả khối đo ngày
   02/12 (dump có .env, bản cũ trừ bản bỏ khối) dài claude-opus-4-6 2.373, gemini-2.5-flash 2.373, gpt-oss-120b 2.373. Gói MB thật 692 ký tự
   ⇒ khối không thể nằm trong gói. Phụ trợ: payload MB − dump thuần 03/12 = +15; dao động ngày-qua-ngày đo được
   ≤ 230.
4. **Phía số — bộ máy luật không chạy lần nào trong dịch vụ sau 14b.** Journal dịch vụ (01/12 → nay, múi +0700): dòng của bộ
   máy luật / khối cộng điểm luật TRƯỚC 18:46:37 03/12 = 254 · SAU = 0. Dấu «[RULE_ENGINE_V2]» (rule_engine in mỗi
   lần chạy tới bước chấm luật — không in khi chế độ 'off', khi bucket không có luật bật, hoặc lỗi DB) theo ngày-giờ VN: 01/12 05h 30 · 16h 19 · 17h 20 | 02/12 00h 1 · 05h 27 · 08h 2 · 16h 14 · 17h 15 | 03/12 05h 23 · 16h 15 · 17h 15; ngày 04/12:
   0. Dòng combo-super: trước 14b
   5/9 dòng có mục `MINED-` (5 mục); 04/12 (MN #37773 05:15 · MT #37794 16:39 · MB #37815 17:31) 0 mục `MINED-` · 0 yếu tố
   `manual_rules`, lý giải đủ. Đối chứng «PHASE 3: Weighted Scoring» ngày 04/12: 3 dòng.
5. **Cùng họ còn sót (RM-07):** 14b đổi 3 nhánh dự phòng «không import được cờ» trong scheduler ('soft' → 'off') nhưng không đụng 3 nhánh
   cùng loại còn 'shadow' — `combo_super.py` ~2117 · ~2142 · `cross_region.py` ~83 (bản chạy khô đợt tối và phép máy QD-091 K2 chỉ nêu
   scheduler). Vô hại về số: shadow cộng 0 điểm và `candidate_tails` chỉ giữ số có điểm > 0; CHỐT GẤP shadow 0,0 có chặn `> 0`. Đầu dò trên
   mã máy chủ (chặn `import main`, DB chỉ đọc — `docs/phien_20261204/du_phong_off/dau_do_may_chu.py`): bộ máy luật VẪN chạy — 5 luật kích hoạt · 2 đuôi hội tụ · 0 ứng viên ⇒
   nhánh này còn ĐỌC bảng luật dù không đổi số. Chưa từng kích hoạt trong dịch vụ (journal mục 4).
6. Soát phụ, kết quả âm: trường `prediction_numbers` của trace rỗng ở MỌI lượt AI chính thức từ 30/11 — ngày|regime|có số/rỗng: 30/11 LEGACY_PROMPT rong 14 · 01/12 LEGACY_PROMPT rong 13 · 02/12 LEGACY_PROMPT rong 10 · 03/12 LEGACY_PROMPT rong 9 · 04/12 CONTEXT_ONLY_V2 rong 9 ⇒
   không do FU-519 (rỗng cả 4 ngày prompt cũ); số dự đoán nằm ở bảng `predictions`.

## 4. Hướng xử lý và vì sao chọn

- FU-519 đóng theo đúng điều kiện ghi khi cài, cộng một phép chặt hơn (đầu ra lưu được) — prompt mới không được làm hỏng đầu ra.
- FU-300: đủ điều kiện đóng nhưng **giữ mở** — 14b là «gỡ dây chuyền luật đào khỏi đường ra số»; còn nhánh dự phòng đọc bảng luật thì việc
  chưa trọn (§60 cấm bỏ nửa chừng). Sửa nằm trong phạm vi QD-091 đã duyệt (cùng loại 3 nhánh scheduler đã đổi) ⇒ không hỏi lại owner; cài
  khung tối nay (việc đã quyết thì cài ở khung gần nhất, không để treo). Không đổi số ⇒ không cần đo trước/sau.
- Không tự gộp vào FU-520 (C1 — khoá PHASE 3c luật tay): đó là câu owner chưa trả lời; nếu owner duyệt trước 18:46 thì đi chung một lần khởi động lại.

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| FU-519 | `DEPLOYED_PENDING_LIVE_VERIFY` (chờ trace 04/12) | `CLOSED_PASS` | V11269 · 04/12 | `kiem_dong_0412.py` (chỉ đọc) |
| FU-300 | `DEPLOYED_PENDING_LIVE_VERIFY` (chờ trace MB 04/12) | `READY_NOT_DEPLOYED` — điều kiện đóng đạt, còn 3 nhánh dự phòng | V11269 | `kiem_dong_0412.py` · `dau_do_may_chu.py` |
| phép đóng | `kiem_trace_sang_0412.py` (3 điều kiện trace) | + `kiem_dong_0412.py`: đầu ra lưu được · mã máy chủ · chặn độ dài khối MB · phía số (DB + journal, đối chứng độ nhạy) | V11269 | chạy 2 lượt (sáng · chiều) |
| sửa dự phòng | — | `sua_du_phong_off.py` (chạy khô ĐẠT, chưa ghi) · bộ cài `_v20261204_cai_du_phong_off.py` | V11269 (chuẩn bị) | thử chặn 11/11 · đầu dò bản cũ / mới |

## 6. Cổng kiểm

`kiem_dong_0412.py` lượt chiều ⇒ `FU519=DONG_DUOC · FU300=DONG_DUOC`. Chạy khô sửa dự phòng: phép máy QD-091 bản mới K1–K6 ĐẠT · thử chặn 11/11
(2 ca mới: đưa lại 'shadow' ở combo_super / cross_region ⇒ K2 TRƯỢT) · đầu dò bản cũ «No rules triggered» (chạy vào rule_engine) → bản mới «Rules
engine OFF». Cổng báo cáo ① ② sau khi đẩy báo cáo này.

## 7. Vướng vấp

- Phép đọc sáng viết tối qua đọc 3 điều kiện trace và được ghi là phép cho «FU-519 · FU-300» — nhưng 5 dấu ô nhiễm không gồm khối MB RULE STACK,
  nên với FU-300 nó không chứng minh được gì. Phát hiện lúc 05:26 (khi đọc danh sách 5 dấu), trước khi dùng kết quả; dựng phép đóng riêng (mã + độ dài + phía số).
- Dòng ví dụ journal có tên máy chủ (từ khoá cấm của kho công khai) — sửa phép kiểm chỉ giữ giờ + nội dung trước khi đẩy.

## 8. Gỡ về

Không áp dụng vì bản này không đổi mã production, không ghi DB — chỉ cập nhật sổ theo dõi + tài liệu. Gỡ về prompt thuần (nếu cần): công tắc
lane về `shadow` + restart.

## 9. Theo dõi tiếp

- Tối nay 18:46–19:55: `sua_du_phong_off.py --ghi` → `_v20261204_cai_du_phong_off.py --cai` (một lần khởi động lại) → đóng FU-300.
- FU-520 chờ owner, hạn 10/12: (A)/(B) dừng 4 job luật + bộ canh tự đào lại · (C) khoá PHASE 3c luật tay theo cổng 14b · (D) nhãn «Manual Rules».
- QD-044: owner xác nhận phép kiểm đổi theo giai đoạn (gói thuần ~600 ký tự) hay quay về phép cũ.
- QD-046 (V11268): owner xác nhận phép «không mất ứng viên» tính theo pool combo-super hiện tại (model đã rời pool không tính).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 03/12 14:52:41 «…==>ok em làm đi em» (QD-094) · câu 14b (QD-091, 02/12 23:38:43) — không có lời mới | `docs/SO_TUONG_TAC_OWNER.md` · `docs/OWNER_DECISION_LEDGER.json` |
| `CODE_DID` | mục 3 — trace + dòng dự đoán 04/12; mã máy chủ = kho; bộ máy luật 0 lần chạy sau 14b; 3 nhánh dự phòng 'shadow' | `docs/phien_20261204/fu519_fu300/kiem_dong_20261204_chieu_out.txt` · `…_sang_out.txt` · `docs/phien_20261204/du_phong_off/dau_do_may_chu_truoc_sua_out.txt` |
| `DOC_SAID` | FU-519 · FU-300 (V11266): điều kiện đóng · bản chạy khô đợt tối «3 chỗ dự phòng trong scheduler 'soft' → 'off'» · V11267 mục 9 «sáng 04/12 … (FU-519 · FU-300) — `kiem_trace_sang_0412.py`» | `docs/FOLLOW_UP_TRACKER.md` · `docs/phien_20261203/dot_toi/BAN_CHAY_KHO_DOT_TOI.md` · `docs/phien_20261203/bao_cao/REPORT_V11267.md` |

Lệch: có — (1) `DOC_SAID` (V11267: phép đọc sáng dùng cho FU-300) ≠ `CODE_DID` (5 dấu ô nhiễm không gồm khối MB) ⇒ dựng phép riêng, không dùng
kết quả sáng để đóng FU-300; (2) `DOC_SAID` (14b: dự phòng 'off' — chỉ nêu scheduler) ≠ `CODE_DID` (combo_super ×2 · cross_region ×1 còn
'shadow') ⇒ sửa trong phạm vi QD-091, cài tối nay.

TanPhatAI cần làm: cập nhật sổ theo dõi (Notion chỉ đọc kho) — FU-519 `CLOSED_PASS` (trace 04/12 cả ba miền đạt); FU-300 còn mở
`READY_NOT_DEPLOYED` hạn 04/12 tới khi cài 3 nhánh dự phòng 'off' tối nay; không có code đi trước tài liệu.
