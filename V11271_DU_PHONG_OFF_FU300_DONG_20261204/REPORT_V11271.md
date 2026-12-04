# V11271 — Cài 3 nhánh dự phòng luật đào 'shadow' → 'off' (QD-091 14b · RM-07 cùng họ) · FU-300 ĐÓNG

> Phiên: 04/12/2026 tối · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** + **RUNTIME_PROVEN** cho hành vi nhánh dự phòng (đầu dò trên
> mã ĐANG CHẠY ở máy chủ, chặn `import main`, DB chỉ đọc). Không đổi số (shadow cộng 0 điểm; nhánh chưa từng kích hoạt) ⇒ không có phép
> trước/sau về số.

## 1. Tóm tắt

3 nhánh dự phòng luật đào 'shadow' → 'off' (combo_super ×2 · cross_region ×1) — cài 18:51 04/12 (một lần khởi động lại): PID 2426446 → 2522555 · «Added job» 24 · Traceback 0 · admin ⇒ 401; FU-300 ĐÓNG. Từ nay mất cờ `MINED_RULES_MODE` thì cả 6 nhánh dự phòng (scheduler ×3 · combo_super ×2 · cross_region ×1) đều TẮT luật, không đọc
bảng luật; phép máy QD-091 soi cả 6 bằng ast (trước chỉ soi 3 nhánh scheduler bằng regex). FU-300 (câu 14b) đóng.

## 2. Owner yêu cầu gì (nguyên văn)

Không có lời owner mới về việc này. Căn cứ: câu 14b (QD-091, owner 02/12 23:38:43) — gỡ dây chuyền luật đào khỏi đường ra số; sửa này
cùng loại với 3 nhánh scheduler đã đổi trong đợt tối 03/12 (V11262 · V11265) nên nằm trong phạm vi đã duyệt. Ghi ở `docs/SO_TUONG_TAC_OWNER.md`.

## 3. Đào bới / phát hiện

1. Phát hiện 04/12 ~05:36 khi dựng phép đóng FU-300 (ghi ở V11269): 3 nhánh `except ImportError` còn 'shadow' — `combo_super.py` ~2117 · ~2142 ·
   `cross_region.py` ~83; bản chạy khô đợt tối và phép máy K2 chỉ nêu scheduler.
2. Vô hại về số (đọc mã): `rule_engine.BOOST_TABLE['shadow'] = {}` · `CONVERGENCE_BONUS['shadow'] = 0.0` · `candidate_tails` chỉ giữ b > 0 ·
   CHỐT GẤP shadow 0,0 có chặn `> 0`.
3. Đầu dò trên mã máy chủ TRƯỚC sửa (`dau_do_may_chu.py`, chặn `import main`, DB chỉ đọc): `cross_region.get_rule_based_candidates` chạy vào
   bộ máy luật — 5 luật kích hoạt · 2 đuôi hội tụ · 0 ứng viên ⇒ nhánh đọc bảng luật dù không đổi số. SAU sửa: «Rules
   engine OFF», 0 ứng viên.
4. Nhánh chưa từng kích hoạt trong dịch vụ: journal sau 14b 0 dòng của bộ máy luật (V11269, `kiem_dong_0412.py`).

## 4. Hướng xử lý và vì sao chọn

Đổi 'off' để 14b trọn (mất cờ ⇒ tắt luật, không đọc bảng luật) — cùng cách đã làm cho 3 nhánh scheduler; nâng phép máy K2 lên dò bằng ast mọi
nhánh ở cả ba tệp để lần sau không sót. Cài khung 18:46–19:55 vì chạm tệp đường ra số chính thức, dù không đổi số.

## 5. Đã làm gì (CODE_DID)

| mặt | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| `combo_super.py` ×2 | `_rm, _ra = 'shadow', 'all'` | `_rm, _ra = 'off', 'all'  # QD-091 14b (04/12, RM-07) …` | V11271 | phép máy K2 · đầu dò |
| `cross_region.py` ×1 | `MINED_RULES_MODE = 'shadow'` | `MINED_RULES_MODE = 'off'  # QD-091 14b (04/12, RM-07) …` | V11271 | đầu dò máy chủ «Rules engine OFF» |
| `_v20261203_kiem_dot_toi.py` K2 | regex 3 nhánh scheduler | ast mọi nhánh `except ImportError` — scheduler ≥3 · combo_super ≥2 · cross_region ≥1, đều 'off'; thử chặn +2 ca ⇒ 11/11 | V11271 | `--thu-chan` |
| `_v11036_kiem_no_answer.py` (bản sao máy chủ) | bản trước V11268 | = kho (V11268 · QD-046 «ứng viên» theo pool) — không tác dụng runtime, chỉ cho máy chủ = kho | V11271 | sha bước 3 |
| sổ QD-091 `kiem_code` | mô tả «scheduler dự phòng 'off' … thử chặn 9/9» | «mọi nhánh dự phòng … (scheduler ×3 · combo_super ×2 · cross_region ×1) … 11/11» + `ghi_chu_doi_phep` (CHẶT hơn) | V11271 | `_v10920` |
| máy chủ | sha combo_super.py 2b750ca29ccd6a83, cross_region.py 03015a59556db913, _v20261203_kiem_dot_toi.py b88183395b25421e, _v11036_kiem_no_answer.py 2eaf679452d60a3d | combo_super.py ea03f4f208e6fa50, cross_region.py 7582203ed37677e8, _v20261203_kiem_dot_toi.py d53ab037f25f7254, _v11036_kiem_no_answer.py 66b3e3080e1b84c3 | V11271 · 18:51 | bộ cài bước 3 |
| FU-300 | `READY_NOT_DEPLOYED` | `CLOSED_PASS` | V11271 | — |

## 6. Cổng kiểm

Bộ cài `web/backend/_v20261204_cai_du_phong_off.py --cai`: bước 0 (khung giờ · bản làm việc = manifest · phép máy + thử chặn 11/11 ở local ·
máy chủ ở bản gốc) → bước 1 (tải · py_compile · đổi tên nguyên khối) → bước 2 (cài 18:51 04/12 (một lần khởi động lại): PID 2426446 → 2522555 · «Added job» 24 · Traceback 0 · admin ⇒ 401) → bước 3 (sha · ✓ K2  dự phòng import lỗi: {'scheduler.py': ['off', 'off', 'off'], 'combo_super.py': ['off', 'off'], 'cross_region.py': ['off']} · đầu dò · _v10647 ·
QD-027) → 4 bảng khoá (predictions = (+0) · final_bundles = (+0) · lottery_results = (+0) · model_daily_eval = (+0)). Trước khi bấm cài: job đánh giá MB 18:45 đã ghi xong — MB 11 dòng · MN 11 dòng · MT 11 dòng mang created_at 18:45 (`kiem_mde_truoc_cai.py`; job ghi `INSERT OR REPLACE` lại mọi miền đã có kết quả — chạy chen giữa hai lần băm thì phép 4 bảng khoá báo lệch giả). `_v10920` sau khi ghi sổ (DB đồng bộ 18:08): 0 TRÔI · 0 phép không kết luận. Cổng
báo cáo ① ②.

## 7. Vướng vấp

Không có sự cố khi cài. Ghi nhận: phép máy K2 cũ được viết theo đúng danh sách «3 chỗ dự phòng trong scheduler» của bản chạy khô đợt tối, nên nó
xác nhận lại đúng cái đã sót — phép mới dò theo HÌNH (mọi nhánh `except ImportError` gán chế độ luật đào), không theo danh sách.

## 8. Gỡ về

Chép `combo_super.py.pre_du_phong_off_20261204` · `cross_region.py.pre_du_phong_off_20261204` · `_v20261203_kiem_dot_toi.py.pre_du_phong_off_20261204`
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
runtime). Kho: `git revert` commit này.

## 9. Theo dõi tiếp

- FU-520 chờ owner, hạn 10/12: (A)/(B) dừng 4 job luật + bộ canh tự đào lại · (C) khoá PHASE 3c luật tay theo cổng 14b · (D) nhãn «Manual Rules».
- QD-044 · QD-046: owner xác nhận hai phép kiểm đã đổi theo giai đoạn (gói thuần · ứng viên theo pool) hay quay về phép cũ.
- FU-486 (hạn 06/12) · FU-454 (07/12) · FU-462 (09/12) · FU-516 (13/12) — theo lịch của từng mục.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | câu 14b (QD-091, 02/12 23:38:43) — không có lời mới | `docs/OWNER_DECISION_LEDGER.json` · `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | mục 3 · 5 — 3 nhánh 'off' đã chạy trên máy chủ; đầu dò trước/sau | `docs/phien_20261204/du_phong_off/cai_du_phong_off_dau_ra.txt` · `dau_do_may_chu_truoc_sua_out.txt` · `dau_do_may_chu_sau_sua_out.txt` |
| `DOC_SAID` | bản chạy khô đợt tối 03/12: «3 chỗ dự phòng trong scheduler 'soft' → 'off'» · sổ QD-091 kiem_code (mô tả cũ) | `docs/phien_20261203/dot_toi/BAN_CHAY_KHO_DOT_TOI.md` · `docs/OWNER_DECISION_LEDGER.json` |

Lệch: có — `DOC_SAID` (14b: dự phòng 'off' chỉ nêu scheduler) ≠ `CODE_DID` trước bản này (combo_super ×2 · cross_region ×1 'shadow'). Bản này
làm `CODE_DID` khớp tinh thần 14b và sửa mô tả sổ QD-091 cho đúng phạm vi.

TanPhatAI cần làm: cập nhật sổ theo dõi (Notion chỉ đọc kho) — FU-300 `CLOSED_PASS`; sổ quyết định QD-091 `kiem_code` đổi mô tả (CHẶT hơn,
ghi_chu_doi_phep 04/12); không có code đi trước tài liệu.
