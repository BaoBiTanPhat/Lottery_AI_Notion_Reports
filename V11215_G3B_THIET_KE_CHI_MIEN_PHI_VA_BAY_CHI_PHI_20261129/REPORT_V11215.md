# V11215 — G3b «chỉ model miễn phí»: thiết kế + 2 phản biện xong (chưa chạy khô) · vá bẫy chi phí phép kiểm QD-061[3] · lane A/B ba tầng z +0,76

> **Phiên bản:** V11215 · **Ngày:** 29/11/2026 12:25 → ~14:05 ICT · **Repo riêng:** `00e315f` (+ `1d46bb8` lưu bản thiết kế đầy đủ) · **governance_seq:**
> 529 · **Quyết định:** thi hành QD-085 (G3b: chạy khô rồi trình) · **Tầng (RM-12):** thiết kế `REPORT_PROVEN`; vá phép kiểm QD-061[3] `CODE_PUSHED`
> (sổ quyết định, đã chạy bộ kiểm); runtime, roster, crontab VPS **không đổi**.

## 1. Tóm tắt

- **G3b đã có thiết kế tối thiểu:** chỉ cần đổi DỮ LIỆU registry cho 5 model trả phí (`RETIRED`, tức DỪNG HẲN theo §59) cộng 2 vá mã nhỏ; combo-super tự
  chạy bằng 4 model ML; mỗi miền còn **7 phiếu**. Nhưng nó đụng 16 phép sổ, luật §59, lane `/nghiem-thu`, ~15 đường shadow, và **số `/du-doan` sẽ đổi** ở
  một số ngày — nên phải chạy khô và để anh quyết.
- **Hai phản biện độc lập kết luận chưa được chạy khô:** 1 lỗi CHẶN + 8 NẶNG trong kế hoạch chạy khô phải vá trước.
- **Phát hiện và vá một bẫy chi phí:** phép kiểm QD-061[3] chạy một script ở chế độ gọi API thật mỗi lần kiểm sổ. Đo bằng lớp vỏ chặn mạng: máy dev chưa cài
  thư viện gọi model nên **0 lần ra mạng — chưa tốn đồng nào**; đã chuyển phép kiểm sang chế độ chỉ đọc.
- **Kết quả phụ:** lane A/B «prompt ba tầng» so với prompt official, 470 cặp: z +0,76 — không khác biệt.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn |
|---|---|
| 29/11 ~12:06 | *«Ok em tiến hành theo khuyến nghị dùm anh nhé. thật kỹ thật tỉ mỉ tinh gọn đi em»* (duyệt gói GỌN — G3b: chạy khô rồi trình) |
| 29/11 ~13:17 | *«khi nào xong có kết quả rõ ràng chi tiết , đề xuất hoàn hảo nhất báo anh nha em»* |
| 29/11 ~13:26 | *«ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»* |
| 29/11 ~13:4x | *«trang demo anh khong xem được toàn code không ah em không có giao diện ⏎ mật khẩu root là gi phải làm sao em? ⏎ Đợi sau 15h a mới quyết định nha em chờ có đầy đủ kết quả đã»* |

## 3. Đào bới / phát hiện

1. **Điểm chặn duy nhất cho mọi lượt gọi trả phí** là trường `status` trong `model_registry` (roster và phiếu đều theo nó). «Bỏ cờ output» một mình
   KHÔNG chặn được lượt gọi.
2. **Thay đổi tối thiểu:** 5 LLM đang bỏ phiếu ⇒ `RETIRED` + `output_eligible False`; tuỳ chọn thêm 3 model đã bỏ cờ (đóng luôn cửa khẩn cấp).
   Mô phỏng trên bản sao: phiếu 7/7/7, roster hợp lệ với danh sách rỗng ở 12/12 cặp miền × lớp, 0/96 lượt được uỷ quyền gọi.
3. **combo-super** không phải sửa mã (roster rỗng ⇒ top-3 trong 4 ML). Hiện nó tự gọi 1–2 model AI mỗi lượt (~2,4 lượt/ngày).
4. **Đính chính tiền đề:** combo-no-token không bỏ phiếu từ V10937 ⇒ sau G3b là 7 phiếu, không phải 8.
5. **Hai vá mã bắt buộc:** MB_WATCHDOG (không vá thì báo «incomplete» giả mỗi ngày) · nâng phiên bản roster.
6. **Sổ quyết định:** 16 phép trôi nếu không sửa cùng commit (14 biểu thức + 2 lệnh) · 4 phép xanh giả · QD mới thay một phần QD-013 · 025 · 048 · 080 ·
   081 · 084 (4, 6, 7) · 085 (RM-19). Phản biện đếm lại độc lập 87 quyết định: khớp.
7. **Người đọc bị đổi:** lane `/nghiem-thu` + DEHERD (khử bầy còn 2 họ; bạch thủ lane đổi 40/90 miền-ngày) · ~15 đường shadow/chẩn đoán · 5 model rời
   bảng xếp hạng · `/choi` MT/MB mất đầu vào AI · số `/du-doan` đổi bạch thủ ước khoảng MB 5/30 · MN 6/30 · MT 3/30 ngày.
8. **Kế hoạch chạy khô bị phản biện chặn:** 1 lỗi an toàn dữ liệu trong cách chép bản sao (CHẶN) · phép phụ thuộc giờ chạy · ngưỡng `incomplete_bundle`
   sai với mã (đếm sau cổng WR/BT) · phép `/choi` không dựng lại chuỗi · gỡ về thiếu 2 script · thiếu trần RAM trên VPS 3,9 GB không swap · 2 NẶNG về
   người đọc · 15 NHẸ. Bản tóm tắt: `evidence/g3b_tom_tat_V11215.md`.
9. **Bẫy chi phí QD-061[3]:** `_v11059_lane_ab_3tang.py` không tham số = chế độ gọi API thật (gọi thẳng hàm provider, không qua roster/cách ly), và bộ kiểm
   sổ chạy nó mỗi lần. Chạy khô: MN đi tới bước gọi provider (`DRY_OK`). Chạy nhánh thật trong lớp vỏ chặn mạng: 3 model dừng ở «package not installed»,
   **0 lần cố ra mạng** (`evidence/chan_mang_qd061_V11215.txt`). Bảng kết quả ở máy dev không có dòng nào sau 13/09 ⇒ không có lượt gọi thành công.
10. **Lỗi có sẵn (không do G3b):** combo-super NameError `MANUAL_RULE_BONUS` (meta rỗng 28/91 lượt) · «missing_row» báo đỏ buổi sáng · `SHADOW_INCOMPLETE`
    hằng ngày ⇒ `FU-474`.

## 4. Hướng xử lý và vì sao chọn

- **Không chạy khô khi kế hoạch còn lỗi CHẶN** — đúng kết luận phản biện; vá xong mới dựng, ngoài khung giờ dự đoán, dưới trần RAM.
- **Vá ngay bẫy chi phí** vì là lỗi rõ có bằng chứng, chỉ đổi phép kiểm (không đổi runtime), có giữ lệnh cũ để truy vết.
- **Không tự quyết thay anh** những điểm đổi số `/du-doan`, luật §59 và rời model khỏi giao diện.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | PHIÊN BẢN | KIỂM |
|---|---|---|---|---|
| thiết kế G3b | chưa có | thiết kế tối thiểu + 2 phản biện | V11215 | bản đầy đủ ở kho riêng `docs/g3b_20261129/` |
| phép kiểm QD-061[3] | chạy không tham số (gọi API thật) | `--report` (chỉ đọc), giữ `chay_lenh_cu` | V11215 | bộ kiểm sổ: QD-061 🟢 4/4 · 0 TRÔI |
| sổ theo dõi | FU-470 «đang thiết kế» | FU-470 cập nhật · FU-474 mới | V11215 | `_v11062_nang_version.py --kiem` ĐẠT (seq 529) |

## 6. Cổng kiểm

| cổng | kết quả |
|---|---|
| chạy nhánh thật lane A/B trong lớp vỏ chặn mạng | 0 lần ra mạng |
| `_v10920_decision_ledger.py` | QD-061 🟢 4/4 · «KHÔNG CÓ QUYẾT ĐỊNH NÀO BỊ TRÔI» |
| `_v11062_nang_version.py --kiem` | ĐẠT · seq 529 |
| `_v10921_report_gate.py` ① ② | xem `CONVERSATION_CONTEXT` mục 4 |

## 7. Vướng vấp

- Phiên bị ngắt giữa chừng; đợt thiết kế chạy tiếp bằng bộ nhớ đệm.
- Bản thiết kế thô có chi tiết hạ tầng ⇒ chỉ lưu kho riêng, kho công khai nhận bản tóm tắt.

## 8. Gỡ về

Phép kiểm QD-061[3]: chép `backups/OWNER_DECISION_LEDGER.json.pre_v11215` (kho riêng) — không khuyến nghị vì sẽ mở lại bẫy chi phí. Thiết kế G3b chưa áp
dụng nên không có gì để gỡ.

## 9. Theo dõi tiếp

| việc | ai chặn | ở đâu |
|---|---|---|
| FU-470 — vá kế hoạch chạy khô G3b rồi chạy, trình anh | agent | kho riêng `docs/FOLLOW_UP_TRACKER.md` · hạn 03/12 |
| FU-474 — lỗi có sẵn lộ ra khi soát | agent | như trên · hạn 15/12 |
| FU-469 — G2 dừng bộ máy thử nghiệm (đang phản biện) | agent | như trên · hạn 01/12 |
| FU-468 · FU-471 — Câu 1 và theo dõi giấy | **owner** (sau 15h) | như trên · hạn 03/12 |
| FU-463 — mật khẩu root | **owner** | kho riêng |

## 10. Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | duyệt G3b «chạy khô rồi trình»; đòi báo cáo chi tiết; quyết sau 15h | kho riêng `docs/SO_TUONG_TAC_OWNER.md` 29/11 |
| `CODE_DID` | phép kiểm QD-061[3] đi tới bước gọi API; 0 lần ra mạng ở máy dev; nay chỉ đọc | `evidence/chan_mang_qd061_V11215.txt` |
| `DOC_SAID` | QD-061[3] mô tả «Lane A/B có dữ liệu» — một phép KIỂM, không phải lệnh CHẠY | kho riêng `docs/OWNER_DECISION_LEDGER.json` QD-061 |

**Lệch:** `DOC_SAID` (phép kiểm dữ liệu) ≠ `CODE_DID` (lệnh chạy thật có gọi API) ⇒ sửa trong bản này.

**TanPhatAI cần làm:** ghi G3b «thiết kế xong, chưa chạy khô, owner quyết sau» (FU-470) và phép kiểm QD-061[3] nay chỉ đọc; mở theo dõi FU-474. Code đi
trước tài liệu: không — sổ và tài liệu cùng commit `00e315f`.
