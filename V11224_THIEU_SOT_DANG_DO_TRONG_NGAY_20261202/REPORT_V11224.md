# V11224 — Gói «thiếu sót / dang dở» trong ngày (owner 02/12 10:04:05): khung đầu /monitoring hết báo động giả · route xem hết ghi DB · VIF đúng thước · khoá phía máy chủ (ổ cắm official · xoá luật · chạy tay dự đoán · prediction_mode) · trang Cài đặt lưu nguyên lô · combo hết lỗi nhãn lý giải · bộ kiểm hết xanh giả · quy ước giờ thứ năm

> **Phiên bản:** V11224 (kho riêng — commit «V11224: …» nhánh làm việc) · **Ngày:** 02/12/2026 10:04 → ~11:30 ICT ·
> **Tầng (RM-12):** `DEPLOYED` (một restart 02/12 10:46:55) — `RUNTIME_PROVEN` chờ: tối 02/12 (bộ kiểm hợp đồng 20:45) + sáng 03/12 (khung đầu /monitoring giai đoạn sáng).
> **Bằng chứng:** `evidence/` (bản lọc).

## 1. Tóm tắt

- Owner hỏi 10:04:05 các thiếu sót / dang dở có xong hết trong ngày không. Trả lời thẳng: **không xong HẾT được** (sổ còn 190 mục treo, 120 quá hạn từ tháng 8);
  kiểm kê **39 mục mở** từ FU-462: 11 chờ lượt chạy thật · 5 cần owner quyết · 2 theo lịch · 21 agent tự làm. Phần agent làm được trong ngày: V11223 (việc vận hành
  máy chủ) và **bản này**.
- **Đã sửa và cài (chạy khô 10/10 trên bản sao, mã cũ vs mã mới cùng DB, một restart):**
  khung đầu /monitoring hết «Thiếu dữ liệu Model» giả mỗi sáng · chuỗi trượt không đếm ngày chưa xổ · thanh scheduler + thẻ «Latest» trang Cài đặt hiện lần CHẠY
  thật theo giờ VN · route xem độ tươi ML hết ghi DB · bỏ VIF 2,92 mượn sai thước · khoá phía máy chủ: ổ cắm đổi official, xoá luật, chạy tay dự đoán, Reload/Retrain
  trong khung cấm, `prediction_mode` · trang Cài đặt lưu nguyên lô (hết ghi dở nửa lô) + nhãn theo đội AI hiện hành · combo-super hết lỗi nhãn lý giải (số không đổi:
  phát lại 21/21) · bộ kiểm hợp đồng hết đòi hàng bóng khi máy bóng đã dừng · hai bộ kiểm hết xanh giả · quy ước giờ thứ năm vào đủ sáu mặt luật.
- **Hệ quả cần owner quyết (FU-507):** hết báo động giả thì khung đầu /monitoring hiện báo động THẬT đang bị che — chuỗi trượt bạch thủ MN 6 ngày (luật §36G cũ
  «5 ngày ⇒ đỏ, owner quyết HOLD/ROLLBACK/RESET»). Theo QD-085 chuỗi này nằm trong dao động may rủi; agent không tự đổi luật.

## 2. Owner yêu cầu gì (nguyên văn)

| giờ (ICT) | nguyên văn | loại | trạng thái |
|---|---|---|---|
| 02/12 10:04:05 | *"giải pháp và các thực hiện các thiếu sót , hoặc dang dỡ thì sao em ? trong hôm nay xử lý xong hết không em"* | HỎI + YÊU_CẦU | đang làm theo kế hoạch trong ngày |

## 3. Đào bới / phát hiện

1. **Kiểm kê 39 mục mở** (bản mới nhất của từng mục trong sổ theo dõi) và phân nhóm — danh sách đủ ở mục 9.
2. **Khung đầu /monitoring (B1):** giai đoạn sáng mong 7 model không token (có `combo-no-token`, không thuộc roster official) nhưng đếm «đã có» theo roster official ⇒
   miền Trung / Bắc luôn «thiếu 1» ⇒ băng-rôn đỏ mỗi sáng. Đo trên bản sao: mã cũ báo thiếu `combo-no-token` ở MT/MB, mã mới không.
3. **Chuỗi trượt (B3):** ngày hôm nay chưa xổ (PENDING) bị đếm như ngày thua — MN mã cũ 7, mã mới 6.
4. **Thanh scheduler (B5) + thẻ «Latest» trang Cài đặt:** khớp cả dòng ĐĂNG KÝ LỊCH «… lúc HH:MM» ghi mỗi lần khởi động lại ⇒ «lần chạy gần nhất» thật ra là giờ
   restart; thẻ Cài đặt chỉ quét 300 dòng (job tuần rơi khỏi cửa sổ sau ~1 ngày); cả hai in giờ UTC. Mẫu dòng CHẠY lấy từ nhật ký thật 21 ngày.
5. **Route xem độ tươi ML (C1):** mỗi lần mở trang ghi 7 dòng vào bảng độ tươi (mã cũ trên bản sao: 4.655 → 4.662 dòng sau một lần gọi).
6. **VIF:** route đo «gan hội tụ» chia z cho √2,92 — hằng đo cho thước «16 model cùng một ngày», không phải thước một cặp mỗi miền-ngày (RM-21).
7. **Trang Cài đặt:** nút xoá hàng loạt luật đang tắt xoá vĩnh viễn (mất bằng chứng) · lưu khoá API ghi xong 3 khoá rồi mới gặp một khoá hệ thống không sửa được ⇒ trả
   lỗi sau khi đã ghi dở (tái hiện trên bản sao) · Reload / Retrain bấm được giữa chuỗi dự đoán · nút «Chạy Dự Đoán AI Ngay» sinh lại số chính thức ngoài lịch ·
   `prediction_mode` cho chọn hai giá trị không có trong mã (mã chỉ hiểu HYBRID / PURE).
8. **Combo-super:** một hằng chưa từng được khai báo ở phần lý giải ⇒ lỗi ⇒ phần lý giải rỗng ở các ngày luật kích hoạt (không ảnh hưởng số).
9. **Bộ kiểm hợp đồng `_v10861`:** máy bóng đã dừng ở G4 mà ngày nào cũng gắn «SHADOW_INCOMPLETE» ⇒ /monitoring tô đỏ giả.
10. **Hai bộ kiểm local (FU-503):** đổi lời gọi panel thành chú thích vẫn báo xanh — thử hai chiều chứng minh bản cũ mù.
11. **`training_history.created_at` (FU-479):** đo lại — dòng bộ ghi cũ (tới 26/07) là UTC, dòng bộ ghi từ V10952 là giờ VN; ba mặt luật đang xếp cả bảng vào «UTC».
12. **Bốn mục đóng có bằng chứng:** FU-467 (lane đã dừng ở G4) · FU-470 (G3b bị QD-086 C14 thay) · FU-472 (bộ đọc đã dừng ở G4) · FU-488 soát: chỉ là nhãn metadata,
    0 chỗ đọc — chưa sửa vì đụng writer bundle chính thức.

## 4. Hướng xử lý và vì sao chọn

- Sửa ĐÚNG gốc, không che triệu chứng; mỗi sửa có phép so mã cũ / mã mới trên cùng dữ liệu bản sao.
- Khoá phía MÁY CHỦ, không chỉ ẩn nút — ẩn nút mà route còn mở thì gọi thẳng vẫn chạy.
- Không sửa theo phỏng đoán: «6 ô trọng số không có tác dụng» chưa chỉ ra đúng 6 ô trong mã ⇒ chưa sửa, giữ mục theo dõi; luật §36G ⇒ hỏi owner.
- Cài ở khung hợp lệ gần nhất sau chạy khô (không đợi tối) — thay đổi combo chỉ là nhãn (số không đổi 21/21) nên không làm nhiễu kiểm sống Câu D chiều nay.

## 5. Đã làm gì (CODE_DID)

| mục | TRƯỚC | SAU | KIỂM |
|---|---|---|---|
| khung đầu /monitoring | băng-rôn «Thiếu dữ liệu Model» giả mỗi sáng · «MB red-line» viết cứng · ngày chưa xổ tính là thua · thanh scheduler = giờ restart, UTC | đếm theo tập đang mong · đúng miền · chỉ LOSE · lần CHẠY thật, giờ VN | chạy khô K2 |
| route xem độ tươi ML | ghi DB mỗi lần mở | chỉ tính | K3: +7 dòng ⇒ +0 |
| VIF route gan hội tụ | 2,92 mượn sai thước | 1 (không hiệu chỉnh cụm) + ghi chú | K4 |
| khoá phía máy chủ | ổ cắm official · xoá luật · chạy tay dự đoán · prediction_mode mở | 423 · 409 · 423 · khoá HYBRID | K5 · phép máy sổ quyết định (QD-084 · QD-085), thử hai chiều 4/4 |
| Reload / Retrain | chạy được giữa chuỗi dự đoán | 423 trong 05:00–06:30 · 15:00–18:45 | K6: 6/6 giờ giả lập |
| trang Cài đặt | lưu ghi dở nửa lô · nhãn cũ | soát cả lô trước khi ghi · nhãn theo đội AI hiện hành | K5 |
| thẻ «Latest» | 300 dòng, dòng đăng ký, UTC | lần CHẠY thật, giờ VN | K7 |
| combo-super | lý giải rỗng ở ngày luật kích hoạt | ghi mức cộng thật của luật | K8: số phát lại 25/11 → 01/12 cũ = mới 21/21, 0 lượt gọi hãng |
| bộ kiểm hợp đồng | đỏ giả hằng ngày vì máy bóng dừng | đọc cờ máy thử nghiệm | K9: 01/12 MN/MB ⇒ PASS |
| hai bộ kiểm local | mù trước chú thích hoá | bỏ chú thích một dòng trước khi đếm | 4 ca hai chiều |
| §55 sáu mặt luật | 4 quy ước giờ | 5 quy ước (thêm `training_history`) | đồng bộ sáu mặt · cổng sổ mục |

Cài: kiểm trước ĐẠT (10 tệp trên máy chủ đúng bản cũ đã soát, bản local đúng manifest chốt sau chạy khô) → tải 10 tệp → **một** restart 02/12 10:46:55 → PID mới · 24 job · 0 Traceback · trang quản trị chưa đăng nhập 401 · kiểm sau trên DB thật đạt (hết báo thiếu model giả · thanh scheduler giờ VN · route xem ghi 0 dòng · VIF 1 · ba khoá 423 / 409 / 423 · bộ kiểm hợp đồng hết đòi hàng bóng) · bộ sức khoẻ 14/14 OK · cổng sống QD-027 ĐẠT · 4 bảng khoá dòng cũ nguyên vẹn. Cùng phiên V11224b: 7 tệp giao diện tĩnh (không restart), mã HTTP các trang trước = sau.

## 6. Cổng kiểm

Chạy khô 10/10 · kiểm trước bộ cài · kiểm sau (chỉ đọc, mã đang phục vụ) · 4 bảng khoá dòng cũ nguyên vẹn · phép máy sổ quyết định thử hai chiều · đồng bộ sáu mặt ·
cổng sổ mục · cổng bốn mặt version · cổng commit · cổng báo cáo.

## 7. Vướng vấp

1. Regex bỏ chú thích NHIỀU dòng khớp từ một chuỗi `*.mdc` trong template JS tới dấu đóng cách 85.669 ký tự, nuốt cả khối làm mới 60 s ⇒ bộ kiểm đỏ giả trên trang
   sạch — đo ra nguyên nhân rồi đổi sang chú thích MỘT dòng (vẫn bắt đúng kiểu vi phạm FU-503).
2. Heredoc của shell làm hỏng chữ có dấu ⇒ script tự dừng ở phép kiểm, không ghi dở — chuyển sang tệp script.
3. Tệp trang Cài đặt dùng xuống dòng CRLF ⇒ chuỗi thay viết LF không khớp — cho script tự nhận kiểu xuống dòng.
4. Lại tự hẹn mốc cài muộn (19:30) khi đang trong khung hợp lệ — sửa ngay, cài trong khung sáng.

## 8. Gỡ về

Chép lại bản trước của 10 tệp (giữ sẵn trên máy chủ) + một restart — lệnh ở cuối đầu ra lượt cài (chi tiết vận hành ở kho riêng). Sổ: hoàn lại commit V11224.

## 9. Theo dõi tiếp

- **Chờ kiểm lượt thật (11):** nhóm Câu D (FU-485 · 486 · 489 · 490 · 491 · 492 · 505 · 506) — chiều 02/12 + sáng 03/12 · FU-484 cổng phiếu MB sau 17:58 · FU-475 G4
  hôm sau · FU-468 /choi.
- **Cần owner quyết:** FU-481 câu 14b · 14c · 15–27 · FU-497 trang /review (theo 14b) · FU-462 demo dọn dẹp · **FU-507 (mới):** giữ hay hạ báo động
  chuỗi trượt §36G.
- Ngoài ra hai mục vận hành / an toàn chờ owner (một mục owner đã hoãn) — chi tiết chỉ ở kho riêng.
- **Theo lịch:** FU-501 bản tin tháng 01/01 · FU-504 theo dõi gpt-oss tới 05/12.
- **Agent làm tiếp (ngày mai):** nhóm rút lại số cũ FU-466 · 473 · 480 · 482 · gói công cụ C8 (FU-477) · học lại an toàn FU-493 · 7 lỗi nhỏ miền/thứ/đài FU-494 · FU-478 ·
  FU-498 · FU-488 (khi sửa writer bundle) · FU-500 phần còn lại (6 ô trọng số + statistical_depth — đo trước) · FU-496 phần cần nền / định nghĩa.
- **Sổ quá hạn cũ (120 mục, phần lớn tháng 8):** rà từng mục có bằng chứng, không đóng hàng loạt — bắt đầu ngày mai.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 02/12 10:04:05 (nguyên văn mục 2) · 01/12 18:42:34 «tiến hành xử lý luôn nếu đã quyết» | `docs/SO_TUONG_TAC_OWNER.md` (kho riêng) |
| `CODE_DID` | 10 tệp (mục 5) + một restart | `evidence/cai_v11224_dau_ra.txt` · `evidence/chay_kho_v11224_out.txt` |
| `DOC_SAID` | CHANGELOG / SSOT / FOLLOW_UP V11224 · §55 sáu mặt · QD-084 / QD-085 phép máy mới | kho riêng |

**Lệch giữa các lớp:** `DOC_SAID` ≠ `CODE_DID` — ba mặt luật xếp `training_history` vào «UTC» trong khi bộ ghi từ V10952 ghi giờ VN (đã sửa) · nhãn /monitoring ghi
«z đã chia √VIF (VIF=2,92)» là đúng mã cũ nhưng sai thước (đã sửa cả mã lẫn nhãn) · trang Cài đặt ghi «Free-Model 04:00» trong khi lịch thật 05:00 (đã sửa).

TanPhatAI cần làm: đồng bộ V11224 (FU-495 · 500 · 502 · 503 · 474 · 479 · 467 · 470 · 472 · 488 · 496 · 507) vào sổ của TanPhatAI; theo dõi FU-507 (owner quyết §36G) và
kiểm sống sáng 03/12 (khung đầu /monitoring giai đoạn sáng không còn «Thiếu dữ liệu Model» do combo-no-token).
