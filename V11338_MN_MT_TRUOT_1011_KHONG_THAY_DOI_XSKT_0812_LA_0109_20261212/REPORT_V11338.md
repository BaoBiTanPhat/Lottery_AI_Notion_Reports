# V11338 — Đêm 11→12/12: owner hỏi «tự nhiên MN và MT dự đoán tệ … có thay đổi nào ảnh hưởng không» — soát máy chủ: KHÔNG có thay đổi nào từ tối 10/12 (cùng tiến trình từ 08/12, không học lại, đủ 11 model mỗi miền-ngày, bộ tự kiểm 56/56 OK, 0 Traceback, 0 cảnh báo); prompt AI ngày 11/12 dựng lại từ hàm đang phục vụ khớp băm 9/9 (phần luật y hệt 10/12); kết quả 10–11/12 ba miền khớp hai nguồn (chấm đúng); phát hiện ca thật thứ hai của lỗi trang xskt (trang MB «8/12» hiện kết quả 01/09) — bản vá 539c chưa cài bắt được; MN · MT trượt 10–11/12 ngay sau tuần trúng dày (MN bạch thủ trúng 5 ngày liền 05–09/12, MT 4 ngày liền 07–09/12) — nằm trong dải may rủi (12/12/2026)

> Phiên: 12/12/2026 00:19 → 00:30 · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): mọi kết luận = **REPORT_PROVEN** (DB + nhật ký + tệp máy chủ CHỈ ĐỌC · dump prompt từ hàm đang phục vụ trên thư mục tạm máy chủ · trang công khai tải bằng đúng hàm bộ cào). Không sửa mã, không đổi số / chấm / quyền / giao diện, không gọi AI.

## 1. Tóm tắt

- **Không có thay đổi nào từ tối 10/12** (soát `chi_thi_1212/soat_thay_doi_1012_1112.py`, chỉ đọc máy chủ):
  - dịch vụ cùng PID 3141846, khởi động 08/12 18:52 — không khởi động lại;
  - tệp dự án sửa sau 10/12 19:00: chỉ 2 tệp tự sinh hằng ngày (bản lưu trace 03:20 · `docs/daily_eval_latest.md` 20:00); lịch chạy (crontab) sửa lần cuối 04/12; `.env` 16/07;
  - cấu hình: chỉ 2 dòng «elimination» tự ghi hằng ngày; cách ly provider không đổi (2 mục cũ 13/09, ngoài đội);
  - không học lại model nào từ 09/12; 0 cảnh báo hệ thống; nhật ký 0 Traceback · 0 cách ly · 0 cờ tắt JSON / nhiệt độ 0 · 0 «DOWNSTREAM_BLOCKED»;
  - đủ **11/11 model** mỗi miền-ngày 09 → 11/12; bộ tự kiểm 18:05 ngày 10 + 11/12: **56/56 OK**.
- **Đầu vào AI không đổi:** prompt AI ngày 11/12 của cả ba miền dựng lại bằng chính hàm đang phục vụ khớp băm trace **9/9** (MN `ce055670b175a24f…` · MT `d73d39b5879c723e…` · MB `359c0f032940ff64…`; mã dựng prompt `86abf4e39358e95b` = bản trong kho; PB-22.0; 0 dấu ô nhiễm). Prompt MT 11/12 so với 10/12: phần system giống hệt, phần luật chỉ khác chữ thứ (Năm → Sáu).
- **Chấm đúng:** đối chiếu 19/11 → 11/12 với từng nguồn (151 dòng): kết quả lưu 10 và 11/12 cả ba miền khớp hai nguồn; DB chỉ còn 2 ô sai cũ (FU-539).
- **Phát hiện mới (không ảnh hưởng 10–11/12):** trang xskt «ngày 8/12/2026» nay hiện bảng **«XSMB ngày 01/09»** — kết quả MB 01/09 (cùng thứ Ba, cùng Quảng Ninh, ĐB 05521). Cùng kiểu lỗi trang 21/09 (V11335), lần này ở MB, và lại qua mặt phép lịch đài C28. DB không sai (08/12 đã lưu đúng, khớp minhngoc); nhưng lượt cào nào gặp xskt trả lời trước là lưu nhầm cả thẻ ⇒ **bản vá 539c (chưa cài) bắt được ca này** — FU-539 cần anh quyết sớm.
- **MN · MT «tệ» 10–11/12 là may rủi, sau một tuần may mắn hiếm:**
  - MN bạch thủ trúng **5 ngày liền 05 → 09/12**, MT **4 ngày liền 07 → 09/12** (tỉ lệ trúng một ngày khi chọn ngẫu nhiên: MN ~43%, MT ~35% ⇒ chuỗi như thế ~1,5% mỗi miền). Sau đó MN trượt 66 · 48, MT trượt 87 · 07.
  - Chuỗi trắng hiện tại MN 2 ngày (gặp ~32% lúc bất kỳ nếu chọn ngẫu nhiên) · MT 2 ngày (~42%).
  - Cả 133 ngày: ngày bạch thủ trúng MN **61** (ngẫu nhiên ~57,5) · MT **46** (~46,9) — đúng mức trung bình; tiền bạch thủ MN −18,5tr (z −0,26) · MT −26,1tr (z −0,55).
  - 7 ngày gần nhất /choi vẫn lời: MN +8,3tr (z +0,98) · MT +8,6tr (z +0,77).

## 2. Owner yêu cầu gì (nguyên văn)

- 12/12/2026 ~00:19: *"qua giờ anh bận em báo cáo tình hình hệ thống dùm anh, tự nhiên MN và MT dự đoán tệ vậy em? nguyên nhân lý do là gì ? có thay đổi nào ảnh hưởng không em?"*

## 3. Đào bới / phát hiện

1. **Soát thay đổi trên máy chủ từ 10/12 19:00** (`chi_thi_1212/soat_thay_doi_1012_1112.py`, chỉ đọc, đo 00:25 ngày 12/12):
   - (1) dịch vụ `lottery` active · PID 3141846 · khởi động Tue 2026-12-08 18:52:14 — trùng PID các lượt kiểm 08 → 10/12.
   - (1) tệp trong thư mục dự án sửa sau mốc (bỏ `data/` · `artifacts/` · `logs/` · `venv/` · `*.db` · `*.jsonl` · `*.log`): 2 — tệp nén trace hằng đêm lúc 03:20 · `docs/daily_eval_latest.md` (báo cáo chấm hằng tối 20:00). **Không tệp mã nào.**
   - (1) crontab sửa lần cuối 2026-12-04 21:44 (19 dòng lệnh) · `.env` sửa lần cuối 2026-07-16.
   - (2) `app_settings` có `updated_at` ≥ 10/12: 2 dòng `elimination_2026-12-10_MB` · `elimination_2026-12-11_MB` (báo cáo loại số tự ghi sau lượt chạy lại MB — không phải tham số).
   - (3) cách ly provider: 2 mục DETERMINISTIC 13/09 (gpt-5-mini · gpt-5.4 — ngoài đội), tệp sửa lần cuối 25/11; `system_alerts` từ 10/12: 0.
   - (4) dự đoán chính thức: 09 · 10 · 11/12 × MN · MT · MB đều **11 model** (4 ML · smart-ml · smart-ensemble · combo-super · combo-no-token · 3 AI), run_source đúng lối (MN `auto_daily` · MT AI `ai_chain` · MB `rerun_post_mt` / `ai_chain`).
   - (5) bộ tự kiểm 18:05 ngày 10 + 11/12: 56 hàng, 0 hàng không OK (gồm C28 lịch / tên đài). `training_history` từ 09/12: 0 dòng (không học lại). Nhật ký dịch vụ từ mốc 3.816 dòng: Traceback 0 · mở cách ly 0 · cờ NO json 0 · cờ NO temp 0 · DOWNSTREAM_BLOCKED 0 · PRIZE_CARD_INCOMPLETE 0 · Attempt 4/4 0 · từ chối uỷ quyền 0.
2. **Dump prompt AI ngày 11/12** (`fu525/dump_khop_bam.py 2026-12-11 MN MT MB` — một lệnh cho cả ba miền nên `ket_qua.json` không bị đè):
   - Trace production: MN 05:15:38 … (3 lượt) băm `ce055670b175a24f…` 14.869 ký tự · MT 16:41:05 · 16:41:20 · 16:42:01 băm `d73d39b5879c723e…` 15.181 ký tự · MB 17:31:12 · 17:31:34 · 17:32:21 băm `359c0f032940ff64…` 15.360 ký tự — tất cả CONTEXT_ONLY_V2 · PB-22.0 · dấu ô nhiễm 0.
   - Dump 9/9 **KHỚP** ⇒ payload thật; `gpt_analyzer.py` đang phục vụ `86abf4e39358e95b` = bản trong kho (= bản 10/12).
   - Prompt MT 11/12: «NGUỒN 1 MN(D-1) 2026-12-10 (3 đài) · NGUỒN 2 MT(D-1) (3 đài) · NGUỒN 3 MB(D-1) (1 đài) · NGUỒN 4 MN(D) 2026-12-11 (3 đài)»; so với 10/12: system giống hệt, gói luật chỉ khác chữ «Thứ Năm» → «Thứ Sáu». 0 chữ «SPENT» ở cả 9 bản.
3. **Đối chiếu nguồn 19/11 → 11/12** (`chi_thi_1212/doi_chieu_nguon_1911_1112.py` — chạy NGUYÊN `chi_thi_1012/doi_chieu_nguon_ket_qua.py`, tệp kết quả mới):
   - 151 dòng · độ phủ MN 65 đài-ngày 2 nguồn + 7 một nguồn · MT 53 + 3 · MB 23 hai nguồn; xsdp không phân tích được 69 trang (như trước) · xskt MN 1 trang.
   - `DB_LECH_DA_SO` 2 (đúng 2 ô cũ FU-539) · `DB_LECH_1_NGUON` 0 · phép thử 19/11: bắt được ⇒ **kết quả 10/12 + 11/12 ba miền khớp nguồn, chấm trúng/trượt đúng**.
   - `NGUON_LECH_NHAU` 8 — **tất cả là MB 08/12 Quảng Ninh**, đủ 8 nhóm giải: DB = minhngoc (ĐB 72985), xskt khác hết (ĐB 05521). Lượt đối chiếu tối 10/12 (V11337) chưa có chỗ lệch này ⇒ trang xskt đổi nội dung sau 10/12 18:40.
   - Tải lại trang bằng `scraper.fetch_xskt_html` (`chi_thi_1212/trang/xskt_2026-12-08_MB.html`, kho riêng): tiêu đề trang «Kết quả xổ số toàn quốc ngày 8/12/2026», nhưng bảng MB0 đứng sau tiêu đề **«XSMB ngày 01/09»**; ĐB 05521 = ĐB MB ngày 01/09 trong DB.
   - `chi_thi_1212/thu_539c_trang_0812.py`: bản cũ `parse_xskt_mb` trả 1 đài, ĐB 05521 (lỗi) · bản vá 539c (bản chép tạm, chưa cài) trả 0 đài ⇒ **THU_539C_TRANG_0812=DAT**.
4. **Tiền ba miền 01/08 → 11/12** (`chi_thi_1212/tien_ba_mien_toi_1112.py` — chạy NGUYÊN `chi_thi_1012/tien_ba_mien_1012.py`, tệp kết quả mới):
   - Bảng MN · MT 01 → 11/12 (bạch thủ · lô 2 · /choi): MN trúng bạch thủ 03 · 05 · 06 · 07 · 08 · 09/12, trượt 10/12 (66) · 11/12 (48); MT trúng 02 · 04 · 05 · 07 · 08 · 09/12, trượt 10/12 (87) · 11/12 (07). Lô 2 ngày 11/12: MN 48-10 · MT 07-09 đều trắng.
   - 133 ngày: bạch thủ MN −18,5tr (z −0,26, ngày trúng 61 / ngẫu nhiên ~57,5) · MT −26,1tr (z −0,55, 46 / ~46,9) · MB +21,4tr (z +0,85); /choi MN −8,9tr · MT +47,3tr (z +1,20) · MB −27,1tr.
   - Chuỗi trắng tới 11/12: MN 2 · MT 2 · MB 1 — xác suất gặp chuỗi ít nhất dài thế lúc bất kỳ nếu chọn ngẫu nhiên: 32,3% · 41,8% · 76,2%.
   - Không chấm model, không thử cách chọn mới (QD-085 G1).

## 4. Hướng xử lý và vì sao chọn

- **Không sửa gì:** không tìm thấy thay đổi hay lỗi nào; hai ngày trượt nằm trong dải may rủi. «Sửa» khi không có lỗi là đổi một hệ đang chạy đúng thiết kế theo nhiễu (RM-13 · V10655 → V10790: bật lại theo backtest đều rữa).
- Trả lời câu «tự nhiên tệ» bằng **cả hai phía**: tuần trước MN · MT tốt bất thường (cũng là may), nên hai ngày thường trông như sụt.

## 5. Đã làm gì

| việc | TRƯỚC | SAU | phiên bản | KIỂM |
|---|---|---|---|---|
| soát thay đổi máy chủ | — | `chi_thi_1212/soat_thay_doi_1012_1112.py` (mới, chỉ đọc) | V11338 | `SOAT_THAY_DOI=XONG` |
| dump prompt AI 11/12 | — | MN · MT · MB khớp băm 9/9; luật giống 10/12 | V11338 · `fu525/dump/2026-12-11/` (kho riêng) | `DUMP_KHOP_BAM=DAT` 9/9 |
| đối chiếu nguồn | tới 10/12 (V11337) | tới 11/12 — `chi_thi_1212/doi_chieu_nguon_1911_1112_out.*` | V11338 | `DOI_CHIEU_NGUON_KET_QUA=XONG` · phép thử ĐẠT |
| ca thật thứ hai cho 539c | 1 ca (trang 21/09 MN · MT) | +1 ca: trang MB «8/12» = 01/09; bản vá bắt được | V11338 · `chi_thi_1212/thu_539c_trang_0812.py` | `THU_539C_TRANG_0812=DAT` |
| tiền ba miền | tới 10/12 (V11337) | tới 11/12 — `chi_thi_1212/tien_ba_mien_toi_1112_out.*` | V11338 | `TIEN_BA_MIEN=XONG` |
| mã · DB · cấu hình | — | **không đổi** | — | — |

## 6. Cổng kiểm

- Dump khớp băm: băm dump = băm trace từng model 9/9 ⇒ prompt đã gửi đúng là bản dựng lại.
- Phép thử của đối chiếu nguồn (RM-15): ca 19/11 Bình Định ĐB.
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Bảng đối chiếu lần này có 8 ô «hai nguồn lệch nhau» — thoạt nhìn như lỗi dữ liệu mới; đọc lại thì cả 8 là một thẻ MB 08/12 mà DB đúng, lỗi nằm ở trang xskt. Phải tải lại trang để biết trang đang hiện ngày nào, không kết luận từ bảng đếm (RM-09).
- Dump lần này chạy MỘT lệnh cho cả ba miền ⇒ `ket_qua.json` của ngày 11/12 đủ ba miền (lỗi đè hai lần trước — 07/12 · 10/12 — vẫn chờ sửa công cụ).

## 8. Gỡ về

- Chỉ đọc ⇒ không có gì để gỡ trên máy chủ. Tài liệu: `git revert` commit V11338.

## 9. Theo dõi tiếp

- Không mở việc mới. **FU-539** thêm ca thật thứ hai cho 539c ⇒ em dời hạn sang **12/12** (rủi ro có ở mọi lượt cào) — anh chọn «FU-539a duyệt sửa» · «FU-539b dựng» · «FU-539c duyệt» (bản vá sẵn, thử 11/11 + ca mới). Vẫn chờ anh · **FU-524** (A/B/C) · **FU-541** (a/b/c) · **FU-542** · **FU-496** (hạn đề xuất 14/12, câu hỏi /user-view) · quá hạn FU-462 · FU-500.

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | 12/12 ~00:19 «… tự nhiên MN và MT dự đoán tệ vậy em? nguyên nhân lý do là gì ? có thay đổi nào ảnh hưởng không em?» | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | không tệp mã / cấu hình / lịch chạy / tiến trình nào đổi từ 10/12 19:00 · đủ 11 model mỗi miền-ngày · tự kiểm 56/56 OK · prompt AI 11/12 khớp băm 9/9, luật giống 10/12 · kết quả 10–11/12 khớp hai nguồn · trang xskt «8/12» MB = kết quả 01/09 · MN/MT trượt 10–11/12 sau chuỗi trúng 05–09/12 | `evidence/soat_thay_doi_1012_1112_out.txt` · `evidence/tien_ba_mien_toi_1112_out.txt` · `evidence/dump_khop_bam_2026-12-11_MN_MT_MB_out.txt` · `evidence/doi_chieu_nguon_1911_1112_out.txt` · `evidence/thu_539c_trang_0812_out.txt` |
| `DOC_SAID` | V11337: «MN · MT hôm nay trượt bạch thủ … trong dải may rủi» — khớp số 11/12 | `REPORT_V11337.md` |

TanPhatAI cần làm: ghi V11338 — (1) owner hỏi MN/MT «tự nhiên tệ … có thay đổi nào»: soát máy chủ KHÔNG có thay đổi nào từ 10/12 19:00 (cùng PID từ 08/12, 0 tệp mã, crontab 04/12, không học lại, đủ 11 model, tự kiểm 56/56 OK, 0 Traceback), prompt AI 11/12 khớp băm 9/9, kết quả 10–11/12 khớp hai nguồn ⇒ MN/MT trượt 10–11/12 là may rủi sau tuần trúng dày (MN 5 ngày · MT 4 ngày liền); (2) FU-539: ca thật thứ hai cho 539c — trang xskt «8/12» MB hiện kết quả 01/09, bản vá bắt được; hạn dời 12/12, chờ anh. Mã đi trước tài liệu: không.
