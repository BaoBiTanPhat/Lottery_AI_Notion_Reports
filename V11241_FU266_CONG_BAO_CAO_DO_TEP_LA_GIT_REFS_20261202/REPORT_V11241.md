# V11241 — FU-266: cổng báo cáo dò tệp lạ trong `.git/refs` — công cụ local (02/12/2026)

> Phiên: 02/12/2026 ~13:58 → ~14:10 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **CODE_PUSHED** (công cụ local)

## 1. Tóm tắt

Ngày 12/08 Google Drive đẻ `desktop.ini` vào `.git/refs` của kho báo cáo; git đọc mọi tệp trong `refs` như con trỏ nên `git fetch` chết, và cổng báo cáo — vốn
kiểm «đã push» bằng con trỏ cục bộ `origin/main` — không biết. Bản này thêm vào cổng một phép rẻ, không cần mạng: có tệp lạ trong `.git/refs` (một trong hai kho)
⇒ cổng TRƯỢT. Thử chặn hai chiều đạt.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

## 3. Đào bới / phát hiện

1. Hiện cả hai kho không có tệp lạ trong `.git/refs`; `git fetch` chạy được.
2. Cổng tính «chưa push» bằng `git log origin/main..HEAD` — chỉ đúng khi con trỏ cục bộ không bị gãy.

## 4. Hướng xử lý và vì sao chọn

Không thêm `git fetch` / `ls-remote` vào cổng: cổng chạy cả trong hook commit, gọi mạng sẽ chậm và hỏng khi mất mạng. Dò tệp lạ là phép cục bộ, bắt đúng nguyên nhân gốc.

## 5. Đã làm gì (CODE_DID)

`web/backend/_v10921_report_gate.py`: `_refs_rac()` + dòng «tệp lạ .git/refs» + điều kiện đạt + `--thu-chan-refs`.

## 6. Cổng kiểm

    R1 kho sạch ⇒ tệp lạ [] (mong []) ✓
      R2 thêm desktop.ini ⇒ tệp lạ ['.git/refs/desktop.ini'] (mong 1) ✓
      R3 hai kho thật ⇒ tệp lạ không
      ✓ THU_CHAN_REFS=DAT
    T1 kho giả: thoát 0 ⇒ DAT
    T2 nối dây: hàm thật thoát 0 (mong 0) · hàm giả có tệp lạ thoát 1 (mong 1) ⇒ DAT
    THU_CHAN_V11241=DAT

## 7. Vướng vấp

Không áp dụng — không có vướng vấp trong bản này.

## 8. Gỡ về

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

## 9. Theo dõi tiếp

Không có việc treo từ bản này.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | cổng TRƯỢT khi có tệp lạ trong `.git/refs` | `evidence/thu_chan_refs_out.txt` |
| `DOC_SAID` | FU-266 (12/08) mô tả lỗ «xanh giả» | `docs/FOLLOW_UP_TRACKER.md` (kho riêng) |

**Lệch giữa các lớp:** không có chỗ lệch mới.

TanPhatAI cần làm: không có — FU-266 đóng.
