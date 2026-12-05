# V11288 — QD-097: owner duyệt khuyến nghị 6 điểm · luật mới `PRJ-INSTALL-CHECKLIST-001` «phiếu cài 6 mục — thiếu một mục thì không cài» vào đủ sáu mặt (06/12/2026)

> Phiên: 06/12/2026 rạng sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **CODE_PUSHED** cho tài liệu quản trị (sáu mặt + sổ quyết định + phép máy
> chỉ-máy-dev); không đổi mã đường ra số, không cài lên máy chủ.

## 1. Tóm tắt

- 01:05:58 anh trả lời *«ok em đòng ý khuyến nghị em tiến hành xử lý đi em»* cho bảng khuyến nghị em gửi ~01:03 (trả lời bài phân tích anh dán 01:00:15).
- Ghi **QD-097** (sổ quyết định) — duyệt 6 điểm: (1) **luật phiếu cài 6 mục** bắt buộc mọi lần cài; (2) /choi FU-526 sửa chỉ-hiển-thị, cài khi đủ 4 điều kiện + **ảnh v2
  anh duyệt trước**; (3) «hai lựa chọn» / «3 càng kiểu nào» tách riêng, gửi mẫu, không tự thêm số; (4) bản đồ đầu-cuối + đo tác động THẬT lên số FINAL, không mặc định
  gỡ; (5) FU-493 ghi đúng rủi ro còn lại; (6) FU-521 báo từng miền, chưa hứa ngày FINAL.
- Luật mới **`PRJ-INSTALL-CHECKLIST-001`** đã vào **đủ sáu mặt** (CLAUDE.md · .Antigravityrules.md · .AGENT.md · .cursorrules sửa tay + AGENTS.md · GEMINI.md sinh
  lại): mỗi lần cài phải có phiếu ghi **quyền · giờ cấm (QD-086 C7) · phép kiểm riêng từng thay đổi · điểm dừng · gỡ về · kiểm sau cài trên thứ đang phục vụ**.
- Phép máy `web/backend/_v20261206_kiem_qd097.py` ⇒ `KIEM_QD097=DAT`; thử chặn RM-15: **42/42** ca vi phạm giả lập bị chặn, bản cũ (chưa có luật) TRƯỢT, bản mới ĐẠT.
- Đang chạy nền (bản sau): ảnh /choi v2 + bảng kiểm đủ ca · mẫu «hai lựa chọn» + luật chấm 3 càng · bản đồ đầu-cuối (hạn 12:00).

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 06/12 01:05:58 | *"ok em đòng ý khuyến nghị em tiến hành xử lý đi em"* | XÁC_NHẬN (**bản này**) |
| 06/12 01:00:15 | *"Xem tiếp dùm anh phân tích bên dưới và tìm hiểu kỹ để đưa ra đề xuất quyết định đúng đăn nhất , đề xuất hợp lý an toàn nhất nha e"* + bài phân tích dán | YÊU_CẦU (**bản này**) |
| 06/12 00:33:09 | *"Xem dùm anh ảnh đính kèm có vẻ còn thiếu soát đó em, nếu /choi mà thiếu sót này thì không được rồi."* + ảnh | YÊU_CẦU (V11287 · FU-526) |

Bài dán 01:00:15 là dữ liệu đầu vào (người viết xưng «em», tự ghi chưa kiểm độc lập máy chủ); ý «coi kiểm quyền, giờ cấm và đường rollback là điều kiện an toàn trước
mỗi lần cài» là gốc của luật phiếu cài.

## 3. Đào bới / phát hiện

- **Luật chấm «3 càng» trên /choi** (database.py:4875–4895): trúng khi 3 số cuối của **BẤT KỲ giải nào** trong miền trùng — tức **lô 3 càng (mọi giải)**, KHÔNG
  phải 3 càng giải đặc biệt. Xiên chấm «đủ số trong **cùng một đài**» (database.py:4902–4912). Nhãn «3 càng» trần trên trang dễ bị đọc nhầm ⇒ đưa vào ảnh v2 + câu
  hỏi «anh đánh 3 càng kiểu nào».
- **Ba công cụ cài dùng ba khung giờ cấm khác nhau** (V11287 K5d): `_v10997` 15:00–18:45 · hook Cursor 05:00–06:30 + 15:30–18:15 · Claude Code chưa có — không cái nào
  khớp QD-086 C7 ⇒ luật phiếu cài ghi giờ cấm đúng C7; cổng tự động là FU-441 (làm trước gói cài lớn).
- Kiểm cổng `_v11027` khoá luật theo mã `PRJ-…-001` ⇒ luật mới phải có ĐÚNG mã ở cả sáu mặt (vế «điều mới thiếu mặt thì chặn»).

## 4. Hướng xử lý và vì sao chọn

- Luật viết ở **cùng một văn bản** cho bốn mặt sửa tay (như `PRJ-EXPERIMENT-GATE-001`), chèn ngay trước `PRJ-INTERACTION-LEDGER-001` — không gom mục cũ, không đổi
  chỗ mục khác (CLAUDE.md «Luật sửa» câu 2–3). Hai mặt sinh lấy từ CLAUDE.md bằng `_v10925`.
- `ENFORCEMENT: SEMI` trung thực: máy kiểm được LUẬT có mặt đủ sáu mặt; việc TUÂN luật ở từng lần cài kiểm bằng phiếu trong thư mục phiên + mục 6 báo cáo; phần giờ cấm
  sẽ thành cổng máy ở FU-441.
- Phiếu cài **không thay** ảnh duyệt (QD-086 C4) — /choi v2 vẫn chờ anh xem ảnh.

## 5. Đã làm gì

- `docs/SO_TUONG_TAC_OWNER.md`: 2 dòng owner (01:00:15 · 01:05:58) + dòng CẬP_NHẬT bản này.
- `docs/OWNER_DECISION_LEDGER.json`: **QD-097** (`QD0612-1`) — nguyên văn + 6 điểm + kiem_code + gỡ về; `_v10920`: QD-097 🟢 khớp 1/1, không mục nào trôi.
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
  AGENTS.md · GEMINI.md («SÁU MẶT ĐỒNG BỘ») → `_v11027`: không mục nào mất, không điều mới thiếu mặt → `--chup` ghi luật mới vào sổ mục (từ nay xoá là bị chặn).
- Phép máy chỉ-máy-dev `web/backend/_v20261206_kiem_qd097.py` (+ `--thu-chan`).
- FU-441: ghi thêm — phiếu cài mục 2 dựa vào khung C7; cổng tự động cho cả ba công cụ làm TRƯỚC gói cài lớn.

## 6. Cổng kiểm

`KIEM_QD097=DAT` · thử chặn 42/42 · `_v10925` SÁU MẶT ĐỒNG BỘ · `_v11027` (không mất mục · không điều mới thiếu mặt) · `_v10920` 0 TRÔI (QD-097 🟢) · `_v11085` ·
`_v11088` · `_v11062 --kiem` · `_v10921_report_gate` ① ② — kết quả ghi trong thông điệp commit.

## 7. Vướng vấp

- Không có. (Ghi chú: phép kiểm chạy trên bản cũ TRƯỚC khi chèn cho TRƯỢT 6/6 mặt — đúng vế «trượt trên mã cũ» của RM-15.)

## 8. Gỡ về

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
`web/backend/_v20261206_kiem_qd097.py`; `git revert`.

## 9. Theo dõi tiếp

- FU-526 · UI0712-1 · ảnh /choi v2 + bảng kiểm đủ ca (nhãn đúng luật chấm · 6 ký hiệu · điện thoại · API lỗi · dữ liệu cũ · quyền) + phiếu cài — chờ anh duyệt · hạn 07/12.
- «Hai lựa chọn» + «3 càng kiểu nào» — mẫu 3 cách hiểu bằng số 05/12 (đang dựng) — chờ anh chọn.
- FU-524 · FU-525 · bản đồ đầu-cuối 12:00 hôm nay; đo tác động thật lên số FINAL 20:00.
- FU-521 · FU-233 · 07:05 hôm nay (MN) · MT/MB tối nay.
- FU-441 · KS0912-2 · cổng giờ cấm tự động cho ba công cụ — trước gói cài lớn · hạn 09/12.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 01:05:58 «ok em đòng ý khuyến nghị em tiến hành xử lý đi em» | `docs/SO_TUONG_TAC_OWNER.md` · QD-097 |
| `CODE_DID` | luật có mặt đủ sáu mặt × 6 mục (`KIEM_QD097=DAT`, thử chặn 42/42); 3 càng chấm «mọi giải» (database.py:4875–4895) | `_v20261206_kiem_qd097.py` |
| `DOC_SAID` | sáu mặt + QD-097 + FU-441 | CLAUDE.md § PRJ-INSTALL-CHECKLIST-001 … |

**Lệch:** nhãn «3 càng» trên /choi (`DOC_SAID` giao diện) ≠ luật chấm «lô 3 càng mọi giải» (`CODE_DID`) ⇒ sửa nhãn trong ảnh v2 + hỏi anh kiểu chơi (FU-526).

TanPhatAI cần làm: ghi QD-097 (duyệt 6 điểm) + luật PRJ-INSTALL-CHECKLIST-001 «phiếu cài 6 mục» vào bảng luật Notion (chỉ đọc — đồng bộ phía TanPhatAI); theo dõi ảnh /choi
v2 chờ owner duyệt, mẫu «hai lựa chọn», bản đồ 12:00; không có mã đường ra số đi trước tài liệu.
