# V11317 — Q11 mục 6 (bản đồ 4.18 · FU-535): mô tả 5 dòng `prediction_policies` nói đúng cách mã chạy — ĐÃ CÀI 07:08 (08/12/2026)

> Phiên: 08/12/2026 sáng · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **DEPLOYED** — ghi DB máy chủ (5 lệnh UPDATE cột `description`), đọc lại ngay; mô tả không nằm
> trên đường chạy nào (phép tĩnh) ⇒ không có «chạy tự nhiên» riêng. Căn cứ: QD-099 (g) (owner 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị TanPhatAI).

## 1. Tóm tắt

- **Lỗi (bản đồ 4.18 — DỮ LIỆU SAI NGHĨA):** bảng `prediction_policies` mô tả bạch thủ / lô 2 / xiên 2 «lấy từ combo_super», lô 3 «90 ngày, ≥ 10 lần, ±1» — mã KHÔNG
  chạy như vậy; ai đọc bảng sẽ hiểu sai nguồn số.
- **Đúng theo mã đang phục vụ** (đọc lại 08/12): bạch thủ = hạng 1 bảng FINAL (gộp phiếu mọi model chính thức; ghi đè V10640 MN) · lô 2 = bạch thủ + số cao nhất còn
  lại · xiên 2 = hạng 1 + hạng 2 (KHÔNG theo bạch thủ ghi đè) · lô 3 = đuôi bạch thủ + chữ số đứng trước đuôi nhiều nhất trong **180 ngày** (lỗi ⇒ chữ số đầu + 1; không
  ngưỡng 10 lần) · xiên 3 = top 3 khi điểm hạng 3 ≥ **0,40** × điểm hạng 1 — tham số DUY NHẤT của bảng mà mã đọc.
- **ĐÃ CÀI 07:08:41:** 5 dòng mô tả cũ ⇒ mới (tiền tố «[Q11-6 · QD-099 · 08/12/2026 — mô tả theo mã thật; tham số không dùng là NHÃN]»); mọi cột khác giống hệt
  (băm trước = sau); ngưỡng xiên 3 đọc ra 0,40. **Không đổi 5 thẻ** — bundle chỉ đọc 4 cột khác (phép tĩnh trên mã đang phục vụ).
- Cài sớm hơn lịch em tự đặt (09/12): thay đổi không nằm trên đường chạy nào, đã kiểm trước sạch ⇒ cài ở khung được phép gần nhất.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 07/12 ~11:13 | *"Xem và tiến hành xử lý dùm anh"* — kèm chỉ thị TanPhatAI (nguyên văn ở V11305) | YÊU_CẦU · XÁC_NHẬN |

Phần chỉ thị Q11 (nguyên văn — `chi_thi_0712/BAI_TANPHATAI_0712_NGUYEN_VAN.md` dòng 172): «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.»

Không có lời mới của owner trong phiên sáng 08/12.

## 3. Đào bới / phát hiện

- Đọc lại mã từng thẻ (RM-10): `main.py` «Step 5» chỉ `SELECT policy_key, policy_version, strategy, parameters_json` · đúng một chỗ đọc bảng · xiên 3 đọc `gate_threshold`
  (mặc định 0,40) · bạch thủ `ranked[0]` + ghi đè · lô 2 bạch thủ + số khác cao nhất · xiên 2 `ranked[0]`, `ranked[1]` · lô 3 `_generate_lo3_frequency` 180 ngày.
- Quét ngược người đọc cột `description`: không trang / route nào; công cụ cũ `_backfill_bundles.py` cũng chỉ đọc 4 cột.
- **Chính em suýt tạo tệp rác:** bản nháp bộ cài mở DB chế độ chỉ đọc mà thiếu tiền tố `file:` — SQLite sẽ coi «…db?mode=ro» là TÊN TỆP và tạo DB rỗng mới trên máy
  chủ; bắt được khi soát mã trước khi chạy, sửa trước lần chạy đầu (soát sau: 0 tệp lạ trong thư mục dữ liệu).

## 4. Hướng xử lý và vì sao chọn

- Chỉ cột `description` (đúng phạm vi mục 6 «chỉ cột mô tả; ngưỡng xiên 3 GIỮ»); `updated_at` không đổi — quy ước giờ của cột này chưa đo (§55: «bảng nào chưa rõ
  thì đọc giá trị thật trước»), nên không ghi thêm dấu giờ; dấu vết thay đổi nằm ở tiền tố mô tả + tệp sao trên máy chủ.
- UPDATE có điều kiện «mô tả hiện tại = mô tả cũ nguyên văn» ⇒ lỡ có người đổi trước thì ghi 0 dòng và bộ cài dừng.
- Kế hoạch Q11 ghi phép «phát lại 5 thẻ giống từng byte»; dùng phép tĩnh thay — chặt hơn (đúng cho MỌI ngày): bundle không đọc cột đã đổi.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| `prediction_policies.description` × 5 (DB máy chủ) | mô tả sai nghĩa (combo_super · 90 ngày · ≥ 10) | mô tả theo mã thật + tiền tố Q11-6 | V11317 · cài 07:08:41 | `cai_q11_muc6_cai_out.txt` CAI_Q11_MUC6=DAT |
| FU-535 | đợt 1a + 1b đã cài (mục 1 · 5 · 7 · 8 · 14) | + mục 6 đã cài | V11317 | khối FU-535 |
| công cụ | — | `cai_q11_muc6.py` (kiểm trước · `--cai` · `--go-ve`) · `phieu_cai_muc6.md` | V11317 | — |

## 6. Cổng kiểm

- Phiếu cài (PRJ-INSTALL-CHECKLIST-001 — trích): **quyền** 5 UPDATE cột mô tả · **giờ** 07:08 (khung được phép) · **phép kiểm riêng** phép tĩnh main.py + cũ/mới từng
  dòng + băm cột khác + gate 0,40 · **điểm dừng** mô tả lạ / số dòng ≠ 5 / cột khác đổi / gate ≠ 0,40 · **gỡ về** `cai_q11_muc6.py --go-ve` (tệp sao trên máy chủ) ·
  **kiểm sau cài** đọc lại DB máy chủ.
- `_v11085` · `_v11088` · `_v11027` · `_v11062 --kiem` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bản nháp bộ cài thiếu tiền tố `file:` ở chế độ chỉ đọc (mục 3) — sửa trước lần chạy đầu.

## 8. Gỡ về

- `python docs/phien_20261206/q11_muc6/cai_q11_muc6.py --go-ve` — trả 5 mô tả cũ từ tệp sao trên máy chủ (~10 giây, không khởi động lại).

## 9. Theo dõi tiếp

- **FU-535 còn:** đợt 2 (mục 9 · 15) cài tối 08/12 sau Q3 MB; chạy tự nhiên đợt 1a · 1b MT · MB chiều 08/12; nhánh ghi đè FU-429 chờ ngày thật.
- Bundle sáng 09/12 vẫn phải mang `policy_version_ref` v1_aggregated_top1 (không đổi) — đọc ở phép kiểm tự nhiên của đợt tối.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 07/12 ~11:13 «Xem và tiến hành xử lý dùm anh» + chỉ thị Q11 «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau, thực hiện theo gate hiện hành.» | `docs/SO_TUONG_TAC_OWNER.md` · QD-099 (g) |
| `CODE_DID` | bundle đọc 4 cột (không đọc mô tả); 5 mô tả DB đã đổi, cột khác giữ nguyên, gate 0,40 | `evidence/cai_q11_muc6_cai_out.txt` |
| `DOC_SAID` | bảng chính sách mô tả nguồn «combo_super» + lô 3 «90 ngày ≥ 10» ≠ mã ⇒ đã sửa | bản đồ 4.18 |

TanPhatAI cần làm: ghi FU-535 (Q11) — mục 6 ĐÃ CÀI 08/12 07:08: mô tả 5 dòng `prediction_policies` nói đúng cách mã chạy (chỉ cột mô tả, không đổi số); còn đợt 2
(mục 9 · 15) tối nay; không có mã đi trước tài liệu.
