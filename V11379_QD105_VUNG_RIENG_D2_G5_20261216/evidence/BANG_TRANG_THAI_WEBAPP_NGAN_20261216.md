# Bảng trạng thái webapp hiện hành (bản ngắn) — 16/12/2026

> **Soạn:** agent Claude Code, 16/12/2026 ~12:20 giờ VN, theo chỉ thị (5) owner chuyển 11:29:46 (QD-105).
> **Cho ai:** TanPhatAI, để thay phần «đối chiếu webapp» đầu trang Notion «00 · CURRENT CONTROL». Agent **không ghi Notion** (§57.1).
> Bảng cũ dừng ở V11331 thì chuyển sang phần lịch sử của trang. Không nối thêm đoạn dài vào bảng cũ.
> **Mốc dữ liệu:** kho tới V11378 + HM-08 (commit `f765560`) + việc ngày 16/12 tới lúc soạn. Một ô ghi «V11379» là việc của phiên đang chạy.

**Đọc bảng thế nào**

- **Quyết định của anh** chỉ là những chỗ dẫn **mã QD** (sổ `docs/OWNER_DECISION_LEDGER.json`). Chữ «em khuyên» là đề xuất của agent, không phải
  quyết định. Báo cáo cũng không phải quyết định.
- Bốn cột tầng tách riêng, không gộp:
  - **đã cài**: tệp hay cấu hình đã nằm trên máy chủ;
  - **đã kiểm sau cài**: đã kiểm thứ đang phục vụ ngay sau khi cài;
  - **đã chạy tự nhiên**: lượt chạy thật theo lịch, không do agent gọi, đã đọc kết quả;
  - **chỉ thử trên bản chép**: chạy trên thư mục tạm hay bản chép DB, máy chủ đang phục vụ không đổi.
- «Hạn» là hạn xem lại, không phải hạn xong. Không mục nào gọi là FINAL.
- Không mục nào hứa làm tăng tỉ lệ trúng. Mục tiêu «nâng tỉ lệ trúng» đã đóng từ 29/11 (QD-085).

| việc | đã cài | đã kiểm sau cài | đã chạy tự nhiên | chỉ thử trên bản chép | cần anh quyết | báo cáo gốc mới nhất |
|---|---|---|---|---|---|---|
| **FU-539** lượt bổ sung đài thiếu + cảnh báo cào (QD-103) | ✅ 15/12 12:28:44 | ✅ 15/12 | ✅ 15/12 17:05 → 16/12 04:45: 9/9 lượt bổ sung, 5/5 lần cảnh báo, số đã chốt không đổi | chạy đồng thời 35 ca × ba miền (V11371) · hai nhánh K1 (V11375) · gỡ về ba pha 20/20 (V11374) · **đang làm (QD-105 mục 3):** nhiều tiến trình · dừng giữa lúc ghi · chạy chậm · chạy tay · khoá giao dịch DB so với K1 | **K1–K3**: đổi cơ chế đang chạy nên cần mã QD · **E2**: cảnh báo giả ngày Tết MB, quyết trước 04/02/2027 | `REPORT_V11378` · `fu539/DONG_THOI_539_20261215.md` · `fu539/K1_HAI_NHANH_FU539_20261215.md` |
| **FU-496** giao diện đợt 1 + đợt 2 (QD-103) | ✅ 15/12 02:32 · 11:13:39 | ✅ 15/12 | đang phục vụ; **anh chưa xem trên trình duyệt** | gỡ về từng đợt (V11368) · gỡ về khi lỗi giữa chừng 14/14 (V11372) | xem 7 dòng trong danh sách, hạn 17/12 | `REPORT_V11372` · `fu496_go_ve/THU_GO_VE_VA_DANH_SACH_XEM_FU496_20261215.md` |
| **FU-501** G6 tổng kết tháng + nhãn tiền «mô phỏng» | ✅ 15/12 01:39 · 03:07:40 | ✅ 15/12 | ⏳ lượt đầu 01/01/2027 20:30 + 20:40 | — | không | `REPORT_V11358` |
| **FU-493 D7** báo động lượt AI chết / chưa xong / không chạy | ✅ 15/12 04:27:38 | ✅ 15/12 | ✅ bốn lượt 15/12 (05:30 · 16:53 · 17:53 · 18:10) ra XONG | — | không | `REPORT_V11370` |
| **FU-493 D3 + D4** chặn và kiểm từng model trước / sau học lại · D4 chỉ báo | ❌ chưa cài | — | — | 12/12 ca (V11366) · học lại thật + học hỏng + phục hồi (V11376) | **D3 / D4 có hay không**, nếu cài thì trước Chủ Nhật 20/12 02:00. D3 và D4 là phương án bảo vệ, không tự phục hồi mọi lỗi, không chặn mọi model sai | `REPORT_V11376` · `hoc_lai/that/HOC_LAI_THAT_BAN_CHEP_20261215.md` |
| **FU-493 học vào vùng riêng**: học trong thư mục riêng, kiểm từng model, đạt mới thay cả bộ, có thử phục hồi (QD-105 mục 1) | ❌ chưa cài | — | — | **V11379, 16/12**: 9 ca trên bản chép máy chủ, **72/72 phép đạt**; bộ đang phục vụ không đổi | **VR-a … VR-d**: có dùng không · thay cả bộ hay theo miền · có chặn khi AUC tụt không · có bịt khe đổi tên trước lượt 05:00 không | `hoc_lai/vung_rieng/HOC_VUNG_RIENG_BAN_CHEP_20261216.md` |
| Bộ học lại **đếm lỗi sai** khi học chết giữa chừng · **LSTM trả rỗng vẫn ghi OK** | ❌ chưa sửa trên máy chủ | — | — | đã sửa trong bản vùng riêng (V11379) | đi cùng gói học lại ở trên: đổi hành vi bộ học lại nên cài phải có duyệt | `REPORT_V11376` |
| **D2** lượt sáng gặp nguồn hỏng thì huỷ cả lượt hay chỉ bỏ model hỏng | — | — | hành vi hiện nay (mã, không phải quyết định): một tệp model thiếu hoặc 0 byte ⇒ huỷ cả lượt ML ba miền (bước kiểm thêm ở commit 14/04/2026) | — | **D2 a / b**. Truy nguyên 16/12 không tìm thấy mã QD nào cho bước này; QD-086 C10 chỉ nói tầng output `/du-doan`. Em khuyên b (cần sửa scheduler + khởi động lại + mã QD mới). Sơ đồ phụ thuộc V11370: bỏ model hỏng rồi chạy tiếp **chưa an toàn** (8 chỗ vẫn báo đủ) | `chi_thi_1612/TRUY_NGUYEN_D2_20261216.md` |
| **MB_WATCHDOG** nhánh sửa bundle đòi ≥ 8 dòng `ai_chain`, MB chỉ có 4 | — | — | lỗi tiềm ẩn, xác minh bằng mã (V11376); chưa gặp trong lượt thật đã đọc | — | sửa thì đổi hành vi nên cần mã QD; chưa trình | `hoc_lai/XAC_MINH_MA_6_MUC_20261215.md` dòng 7 |
| **Prompt AI chính thức** | — (không đổi gì) | — | 60/60 payload 05 → 14/12 khớp băm trace production (V11360) | thử hợp đồng nhãn 40 tổ hợp (V11367) | mỗi đợt sửa prompt cần **một mã QD mới**. QD-101 «giữ như QD-094» đang có hiệu lực. Mẫu trả lời: `prompt/BANG_TUNG_CAU_TRUOC_SAU_20261215.md` (V11371) | `REPORT_V11371` |
| **G5** trong prompt | — | — | **hiện CÓ gửi** G5 của đài MN / MT (bản dump: MN 6 · MT 9 · MB 11 dòng «G5», dòng ở MB là đài nguồn MN / MT) | — | **G5 giữ / bỏ**. Ba tài liệu ghi ngược nhau, không tài liệu nào có nguyên văn anh. Không quy cho anh khi thiếu nguồn. Bỏ là sửa prompt nên cần mã QD | `chi_thi_1612/G5_TRUY_NGUYEN_20261216.md` |
| **FU-183** lớp V10640 MN | — (không cài mới) | — | chưa tới mốc đọc | — | không, anh đã GIỮ; xem lại 26/02/2027 | sổ theo dõi |
| Bàn giao Hermes (HM-08) | — | — | — | — | không. Khép 16/12 ~11:09: Hermes tự lo bốn việc; agent IDE không làm trên máy Hermes | commit `f765560` · `docs/SO_TUONG_TAC_OWNER.md` |
| Hạ tầng máy chủ (QD-086 C13) | — | — | — | — | đã hoãn | sổ quyết định |

**Câu cần anh trả lời (gọn)**

- «D3 có · D4 có» hoặc «D3 không»: hạn trước Chủ Nhật 20/12 02:00. Có thể thêm «VR-a có · VR-b cả bộ · VR-c chưa · VR-d có» (học vào vùng riêng, hồ sơ V11379).
- «D2 a» (giữ huỷ cả lượt) / «D2 b» (chỉ bỏ model hỏng).
- «G5 giữ» / «G5 bỏ».
- «FU-539 K1 + K2 thử thêm rồi trình cài» / «FU-539 K để nguyên»; E2 trước 04/02/2027.
- «FU-496 xem xong, khớp» / «lệch khung số …»: hạn 17/12.

TanPhatAI cần làm: thay phần «đối chiếu webapp» đầu trang Notion «00 · CURRENT CONTROL» bằng bảng này và chuyển bảng cũ (tới V11331) xuống phần
lịch sử. Giữ nguyên chữ «em khuyên» và «cần anh quyết», không chép thành quyết định. Ô «V11379» đọc lại sau khi báo cáo V11379 lên kho công khai.
