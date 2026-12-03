# V11267 — FU-474: lượt kiểm hợp đồng đầu ra 20:45 ngày 03/12/2026 ⇒ ĐÓNG mục · soi trước sau: 2 câu mới cho owner (FU-520)

> Phiên: 03/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): vế (3) **RUNTIME_PROVEN** (đọc bảng ghi của lượt cron thật trên DB máy
> chủ, chỉ đọc) · vế (1) **DEPLOYED** — hết đối tượng, chứng minh bằng mã ĐANG CHẠY trên máy chủ (sha khớp kho + tiến trình khởi động sau lần sửa
> cuối); lượt combo đầu tiên sau 14b chạy sáng 04/12 · PHASE 3c **RUNTIME_PROVEN** cho «tới nay không đổi số» (DB + journal của dịch vụ).
> Không đổi mã, không ghi DB.

## 1. Tóm tắt

FU-474 ĐÓNG — 20:45 03/12: MN PASS (20:45) · MT PASS (20:45) · MB PASS (20:45) · SHADOW_INCOMPLETE không · Traceback 0. Vế (1) hết đối tượng sau 14b (luật đào không còn cộng điểm cho bộ gộp ⇒ không còn ngày
«luật kích hoạt»). Trạng thái FU-474: `CLOSED_PASS`.

Soi trước sau khi đóng vế (1) (§60.2) ra **hai câu mới cho owner**, đưa vào FU-520 — không tự sửa:
- **(C)** combo-super PHASE 3c đọc **luật tay** `pattern_rules` ở mọi lượt, **không qua cổng 14b**. Hiện vô hại: 0/160 luật đang bật · 0/99 dòng combo-super từ 01/11 có `prize_prefilter` bật · journal từ 27/11 có 0 dòng cộng / chèn (đối chứng: 21 lượt combo có in vào journal). Nhánh `+0,50`
  «hội tụ đa giải» sẽ sống lại nếu bật lại một luật dạng giải.
- **(D)** nhãn «Manual Rules: X%» (`source_weights.manual_rules`) trên trang cài đặt vẫn hiện sau 14b, dù luật đào đóng góp 0 — đổi giao diện cần
  ảnh duyệt (QD-086 C4).

Bản soát RM-20 (V11266) viết «không đường ra số nào đọc dữ liệu luật» — đúng cho dữ liệu của các job luật, nhưng không nêu nguồn luật tay ⇒
đã chèn **bổ sung phạm vi** ngay dưới câu đó và dưới bảng (kho riêng + bản evidence công khai V11266). Không phải rút lại: câu gốc không sai trong
phạm vi nó nêu, và không quyết định nào đã dựa trên phần thiếu (FU-520 vẫn chờ owner).

## 2. Owner yêu cầu gì (nguyên văn)

Không có lời owner mới về việc này trong phiên — đây là lượt kiểm đã hẹn khi mở FU-474 (V11224, 02/12) và đã báo trong tin nhắn chiều 03/12
(«20:45: đọc lượt kiểm FU-474»). Lời owner trong phiên (03/12 14:52:41 — «ok em làm đi em» · «làm luôn sạch sẻ đi») ghi ở V11266 và
`docs/SO_TUONG_TAC_OWNER.md`.

## 3. Đào bới / phát hiện

1. Lượt cron 20:45 2026-12-03 của `_v10861_runtime_contract_audit.py`: MN PASS (20:45) · MT PASS (20:45) · MB PASS (20:45) · SHADOW_INCOMPLETE không ·
   Traceback 0 (`docs/phien_20261202/kiem_chieu/fu474_v10861_20261203_out.txt`).
2. Vế (1): `combo_super.py` — khối PHASE 4 chỉ chạy khi `MINED_RULES_MODE != 'off'`; `rule_boost_set` rỗng ⇒ Factor 5 «manual_rules» không sinh.
   Mã ĐANG CHẠY trên máy chủ (`docs/phien_20261203/fu474/kiem_ma_may_chu.py`, RM-13):
   - main.py: máy chủ 6ae084efc2b9aefa · kho 6ae084efc2b9aefa · KHỚP · máy chủ sửa lần cuối 19:18:00 03/12/2026
   - combo_super.py: máy chủ 2b750ca29ccd6a83 · kho 2b750ca29ccd6a83 · KHỚP · máy chủ sửa lần cuối 10:46:52 02/12/2026
   - tiến trình dịch vụ PID 2426446 khởi động 19:18:02 03/12/2026 ⇒ SAU lần sửa cuối của cả hai tệp: ✓
   - máy chủ main.py: MINED_RULES_MODE = 'off' · ✓
   - máy chủ combo_super.py: cổng luật đào (`if _rm != 'off' and _ra in ('all', 'combo_super'):`) 2 chỗ · ✓
3. **Soi trước sau (§60.2) — PHASE 3c «Prize-Based Pre-filter»** (`combo_super.py` ~1911–2132): gọi thẳng `database.get_pattern_rules(...)` —
   bảng luật TAY (tạo / sửa / bật ở trang quản lý luật; thống kê do `pattern_tracker`), **không** đi qua `rule_engine`, **không** có cổng
   `MINED_RULES_MODE`. Dù `PRIZE_PREFILTER_BONUS = 0.0` (ghi chú V6.1 «REFERENCE-ONLY»), khối còn hai đường đổi điểm: `+0,50` cho số «hội tụ đa
   giải» đã có trong pool (~2073) · «GUARDED INJECTION» V9.6 chèn tối đa 2 số của luật hạng READY_STRONG / READY_WITH_CAUTION (~2076).
   Đo trên DB + journal của dịch vụ (`docs/phien_20261203/rm20/do_pha3c_pattern_rules.py`, chỉ đọc): 0/160 luật đang bật · 0/99 dòng combo-super từ 01/11 có `prize_prefilter` bật · journal từ 27/11 có 0 dòng cộng / chèn (đối chứng: 21 lượt combo có in vào journal) ⇒ **tới nay không đổi số**.
   Bảng không có cột `production_tier` ⇒ `_rule_inject_ok` luôn sai ⇒ nhánh chèn là mã chết; nhánh `+0,50` sống lại nếu bật lại một luật dạng giải.
4. **Soi trước sau — nhãn `source_weights.manual_rules`**: combo (`combo_super.py` ~2622–2684) và lý giải ở `scheduler.py` (~3908–3931) ghi
   0,3 khi chưa đủ dữ liệu, còn lại là phần dư `1 − prompt − learned` — chưa từng đo đóng góp thật của luật; trang cài đặt in «Manual Rules: X%»
   (`settings.js` ~1705 · ~1794). Sau 14b luật đào đóng góp 0 ⇒ nhãn sai nghĩa (`PRJ-PROMPT-COHERENCE-001` cột «nhãn mô tả dữ liệu đã gỡ» — ở
   đây là nhãn giao diện, không vào prompt).
5. Bản soát RM-20 chiều 03/12 (evidence V11266) soát người đọc **dữ liệu của các job luật**, đi theo đường `rule_engine`; không nêu PHASE 3c vì
   bảng `pattern_rules` không do job luật nào ghi ⇒ khác phạm vi, không sai số.

## 4. Hướng xử lý và vì sao chọn

Đóng FU-474 theo đúng điều kiện ghi khi mở mục (MT/MB `PASS` ở lượt 20:45 03/12 · khung đầu sáng 03/12 · vế lý giải luật) — không nới điều kiện;
vế (1) đóng vì HẾT ĐỐI TƯỢNG có bằng chứng mã đang chạy, không phải vì «chưa thấy lỗi».

Hai phát hiện (C) (D) **không tự sửa**: (C) đổi đường ra số chính thức của combo — dù hôm nay không đổi số nào, khoá luật tay là quyết định phạm vi
của owner (QD-091 chỉ phủ luật đào); (D) đổi giao diện ⇒ ảnh duyệt trước (QD-086 C4). Gộp vào FU-520 vì cùng câu hỏi «dọn phần còn lại của luật».

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| FU-474 | `DEPLOYED_PENDING_LIVE_VERIFY` (còn (1) + lượt 20:45) | `CLOSED_PASS` | V11267 · 03/12 tối | `fu474_v10861.py 2026-12-03` · `kiem_ma_may_chu.py` (chỉ đọc) |
| FU-520 | (A)/(B) chờ owner | thêm (C) PHASE 3c luật tay · (D) nhãn «Manual Rules» — vẫn `OWNER_DECISION_NEEDED`, hạn 10/12 | V11267 | `do_pha3c_pattern_rules.py` |
| bản soát RM-20 | «không đường ra số nào đọc dữ liệu luật» (không ghi chú) | + 2 dòng «bổ sung phạm vi» ngay dưới bảng mục 2 và dưới câu kết luận mục 4 — kho riêng + evidence công khai V11266 | V11267 | `_v11217_rut_lai.chen_tep` (bản công khai qua cổng `_v11085 --tep`) |

## 6. Cổng kiểm

`_v11085 --tep` trên bản công khai đã chèn (trước khi ghi) · cổng báo cáo ① ② sau khi đẩy báo cáo này. Không đổi mã ⇒ không có cổng mã mới.

## 7. Vướng vấp

Bản soát RM-20 chiều nay đi theo đường `rule_engine` nên không nêu PHASE 3c — chỉ lộ ra khi soi trước sau cho vế (1) tối nay. Phép đo cho thấy
khoảng thiếu không đổi số nào; đã bổ sung phạm vi tại chỗ gốc thay vì sửa câu cũ.

## 8. Gỡ về

Không áp dụng vì không đổi mã, không ghi DB — chỉ cập nhật sổ theo dõi và chèn ghi chú tài liệu (xoá hai dòng ghi chú là về như cũ).

## 9. Theo dõi tiếp

- Sáng 04/12: trace lượt AI chính thức đầu tiên của từng miền với prompt thuần (FU-519 · FU-300) — `docs/phien_20261203/fu519/kiem_trace_sang_0412.py`.
- FU-520 chờ owner, hạn 10/12: (A)/(B) dừng 4 job luật + bộ canh tự đào lại · (C) khoá PHASE 3c theo cổng 14b hay để · (D) nhãn «Manual Rules».

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | không có lời mới về việc này | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | mục 3 · 5 — lượt 20:45 đạt; mã máy chủ khớp kho; PHASE 3c đọc luật tay mỗi lượt, rỗng | `docs/phien_20261202/kiem_chieu/fu474_v10861_20261203_out.txt` · `docs/phien_20261203/fu474/kiem_ma_may_chu_out.txt` · `docs/phien_20261203/rm20/do_pha3c_pattern_rules_out.txt` |
| `DOC_SAID` | FU-474 (V11259 · V11262): «còn (1) + lượt 20:45 03/12» · bản soát RM-20 (V11266) mục 2 · 4 | `docs/FOLLOW_UP_TRACKER.md` · `docs/phien_20261203/rm20/SOAT_NGUOI_DOC_JOB_LUAT_20261203.md` |

Lệch: có — `DOC_SAID` (bản soát RM-20: «không đường ra số nào đọc dữ liệu luật») ≠ `CODE_DID` (combo PHASE 3c đọc luật tay `pattern_rules` mỗi
lượt, không qua cổng 14b). Khác PHẠM VI, không sai số (0 luật bật) ⇒ đã bổ sung phạm vi tại chỗ gốc.

TanPhatAI cần làm: cập nhật sổ theo dõi (Notion chỉ đọc kho) — FU-474 `CLOSED_PASS` (lượt 20:45 03/12 MN PASS (20:45) · MT PASS (20:45) · MB PASS (20:45)); FU-520 thêm câu (C) PHASE 3c luật tay ·
(D) nhãn «Manual Rules», vẫn chờ owner tới 10/12; bản soát RM-20 có bổ sung phạm vi.
