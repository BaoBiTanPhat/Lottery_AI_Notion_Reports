# V11268 — QD-046: phép «không mất ứng viên» báo nhầm `glm-5.1` (đã rời pool 01/12, QD-087) ⇒ «ứng viên» tính theo pool combo-super hiện tại

> Phiên: 04/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **CODE_PUSHED** — chỉ đổi một phép kiểm chạy ở máy dev
> (`web/backend/_v11036_kiem_no_answer.py`, không có cron / mã nào trên máy chủ gọi nó) + ghi chú sổ quyết định. Không đổi mã production,
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 1. Tóm tắt

QD-046 trôi sau đồng bộ DB (phép 4 «không mất ứng viên»: MB 7 ngày `glm-5.1` n=4 < sàn 5) là BÁO NHẦM — `glm-5.1` rời pool combo-super 01/12 (QD-087 câu A). Sửa: «ứng viên» = model TRONG pool combo-super hiện tại (7 model); thử chặn 4/4; sổ 0 trôi.

Cùng họ V11096 (21/08: `gemma-4-31b` ngừng chạy làm đỏ cổng): V11096 lấy «ngừng ≥ 14 ngày» làm thước «không còn là ứng viên»; model RỜI pool
theo quyết định owner thì phải tính từ hôm rời. Model TRONG pool rớt sàn vẫn TRƯỢT như cũ (thử chặn có ca bỏ bộ lọc ⇒ TRƯỢT, chứng minh
chính bộ lọc pool tạo khác biệt).

## 2. Owner yêu cầu gì (nguyên văn)

Không có lời owner mới trong phiên về việc này. Căn cứ: QD-046 (08/08/2026) — *«mở khóa làm luôn»* (FU-355: lượt không-trả-lời không tính
thua) · QD-087 câu A (owner 01/12/2026 13:23:59) — pool AI của combo-super = đúng đội AI official, `glm-5.1` · `claude-sonnet-4-6` rời pool.
CLAUDE.md: «Có mục TRÔI thì dừng, xử trước khi làm việc mới».

## 3. Đào bới / phát hiện

1. 05:56 `_v10920_decision_ledger.py`: 0 trôi · 2 phép «KHÔNG KẾT LUẬN ĐƯỢC» (QD-046 · QD-056) — DB máy dev đồng bộ lần cuối 03/12 09:43 (> 6 giờ,
   RM-01). 05:59 đồng bộ (`web/_sync_live_forensic_inputs.py`, bản chụp `artifacts/live_sync/20261204_055926`) ⇒ chạy lại: QD-056 khớp 4/4 ·
   **QD-046 TRÔI 1/2**.
2. Phép trượt — `_v11036_kiem_no_answer.py` phép 4: «model rớt sàn vì loại lượt rỗng: 1» — MB cửa sổ 7 ngày `glm-5.1` n=4 rỗng=1
   (`docs/phien_20261204/qd046/kiem_no_answer_ban_cu_out.txt`).
3. `glm-5.1` rời pool combo-super + roster gọi token ngày 01/12 (V11220 · QD-087 câu A — ghi ngay trong `combo_super.AI_MODELS`); lượt dự đoán
   cuối 01/12. Cửa sổ MB 7 ngày còn 5 lượt cũ (27/11 → 01/12, lượt 29/11 rỗng) ⇒ 4 lượt có số < sàn `MIN_MAU_DU_TUYEN` = 5. Mỗi ngày qua cửa
   sổ rơi thêm lượt cũ ⇒ phép đỏ dần theo ngày, dù không ứng viên nào mất.
4. Khối V11096 trong cùng phép đã loại model «ngừng ≥ 14 ngày» — `glm-5.1` mới ngừng 3 ngày nên lọt. `claude-sonnet-4-6` (rời cùng ngày) MN 30 ngày
   n=14 — chưa rớt, sẽ rớt về sau nếu không sửa.
5. Pool combo-super hiện tại đọc thẳng từ mã: ['claude-opus-4-6', 'gemini-2.5-flash', 'gpt-oss-120b', 'lstm', 'meta-learning', 'random-forest', 'xgboost'] — khớp CLAUDE.md §59 «4 ML + 3 AI = 7».
6. Cùng họ với bài học «đổi số model ⇒ sửa sổ quyết định cùng lúc»: V11220 đổi pool nhưng phép này soi CỬA SỔ trượt nên trôi CHẬM — lúc
   V11220 chạy sổ vẫn xanh vì cửa sổ còn đủ lượt cũ.

## 4. Hướng xử lý và vì sao chọn

«Ứng viên» = model trong pool combo-super hiện tại (`ML_MODELS` + `AI_MODELS`) — đúng nghĩa câu của chính phép (V11096: «MẤT ỨNG VIÊN chỉ có
nghĩa với model CÒN LÀ ỨNG VIÊN») và đúng QD-087. Không nới: model trong pool rớt sàn vẫn trượt; model ngoài pool vẫn IN RA (ⓘ), không giấu.
Bỏ phương án «chờ 14 ngày cho tự xanh» (để sổ đỏ giả 10 ngày, che mất trôi thật nếu có) và «hạ sàn» (đổi luật chọn combo — QD-014/§59, ngoài
phạm vi). Đổi PHẠM VI phép kiểm của một quyết định ⇒ ghi `ghi_chu_doi_phep` vào sổ (RM-19 ← QD-087) và trình owner xác nhận.

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| `_v11036_kiem_no_answer.py` phép 4 | đếm mọi model rớt sàn, trừ model ngừng ≥ 14 ngày | + trừ model NGOÀI pool combo-super hiện tại (in ⓘ «ngoài pool»); thêm `--thu-chan` 4 ca | V11268 | bản cũ TRƯỢT · bản mới ĐẠT · thử chặn 4/4 |
| sổ QD-046 `kiem_code` | lệnh + chuỗi phải có | GIỮ NGUYÊN + `ghi_chu_doi_phep` (04/12, RM-19 ← QD-087) | V11268 | `_v10920` 0 trôi |

Thử chặn (`docs/phien_20261204/qd046/thu_chan_out.txt`):
- ✓ model TRONG pool (claude-opus-4-6) rớt sàn ⇒ TRƯỢT — mất ứng viên 1 (mong 1)
- ✓ model NGOÀI pool rớt sàn ⇒ ĐẠT — mất ứng viên 0 (mong 0)
- ✓ model TRONG pool (claude-opus-4-6) đủ sàn ⇒ ĐẠT — mất ứng viên 0 (mong 0)
- ✓ BỎ bộ lọc pool ⇒ model ngoài pool rớt sàn TRƯỢT (hành vi cũ) — mất ứng viên 1 (mong 1)

## 6. Cổng kiểm

`_v11036_kiem_no_answer.py` ⇒ `NO_ANSWER_V11036=DAT` · `--thu-chan` ⇒ `THU_CHAN_NO_ANSWER_V11036=DAT (4/4)` · `_v10920_decision_ledger.py` ⇒
«KHÔNG CÓ QUYẾT ĐỊNH NÀO BỊ TRÔI», không còn phép «không kết luận được» (DB vừa đồng bộ). Cổng báo cáo ① ② sau khi đẩy báo cáo này.

## 7. Vướng vấp

Phép chỉ đỏ SAU khi đồng bộ DB: với DB cũ nó bị chặn ở «không kết luận được» (RM-01 làm đúng việc). Loại trôi này xuất hiện CHẬM vài ngày sau
một lần đổi pool — lúc đổi, sổ vẫn xanh. Từ nay phép 4 đọc pool từ mã nên đổi pool lần sau không làm nó trôi giả.

## 8. Gỡ về

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
của QD-046 trong `docs/OWNER_DECISION_LEDGER.json`. Kho: `git revert` commit này.

## 9. Theo dõi tiếp

- Owner xác nhận đổi phạm vi phép QD-046 (gộp câu hỏi với phép QD-044 đổi theo giai đoạn).
- Bản sao `_v11036_kiem_no_answer.py` trên máy chủ: cập nhật cùng lượt cài 18:46–19:55 tối nay (không có tác dụng runtime).
- Tối nay: FU-519 đọc trace MT/MB (17:50) · FU-300 cài 3 nhánh dự phòng 'off'.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | QD-046 «mở khóa làm luôn» (08/08) · QD-087 câu A (01/12 13:23:59): pool AI combo-super = đội AI official, `glm-5.1` rời pool | `docs/OWNER_DECISION_LEDGER.json` · `web/backend/combo_super.py` ghi chú `AI_MODELS` |
| `CODE_DID` | phép 4 vẫn coi `glm-5.1` là ứng viên ⇒ TRƯỢT; sau sửa ĐẠT, thử chặn 4/4 | `docs/phien_20261204/qd046/kiem_no_answer_ban_cu_out.txt` · `…_ban_moi_out.txt` · `thu_chan_out.txt` |
| `DOC_SAID` | V11096 (phép 4): «MẤT ỨNG VIÊN chỉ có nghĩa với model CÒN LÀ ỨNG VIÊN» | `web/backend/_v11036_kiem_no_answer.py` (khối V11096) |

Lệch: có — `OWNER_SAID` (QD-087: `glm-5.1` rời pool) ≠ `CODE_DID` (phép 4 vẫn đếm nó là ứng viên) ⇒ sửa phép theo pool hiện tại, ghi sổ.

TanPhatAI cần làm: ghi nhận phép máy QD-046 đổi phạm vi «ứng viên» theo pool combo-super hiện tại (`ghi_chu_doi_phep` 04/12, RM-19 ← QD-087),
chờ owner xác nhận; sổ quyết định 0 trôi; không đổi mã production, không có code đi trước tài liệu.
