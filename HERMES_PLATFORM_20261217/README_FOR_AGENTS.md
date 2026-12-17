# H0104 — HERMES PLATFORM — GÓI BÁO CÁO CHO AGENT KHÁC PHÂN TÍCH (17/12/2026)

> Trạng thái: **bản staging trên máy Hermes** — chưa kết nối/đẩy GitHub được vì bản sao không có `gh` CLI, không có token GitHub, kho chính không có remote.
> Kho báo cáo công khai hiện có clone HTTPS read-only: `/root/Lottery_AI_Notion_Reports` → `https://github.com/BaoBiTanPhat/Lottery_AI_Notion_Reports.git`.

## 1. Nội dung gói
- `bao_cao/QUY_TRINH_VAN_HANH_VA_BAI_HOC.md` — quy trình vận hành + 8 bài học.
- `bao_cao/NHAN_XET_VA_DE_XUAT_SAU_BAO_CAO_CLAUDE_20261217.md` — nhận xét/đề xuất Hermes sau báo cáo webapp.
- `bao_cao/KET_QUA_5CUA_SO_VA_WEBAPP_20261217.md` — kết quả 5 cửa sổ 60 ngày (896 ô) + đối chiếu webapp bản sao.
- `bao_cao/BACKTEST_60NGAY_5AI_SANDBOX_20261217.md` — kiểm chứng 180 ô phương pháp 5 AI + baseline → gpt-oss.
- `bao_cao/KIEM_CHUNG_CUA_SO_3_VA_TONG_3CUA_SO_20261217.md` — cửa sổ 3 + tổng 3 cửa sổ.
- `bao_cao/SO_SANH_WEBAPP_BANSAO_3CUASO_20261217.json` — số liệu JSON đối chiếu.

## 2. Dữ liệu & giới hạn (quan trọng cho agent phân tích)
- Hermes Platform chỉ đọc kết quả xổ: `docs/hermes/HERMES_PLATFORM/data/hermes_platform.sqlite` (16.093 dòng).
- Không đọc `predictions`/`final_bundles` của webapp bản sao.
- Bản sao webapp khớp webapp thật 870/875 bundle đến hết 15/12; khác từ 16/12 do H0059 (bản sao tự sinh).
- Webapp thật (Claude Code xuất): W2–W5 720 ô sống sạch, P/L −68,85M, ROI −2,06% ≈ ngẫu nhiên (z≈0,00).
- W1 webapp 16/02–16/04: 92/144 bundle tạo sau giờ xổ → **bỏ khỏi so sánh sống**.
- `maj3_base` được chọn sau khi quét 17 phương pháp trên W3–W5 (in-selection); ngoài cửa sổ chọn (W1+W2) +73,0M, z≈1,1 — chưa đủ kết luận.
- Backtest 5 AI lùi ngày có thể bị rò rỉ kiến thức (`[CHƯA KIỂM]`); chỉ chạy sống realtime mới sạch.

## 3. Việc cần owner cung cấp để xuất GitHub
1. **Repo đích + nhánh** (repo hiện có `BaoBiTanPhat/Lottery_AI_Notion_Reports` hay repo mới/private?).
2. **Quyền ghi** (fine-grained PAT chỉ quyền `Contents: Read and write` cho repo đó — đặt vào file bí mật, không dán vào chat; hoặc owner đẩy từ máy dev; hoặc bật GitHub connector).
3. **Phạm vi công khai:** gói này **chưa gồm** báo cáo Claude Code đầy đủ vì có mục can thiệp admin/điểm yếu bảo mật (`BAO_CAO_CHINH.md` mục 3.3, `bang_chung/agent_code.md`) — nếu đưa cho agent khác đọc, nên dùng **repo private** hoặc bản đã lọc bảo mật.
4. Tên thư mục đích trên repo (đề xuất `HERMES_PLATFORM_20261217/`).
