# V11226 — Gói công cụ agent QD-086 C8: hook đầu phiên cho Claude Code + bản tin G6 · cổng chống cắt cụt vào hook commit · bỏ cổng hết hạn · sổ quyết định tách mục đã bị thay · miễn trừ đúng 39 báo cáo nợ di sản (02/12/2026)

> Phiên: 02/12/2026 ~11:25 → ~11:50 ICT · Agent: Claude Code (Opus 5.5) · Chỉ công cụ local — KHÔNG đổi số, không đụng máy chủ
> Tầng (RM-12): **CODE_PUSHED**. Hook đầu phiên thành RUNTIME_PROVEN khi lần mở / nén phiên THẬT kế tiếp ghi điểm danh (FU-349).

## 1. Tóm tắt

Owner duyệt gói C8 «công cụ agent, một chữ ký» trong QD-086 (01/12 10:02). Bản này làm 5/6 phần; phần thứ sáu (FU-480, miễn trừ hẹp cho ghi chú rút
lại) làm ở V11227 vì đụng báo cáo công khai cũ.

| phần | kết quả |
|---|---|
| hook đầu phiên Claude Code | có hook `SessionStart` — trước nay CHỈ hook Cursor chạy bộ kiểm đầu phiên, bản briefing đứng từ **06/09/2026** |
| bản tin G6 (FU-477) | mỗi đầu phiên in bản tin một trang của lượt tổng kết tháng gần nhất; lượt chưa ai đọc ⇒ nêu owner |
| cổng chống cắt cụt | nối vào hook commit Claude Code — hook cũ để một tệp bị cắt còn nửa, đã stage, đi qua (thoát 0) |
| cổng hết hạn `_v11028` | gỡ khỏi hook commit (cửa sổ QD-041 hết 21/08) |
| sổ quyết định | mục đã bị thay không còn làm banner đỏ |
| cổng báo cáo toàn dải | miễn trừ ĐÚNG 39 bản nợ di sản (danh sách đóng băng + mã băm) ⇒ cổng ① thoát 0 «262/301 ĐẠT · 39 nợ di sản»; vá luôn một điểm mù có từ V11060 |

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 01/12 10:02 | QD-086 C8 — duyệt «gói công cụ agent, một chữ ký: hook đầu phiên cho Claude Code · cổng chống cắt cụt `_v11015` · bỏ cổng hết hạn `_v11028` (QD-041) · bộ kiểm sổ quyết định bỏ qua mục đã bị thay · miễn trừ 39 báo cáo nợ di sản (QD-075 khoản 7) · FU-480 (a) miễn trừ hẹp cho ghi chú rút lại, kèm thử chặn RM-15» (ghi trong sổ quyết định) | XÁC_NHẬN |
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |
| 02/12 10:59:44 | *"vẪN CÒN NHIỀU THỜI GIAN MỚI CHỐT SỐ XỔ CỦA MIỀN NAM ĐẦU NGÀY EM TIẾN HÀNH TỚI MỨC CÓ THỂ ĐƯỢC ĐI TỚI GIỜ CHỐT SỐ MÀ CÓ CÁC YẾU TỐ ĐỔI SỐ THÌ DỪNG ĐỢI HẾT CHU KỲ XỔ CỦA NGÀY TIẾN HÀNH TIÊP NHA EM. LÀM THẬT KỸ CÀNG CHUẨN XÁC DÙM A"* | YÊU_CẦU |

## 3. Đào bới / phát hiện

1. **Claude Code chưa từng có hook đầu phiên.** `.claude/settings.json` chỉ có `PreToolUse`; `docs/_BRIEFING_DAU_PHIEN.txt` sinh lần cuối 06/09/2026 (do
   hook Cursor). FU-349 (16/08) đã ghi đúng việc này, treo từ đó.
2. **Bộ kiểm đầu phiên chạy < 2 giây, chỉ đọc tệp local** (không gọi máy chủ) ⇒ an toàn để chạy mỗi lần mở / tiếp / nén phiên.
3. **Lượt G6 01/12** nằm ở log máy chủ; bản chép đã đọc ở `docs/phien_20261201/v11220/` — đọc được chỉ vì agent nhớ (FU-477).
4. **Hook commit Claude Code không gọi `_v11015`** (chỉ hook Cursor gọi), vẫn gọi `_v11028` (cửa sổ QD-041 08/08 → 21/08 đã hết, luôn thoát 0). Sổ
   quyết định QD-041/042/044/045/047/048 vẫn gọi thẳng `_v11028` ⇒ giữ tệp, chỉ gỡ khỏi hook.
5. **Sổ quyết định có 7 mục `SUPERSEDED_BY_*`** (QD-021 · OD-20260801-D · QD-014 · QD-027 · QD-029 · QD-049 · QD-065); hôm nay 0 mục trong đó lệch.
6. **39 bản nợ di sản** khớp đúng con số QD-075 khoản 7; bản mới nhất V11157 ngày 03/09 — trước QD-075 (10/09). 22 bản trong đó FU-444 «không bù».
7. **Điểm mù có từ V11060 trong cổng báo cáo** — thử chặn bắt được: đọc `git status --porcelain` rồi `.strip()` cả khối ⇒ dòng đầu « M <đường dẫn>» mất
   dấu cách ⇒ đường dẫn bị cắt mất ký tự đầu ⇒ phép «ĐÃ SỬA mà CHƯA COMMIT» không thấy tệp báo cáo bị sửa khi tệp đó là dòng ĐẦU (vd chỉ một tệp bị sửa).
   QD-060 ghi phép này «RM-15 đã thử chặn» — đúng một phần.

## 4. Hướng xử lý và vì sao chọn

- **Hook đầu phiên nạp TÓM TẮT, không nạp cả bản**: banner «CẦN NÊU VỚI OWNER» + bản tin G6 + các dòng ⚠ (≤ 24 dòng) — bản đầy đủ ghi ra tệp. Hook
  hỏng vẫn thoát 0 (không được chặn mở phiên) nhưng nói rõ «KHÔNG CHẠY ĐƯỢC»; điểm danh ghi nguồn + mã phiên để tách lượt thật khỏi lượt thử.
- **Miễn trừ nợ di sản phải HẸP và KHÓA**: danh sách đóng băng đúng 39 mã + mã băm (sửa danh sách mà quên mã băm ⇒ cổng nổ); chỉ miễn nợ NỘI DUNG — bản
  trong danh sách mà bị sửa chưa commit vẫn trượt (đó là lỗi mới, không phải nợ cũ); bản ngoài danh sách vẫn trượt như cũ.
- **Mục đã bị thay vẫn chạy phép và vẫn in** — chỉ không cộng vào tổng; «đóng một phần» (`DONG_PHAN_*`) vẫn tính TRÔI.
- **Mỗi phần có thử chặn hai chiều**, kể cả chạy bản CŨ trên cùng giả lập để chứng minh bản mới làm khác.

## 5. Đã làm gì (CODE_DID)

| tệp | việc |
|---|---|
| `.claude/hooks/dau_phien.py` (mới) · `.claude/settings.json` | hook `SessionStart` (không matcher ⇒ mọi nguồn), JSON `hookSpecificOutput.additionalContext` |
| `web/backend/_v10920_session_start.py` | mục [7]: bản tin G6 một trang + kiểm nguồn năm; lượt chưa đọc ⇒ «CẦN NÊU VỚI OWNER» |
| `.claude/hooks/cong_git_commit.py` | + `_v11015_cong_chan_cat_cut.py --staged` · − `_v11028_cong_dong_bang.py` |
| `web/backend/_v10920_decision_ledger.py` | `bi_thay()` — mục `SUPERSEDED*` in «tham khảo, không tính» |
| `web/backend/_v10921_report_gate.py` | `NO_DI_SAN_QD075` (39) + `_SHA_NO_DI_SAN` + `--khong-mien-tru` · `.rstrip()` thay `.strip()` |
| `docs/OWNER_DECISION_LEDGER.json` (`_v11226_so_quyet_dinh.py`) | QD-086 += 5 phép máy · QD-060 += 1 |
| `CLAUDE.md` §0 (+ AGENTS/GEMINI sinh lại) | ghi rõ hook đầu phiên của Claude Code và của Cursor |

## 6. Cổng kiểm

| bộ thử | kết quả |
|---|---|
| `thu_chan_dau_phien.py` D1–D4 | ĐẠT — thật thoát 0 + bản tin G6 · giấu bản chép G6 ⇒ «chưa đọc» · bộ kiểm hỏng ⇒ hook vẫn thoát 0 + nói rõ · trả nguyên trạng |
| `thu_chan_hook_commit.py` H1–H5 | ĐẠT — sạch ⇒ 0 · stage bản cụt ⇒ hook mới 2 · hook CŨ cùng giả lập ⇒ 0 · trả nguyên trạng |
| `thu_chan_so_quyet_dinh.py` S1–S5 | ĐẠT — chỉ mục đã bị thay lệch: cũ 2 · mới 0; `DONG_PHAN_*` vẫn TRÔI; sổ thật không đụng |
| `thu_chan_mien_tru.py` T1–T8 | ĐẠT — xem mục 1; T8 cổng cũ mù «ĐÃ SỬA» trên cùng giả lập |
| sổ quyết định thật | 0 TRÔI · 7 mục đã bị thay |
| phép máy mới trong sổ | thử hai chiều: tệp mới 6/6 · bản trước 0/6 |
| đồng bộ sáu mặt | SÁU MẶT ĐỒNG BỘ |

## 7. Vướng vấp

1. Thử chặn lần đầu của miễn trừ trượt hai ca — một ca do phép thử (thông báo lỗi tiếng Việt in ra stderr bị mã hoá thoát ký tự), một ca là **lỗi thật có
   từ trước** (điểm mù `.strip()`, mục 3.7). Đây đúng là lý do RM-15 bắt thử hai chiều.
2. Thử chặn hook commit lần đầu cắt chính một tệp CỔNG (`_v11062_nang_version.py`) ⇒ hook cũ cũng chặn vì cổng đó tự hỏng, không vì phát hiện cắt cụt —
   đổi sang tệp không phải cổng; hook cũ khi đó cho tệp cụt đi qua (thoát 0).
3. Sổ giả của thử chặn sổ quyết định thiếu trường `vi_sao` mà bản `.md` đòi ⇒ lần đầu trượt vì phép thử — bổ sung trường.
4. Bộ lọc dòng bản tin G6 lần đầu lấy nhầm khối chi tiết từng ngày — đổi sang dòng «3 miền | TỔNG» của từng sản phẩm.

## 8. Gỡ về

Chép bản trước-cài `.pre_v11226` của `_v10921_report_gate.py` · `_v10920_decision_ledger.py` · `_v10920_session_start.py` · `cong_git_commit.py` ·
`settings.json` · `OWNER_DECISION_LEDGER.json` về chỗ cũ, xoá `.claude/hooks/dau_phien.py`, hoàn lại commit V11226.

## 9. Theo dõi tiếp

| việc | ai / khi nào |
|---|---|
| FU-349: lần mở / tiếp / nén phiên THẬT kế tiếp phải ghi `VAO_HOOK · nguồn=… · phiên=<mã thật>` | agent, 03/12 |
| FU-480 (+ FU-482): miễn trừ hẹp cho ghi chú rút lại + gắn ghi chú vào báo cáo cũ (phần 6 của C8) | agent, V11227 (hôm nay, không đổi số) |
| G6 lượt kế: 01/01/2027 20:30 (+ kiểm nguồn năm 20:40) — đầu phiên sẽ tự nêu nếu chưa đọc | agent |
| 119 mục theo dõi quá hạn + 26 quyết định tới hạn rà soát (banner đầu phiên) | agent rà, owner quyết từng nhóm |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | QD-086 C8 (01/12 10:02) · 02/12 10:04:05 · 10:59:44 (mục 2) | `docs/OWNER_DECISION_LEDGER.json` QD-086 · `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 7 tệp công cụ + 1 tệp hook mới (mục 5) | bốn đầu ra thử chặn trong `evidence/` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11226 · CLAUDE.md §0 | kho riêng |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` hai chỗ — CLAUDE.md §0 nói hook đầu phiên tự chạy (với Claude Code thì không, briefing đứng từ 06/09) · QD-060
nói cổng bắt được báo cáo bị sửa chưa commit (mù khi tệp đó là dòng đầu porcelain). Cả hai đã sửa mã + chữ trong bản này.

TanPhatAI cần làm: đồng bộ V11226 (FU-349 · FU-477) và hai phép máy mới của QD-086 / QD-060 vào sổ của TanPhatAI; code đi trước tài liệu trong phiên (công cụ xong ~11:35, tài liệu ~11:45) — căn cứ `docs/SO_TUONG_TAC_OWNER.md` dòng 02/12 10:59:44; theo dõi FU-349 (lượt mở phiên thật kế tiếp).
