# V11325 — Xem bài TanPhatAI 08/12 chiều: hồ sơ FU-539 từng dòng (trang thứ ba 5/5 · tác động rộng · thử sửa/gỡ trên bản chép 13/13) · ảnh FU-538 hai tình huống · xiên 2 ngày ghi đè · RL-114 (08/12/2026)

> Phiên: 08/12/2026 chiều · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): **REPORT_PROVEN** — chỉ đọc DB máy chủ + trang công khai; chạy thử trên BẢN CHÉP ở máy dev;
> không sửa DB máy chủ, không cài, không đổi luồng cào.
> Căn cứ: owner 08/12 ~14:05 «Xem dùm a» kèm bài TanPhatAI thứ hai — owner chỉ nói «xem dùm» ⇒ KHÔNG mở mã QD mới; chỉ làm phần CHUẨN BỊ trong quyền đã có (QD-100 +
> lời owner 06/12 ~23:55 «các mục còn lại em tự xử lý được cũng tiến hành luôn»).

## 1. Tóm tắt

> PRJ-SELECTION-WINDOW: bản này không tuyên bố hiệu quả bạch thủ hay xiên nào — chỉ đếm dòng dữ liệu lệch, món bị dính và ví dụ trước/sau.

| việc (theo bài TanPhatAI) | kết quả |
|---|---|
| FU-539 · đối chiếu nguồn có căn cứ | trang công khai thứ ba (xoso.com.vn) xác nhận giá trị hai nguồn **5/5**, không trang nào có giá trị DB; tiêu đề trang đúng đài + ngày. Không gọi là «nguồn chính thức» (trang tổng hợp) |
| FU-539 · rà tác động rộng | quét 96 bảng: FINAL · /choi (cả tiền theo nháy) · dự đoán · chấm điểm **không đổi** trong 5 miền-ngày; 6 bảng chẩn đoán giữ **bản chép** đuôi cũ (27 ô-bảng); 3 bảng shadow có 11 dòng chấm/tiền phụ thuộc số đổi; 122 mô-đun đang chạy đọc bảng kết quả (dữ liệu học, prompt…) |
| FU-539 · MB 19/11 | bạch thủ MB ∈ đuôi ĐB MT cùng ngày 23/130 ngày (17,7%) so với nền 2,4%; MB 19/11 không có cả 83 lẫn 93 ⇒ nếu chọn 93 vẫn trượt — CHƯA chứng minh 83 do đuôi sai |
| FU-539 · chạy thử sửa/gỡ trên bản chép | **13/13 ĐẠT** — sửa qua đúng hàm ghi đang phục vụ (có chốt); chỉ đúng giải lệch đổi; mọi thứ khác băm y nguyên; gỡ về trùng băm gốc |
| FU-539 · thiết kế đối soát D-1 + cào lần hai | D-1 chỉ cảnh báo, 7 nhãn, «thiếu nguồn / sai ngày / không kiểm được» không coi là sạch; cào lần hai là phương án riêng, chưa đề nghị |
| FU-538 · ảnh hai tình huống | thiếu đài + đính chính sau khi dò — TRƯỚC/SAU dựng bằng chính trang + hàm thật; phép máy **6/6** — **chờ anh duyệt ảnh** |
| xiên 2 ngày ghi đè (FU-540) | 19 ngày ghi đè từ 01/08 · 8 ngày xiên 2 sẽ đổi cặp · 0 ngày đổi trạng thái — câu hỏi sản phẩm, anh quyết lúc nào cũng được |
| RL-114 | rút lại câu của em «đổi xiên 2 … trộn thêm một biến vào phép đo» (FU-183 chỉ đọc bạch thủ) — ghi chú đúng chỗ gốc, thử chặn 3/3 |

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~14:05 | *"Xem dùm a"* — kèm bài TanPhatAI thứ hai (nguyên văn: `evidence/BAI_TANPHATAI_0812_CHIEU_NGUYEN_VAN.md`) | YÊU_CẦU |
| 08/12 ~11:32 (còn hiệu lực) | *"Xem xử lý tiếp đi em"* — QD-100 (7 điểm) | YÊU_CẦU |

Bài TanPhatAI tự ghi «Em chưa gửi trực tiếp chỉ thị này cho agent» và owner chỉ nói «xem dùm» ⇒ agent không coi khối «Chỉ thị đề xuất» là chỉ thị owner; làm phần chuẩn bị,
mọi việc đổi máy chủ / dữ liệu chính thức vẫn chờ owner duyệt + phiếu cài.

## 3. Đào bới / phát hiện

> PRJ-SELECTION-WINDOW: mục này không tuyên bố hiệu quả — đếm dòng, bảng, ngày.

- **Đối chiếu bài TanPhatAI với số liệu kho:** «7 khớp một nguồn · 1 lệch một nguồn» đúng; cả 8 đều ngày 05/12 và đều do trang lưu trữ xskt 05/12 trả kết quả 04/12
  (đã ghi ở V11324) — không phải lỗi DB. «Một số số nháy đã thay đổi» đúng ⇒ đã rà thêm (dưới).
- **Trang thứ ba** (`q2/nguon_thu_ba_fu539.py`): xoso.com.vn — 5/5 trang HTTP 200, tiêu đề đúng đài + ngày, thấy giá trị DB 0 lần, giá trị hai nguồn 1 lần.
  Chưa đối chiếu công bố gốc của công ty XSKT từng tỉnh.
- **Tác động rộng** (`q2/tac_dong_rong_fu539.py`, DB máy chủ chỉ đọc, 96 bảng có cột ngày + miền):
  - FINAL: 0 món chứa số đổi trạng thái (S) hay số chỉ đổi số nháy (N) · /choi: 5/5 miền-ngày có số, 0 dính S/N · dự đoán / chấm điểm:
    `hit_count` = số lượng số trúng (`database.py:1052`) — 0 dòng có số thuộc S.
  - bản chép đuôi kết quả: 27 ô-bảng ở 6 bảng chẩn đoán (candidate_drop_stage_daily · experimental_preview_shadow · output_policy_replay_daily · shadow_daily_comparison · shadow_results · strongest_vs_final_conversion_daily) — sửa bảng gốc KHÔNG tự sửa chúng; phép lọc bắt nhầm
    `predictions.analysis_text` 3 ô (văn bản phân tích viết trước giờ xổ — RM-09: phân loại, không đếm thô).
  - dòng shadow có số ứng viên thuộc S: 5 · thuộc N ở bảng có cột nháy/tiền: 6.
- **Bản đồ điểm đọc** (`q2/ban_do_doc_ket_qua.py`, RM-20): bao đóng import của `main.py` + `scheduler.py` + tệp crontab gọi ⇒ 122 mô-đun / 461 dòng nhắc bảng
  kết quả (đặc trưng ML, prompt AI, combo-super, bộ lọc, chấm tiền, /choi, nhiều lane shadow) — lượt đọc sau mỗi ngày sai đã thấy số sai; không sửa ngược quá khứ.
- **MB 19/11:** bundle MB ghi 17:31:21, sau dòng Bình Định sai 80 giây; 23/130 ngày (31/07 → 07/12)
  bạch thủ MB nằm trong đuôi ĐB MT cùng ngày, nền 2,4% (RM-18); MB 19/11 có 83: 0 nháy · 93: 0 nháy.
- **Chạy thử sửa/gỡ** (`q2/thu_sua_go_fu539.py`, bản chép ảnh chụp 08/12 06:35, 5 dòng trùng DB máy chủ từng trường): 13/13 ĐẠT. Hàm ghi là
  «INSERT OR REPLACE» ⇒ 5 dòng nhận id mới + giờ ghi = lúc sửa (giờ gốc giữ trong ảnh trước).
- **FU-538** (`fu538/anh_fu538.py`): K1 thiếu đài — mã đang chạy vẫn chấm + tính tiền trên 2/3 đài; đề xuất hiện «chưa đủ đài 2/3» · K2 đính chính thật (19/11 · 21/11) —
  dấu + tiền không đổi, có vết · K3 đính chính GIẢ LẬP (2026-12-07 MT Thừa Thiên Huế Giải sáu 7876 → 7877) làm số 76 ✓ → ✗,
  đề xuất ghi «trước đính chính» · K4 mọi dòng khác giống hệt · K5 dữ liệu thật không bị bắt nhầm · K6 ảnh dựng đủ.
- **Xiên 2** (`chi_thi_0812/xien2_ngay_ghi_de.py`): phép dò xiên 2 khớp trạng thái đang lưu 129/129 bundle MN; 19 ngày ghi đè ·
  8 ngày đổi cặp · 0 ngày đổi trạng thái. Số ngày rất nhỏ ⇒ chưa được phép kết luận cách nào hơn (RM-04).
- **RL-114:** đọc mã `_v10918_override_watch.compute_view` (phép đo FU-183) — chỉ đọc `bach_thu`, không đọc xiên 2 ⇒ câu em ghi ở V11322 sai (mục 7).

## 4. Hướng xử lý và vì sao chọn

- Không tự sửa 5 dòng: dữ liệu chính thức — chỉ dựng hồ sơ + chạy thử trên bản chép để anh duyệt đúng phạm vi (TanPhatAI khuyến nghị cùng hướng).
- Rà tác động bằng DỮ LIỆU (quét mọi bảng có ngày + miền) chứ không chỉ đọc mã: bảng nào giữ bản chép / dòng nào dính số đổi thì thấy ngay.
- Ảnh FU-538 dựng bằng chính trang + hàm thật trên DB tạm (không vẽ tay) để anh thấy đúng thứ sẽ hiện; chưa cài vì giao diện phải có ảnh duyệt (QD-086 C4).
- Câu xiên 2: tách khỏi FU-183 sau khi đọc mã — mở FU-540 để câu hỏi không trôi.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| hồ sơ FU-539 | bảng V11324 (2 nguồn) | `q2/HO_SO_FU539.md` — từng dòng, mức tin cậy, tác động, thử sửa/gỡ, D-1, cào lần hai | V11325 | các phép dưới |
| trang thứ ba | — | `q2/nguon_thu_ba_fu539.py` | V11325 | 5/5 |
| tác động rộng | soi 5 nhóm bảng | `q2/tac_dong_rong_fu539.py` — 96 bảng + MB | V11325 | — |
| bản đồ điểm đọc | — | `q2/ban_do_doc_ket_qua.py` | V11325 | — |
| thử sửa/gỡ | — | `q2/thu_sua_go_fu539.py` + ảnh trước 5 dòng | V11325 | 13/13 (thử chặn T7a · T7b) |
| ảnh FU-538 | chưa có | `fu538/anh_fu538.py` ⇒ `anh_fu538.png` + bản đề xuất (chưa cài) | V11325 | 6/6 |
| xiên 2 | câu hỏi không ví dụ | `chi_thi_0812/XIEN2_NGAY_GHI_DE.md` | V11325 | phép dò 129/129 |
| RL-114 | câu sai ở V11322 | ghi chú đúng chỗ (kho riêng 2 · công khai 2) + sổ rút lại | V11325 | thử chặn 3/3 |

## 6. Cổng kiểm

- Không cài, không sửa DB máy chủ. `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- **RL-114 — em nói sai ở V11322:** «đổi xiên 2 bây giờ sẽ trộn thêm một biến vào phép đo đó» — phép đo FU-183 không đọc xiên 2. Đã rút lại đúng chỗ (4 tệp) + sổ rút lại.
- Phép lọc «bản chép đuôi» (≥ 80% số đuôi trong một ô) bắt nhầm văn bản phân tích của model — đã phân loại tay; hồ sơ bản nháp ghi «25 + 5», sửa thành
  «27 + 3» trước khi ghi.
- Chú thích ảnh FU-538 bản đầu gọi sai «dòng thứ tư» — sửa, dựng lại.

## 8. Gỡ về

- Không đổi gì đang chạy. Gỡ = revert commit (hồ sơ · ảnh · RL-114 · FU-540).

## 9. Theo dõi tiếp

- **Chờ anh — FU-539 (hạn 10/12):** (a) sửa 5 dòng — phiếu cài riêng, sau 18:45 · (b) đối soát D-1 chỉ cảnh báo — duyệt thiết kế rồi em dựng + thử chặn ·
  (c) cào lần hai — chưa đề nghị.
- **Chờ anh — FU-538 (hạn 13/12):** duyệt ảnh `evidence/anh_fu538.png` (thiếu đài + đính chính) và chọn nơi để sổ đính chính (bảng DB mới hay tệp) — có ảnh duyệt mới
  viết mã thật + phiếu cài.
- **Chờ anh — FU-540:** xiên 2 ngày ghi đè theo hạng 1 + 2 (như nay) hay chứa bạch thủ đã ghi đè.
- Phát lại lượt 17:30 MB ngày 19/11 (phản thực tế) nếu anh cần biết chắc — cần môi trường ML trên bản chép.
- Q12: trình trước/sau + tác động + phép kiểm cho A1 và D4 (nhãn · strength · phiếu) — hạn 13/12.
- 16:50 · ~17:46: Q3 / Q11 từng miền; sau 18:45 đợt cài tối nếu đủ điều kiện («đã cài» tách «đã chạy thật»).

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~14:05 «Xem dùm a» kèm bài TanPhatAI (không có lời «xử lý») | `SO_TUONG_TAC_OWNER.md` · `evidence/BAI_TANPHATAI_0812_CHIEU_NGUYEN_VAN.md` |
| `CODE_DID` | phép đo FU-183 chỉ đọc `bach_thu` · hàm ghi kết quả «INSERT OR REPLACE» (id + giờ ghi mới) · `compute_view` chấm khi cờ = 1 và có ≥ 1 đài | `_v10918_override_watch.py` · `database.py:2370` · `_v10877_choi_history.py:138` |
| `DOC_SAID` | V11322 `DOI_CHIEU_SAN_PHAM_QD.md`: «đổi xiên 2 … trộn thêm một biến vào phép đo đó» — LỆCH `CODE_DID` ⇒ RL-114 | `docs/SO_RUT_LAI.json` RL-114 |

TanPhatAI cần làm: ghi V11325 — FU-539 hồ sơ từng dòng (trang thứ ba 5/5, tác động rộng, thử sửa/gỡ trên bản chép 13/13, thiết kế D-1)
vẫn chờ owner; FU-538 ảnh chờ owner duyệt; mở FU-540 (xiên 2 ngày ghi đè — câu hỏi sản phẩm); RL-114 (câu «trộn thêm một biến vào phép đo» của V11322 sai); không mở QD
mới; không có mã đi trước tài liệu.
