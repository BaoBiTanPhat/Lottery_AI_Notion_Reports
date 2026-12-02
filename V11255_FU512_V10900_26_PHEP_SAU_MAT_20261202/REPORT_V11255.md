# V11255 — FU-512: bộ tự kiểm `_v10900` có 26 phép — sửa chữ «24 phép» ở sáu mặt quy tắc + PLAYBOOK (02/12/2026)

> Phiên: 02/12/2026 ~18:20 → ~18:35 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** (chỉ tài liệu) · số đếm **RUNTIME_PROVEN**

## 1. Tóm tắt

Lúc kiểm G4 «hôm sau» (V11254) thấy bộ tự kiểm 18:05 ghi 26 phép, trong khi sáu mặt quy tắc và PLAYBOOK vẫn ghi «24 phép» từ 08/08 (C25 · C26 thêm ngày 09/08).
Đếm lại bằng hai nguồn độc lập (máy + mã) đều ra 26 — sửa chữ ở đủ bảy nơi, sinh lại hai mặt sinh, cổng «không mất mục» đạt. Chỉ là chữ mô tả, không đổi luật nào.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

1. Bảng `v10900_consistency_guard` lượt 18:05 ngày 02/12: 26 `check_id` khác nhau (C1–C26).
2. Mã `_v10900_consistency_guard.py`: 26 số phép C1–C26, không thiếu số; mọi `check_id` máy ghi đều có nguyên văn trong mã. Tên khác trong mã là nhãn nhóm trong chú
   thích (`C10_C11_freeze` …) và `C1_final` — dòng lỗi dự phòng khi không đọc được mốc FINAL, không phải phép thứ 27.
3. Chữ «24 phép» ở bảy nơi: `CLAUDE.md` §55 · `AGENTS.md` · `GEMINI.md` · `.cursorrules` · `.AGENT.md` · `.Antigravityrules.md` · PLAYBOOK §1. Nơi khác còn chữ
   «24 phép» là lịch sử (SSOT § V11037 · sổ tương tác 08/08 · đúc kết 27/11 «mỗi lần đọc ~24 phép» là chuyện khác) — để nguyên.
4. Đúc kết toàn hệ 30/11 đã thấy đúng lệch này và xếp vào danh sách «câu luật / tài liệu nói khác mã — cần anh duyệt sửa»; QD-086 (01/12) không có câu nào về danh
   sách đó. Xem mục 4.

## 4. Hướng xử lý và vì sao chọn

Sửa ngay vì đây là con số MÔ TẢ mã đang chạy, có bằng chứng máy, không phải luật — cùng loại V11037 đã tự sửa «16 → 24» ngày 08/08; hỏi owner một con số đếm được là
đúng loại câu hỏi owner không muốn (§56). Chỉ sửa đúng câu này; các câu khác của danh sách 30/11 (Notion «đứng đông 01/08», CHANGELOG V10800 «4/6 tuần» …) KHÔNG
đụng. Sửa `CLAUDE.md` trước rồi sinh lại hai mặt sinh — đúng quy trình sáu mặt.

## 5. Đã làm gì (CODE_DID)

- `CLAUDE.md` §55: «24 phép» → «26 phép» + một dòng ghi C25 · C26 thêm 09/08 · `.cursorrules` · `.AGENT.md` · `.Antigravityrules.md` · PLAYBOOK §1: «24» → «26».
- `AGENTS.md` · `GEMINI.md`: sinh lại bằng `web/backend/_v10925_rule_sync_check.py`.
- `docs/phien_20261202/fu512/dem_phep_v10900.py` — đếm hai nguồn (chỉ đọc).

## 6. Cổng kiểm

    KQ_FU512: may=26 ma=26 khop=CO
    _v10925_rule_sync_check --check: SÁU MẶT ĐỒNG BỘ · MỌI .mdc ĐỀU ĐƯỢC TỰ NẠP · KHÔNG CÒN FILE CHẾT
    _v11027_so_muc_quan_tri: Không mục nào biến mất · không điều mới nào thiếu mặt.

Bằng chứng: `evidence/dem_phep_v10900_out.txt` · `evidence/rule_sync_check_out.txt` · `evidence/so_muc_quan_tri_out.txt`.

## 7. Vướng vấp

Bộ đếm lần đầu báo `khop=KHONG` do mẫu tìm tên chỉ nhận chữ thường (cắt `C15_cot_khai_VN_…`) — sửa mẫu rồi chạy lại; số đếm không đổi.

## 8. Gỡ về

`git revert` commit của bản này (bản trước của năm tệp sửa tay giữ ở kho riêng).

## 9. Theo dõi tiếp

Không có việc treo từ bản này — FU-512 đóng.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | bộ tự kiểm chạy 26 phép | `evidence/dem_phep_v10900_out.txt` |
| `DOC_SAID` | sáu mặt + PLAYBOOK ghi «24 phép» (từ 08/08) | bảy tệp nêu ở mục 3 |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — đã sửa ở bản này.

TanPhatAI cần làm: ghi nhận bộ tự kiểm `_v10900` có 26 phép (C1–C26); FU-512 đóng.
