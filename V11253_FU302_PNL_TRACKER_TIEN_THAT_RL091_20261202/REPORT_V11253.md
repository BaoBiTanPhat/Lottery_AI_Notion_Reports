# V11253 — FU-302: sổ /pnl-tracker là tiền THẬT — RÚT LẠI RL-091 tại chỗ gốc; kế hoạch «gắn nhãn mô phỏng» bỏ (02/12/2026)

> Phiên: 02/12/2026 ~17:20 → ~17:45 ICT · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): số đo **RUNTIME_PROVEN** (chỉ đọc DB máy chủ) · chỉ tài liệu ·
> không in số tiền của owner

## 1. Tóm tắt

FU-302 (từ 06/08) định gắn nhãn «mô phỏng — không phải tiền thật» cho `pnl_daily_summary` và trang /pnl-tracker, dựa trên câu «P&L 100% mô phỏng». Soát lại
thì câu đó SAI: ba bảng `pnl_daily_*` là **sổ cược THẬT nhập tay** trên /pnl-tracker (28 lệnh MN/MT 07/05 → 20/05/2026 + lệnh vốn 10/05), chỉ route admin
ghi. Tài liệu sau này đã ghi đúng (CHANGELOG V11190 · đúc kết tiền 29/11) nhưng chưa ai rút ở chỗ gốc. Bản này rút lại tại 6 chỗ (RL-091) và đóng FU-302
mà **không** làm kế hoạch cũ — làm thì dán nhãn sai lên tiền thật.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU |

Không có lời owner mới trong khoảng của bản này.

## 3. Đào bới / phát hiện

1. Đọc FU-302 hai khối: V11233 (việc còn lại: gắn nhãn mô phỏng) · V11008 (06/08: «`money_board_log` 114/114 và `pnl_forward_track_shadow` 1.242/1.242 đều
   `shadow_only=1`… `pnl_daily_summary` không có cột cờ» ⇒ «đổi cách gọi thành P&L_mô_phỏng trong mọi tài liệu/bảng»).
2. Đọc mã: `pnl_settlement.py` giữ bốn bảng (`pnl_capital_events` · `pnl_daily_bets` · `pnl_daily_settlements` · `pnl_daily_summary`); trang /pnl-tracker
   gọi `POST /api/admin/pnl/bets` để nhập lệnh — người ghi DUY NHẤT của `pnl_daily_bets` là `pnl_router.py:379` (route admin). Lịch cron máy chủ: dòng duy nhất có
   «pnl» là `_v10730_pnl_forward_track` — ghi bảng khác (`pnl_forward_track_shadow`), dừng 29/11.
3. Đọc DB máy chủ (chỉ đọc, không in số tiền): 2 lệnh vốn 10/05/2026 · 28 lệnh đánh MN/MT 14 ngày 07/05 → 20/05, 1 số/lệnh, 50 điểm · giờ nhập so với giờ xổ:
   **27/28 SAU xổ** (17 lệnh ghi ngày sau), 1 trước · 76 dòng chấm theo đài · 14 ngày tổng hợp.
4. Tài liệu đã nói đúng từ trước: CHANGELOG V11190 «Ví P&L chỉ có lượt chơi thật 07/05→20/05» · đúc kết tiền 29/11 (`docs/tong_ket_20261129/tien/tien.md`) A1–A7:
   «Sổ cược thật 14 ngày … anh chọn số, hệ tự chấm» · «27/28 nhập SAU giờ xổ ⇒ chỉ là lời anh (OWNER_SAID)». Mâu thuẫn với chữ V10980/V11009 còn nguyên ở chỗ gốc.
5. Chỗ gốc câu sai: CHANGELOG + SSOT § V11009 «Khác» «P&L 100% mô phỏng» · công khai V11009 §3.7 «Q11 — P&L 100% mô phỏng» + hàng FU-302 «cho mọi con số hiện
   có» · công khai V10980 «`pnl_daily_bets` 28 — đều là sổ đo» · FOLLOW_UP FU-302 (V11008) ô «phải làm».
6. KHÔNG rút: «Tiền thật = 0 đồng» của V10988 (05/08) — câu đó gắn với `money_board_log` (cờ shadow) và mốc dừng tiền thật 01/08 (QD-013), đúng như đã viết.
   Các bảng chỉ chép TIÊU ĐỀ FU-302 («Ký hiệu P&L_mô_phỏng») là tham chiếu, không khẳng định — để nguyên (RM-09). Tệp trích báo cáo trong
   `docs/tong_ket_20261129/gd06/` là bằng chứng của đợt soát 29/11 — không sửa.
7. Tái phạm: **RM-13** (đo hai bảng shadow rồi kết luận cho cả P&L) · cùng họ **RM-20** («không có cột cờ» ⇒ đoán là mô phỏng, không soát ai GHI bảng).

## 4. Hướng xử lý và vì sao chọn

Không hỏi owner: câu trả lời đã có trong tài liệu (CHANGELOG V11190 · đúc kết tiền 29/11 A1–A7) — §56. Không gắn nhãn «mô phỏng»: sổ là tiền thật. Rút lại đủ bốn
phần tại đúng chỗ gốc, dấu hiệu chọn hẹp (hai cụm câu sai) để không đụng tệp bằng chứng; ghi tên đúng của ba bảng vào SSOT.

## 5. Đã làm gì (CODE_DID)

- `docs/phien_20261202/kiem_chieu/fu302_pnl_tracker.py` — chỉ đọc bốn bảng `pnl_*` (số dòng · khoảng ngày · giờ nhập so với giờ xổ; số tiền chỉ in khi thêm
  `--tien`, không dùng trong bản này).
- `web/backend/_v11253_rut_lai.py` — RL-091: 6 ghi chú (CHANGELOG · SSOT · FOLLOW_UP · công khai V10980 · V11009 ×2) + sổ rút lại 90 → 91.
- Sổ: FU-302 → `CLOSED` (không làm kế hoạch cũ) · SSOT thêm dòng tên đúng của ba bảng.

## 6. Cổng kiểm

    KQ_FU302: lenh_von=2 lenh_danh=28 ngay=14 nhap_sau_xo=27 nhap_truoc_xo=1
    _v11085 trên bản đã chèn (V10980 · V11009): PRJ_RETRACTION=SACH
    _v11088 --tep (V10980 · V10988 · V11009, trước khi chèn): PRJ_WINDOW=SACH

Bằng chứng: `evidence/fu302_pnl_tracker_out.txt` · `evidence/rl_091.json`.

## 7. Vướng vấp

Kế hoạch ban đầu của phiên là «gắn nhãn mô phỏng» đúng như FU-302 ghi — dừng lại vì đọc mã thấy bảng do route admin ghi tay, rồi tìm thấy đúc kết tiền 29/11 đã
gọi đó là sổ cược thật. Nếu làm theo chữ FU-302 thì đã ghi sai lên tiền của owner.

## 8. Gỡ về

`git revert` commit của bản này ở cả hai kho (chỉ tài liệu) — không có gì trên máy chủ.

## 9. Theo dõi tiếp

Không có việc treo từ bản này — FU-302 đóng. Ba bảng `pnl_daily_*` giữ RETIRED (FU-254); muốn ghi tiếp sổ cược thật thì là quyết định của owner (QD-085 G5).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (mục 2) · 28 lệnh trên /pnl-tracker là lời owner ghi lại (27/28 sau giờ xổ) | `docs/SO_TUONG_TAC_OWNER.md` · `evidence/fu302_pnl_tracker_out.txt` |
| `CODE_DID` | chỉ route admin `POST /api/admin/pnl/bets` ghi `pnl_daily_bets`; không job nào ghi | `web/backend/pnl_router.py:379` · lịch cron máy chủ |
| `DOC_SAID` | V11009 «P&L 100% mô phỏng» · V10980 «`pnl_daily_bets` 28 — đều là sổ đo» ≠ V11190 «Ví P&L chỉ có lượt chơi thật» | CHANGELOG · SSOT · báo cáo công khai V10980 / V11009 |

**Lệch giữa các lớp:** `DOC_SAID` (04/08 · 06/08) ≠ `CODE_DID` (bảng do người ghi tay) — đã rút lại tại chỗ gốc (RL-091).

TanPhatAI cần làm: cập nhật FU-302 → `CLOSED` (không làm kế hoạch «gắn nhãn mô phỏng»); ghi nhận RL-091 — ba bảng `pnl_daily_*` là sổ cược THẬT nhập tay 07/05 → 20/05/2026.
