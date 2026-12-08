# V11330 — Sáng 09/12: lượt 05:00 chạy thật trên mã đợt tối (Q11-9 đạt 3/3 miền) · FU-462 điều kiện 7/7 đêm ĐẠT + hồ sơ phạm vi — khuyến nghị KHÔNG DỜI, chờ owner (09/12/2026)

> Phiên: 09/12/2026 05:06 → 05:51 (hẹn giờ nền; không có lời owner mới) · Agent: Claude Code (Opus 5.5) · Tầng (RM-12): lượt 05:00 = **RUNTIME_PROVEN** (đọc DB máy chủ chỉ đọc); FU-462 = **REPORT_PROVEN** (máy dev — không dời, không cài, không ghi máy chủ).

## 1. Tóm tắt

- **Lượt 05:00 ngày 09/12 — lần chạy thật đầu tiên của đợt cài tối 08/12 (V11328):** smart-ensemble ghi đúng cặp ML thật vào `cap_ml` và lý do mang đúng tên model đầu cặp ở cả **3/3 miền**; 0 Traceback; mã đang phục vụ = bản sửa (4/4 sha), PID 3141846. Báo riêng «đã chạy thật» (QD-100). FU-535 còn chờ lượt bộ tự kiểm 18:05 (C27).
- **FU-462 — điều kiện QD-091 câu 15 ĐẠT: 7/7 đêm liên tiếp (03/12 → 09/12).** Theo QD-100 điểm 6: CHƯA dời — trình phạm vi.
- **Luật giữ 08/12 có hai lỗ:** chỉ nhìn tệp git theo dõi, trong khi `artifacts/` bị .gitignore ⇒ **305 mốc** được tệp chưa commit trỏ tới; mẫu một gạch chéo lọt đường dẫn JSON hai gạch chéo ngược ⇒ 0 mốc hôm nay (lỗ có thật — thử chặn T7 bắt được — nhưng chưa làm sai mốc nào). Giữ đủ những mốc này thì chỉ dời được **26 mốc · 35,5 GB** (08/12 báo 331 mốc · 162,2 GB).
- **Lỗ thứ ba — không luật đường dẫn nào bắt được:** 3/4 script ĐÃ COMMIT của bản tổng kết 29/11 đọc ảnh chụp theo NGÀY hoặc đọc MỌI mốc ⇒ dời dù chỉ 26 mốc thì chạy lại các script đó ra số khác (RM-11).
- **Khuyến nghị: KHÔNG DỜI.** Nguồn và đích cùng ổ ⇒ dời không lấy lại byte nào; `artifacts/` đã .gitignore ⇒ gọn kho gần như không có lợi ích đo được; lựa chọn nào có dời cũng làm số tổng kết 29/11 chỉ tái lập được sau khi trả lại. Bốn lựa chọn D (không dời) · A 26 mốc · B 252 mốc · C 331 mốc — chờ owner.
- **Dời thử 3 mốc thật trên bản chép rồi trả lại:** giống từng byte · sha từng tệp = sha manifest lúc đồng bộ · integrity_check đầy đủ «ok» · đọc được 4 bảng khoá — cả 3/3. Lưu ý: mở DB chế độ WAL bằng `mode=ro` thường tạo tệp phụ cạnh DB ⇒ đọc ảnh chụp phải `immutable=1`.
- **Công cụ dời đã sửa** (luật giữ (d) · mục lục ghi dấu đã trả · cổng chạy trước khi quét); thử chặn **17/17**; bộ thử mới trên công cụ bản cũ: phép mới trượt **3/3** (RM-15).

## 2. Owner yêu cầu gì (nguyên văn)

Phiên này không có lời owner mới (chạy theo hẹn giờ 05:06 đã báo). Việc làm theo các lời trước:

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 08/12 ~11:32 | *"Xem xử lý tiếp đi em"* (kèm bài TanPhatAI ⇒ QD-100 — điểm 6: FU-462 dừng ở kiểm điều kiện, trình phạm vi mới) | YÊU_CẦU |
| 08/12 ~14:05 | *"Xem dùm a"* (kèm bài TanPhatAI chiều — mục FU-462: chưa dời; kiểm 7 đêm, danh sách, phạm vi mới rồi trình anh) | YÊU_CẦU |
| 06/12 ~23:55 | *"mục cần anh đồng ý xử lý hết đi em. các mục còn lại em tự xử lý được cũng tiến hành luôn."* | YÊU_CẦU |

## 3. Đào bới / phát hiện

**(1) Lượt 05:00 trên mã đợt tối** (`kiem_tu_nhien_toi.py 2026-12-09 --chi-se`, đo 05:06, chỉ đọc DB máy chủ):

| miền | dòng | giờ tạo | cặp ML (models_used) | cap_ml | lý do mang |
|---|---|---|---|---|---|
| MT | 38160 | 05:00:07 | xgboost + rf | xgboost + random-forest | `xgboost→` |
| MN | 38173 | 05:00:12 | meta + rf | meta-learning + random-forest | `meta-learning→` |
| MB | 38186 | 05:00:17 | meta + lstm | meta-learning + lstm | `meta-learning→` |

Nhật ký dịch vụ từ 00:00: Traceback 0 · dòng VERIFY_DEFERRED 0 (nhánh hiếm chưa gặp — chữ mới đã chứng minh bằng phép tĩnh V11328).

**(2) FU-462 — điều kiện:** 7/7 đêm (03/12 → 09/12), mỗi đêm đạt cả bốn phép.

**(3) FU-462 — luật giữ có ba lỗ:**
- `git grep` chỉ thấy tệp git theo dõi; `artifacts/` bị .gitignore ⇒ 305 mốc được 171 tệp chưa commit trỏ tới bị xếp vào DỜI. Trong đó 226 mốc chỉ có «bản kê» trỏ tới (10 tệp, mỗi tệp trỏ ≥ 20 mốc — kiểm kê tệp V10638, danh mục DB ứng viên của 2 phép tìm V11024), 79 mốc có báo cáo / bằng chứng trích dẫn.
- Mẫu một gạch chéo lọt đường dẫn JSON hai gạch chéo ngược ⇒ 0 mốc hôm nay (lỗ có thật — thử chặn T7 bắt được — nhưng chưa làm sai mốc nào).
- Script ĐÃ COMMIT đọc thư mục ảnh chụp theo ngày / mọi mốc — luật đường dẫn không bắt được:

| script | cách đọc | đổi nếu A | đổi nếu B | đổi nếu C |
|---|---|---|---|---|
| `docs/tong_ket_20261129/bao_cao_cuoi/bu/tc45_05_kiem_lien_tuc_va_loi64.py` | quét mọi mốc 20260420–20260601 | 0 | 170 | 246 |
| `docs/tong_ket_20261129/bao_cao_cuoi/soat/n04_snapshot_db.py` | chọn mốc gần nhất ≤ 8 mốc mẫu | 1 | 3 | 3 |
| `docs/tong_ket_20261129/bao_cao_cuoi/soat/n05_bang_bi_xoa.py` | quét mọi mốc có DB | 25 | 251 | 330 |
| `docs/tong_ket_20261129/bao_cao_cuoi/soat/n17_lich_su_trong_so.py` | quét mọi mốc có DB | 25 | 251 | 330 |

**(4) Dời thử 3 mốc thật (20260808_082653, 20260816_145410, 20260902_233615) trên bản chép rồi trả lại** — so từng tệp trước mọi lần mở:

| mốc | chế độ DB | giống từng byte | sha = manifest lúc đồng bộ | integrity_check | số dòng 4 bảng khoá | ngày cuối predictions / kết quả |
|---|---|---|---|---|---|---|
| 20260808_082653 | rollback | ✓ (5 tệp) | ✓ (4 tệp) | ok | predictions 11.997 · final_bundles 484 · lottery_results 15.232 · model_daily_eval 11.820 | 2026-08-08 / 2026-08-07 |
| 20260816_145410 | WAL | ✓ (5 tệp) | ✓ (4 tệp) | ok | predictions 12.644 · final_bundles 508 · lottery_results 15.286 · model_daily_eval 12.467 | 2026-08-16 / 2026-08-15 |
| 20260902_233615 | WAL | ✓ (5 tệp) | ✓ (4 tệp) | ok | predictions 14.039 · final_bundles 561 · lottery_results 15.403 · model_daily_eval 13.903 | 2026-09-02 / 2026-09-02 |

Lượt thử đầu (05:35) báo «khác từng byte» ở 2 mốc: chính phép thử mở DB chế độ WAL bằng `mode=ro` thường ⇒ SQLite tạo tệp `-wal` / `-shm` cạnh DB (dữ liệu không đổi — sha vẫn khớp manifest). Lượt này đổi sang `immutable=1`, so từng tệp trước mọi lần mở; mở thường lại sau cùng để biết: 2 mốc chế độ WAL (20260816_145410, 20260902_233615) tạo `lottery_ai.db-shm` + `lottery_ai.db-wal`; 1 mốc rollback không tạo.

**(5) Tham chiếu còn chạy:** mã đang chạy (dịch vụ · cron · hook · đầu phiên) chỉ đọc `latest_manifest.json` — mốc đó luôn giữ; 0 chỗ liệt kê thư mục ảnh chụp trong mã đang chạy. Mã liệt kê thư mục ảnh chụp: 30 chỗ ở 28 tệp (21 tệp chưa commit — phép một lần cũ).

**(6) Cùng một máy:** nguồn và đích cùng ổ, cùng một đĩa vật lý ⇒ dời là đổi tên (không lấy lại byte nào) và không tạo bản dự phòng độc lập. Các mốc ảnh chụp là nơi DUY NHẤT còn trạng thái DB cũ hơn vài ngày.

**(7) Thư mục tạm cũ của lượt thử chặn 08/12:** 1 thư mục · 1 tệp DB thử 8 KB (bảng `t`, một dòng tên mốc giả) — kiểm bằng liệt kê + mở chỉ đọc; chưa xoá, chờ owner.

## 4. Hướng xử lý và vì sao chọn

- Không dời (QD-100 điểm 6) — trình bốn lựa chọn, khuyến nghị **D — không dời**: không lấy lại byte nào (cùng ổ), lợi ích gọn kho gần như bằng 0 (artifacts/ đã .gitignore), còn lựa chọn nào có dời cũng làm số tổng kết 29/11 phải trả lại mới tái lập được (RM-11).
- Nếu owner vẫn muốn dời: A — không gãy tệp trỏ tới nào; chạy lại n04 · n05 · n17 của tổng kết 29/11 thì phải `--tra-lai` trước (n05 · n17 đọc MỌI mốc — không luật giữ nào tránh được).
- Không đề xuất bản dự phòng trong FU-462 (khác việc); chỉ nêu rủi ro một đĩa để owner biết.
- Sửa công cụ theo hướng GIỮ NHIỀU HƠN (an toàn hơn), kèm thử chặn hai chiều (RM-15) — dù khuyến nghị không dời, công cụ đúng vẫn cần nếu owner chọn A.

## 5. Đã làm gì

| việc | trước | sau | phiên bản | kiểm |
|---|---|---|---|---|
| kiểm lượt 05:00 (Q11-9) | chờ chạy thật | 3/3 miền `cap_ml` đúng cặp | V11330 | `dot_toi_0812/kiem_tu_nhien_toi_2026-12-09_se_out.txt` KIEM_TU_NHIEN_TOI=DAT |
| điều kiện FU-462 | 6/7 đêm (08/12) | 7/7 đêm | V11330 | tệp kiểm 09/12 (kho riêng) |
| luật giữ công cụ dời | (a)–(c), `git grep` một gạch chéo | (a)–(d): + tệp chưa commit, mẫu nhiều gạch chéo, bỏ cây ảnh chụp thật khi quét | V11330 | thử chặn T7 |
| mục lục khi trả lại | không ghi dấu ⇒ kiểm nơi nhận báo «thiếu» giả, `--doi` không dời lại được | ghi `tra_lai_luc` | V11330 | thử chặn T5b · T6b |
| thứ tự cổng | phân loại trước cổng | ba cổng trước, quét sau | V11330 | thử chặn T1–T3 (kèm QD hợp lệ — chỉ cổng điều kiện chặn) |
| tệp chạy khô | đè `doi_anh_chup_f19_kho_out.txt` | tệp mang ngày | V11330 | `doi_anh_chup_f19_kho_2026-12-09_out.txt` |
| dọn thư mục tạm của bộ thử | `rmtree(ignore_errors=True)` sót tệp git chỉ đọc | gỡ cờ chỉ đọc rồi xoá, sót thì báo | V11330 | chạy lại: không còn thư mục tạm mới |
| hồ sơ phạm vi | — | `fu462/ho_so_pham_vi_f19.py` + `HO_SO_PHAM_VI_FU462.md` (kho riêng) | V11330 | HO_SO_PHAM_VI_F19=XONG |

## 6. Cổng kiểm

- Không cài (không áp dụng phiếu cài); máy chủ chỉ đọc.
- Thử chặn công cụ dời 17/17 trên thư mục tạm; bộ thử mới trên công cụ bản HEAD: phép mới trượt 3/3 (T5b, T6b, T7), phép khác đạt 14/14.
- Hồ sơ phạm vi: số lựa chọn A trùng chạy khô của chính công cụ (26 mốc).
- `_v11085` · `_v11088` · `_v11062 --kiem` · `_v11027` · `_v10920` · `_v10921_report_gate` ① ② — kết quả trong thông điệp commit.

## 7. Vướng vấp

- Lượt thử chặn đầu tiên chạy hơn 10 phút: khi NGUON trỏ sang thư mục tạm, phép quét tệp trỏ tới không còn bỏ cây ảnh chụp thật ⇒ đọc ~600 tệp trace (~18 GB) mỗi lần gọi. Đã dừng (TaskStop không dừng tiến trình Python con trên Windows ⇒ Stop-Process), xoá thư mục tạm của nó sau khi xác nhận chỉ có 9 tệp thử; sửa: luôn bỏ cây ảnh chụp thật + bộ thử dùng kho git tạm.
- Bộ thử để sót 2 tệp đối tượng git chỉ đọc trong thư mục tạm (`ignore_errors` im lặng) — đã đọc nội dung (tệp thử), xoá, sửa phần dọn.
- T1–T3 cũ không kèm mã QD ⇒ cổng QD chặn trước, cổng điều kiện chưa thật sự được thử — nay kèm QD hợp lệ.
- Lượt hồ sơ đầu (05:35) báo dời thử «hỏng» 2/3 mốc — chính phép thử tạo tệp phụ WAL khi mở `mode=ro`; sửa phép thử, chạy lại đạt 3/3.

## 8. Gỡ về

- Không đổi gì đang chạy, không dời ảnh chụp nào. Gỡ = revert commit (công cụ + bộ thử + hồ sơ chỉ ở máy dev).

## 9. Theo dõi tiếp

- **FU-462:** chờ anh «FU-462 không dời» (khuyến nghị) / A / B / C ⇒ ghi mã QD. Thư mục tạm cũ của bộ thử: chờ anh nói «xoá».
- **FU-535:** sau 18:05 hôm nay `kiem_tu_nhien_toi.py 2026-12-09 --chi-c27` ⇒ đóng nếu đạt.
- **FU-500** (hạn hôm nay): chờ anh duyệt ảnh khung ④ + nhóm khoá API theo mã QD.
- **FU-539** (hạn 10/12) · FU-538 · FU-540 · Q12 từng mục (hạn 13/12) · FU-524 (đo tiếp tối 09–10/12) · FU-523 · FU-533 · FU-537.

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | 08/12 ~11:32 «Xem xử lý tiếp đi em» (⇒ QD-100 điểm 6) · 08/12 ~14:05 «Xem dùm a» (bài TanPhatAI chiều) | `docs/SO_TUONG_TAC_OWNER.md` |
| `CODE_DID` | lượt 05:00: `cap_ml` đúng 3/3 · công cụ dời: luật giữ (a)–(d), thử chặn 17/17, dời thử 3 mốc thật rồi trả lại đạt; chưa dời | `evidence/thu_chan_doi_f19_out.txt` · `evidence/thu_chan_ma_cu_f19_out.txt` |
| `DOC_SAID` | V11318: «dời 331 mốc 162,2 GB, giữ 243 mốc tệp đã commit trỏ tới» — LỆCH với luật giữ đúng: con số đó là lựa chọn C, gãy 79 mốc được trích dẫn + script tổng kết 29/11 | `docs/FOLLOW_UP_TRACKER.md` (FU-462, V11318) |

TanPhatAI cần làm: ghi V11330 — lượt 05:00 09/12 trên mã đợt tối: `cap_ml` đúng 3/3 miền (Q11-9 «đã chạy thật»); FU-535 chờ C27 18:05. FU-462: điều kiện 7/7 đêm đạt; luật giữ 08/12 sót 305 mốc (tệp chưa commit; mẫu JSON gạch chéo kép: 0 mốc hôm nay (lỗ có thật — thử chặn T7 bắt được — nhưng chưa làm sai mốc nào)) và không bắt script tổng kết 29/11 đọc theo ngày / mọi mốc; khuyến nghị KHÔNG DỜI (cùng ổ ⇒ 0 byte; artifacts/ đã .gitignore) — bốn lựa chọn chờ owner (QD-100 điểm 6); dời thử 3 mốc thật rồi trả lại đạt. Không có mã đi trước tài liệu.
