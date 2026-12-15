# FU-539 — soát bốn mục theo chỉ thị anh chuyển 15/12 (tên đài thô · nguồn sai ngày · cào trùng lúc bổ sung · lịch nghỉ) + đầu vào thiếu

> Nguồn chỉ thị: bài phân tích anh dán kèm lời *«Xem xử lý tiếp nha em»* (15/12/2026 chiều), mục 2: *«audit nhánh tên đài thô, lịch nghỉ, nguồn sai
> ngày và trường hợp vừa cào vừa bổ sung … không dùng PASS của bộ đọc làm bằng chứng duy nhất»*. Mọi phép đo dưới đây **chỉ đọc** DB máy chủ
> (`mode=ro`), chạy 15/12/2026 13:5x–14:2x. Không sửa mã, không sửa dữ liệu. Ký hiệu nguồn: **[máy chủ]** đo trên DB máy chủ · **[mã]** đọc mã ·
> **[bộ thử]** bộ thử đã commit.

## Kết luận một dòng mỗi mục

| # | mục | kết luận | cần anh? |
|---|---|---|---|
| 1 | nhánh V5.3 so tên đài thô | **không thấy ghi đè** — nhánh này mới thêm đài đúng 1 ngày (28/03/2026, 5 tên, cả 5 đã quy chuẩn) [máy chủ]. Riêng dữ liệu có **1 dòng trùng danh tính từ 2021** (21/08/2021 MT có cả «Đắc Nông» lẫn «Đắk Nông») — có trước nhánh V5.3, không do nó | không (dòng 2021: chỉ báo, cấm tự xoá — QD-102) |
| 2 | nguồn trả trang sai ngày | **đã chặn từ V11342** — cả 3 nguồn × 3 miền đều so ngày in trên trang với ngày cần cào; lệch hoặc không đọc được ngày ⇒ bỏ nguồn đó lượt đó [mã]; bộ thử 32/32 gồm ca trang xskt «8/12» chứa bảng «01/09» [bộ thử] | không |
| 3 | vừa cào vừa bổ sung | chiều **job cào đang chạy → lượt bổ sung bỏ** và **hai lượt bổ sung chồng nhau → lượt sau bỏ** đã có ca thử (ca JC). Chiều ngược (**lượt bổ sung đang chạy → job cào bắt đầu**) **không có chốt** — chỉ xảy ra khi người bấm «Chạy ngay» tay đúng lúc đó; hậu quả nặng nhất là ghi cùng một dòng hai lần (khoá UNIQUE chặn dòng đôi) | tuỳ anh — đề xuất E1 |
| 4 | lịch nghỉ | cảnh báo cào (V11364) **không đọc lịch nghỉ** ⇒ **Tết 2027 MB sẽ báo «KHÔNG CÓ KẾT QUẢ» 4 ngày liền** (05–08/02/2027). Lịch nghỉ có sẵn trong mã **sai 10 ngày** ở 2025–2026 (ghi nghỉ nhưng MB vẫn xổ) [máy chủ] | **có** — đề xuất E2, hạn trước 04/02/2027 |
| 5 | MB/MT dự đoán khi miền trước còn thiếu đài | dấu vết **đã có** (`[UPSTREAM_COVERAGE]`, từ 12/04/2026): 494 lượt, **0 lượt thiếu** [máy chủ] — chưa từng xảy ra trong 8 tháng | không (đề xuất E3 tuỳ chọn) |

## 1. Nhánh V5.3 so tên đài thô

- **Cơ chế [mã]:** khi job cào chính chạy lại cho miền đã có một phần, nhánh V5.3 lọc đài mới bằng tên **thô** bộ cào trả (`r['station'] not in
  existing_stations`) rồi ghi bằng `save_lottery_result` — hàm này quy chuẩn tên rồi `INSERT OR REPLACE` theo khoá (ngày, miền, đài). Ghi đè chỉ
  xảy ra khi bộ cào trả một tên **chưa quy chuẩn** trùng (sau quy chuẩn) một đài đã có.
- **Đo [máy chủ]** (`soat_ten_dai_v53.py` ⇒ `soat_ten_dai_v53_out.txt`), 16.081 dòng kết quả 01/01/2020 → 14/12/2026:
  - P1 tên đã lưu chưa quy chuẩn: **1 dòng** — MT «Đắc Nông».
  - P2 trùng danh tính (≥ 2 dòng cùng ngày-miền quy về một đài): **1 ngày-miền** — 21/08/2021 MT có cả «Đắc Nông» và «Đắk Nông».
  - P3 nhánh V5.3 đã thêm đài: dòng nhật ký «🆕 Bổ sung … đài mới» chỉ có **ngày 28/03/2026** (2 dòng, 5 tên: TP. HCM, Long An, Bình Phước,
    Đà Nẵng, Đắk Nông) — **0 tên chưa quy chuẩn**.
  - Kết quả máy: `GHI_DE_V53=KHONG_THAY_DAU_HIEU` · `TRUNG_DANH_TINH_TRONG_DU_LIEU=1 ngày-miền (2021-08-21 MT)`.
- **Đọc đúng tầng:** lần chạy đầu em in một cờ gộp «CO_DAU_HIEU» — cờ đó bật vì dòng 2021, **không** vì nhánh V5.3. Đã tách thành hai dòng kết
  quả riêng (RM-09) trước khi ghi biên bản này.
- **Dòng trùng 2021:** một đài bị đếm hai lần trong một ngày cũ — dữ liệu học có thêm một đài trùng trong 1/2.511 ngày MT. Không sửa: QD-102 cấm ghi
  đè dữ liệu; muốn dọn thì cần mã quyết định riêng.

## 2. Nguồn trả trang sai ngày

- **[mã]** `scraper._ngay_trang` + `_bo_nguon_ngay` (FU-539c v2, V11342): minhngoc (MN·MT·MB) đọc ô «ngày» của từng bảng; xskt đọc dòng tiêu đề;
  xsdp đọc tiêu đề h1–h4 trước bảng. **Khớp** ngày cần cào ⇒ nhận; **lệch** ⇒ `NGAY_LECH`, bỏ nguồn; **không đọc được ngày** ⇒ `NGAY_CHUA_XAC_MINH`,
  bỏ nguồn. Lượt bổ sung đài thiếu dùng đúng `scrape_region` này (không đường tắt).
- **[bộ thử]** `chi_thi_1212/fu539c2/va_539c2_thu_out.txt`: 32/32 ca, có ca thật «trang xskt 8/12 chứa bảng MB ngày 01/09» và ca «mã vé MB không bị đọc
  thành ngày».
- **MB Hà Nội thứ Hai / thứ Năm:** tên đài MB đổi theo thứ nên phép soát lịch bắt được phần lớn trang cũ, trừ hai ngày cùng tên Hà Nội — chính chỗ đó
  phép so ngày trên trang chặn. Không thấy kẽ hở còn lại trong mã.

## 3. Vừa cào vừa bổ sung

- **Đã chốt [mã + bộ thử ca JC]:** `_sync_auto_update` đánh dấu miền đang cào (`_FU539_CAO_DANG_CHAY`) ⇒ lượt bổ sung của miền đó bỏ, ghi
  `[BO_SUNG_DAI_SKIP] … job cào chính đang chạy`. Hai lượt bổ sung chồng nhau ⇒ khoá `_FU539_BO_SUNG_LOCK` ⇒ lượt sau bỏ.
- **Chưa chốt [mã]:** job cào chính **không** xem lượt bổ sung có đang chạy không. Ba đường gọi job cào: (i) lịch 16:30 · 17:30 · 18:30 — không trùng
  giờ lượt bổ sung (17:05 · 18:05 · 19:05 · 19:40 · 04:40) trừ khi vòng chờ 30 phút kéo dài, mà ca đó đã chốt ở chiều thuận; (ii) lượt bù khi khởi
  động — chỉ chạy lúc dịch vụ vừa lên, khi đó không thể có lượt bổ sung nào đang chạy trong cùng tiến trình; (iii) **«Chạy ngay» tay** (admin, bị
  cấm sau khi miền đã dò) — đây là đường duy nhất trùng được.
- **Hậu quả nếu trùng:** lượt bổ sung đọc lại DB ngay trước khi ghi và chỉ ghi đài chưa có; khoá UNIQUE (ngày, miền, đài) chặn dòng đôi; nặng nhất là
  một đài bị ghi hai lần liền bằng số của hai lượt cào — cả hai đã qua bộ chọn v3 (đồng thuận chéo).
- **E1 (tuỳ anh):** cho job cào chính chờ hoặc bỏ khi khoá lượt bổ sung đang giữ. Đổi mã cào chính ⇒ phải khởi động lại dịch vụ; rủi ro thấp,
  lợi ích thấp. Em khuyên **chưa làm**, ghi vào sổ xử lý sự cố «không bấm Chạy ngay trong 17:05–17:10 · 18:05–18:10 · 19:05–19:10 · 19:40–19:50».

## 4. Lịch nghỉ

- **Đo [máy chủ]** (`do_ngay_nghi_lich_su.py` ⇒ `do_ngay_nghi_lich_su_out.txt`) — mọi ngày-miền không có dòng kết quả nào, 2020 → 14/12/2026:
  - **MN, MT: chưa từng nghỉ Tết** (đúng câu chú thích trong mã). Ngày vắng duy nhất là 04/2020 (22 ngày) và 07–08/2021 (7 ngày) — đợt dịch, không lặp.
  - **MB nghỉ đúng 4 ngày mỗi Tết, 7/7 năm:** từ **ngày trước mùng 1 tới mùng 3** (2020 · 2021 · 2022 · 2023 · 2024 · 2025 · 2026). Ngoài Tết, MB chỉ
    vắng đợt dịch 04/2020.
  - Lịch nghỉ trong mã (`MB_LOTTERY_HOLIDAYS`, chỉ để tham khảo, không chặn gì): chỉ có 2025–2027; **10 ngày ghi «nghỉ» nhưng MB vẫn xổ** (01–02/02/2025,
    Giỗ Tổ, 30/4, 1/5, 2/9 của 2025 và 2026). Năm 2027 ghi Tết 05–10/02 (6 ngày) + 30/4 + 1/5 + 2/9; theo nếp 7 năm thì MB nghỉ **05–08/02/2027**.
- **Hậu quả:** cảnh báo cào (`_v20261215_canh_bao_cao.py`, V11364) không đọc lịch nghỉ ⇒ 05–08/02/2027 MB sẽ có cảnh báo «KHÔNG CÓ KẾT QUẢ» ở
  19:10 · 19:45 · 04:45 — 4 ngày cảnh báo giả. Dùng thẳng lịch trong mã thì **còn tệ hơn**: 30/4, 1/5, 2/9 (MB vẫn xổ) sẽ bị coi là ngày nghỉ và
  **giấu mất** cảnh báo thật nếu hôm đó cào hỏng.
- **E2 (cần anh — hạn trước 04/02/2027):** cảnh báo cào đọc một **danh sách nghỉ đã đo** (MB: ngày trước mùng 1 → mùng 3 mỗi năm, chỉ Tết), ghi
  «MB 05/02/2027: NGHỈ TẾT DỰ KIẾN — 0/1 đài, đúng lịch nghỉ» thay cho «KHÔNG CÓ KẾT QUẢ»; nếu ngày đó lại có kết quả thì đọc như ngày thường. Kèm
  sửa `MB_LOTTERY_HOLIDAYS` 2027 cho khớp nếp đo (bỏ 30/4 · 1/5 · 2/9 · 09–10/02). Chỉ đổi câu cảnh báo + bảng tham khảo; **không** chặn dự đoán
  (nguyên tắc «dự đoán luôn, dò sau» V20.3.25 giữ nguyên). Không cần khởi động lại (cảnh báo chạy bằng cron). Em khuyên **làm**, trước Tết.

## 5. Miền sau dự đoán khi miền trước còn thiếu đài

- **[mã]** chuỗi AI MT đọc MN(D), MB đọc MN(D) + MT(D) từ DB lúc chạy; dự đoán vẫn chạy khi thiếu (dự đoán luôn) và ghi dấu `[UPSTREAM_COVERAGE]`
  (V17.9 A2): ✅ đủ / ⚠️ thiếu kèm số đài và tình trạng thẻ giải.
- **Đo [máy chủ]** (`do_dau_vao_thieu.py` ⇒ `do_dau_vao_thieu_out.txt`): 494 dấu 12/04 → 14/12/2026 (mỗi ngày một dấu MT + một dấu MB), **0 dấu thiếu**.
  Lần đầu em phân loại sai (dấu MB ghi kiểu «3/3=OK,D2=OK», khác kiểu MT «COMPLETE D2=OK» ⇒ bị kể nhầm là thiếu 247 lần); đã sửa phép phân loại theo
  dấu ✅/⚠️ rồi đo lại — số trên là số sau sửa.
- **E3 (tuỳ chọn):** khi có dấu ⚠️, cảnh báo cào ghi thêm một câu «MB {ngày} dự đoán lúc … dùng MN 3/4» — để người xem bảng cảnh báo thấy ngay, khỏi
  lục nhật ký. Chưa từng xảy ra trong 8 tháng ⇒ em khuyên **để sau**, gộp nếu anh duyệt E2 (cùng một tệp cảnh báo).

## Phép kiểm

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- Lượt chạy tự nhiên 15/12 (17:05 → 04:45) và phép so số đã chốt trước/sau: đọc tối nay bằng `doc_tu_nhien_539d.py` (bản mở rộng có phân loại + so
  ảnh chụp số chốt — bộ thử 31/31), ghi ở version sau.
