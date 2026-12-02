# V11249 — FU-441 (một phần): hook commit Claude Code đủ cổng con của Cursor · matcher chặn deploy nhận bộ cài `_cai` (02/12/2026)

> Phiên: 02/12/2026 ~15:17 → ~15:25 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **CODE_PUSHED** (công cụ local)

## 1. Tóm tắt

Commit từ Claude Code đi qua `.claude/hooks/cong_git_commit.py`, có danh sách cổng riêng; ba cổng vốn chỉ nối ở hook Cursor (`_v11044` ô status ·
`_v11048` mục treo bị đẩy vào archive · `_v11050` biên anchor) chưa từng soi commit của Claude Code — nay đã nối (12 → 15 cổng con, đạt). Hook chặn
deploy của Cursor không nhận các bộ cài `_v…_cai….py` dùng từ 01/12 — đã thêm mẫu (§56). Bản chặn deploy cho Claude Code để sau lượt cài tối nay.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

1. Hook Cursor `code_quality_guard.py` có 3 cổng con mà hook Claude Code không có; cả ba thoát 0 trên kho lúc kiểm (1 s · 1 s · 7 s).
2. Matcher chặn deploy (`governance_guard.py`) chỉ bắt `_v…_deploy.py` · `_deploy_….py` · `_retire_lanes.py` — các bộ cài `_v11221_cai.py` ·
   `_v11222_cai_cau_d.py` · `_v11231_cai.py` · `_v11235_cai.py` đi vòng. §56 đòi thêm mẫu ngay phiên viết script deploy kiểu mới.
3. Hook Cursor «ask» khi mã runtime đổi mà ba tài liệu lõi chưa đổi cùng lúc (giờ giả 20:00 ⇒ «ask») — chép y vào Claude Code sẽ làm lượt cài chờ người
   bấm.

## 4. Hướng xử lý và vì sao chọn

Nối ngay phần không rủi ro (cổng commit; mẫu matcher cho Cursor — Claude Code không chạy hook Cursor nên lượt cài tối nay không bị ảnh hưởng). Bản chặn
deploy cho Claude Code cần quyết cách xử «ask» — làm sau lượt cài, không vội trong ngày có lượt cài.

## 5. Đã làm gì (CODE_DID)

`.claude/hooks/cong_git_commit.py` +3 cổng con · `.cursor/hooks/governance_guard.py` +1 mẫu · `docs/phien_20261202/fu441/thu_matcher_v11249.py`.

## 6. Cổng kiểm

    ✓ khớp      : python web/backend/_v11235_cai.py --cai
      ✓ khớp      : python web/backend/_v11222_cai_cau_d.py
      ✓ khớp      : python web/backend/_v11231_cai.py --cai
      ✓ khớp      : python web/backend/_v11221_cai.py
      ✓ không khớp: python web/backend/_v11242_ghi_tai_lieu.py --ghi
      ✓ không khớp: python web/backend/_v11244_rut_lai.py --ghi
      ✓ không khớp: python docs/phien_20261202/v11235/tao_cai_v11235.py
      ✓ không khớp: git commit -F m.txt
      ✓ giờ giả 16:00 ⇒ permission=deny (mong deny)
      ✓ giờ giả 20:00 ⇒ permission=ask (mong không deny)
    THU_MATCHER_V11249=DAT

    2026-12-02 15:18:43	CONG_GIT_COMMIT	CHAY · phiên=c6dde3d1 · PID=21480 · 15 cổng con
    2026-12-02 15:19:06	CONG_GIT_COMMIT	DAT · 15/15 cổng con qua
    2026-12-02 15:19:07	CONG_GIT_COMMIT	CHAY · phiên=c6dde3d1 · PID=21480 · 15 cổng con
    2026-12-02 15:19:30	CONG_GIT_COMMIT	DAT · 15/15 cổng con qua

## 7. Vướng vấp

Không áp dụng — không có vướng vấp trong bản này.

## 8. Gỡ về

Chép bản `.pre_v11249` của hai hook (giữ ở kho riêng) về chỗ cũ.

## 9. Theo dõi tiếp

- **FU-441** (hạn 09/12): bản chặn deploy cho Claude Code — thiết kế sau lượt cài tối 02/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | hook Claude Code 15 cổng con; matcher Cursor nhận `_cai` | `evidence/thu_matcher_v11249_out.txt` · `evidence/hook_diem_danh_out.txt` |
| `DOC_SAID` | §56 «viết script deploy kiểu mới thì phải thêm vào matcher trong cùng phiên» | `CLAUDE.md` §56 |

**Lệch giữa các lớp:** `DOC_SAID` (§56) ≠ `CODE_DID` từ 01/12 (bốn bộ cài đi vòng matcher) — nay khớp ở hook Cursor; Claude Code còn thiếu (FU-441).

TanPhatAI cần làm: theo dõi FU-441 (hạn 09/12) — bản chặn deploy cho Claude Code.
