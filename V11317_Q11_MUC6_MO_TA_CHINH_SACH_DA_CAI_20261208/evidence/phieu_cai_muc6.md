# Phiếu cài — Q11 mục 6 (bản đồ 4.18 · FU-535 · QD-099 (g)): cột MÔ TẢ của 5 dòng `prediction_policies`

> PRJ-INSTALL-CHECKLIST-001 (QD-097): đủ 6 mục TRƯỚC khi cài. Bộ cài: `cai_q11_muc6.py` (kiểm trước · `--cai` · `--go-ve`).
> Căn cứ: chỉ thị owner chuyển 07/12 ~11:13 (QD-099 (g)): «Những sửa **thật sự chỉ là vết, nhật ký hoặc nhãn**, không đổi số/chấm/quyền: kiểm trước–sau,
> thực hiện theo gate hiện hành.»

## Thay đổi

| dòng | mô tả trước (nguyên văn) | mô tả sau (tóm) |
|---|---|---|
| single_pick | «Bạch thủ = top1 từ final aggregated ranking (combo-super)» | hạng 1 bảng FINAL (gộp mọi model chính thức), ghi đè V10640 MN; KHÔNG từ combo_super |
| two_pick | «Lô 2 số = top1+top2 từ final aggregated ranking» | bạch thủ + số cao nhất còn lại (ngày thường = hạng 1 + 2) |
| lo3_prefix | «Lô 3 số: tail=bạch thủ, prefix=chữ số đi chung nhiều nhất (frequency co-occurrence)» | chữ số đứng trước đuôi nhiều nhất trong 180 ngày; lỗi ⇒ chữ số đầu + 1; không ngưỡng 10 lần |
| xien2 | «Xiên 2 = cả 2 số trong cùng prediction đều hit» | hạng 1 + hạng 2 bảng FINAL (không theo bạch thủ ghi đè) |
| xien3 | «Xiên 3: top3 aggregated + quality gate (score[2] >= 40% score[0])» | như cũ + gate_threshold là tham số DUY NHẤT mã đọc (0,40) |

Mỗi mô tả mới có tiền tố «[Q11-6 · QD-099 · 08/12/2026 — mô tả theo mã thật; tham số không dùng là NHÃN]». Chỉ cột `description`; `parameters_json` ·
`policy_version` · `strategy` · `updated_at` GIỮ NGUYÊN.

## 1. Quyền

Ghi DB máy chủ: đúng 5 lệnh UPDATE cột `description` (có điều kiện = mô tả cũ nguyên văn). Không route, không quyền, không bảng khác. Không đọc dữ liệu admin.

## 2. Giờ cấm (QD-086 C7 · QD-097 mục 2)

Không ghi 05:00–06:30 · 15:00–18:45 · phút :04–:06 + tránh 19:58–20:30. Không đổi số ⇒ không ràng «chỉ sau 18:45». Bộ cài tự từ chối trong khung cấm.

## 3. Phép kiểm riêng (RM-15)

- Phép tĩnh trên `main.py` đang phục vụ (sha máy chủ = kho): bundle `SELECT policy_key, policy_version, strategy, parameters_json` — không đọc `description`; đúng một
  chỗ đọc bảng; xiên 3 đọc `gate_threshold` (mặc định 0,40) ⇒ sửa mô tả KHÔNG thể đổi 5 thẻ. (Kế hoạch Q11 ghi «phát lại 5 thẻ giống từng byte» — phép tĩnh này chặt
  hơn: chứng minh cho MỌI ngày, không chỉ ngày phát lại.)
- Bộ cài: trước ghi mô tả 5 dòng phải đúng «cũ» nguyên văn; sau ghi đúng «mới»; băm các cột khác GIỐNG HỆT trước/sau; gate xiên 3 đọc ra 0,40; số dòng ghi = 5.
- Không có trang / route nào đọc cột `description` (quét ngược 08/12: chỉ `main.py` khối Step 5 + công cụ cũ `_backfill_bundles.py` đọc 4 cột).

## 4. Điểm dừng

Mô tả hiện tại LẠ (không phải cũ / mới) · số dòng ghi ≠ 5 · cột khác đổi · gate ≠ 0,40 · lỗi DB ⇒ DỪNG, chạy `--go-ve`.

## 5. Gỡ về

Bộ cài sao 5 dòng (mô tả + băm cột khác) ra tệp JSON trên máy chủ trước khi ghi. `python docs/phien_20261206/q11_muc6/cai_q11_muc6.py --go-ve` trả mô tả cũ từ tệp sao
(~10 giây, không khởi động lại).

## 6. Kiểm sau cài (trên thứ đang phục vụ)

Đọc lại 5 dòng trên DB máy chủ ngay sau ghi (trong bộ cài). Không có «chạy tự nhiên» riêng: mô tả không nằm trên đường chạy nào (phép tĩnh mục 3) — bundle sáng 09/12
vẫn phải mang `policy_version_ref` cũ (v1_aggregated_top1) ⇒ đọc lại ở phép kiểm tự nhiên của đợt tối.
