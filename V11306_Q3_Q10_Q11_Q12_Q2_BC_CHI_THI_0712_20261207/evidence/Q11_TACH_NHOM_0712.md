# Q11 — tách 15 mục theo TÁC ĐỘNG (chỉ thị 07/12 · QD-099 (g)) — bản 07/12/2026 12:3x

> Chỉ thị (owner chuyển ~11:13): «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện
> hành. Hai mục có thể đổi tính toán ở ca đặc biệt và mục thay quyền cấu hình: trình riêng ca ảnh hưởng, kiểm thử và rollback. Giao diện mới ngoài phần đã
> duyệt: trình ảnh trước. Không duyệt cả 15 mục chỉ bằng nhãn "không đổi số".» — Vị trí mã đọc từ bản đồ đầu-cuối (`ban_do/ban_do.json`, V11295–V11297),
> **phải đối chiếu lại dòng mã lúc sửa** (RM-10).

## Nhóm A — chỉ vết / nhật ký / nhãn ⇒ LÀM theo gate (8 mục)

| # | lớp | sửa gì | tệp (bản đồ) | phép kiểm trước–sau (bắt buộc, RM-15) | lịch |
|---|---|---|---|---|---|
| 1 | 2.11 | lưu THÊM strength gốc MB (trước trần 6,0) vào kết quả + vết; trần giữ nguyên | `gpt_analyzer.py:6502-6515` | phát lại 1 lượt MB: strength lưu · verdict · bundle **giống từng byte**; trường mới có giá trị gốc; prompt dump **giống băm** (prompt đóng băng QD-084/094) | đợt 1 — 08/12 ngày |
| 5 | 4.29 · 4.12 | vết bundle: top1_reason / danh sách rơi theo hạng 1 THẬT ngày ghi đè (FU-429) · nguồn giải lọc theo đội · bỏ nhãn `mt_rerun_post_mn_boost 1.15` đã chết | `main.py:10529-10740` (+ `10698-10702`) | phát lại bundle (công cụ `_v11210_phat_lai_bundle.py`): **5 thẻ giống từng byte**, chỉ khối vết đổi; ca ghi đè MN 07/11 · 11/11 · 14/11 tả đúng hạng 1 | đợt 1 — 08/12 ngày |
| 7 | 2.10 | nhánh sửa JSON cũng ghi vết như đường thường | `gpt_analyzer.py:6623-6680` (vết `6587-6594`) | thử riêng 1 câu trả lời bị cắt trên bản chép: có dòng vết; số/strength/nhãn như nhánh cũ | đợt 1 — 08/12 ngày |
| 8 | 2.06 · 3.08 | chữ nhật ký: «[CONTEXT_ONLY_V2] lane=shadow» / «[SHADOW-GATE ON]» in cho lượt OFFICIAL · «AI_wt» in số không dùng | `gpt_analyzer.py` (2.06) · `combo_super.py:1606` (3.08) | so dòng nhật ký trước–sau trên bản chép; prompt dump giống băm; combo phát lại giống từng byte | đợt 1 — 08/12 ngày |
| 9 | 1.21 | nhãn vết smart-ensemble ghi đúng cặp ML THẬT (đang ghi «meta/lstm» cho mọi cặp) | `scheduler.py:2894-2922` | phát lại smart-ensemble: 2 số giống từng byte, nhãn đúng cặp | đợt 2 — **sau** khi Q3 (K1b, cùng tệp scheduler.py) chạy tự nhiên đủ 3 miền |
| 14 | 3.21 | vết bundle ghi «verdict combo SKIP cố định do ngưỡng» (không đổi nhãn, không đổi hệ số) | `combo_super.py:2385-2416` | phát lại combo + bundle: số + hệ số giống từng byte | đợt 1 — 08/12 ngày |
| 15 | 1.30 | chữ nhật ký VERIFY_DEFERRED nói đúng (H2 đã nghỉ — không có lượt dò tự động) + F05 ghi cách dò tay | `scheduler.py:1697-1706` · `1714-1786` | thử 1 ca cổng không đạt trên bản sao: dòng nhật ký mới; không đổi nhánh chạy | đợt 2 — như mục 9 |

> ⚠ **RÚT LẠI — RL-109 (07/12/2026, V11311 · FU-535 · Q11 mục 14):** nguyên nhân của «verdict combo luôn SKIP» — «ngưỡng thiết kế cho 7–8 model (CHỐT cần ≥ 4–5 phiếu, combo chỉ có 3 nguồn) ⇒ verdict là hằng SKIP, không mang thông tin» · «SKIP cố định do ngưỡng cho 7–8 model» · «verdict SKIP cố định hạ trọng số phiếu» — **sai một nửa**. Đúng (mã `combo_super._get_adaptive_thresholds` + lý do verdict đã lưu): CHỐT cần ≥ 4–5 phiếu nên không đạt được với ≤ 3 nguồn — đúng; nhưng CHOT_HA cần ≥ 2–3 phiếu + strength ≥ 5,5–6,0 — **đạt được**. Đo 204 lượt combo 01/10–07/12 (ảnh chụp DB 07/12, chỉ đọc): 204/204 SKIP (quan sát «luôn SKIP» vẫn đúng); **136/204 lượt CHOT_HA đạt được về nguyên tắc**; 68/204 lượt không thể đạt vì ngưỡng phiếu > số nguồn của combo hôm đó; chỗ vấp: thiếu cả phiếu lẫn strength 166 · đủ phiếu nhưng thiếu strength 37 · thiếu phiếu nhưng đủ strength 1. Đo lại: `docs/phien_20261206/q10_q11/q11_dot1/do_nguyen_nhan_skip_combo.py`. Quyết định đã dựa vào: Q8 «giữ như nay, không đổi ngưỡng» — **giữ** (đổi ngưỡng là luật mới trên đường đóng băng QD-084, không vì «hằng SKIP»); Q11 mục 14 «vết ghi SKIP cố định» ⇒ đã đổi thành ghi chú **có điều kiện** trong lý do verdict combo (chỉ khi ngưỡng phiếu > số nguồn), cài 07/12 21:18. Chi tiết: sổ rút lại (kho riêng) RL-109.

Mỗi đợt: phiếu cài 6 mục (QD-097) · ngoài giờ cấm · một lần khởi động lại · kiểm trên thứ đang phục vụ · băm 4 bảng khoá · báo «đã cài» / «đã chạy tự nhiên»
riêng. **Vì sao tách đợt:** mục 9 · 15 sửa `scheduler.py` — cùng tệp Q3 cài tối 07/12; trộn vào thì phép «diff đúng 2 dòng K1b» của Q3 không còn sạch và
lượt tự nhiên 08/12 không tách được thay đổi nào gây ra gì.

## Nhóm B — CÓ THỂ ĐỔI TÍNH TOÁN ở ca đặc biệt ⇒ TRÌNH RIÊNG (chưa làm)

| # | lớp | ca ảnh hưởng | hôm nay | kiểm thử đề xuất | gỡ về |
|---|---|---|---|---|---|
| 2 | 2B.04 | guard thiếu mẫu Fix1 trả về sớm ⇒ bỏ luôn CONV/Fix5/Fix7 — chỉ khi model MỚI vào miền (< 3 mẫu) | roster hiện tại: **0 phiếu đổi** | ca < 3 mẫu + strength dưới ngưỡng ⇒ SKIP; ca đủ mẫu giữ nguyên từng byte (phát lại 30 ngày) | chép lại tệp cũ |
| 4 | 4.03 | watchdog MB 17:55 xét đủ theo roster (thay ngưỡng cũ) ⇒ quyết định KHI NÀO tạo bundle bù | ngày bình thường **không chạy nhánh** (MB_WATCHDOG 6/6 «already complete» 01–06/12) | 2 ca: thiếu bundle ⇒ tạo; đủ ⇒ không làm gì | chép lại tệp cũ |

## Nhóm C — QUYỀN CẤU HÌNH ⇒ TRÌNH RIÊNG (gộp FU-500, chưa làm)

| # | lớp | việc | kiểm thử đề xuất |
|---|---|---|---|
| 3 | 4.19 · 2.08 · 2.09 | trang Cài đặt / API không ghi được nhóm `official_connector` + khoá quy tắc prompt khi không có mã QD | lệnh ghi bị từ chối (403), đọc vẫn được; tài khoản admin vẫn vào trang |

## Nhóm D — GIAO DIỆN ⇒ ẢNH TRƯỚC (QD-086 C4, chưa làm)

10 (4.28 nhãn đồng thuận thẻ bạch thủ đếm nguồn độc lập) · 12 (1.27 nhãn /app «DĐ Ban Đầu — lúc 05:00» với MB) · 13 (3.23 nhãn lý giải combo) — dựng ảnh
trước–sau, owner duyệt rồi mới cài. **Mục 11** (/choi FU-526 · FU-532) đã duyệt + đã cài (QD-098 · QD-099).
