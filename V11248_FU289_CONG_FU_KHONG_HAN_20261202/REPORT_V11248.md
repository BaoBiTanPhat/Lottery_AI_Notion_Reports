# V11248 — FU-289 phần 2: cổng commit chặn mục treo MỚI không ghi hạn — công cụ local (02/12/2026)

> Phiên: 02/12/2026 ~15:12 → ~15:20 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **CODE_PUSHED** (công cụ local)

## 1. Tóm tắt

Mục treo không ghi hạn không bao giờ bị báo quá hạn — vô hình vĩnh viễn (ngày 14/08 có 56 mục như vậy). V11242 rà xong 34 → 0; bản này dựng cổng để
con số 0 đứng được: commit nào đưa vào sổ một mục TREO MỚI không có hạn thì bị chặn. Cổng nối cả hai hook commit; thử chặn 4 ca đạt.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

1. FU-289 (14/08) ghi «Sau đó cổng chặn mục treo mới không có hạn» — phần cổng chưa từng được dựng.
2. Hook commit Claude Code có 11 cổng con, Cursor có danh sách riêng — cổng mới phải nối CẢ HAI (bài học FU-457: cổng chỉ nối một hook thì commit từ
   công cụ kia đi qua mà không bị soi).

## 4. Hướng xử lý và vì sao chọn

Đọc bằng ĐÚNG bộ đọc của sổ (`treo_items`) để hạn kế thừa y như cách sổ được đếm — không tự viết bộ phân tích thứ hai. So bản INDEX với HEAD: chỉ chặn
mục MỚI, để một mục cũ lỡ lọt vào HEAD không khoá cứng mọi commit về sau. Sổ không đổi trong commit ⇒ thoát ngay (0,3 s).

## 5. Đã làm gì (CODE_DID)

`web/backend/_v11248_cong_fu_khong_han.py` (cổng + `--thu-chan` + `--kho`) · `.claude/hooks/cong_git_commit.py` +1 cổng con · `.cursor/hooks/code_quality_guard.py` +1 cổng con.

## 6. Cổng kiểm

    ✓ (1) index = HEAD sạch
      ✓ (2) stage khối FU-999 không hạn ⇒ bắt
      ✓ (3) chỉ sửa bản làm việc, không stage ⇒ cho qua
      ✓ (4) HEAD đã có FU-998 ⇒ không khoá cứng; thêm FU-999 ⇒ chỉ bắt FU-999
    THU_CHAN_V11248=DAT

Sổ điểm danh hook (Claude Code): trước sửa 11 cổng con, sau sửa 12 — cả hai lượt đạt:

    2026-12-02 15:11:02	CONG_GIT_COMMIT	CHAY · phiên=c6dde3d1 · PID=21480 · 11 cổng con
    2026-12-02 15:11:18	CONG_GIT_COMMIT	DAT · 11/11 cổng con qua
    2026-12-02 15:11:35	CONG_GIT_COMMIT	CHAY · phiên=c6dde3d1 · PID=21480 · 11 cổng con
    2026-12-02 15:11:51	CONG_GIT_COMMIT	DAT · 11/11 cổng con qua
    2026-12-02 15:14:02	CONG_GIT_COMMIT	CHAY · phiên=c6dde3d1 · PID=21480 · 12 cổng con
    2026-12-02 15:14:18	CONG_GIT_COMMIT	DAT · 12/12 cổng con qua
    2026-12-02 15:14:19	CONG_GIT_COMMIT	CHAY · phiên=c6dde3d1 · PID=21480 · 12 cổng con
    2026-12-02 15:14:34	CONG_GIT_COMMIT	DAT · 12/12 cổng con qua

## 7. Vướng vấp

Không áp dụng — lượt hook 15:14:02 là hook THẬT chạy trên chính lệnh thử của phiên (lệnh có chữ «git commit»), cho thêm một bằng chứng nối dây.

## 8. Gỡ về

Chép bản `.pre_v11248` của hai hook (`cong_git_commit.py` · `code_quality_guard.py`, giữ ở kho riêng) về chỗ cũ (tệp cổng giữ lại vô hại).

## 9. Theo dõi tiếp

Không có việc treo từ bản này — FU-289 đóng.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | cổng chặn mục treo mới không hạn ở cả hai hook commit | `evidence/thu_chan_out.txt` · `evidence/hook_diem_danh_out.txt` |
| `DOC_SAID` | FU-289 (14/08) «sau đó cổng chặn mục treo mới không có hạn» | `docs/FOLLOW_UP_TRACKER.md` |

**Lệch giữa các lớp:** `DOC_SAID` hứa cổng từ 14/08 mà `CODE_DID` chưa có — nay đã có.

TanPhatAI cần làm: không có — FU-289 đóng.
