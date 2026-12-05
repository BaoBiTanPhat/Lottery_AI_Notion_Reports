# «Hai lựa chọn» trên /choi — 3 mẫu để anh chọn (số thật 05/12/2026)

**Anh viết** (06/12/2026 00:33:09, trên ảnh /choi): «Xiên 2,3 ,3 càng số đâu? · 2 số thì có 2 option của xiên 2,3, 3 càng · Hết giờ xổ verify xong sao không stick xanh đỏ…»
**Anh duyệt** (01:05:58, QD-097 mục 3): «ok em đòng ý khuyến nghị em tiến hành xử lý đi em». Theo đó «hai lựa chọn» và «3 càng kiểu nào» là **đổi số chính thức**, nên tách riêng: em gửi mẫu, anh chọn rồi mới đưa vào gói. **Em không tự thêm số.**

Ảnh mẫu: `hai_lua_chon.png`. Số đo: `hai_lua_chon_do_out.txt`. Đo lại bằng `python docs/phien_20261206/choi/hai_lua_chon_do.py` (chỉ đọc DB máy chủ), dựng lại tài liệu và ảnh bằng `python docs/phien_20261206/choi/hai_lua_chon_dung.py`.
Kiểm đối nghịch (tính lại độc lập, không exec mã trích từ máy chủ): `python docs/phien_20261206/choi/hai_lua_chon_kiem_doi_nghich.py` ⇒ `hai_lua_chon_kiem_doi_nghich_out.txt` — mọi số khớp (06/12/2026 01:49).
Em không chấm cách nào «tốt hơn». QD-085 G1 đã ghi: không cách chọn số nào đổi được kỳ vọng.

## Hệ đang chạy (mã đang phục vụ khớp kho, 6/6 tệp, sha bỏ CR)

- **3 càng = MỘT số.** 2 chữ cuối là bạch thủ. Chữ hàng trăm là chữ số đứng ngay trước bạch thủ nhiều lần nhất trong kết quả 180 ngày trước, đếm ở mọi vị trí trong giải (`main.py:10489` · hàm `10771–10869` · 180 ngày `10802`).
- **Xiên 2** = hạng 1 + hạng 2 bảng điểm (`main.py:10501`). **Xiên 3** = hạng 1-2-3, chỉ khi điểm hạng 3 ≥ 0,40 × hạng 1; không qua cổng thì «—» (`main.py:10503–10518`, số 0,40 đọc từ bảng chính sách).
- **Chấm.** 3 càng trúng khi khớp **3 số cuối của BẤT KỲ giải nào, ở mọi đài** trong miền (`database.py:4892–4895`). Xiên trúng khi đủ số trong **CÙNG MỘT đài** (`database.py:4910` · `4929`).
- **/choi.** MN chơi 1 số (bạch thủ), MT/MB chơi 2 số đầu bộ lô (`_v10759_money_board.py:102`).

## Ba cách hiểu, áp vào số thật 05/12

| | Miền Nam (chơi 1 số) | Miền Trung | Miền Bắc |
|---|---|---|---|
| **Đang có** | 69 — 3 càng 469 ✓ · xiên 2 69-54 ✗ · xiên 3 — | 75 · 15 — 3 càng 075 ✓ · xiên 2 75-15 ✗ · xiên 3 75-15-23 ✗ | 34 · 60 — 3 càng 434 ✗ · xiên 2 34-60 ✗ · xiên 3 34-60-18 ✗ |
| **A** — 3 càng cho cả hai số | không thêm (MN chơi 1 số) — nếu theo bộ lô: số 2 là 54 ⇒ 554 | 075 + **115** (từ 15) ✗ | 434 + **360** (từ 60) ✗ |
| **B** — hai bộ xiên | xiên 2 + **69-99** ✗ · xiên 3 bộ 2 — (hạng 4 = 0,32 × hạng 1, dưới cổng) | xiên 2 + **75-23** ✗ · xiên 3 bộ 2 — (hạng 4 = 0,30 × hạng 1, dưới cổng) | xiên 2 + **34-18** ✗ · xiên 3 + **34-60-55** ✗ |
| **C** — hai kiểu chấm 3 càng (không thêm số) | 469: mọi giải ✓ (Long An · giải tư 54469) · giải ĐB ✗ (3 số cuối ĐB: TP. HCM 871 · Long An 843 · Bình Phước 472 · Hậu Giang 134) | 075: mọi giải ✓ (Đà Nẵng · giải sáu 6075) · giải ĐB ✗ (3 số cuối ĐB: Đà Nẵng 851 · Quảng Ngãi 442 · Đắk Nông 581) | 434: mọi giải ✗ · giải ĐB ✗ (3 số cuối ĐB: Nam Định 016) |

Dấu ✓/✗ là kết quả dò thật ngày 05/12 theo đúng luật đang chạy. Nó chỉ cho anh thấy dấu sẽ hiện ra sao. Một ngày không nói lên cách nào tốt hơn. **In đậm** = số chưa có trong bundle.

## Mỗi cách làm gì

| | A — 3 càng cho cả hai số | B — hai bộ xiên | C — hai kiểu chấm 3 càng |
|---|---|---|---|
| **Cách tạo** | Thêm 3 càng cho số thứ hai, dùng đúng hàm đang chạy: MT 15 → 115, MB 60 → 360. Bản tự kiểm cho ra đúng 3 càng đã lưu của cả 3 miền (3/3). Số thứ hai không phải bạch thủ; anh tả 3 càng hiện nay: 03/09/2026 ~09:00 «3 càng anh đang xây dựng với số đuôi bạch thủ.» | Lấy từ bảng điểm đã lưu trong bundle. Xiên 2 bộ 2 = hạng 1 + hạng 3. Xiên 3 bộ 2 = hạng 1-2-4, cùng cổng 0,40 | Không thêm số. Giữ 469 · 075 · 434 |
| **Hiện trên /choi** | Dòng «3 càng» có 2 số, mỗi số một dấu ✓/✗/⏳ | «Xiên 2» và «Xiên 3» mỗi loại 2 dòng (bộ 1 · bộ 2), mỗi dòng một dấu | Dòng «3 càng» có 2 dấu: «mọi giải» (ghi đài + giải trúng) và «giải ĐB» |
| **Chấm** | Như hiện nay: 3 số cuối của bất kỳ giải nào, mọi đài | Như hiện nay: đủ số trong cùng một đài | «Mọi giải» như hiện nay. «Giải ĐB» = 3 số cuối giải đặc biệt; MN/MT phải chọn đài (câu 2) |
| **Đổi đường chính thức?** | **CÓ** (thêm số vào bundle chính thức) ⇒ cần mã QD, cài sau 18:45 (QD-086 C7), phiếu cài 6 mục (PRJ-INSTALL-CHECKLIST-001) và ảnh duyệt | **CÓ**, như A | C1: không đổi số, chỉ đổi cách hiện ⇒ ảnh duyệt + phiếu cài. C2: đổi trạng thái chính thức ⇒ cần mã QD |
| **Rủi ro** | Đổi cấu trúc bảng khoá `final_bundles`. Ghi bundle lỗi thì /du-doan trống. Chơi cả hai số thì tiền 3 càng gấp đôi. MN không áp | Như A. Xiên 3 bộ 2 không phải ngày nào cũng có: 05/11–05/12 qua cổng 0,40 ở MN 16/31 · MT 19/31 · MB 28/31 ngày (bộ 1: 22 · 27 · 29); riêng 05/12 chỉ MB qua. Điểm bộ 2 thấp hơn bộ 1 (0,30–0,46 × hạng 1 ngày 05/12) nhưng điểm không phải bằng chứng trúng nhiều hay ít hơn (QD-085 G1) | C1 thấp nhất: chỉ tệp tĩnh; route lỗi thì hiện dấu «?». C2: tỉ lệ 60 ngày và nền trên /choi (nền 3 càng MN 5,2% · MT 4,0% · MB 2,3% — `SIDE_BET_NEN`, đo 729 ngày, `lane_choi.md:323`) đều theo kiểu «mọi giải»; đổi kiểu thì phải đo lại cả hai, trộn hai kiểu thì số mất nghĩa |
| **Gỡ về** | Tắt nhánh thêm số, cột mới để trống. Chép lại `main.py` · `database.py` từ bản lưu. Bundle trước ngày cài giữ nguyên | Như A | C1: chép lại `choi.html`. C2: chép lại `database.py` |

**Đã soát, KHÔNG phải đổi:** bản tin tháng G6 (`_v11212_tong_ket.py` chỉ đọc bạch thủ · lô 2 · số khoá /choi) · bộ tự kiểm 18:05 (`_v10900_consistency_guard.py`, không đọc 3 càng/xiên) · lịch sử /choi (`_v10877_choi_history.py`, không đọc 3 càng/xiên). Trang /nghiem-thu và một bảng /monitoring có hiện 3 càng/xiên official (đọc `off_lo3` · `off_xien*` của bảng so lane) — sẽ chỉ hiện bộ 1, không hỏng.

## Đo 05/11 → 05/12: 3 càng hiện có, chấm hai kiểu khác nhau tới đâu (chỉ đếm)

«Mọi giải» là đúng luật đang chấm. «Giải ĐB» là 3 số cuối giải đặc biệt của **bất kỳ** đài nào trong miền. DB máy chủ, chỉ đọc.
«Nền ngẫu nhiên» = số ngày trúng kỳ vọng nếu chọn một số 3 chữ số ngẫu nhiên: mỗi miền-ngày lấy số «3 số cuối» khác nhau chia 1000, cộng qua các ngày (RM-18).

| miền | ngày có 3 càng + kết quả | trúng «mọi giải» | nền ngẫu nhiên | trúng «giải ĐB» | nền ngẫu nhiên | trúng mọi giải mà KHÔNG trúng ĐB |
|---|---|---|---|---|---|---|
| Miền Nam | 31 | 5 | 1,61 | 0 | 0,10 | **5** |
| Miền Trung | 31 | 2 | 1,26 | 0 | 0,08 | **2** |
| Miền Bắc | 31 | 0 | 0,71 | 0 | 0,03 | **0** |
| **Cả 3 miền** | **93** | **7** | **3,58** | **0** | **0,21** | **7** |

Có 7 miền-ngày đang được chấm ✓ (`lo3_status` = WIN). Trạng thái đã lưu khớp phép tính lại, lệch 0. Nếu chấm kiểu giải ĐB thì cả 7 ngày này thành ✗. Các ngày: 12/11 MN 326 (An Giang · giải nhì 18326); 14/11 MN 519 (Long An · giải nhì 69519); 15/11 MN 749 (Tiền Giang · giải nhì 01749); 19/11 MN 864 (An Giang · giải nhất 71864); 05/12 MN 469 (Long An · giải tư 54469); 15/11 MT 561 (Kon Tum · giải sáu 0561); 05/12 MT 075 (Đà Nẵng · giải sáu 6075).
Nếu chỉ tính một đài (ví dụ đài chính) thì số ngày trúng kiểu giải ĐB chỉ có thể ít hơn hoặc bằng (nền cũng nhỏ đi theo).

**Đọc bảng này thế nào.** Hai kiểu là hai loại cược đặt trên số giải khác nhau: «mọi giải» xét 17 giải mỗi đài ở MN, 17 ở MT, 23 ở MB; «giải ĐB» xét 1 giải mỗi đài. Vì vậy số ✓ của hai kiểu **không so với nhau được** — chênh lệch đến từ luật cược, không từ cách chọn số. 31 ngày mỗi miền là n nhỏ ⇒ **chưa được phép kết luận** (RM-04), kể cả khi số trúng cao hơn nền. Thước dài: `lane_choi.md:323` (729 ngày, tới 28/11) — 3 càng mọi giải 3,98% vs nền 3,85%, z +0,18, không khác ngẫu nhiên.

## Em thấy thêm khi đọc mã (tài liệu ≠ mã, §62)

1. **Bảng chính sách `lo3_prefix` trên máy chủ** ghi: 90 ngày · tối thiểu 10 lần · dự phòng ±1. Mã **không đọc dòng này**. Nó chạy 180 ngày cứng (`main.py:10802`, từ V10753.1) và không có ngưỡng tối thiểu: dưới 3 lần chỉ in cảnh báo (`main.py:10866`). Dự phòng chỉ +1 và chỉ chạy khi hàm lỗi (`main.py:10496`). Từ bảng chính sách, mã chỉ đọc cổng 0,40 của xiên 3 và nhãn phiên bản.
2. **Cách tạo và cách chấm 3 càng dùng hai định nghĩa khác nhau.** Lúc tạo, mã đếm chữ số đứng trước ở **mọi vị trí** trong giải (`main.py:10843`). Lúc chấm, mã chỉ xét **3 số cuối** của giải (`database.py:4892`).
3. **Chữ hàng trăm được chọn theo chênh lệch rất nhỏ.** MN 69: chữ 4 và chữ 9 cùng 30 lần, phải phân bằng phép phụ (đếm 5 chữ nhiều nhất: chữ 4 30 lần · chữ 9 30 lần · chữ 7 29 lần · chữ 2 28 lần · chữ 5 27 lần). MB 60: chữ 3 có 14 lần, chữ 1 có 13 lần (đếm 5 chữ nhiều nhất: chữ 3 14 lần · chữ 1 13 lần · chữ 7 9 lần · chữ 8 9 lần · chữ 6 9 lần).
4. **Anh đã nói gì về 3 càng (tra trước khi hỏi, §56).** Nguyên văn: 26/06/2026 00:45 «…3 CÀNG LÀ SỐ CÓ PHƯƠNG PHÁP ĐÃ VÀ ĐANG LÀM CẦN TÌM HIỂU THÊM CÓ CÁCH NÀO PHƯƠNG PHÁP NÀO GHÉP THÊM 1 SỐ VÀO SỐ BT ĐỂ KHẢ NĂNG 3 CÀNG DỄ HIT NHẤT NHA EM, 3 CÀNG ĐANG NƠI LỎNG LÀ 3 CHỮ SỐ XUẤT HIỆN Ở BẤT KỲ GIẢI NÀO CỦA ĐÀI MIỀN NHA EM» (`docs/tong_ket_20261129/gd03/gd03.md:416`, nguồn `NOTION_SYNC_PAYLOAD_V10753.md:11`) · 03/09/2026 ~09:00 «3 càng anh đang xây dựng với số đuôi bạch thủ.» (`docs/FOLLOW_UP_TRACKER.md` FU-450, bản cập nhật 03/09). `CHANGELOG.md` § V10753 chép lại thành «lô3 = 3 chữ số ở bất kỳ giải nào + cần ghép 1 số vào BT» — đó là bản chép của agent, không phải nguyên văn. Câu 26/06 «xuất hiện ở bất kỳ giải nào» được hai phần của hệ đọc hai cách: bộ chấm đọc là «3 số cuối của bất kỳ giải nào», bộ tạo đọc là «ở bất kỳ vị trí nào trong giải» (mục 2). Sổ quyết định chỉ có NOTION-D-18 (bản ghi Notion của TanPhatAI ngày 24/08, nhãn OWNER LOCKED, không phải lời anh gốc): «UI gồm BT · Xiên 2 · Xiên 3 · 3-càng; không Lô 2/Lô 3; số phụ chấm riêng, không cộng BT» — chưa nói 3 càng chấm kiểu nào. Các câu này đều đã quá 30 ngày, nên em xin anh xác nhận ở câu 2.
5. **Bảng chính sách còn ghi nguồn số cũ.** `single_pick` «combo_super.main_numbers[0]» · `xien2` «combo_super.main_numbers[0:2]» · `xien3` «combo_super.sorted_nums[0:3]» — nhưng mã lấy xiên 2 · xiên 3 (và bạch thủ, trước các bước ghi đè theo miền) từ bảng điểm gộp phiếu của mọi model chính thức (`main.py:10346` rồi `10407` · `10501` · `10515`), không lấy riêng combo-super. Nếu anh chọn B thì dòng `xien2`/`xien3` của bảng này cũng phải ghi lại cho đúng.

## Anh chọn giúp em (trả lời ngắn là được)

1. «2 số thì có 2 option»: anh muốn **A** (thêm 3 càng cho số thứ hai), **B** (thêm bộ xiên thứ hai), **C** (không thêm số, hiện thêm kiểu chấm giải ĐB), hay **cách khác** (anh tả một câu)?
2. **3 càng anh đánh kiểu nào?** (a) lô 3 càng: 3 số cuối của bất kỳ giải nào, mọi đài (bộ chấm đang chạy thế này — câu anh 26/06 và 03/09 ở mục 4). (b) 3 càng giải ĐB: nếu chọn (b), MN/MT tính đài nào (bất kỳ đài / đài chính / đài anh chọn)?
3. Nếu chọn A hoặc B: MN đang chơi 1 số, có thêm cho MN không?

**Sau khi anh chọn.** A, B hoặc C2 là đổi đường chính thức. Em sẽ ghi mã QD, phát lại bundle trên bản sao để thử, gửi ảnh duyệt và phiếu cài 6 mục, rồi cài sau 18:45.
C1 chỉ sửa tệp tĩnh, nên cần ảnh duyệt và phiếu cài; gộp được với /choi v2 (FU-526). Trước khi anh chọn, em không sửa gì.
