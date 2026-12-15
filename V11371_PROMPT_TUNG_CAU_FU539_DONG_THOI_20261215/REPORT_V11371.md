# REPORT V11371 — tối 15/12: prompt bảng từng câu trước / sau (chỉ thị 4) · FU-539 thử chạy đồng thời trên bản chép (chỉ thị 2) · FU-539 lượt tự nhiên tối 15/12

**Ngày:** 15/12/2026 (19:2x → 20:0x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23) — chỉ thị 2 và 4 của bài TanPhatAI anh chuyển (QD-104 b · d)
· **Không cài gì, không sửa prompt, không gọi AI, không khởi động lại máy chủ.**

**Tầng từng phần (RM-12):**
- Bảng prompt: `CODE_READ` + ca thử chạy trên mã thật trong kho (máy dev, không mạng, không DB). Phép đo nhãn đọc DB máy chủ (chỉ đọc).
- Thử chạy đồng thời: `REPORT_PROVEN` **trên bản chép** (máy dev, khoá mạng). Không phải `RUNTIME_PROVEN`. Tần suất xảy ra thật chưa đo.
- Lượt tự nhiên tối 15/12: lượt chạy thật theo lịch trên máy chủ, đọc chỉ đọc bằng hai đường đọc riêng.

## 1. Tóm tắt

- **Prompt — bảng từng câu trước / sau xong** (`prompt/BANG_TUNG_CAU_TRUOC_SAU_20261215.md`):
  - đủ 21 câu + 15 câu liên quan, 67 dòng chia bốn loại: A-1 sửa mâu thuẫn chữ (33) · A-2 chữ chạm nhãn / số phụ / ví dụ (16) · B đổi dữ kiện (6) ·
    C đổi mã (12);
  - mỗi dòng có câu trước nguyên văn (dò lại trên 3 bản prompt thật 14/12), câu sau, mức tác động (trực tiếp / gián tiếp mạnh / gián tiếp yếu — không dòng
    nào ghi «không ảnh hưởng») và phép kiểm;
  - chia 5 đợt (0 → 4), mỗi đợt một mã QD, một phiếu cài; đối chứng cũ ↔ mới cần **720–1.440 lượt gọi AI**, chỉ chạy khi anh duyệt mã QD.
- **Nhãn không hợp lệ — chỗ hở ở mã, không ở prompt:**
  - nhãn viết thường `chot_ha` **lọt qua** bộ soát nhãn nhưng FINAL viết hoa nó ⇒ hệ số **×1,5**; nhãn đúng chữ `CHOT_HA` cùng điều kiện bị hạ SKIP
    **×0,7** (chạy trên mã thật, 24 ca);
  - **đo trên DB máy chủ, 01/08 → 14/12:** 0 nhãn thô lạ trên 2.007 dòng AI đọc được · 0 nhãn đã lưu lạ trên 5.313 dòng ⇒ chỗ hở **chưa từng xảy
    ra**; đợt 0 (bộ kiểm nhãn) là chặn trước, không phải sửa một lỗi đã làm lệch phiếu.
- **FU-539 — thử chạy đồng thời trên bản chép** (`fu539/DONG_THOI_539_20261215.md`):
  - 35 ca × ba miền (chồng giờ · khác nội dung · lỗi nguồn · ghi dở · kết quả về từng phần), gọi đúng hàm thật, so **nội dung** (băm từng đài), giờ tạo,
    trạng thái chấm — không đếm dòng suông;
  - mã hiện nay: 17 an toàn · **18 rủi ro**, trong đó **3 lối nặng**: đài đã dò bị ghi đè sau khi dò; riêng MB còn để bảng `predictions` chấm theo nội
    dung cũ trong khi `final_bundles` chấm theo nội dung mới;
  - **theo lịch hai job không chồng nhau** (lượt bổ sung chạy 35 phút sau giờ cào, job cào chính chờ tối đa 30 phút) — chỉ chồng khi job cào chạy quá 35
    phút, khi khởi động trùng giờ hoặc khi chạy tay;
  - bản vá thử **K1** (khoá theo miền) + **K2** (bật cờ cập nhật): 35/35 an toàn, 15 ca cũ vẫn đạt. Chỉ thử trong thư mục tạm, **chưa sửa mã, chưa cài**.
- **FU-539 — lượt tự nhiên tối 15/12 đủ và sạch:**
  - lượt cào MN 16:37 · MT 17:30 · MB 18:33 đủ đài, 0 lỗi, 0 lần thử lại;
  - lượt bổ sung 17:05 · 18:05 · 19:05 · 19:40 đều «đủ ngay, không cào»; cảnh báo 17:10 · 18:10 · 19:10 · 19:45 đều XONG, mọi miền ĐỦ;
  - **số đã chốt không đổi cột nào** (so bằng bộ đọc và bằng đường đọc riêng); chỉ các cột trạng thái trúng đổi sau giờ xổ;
  - còn lượt 04:40 + cảnh báo 04:45 sáng 16/12.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN |

Không có lời anh mới với phiên này kể từ 18:52:23. Bản này làm hai chỉ thị của bài TanPhatAI anh chuyển (chép nguyên văn ở
`chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`, ghi thành QD-104 ở V11370):
- chỉ thị 2 (FU-539): *tái hiện chạy đồng thời và các ca thiếu đài, lỗi nguồn, ghi dở trên bản sao; so nội dung dữ liệu và trạng thái chấm* — phần lịch Tết
  2027 đã báo ở V11370;
- chỉ thị 4 (prompt): *bảng từng câu trước / sau và tác động; nhãn không hợp lệ xử ở cả prompt và bộ kiểm; tách sửa mâu thuẫn khỏi đổi dữ liệu / phép tính;
  thử cô lập; không cài*.

## 3. Đào bới / phát hiện

1. **Bảng prompt** (tác tử con soạn; em soát lại):
   - **Câu trích:** `prompt/kiem_bang_tung_cau.py` dò lại mọi câu trong cột TRƯỚC trên 3 bản prompt thật 14/12. Ngoài các tên mã cố ý (tên cột, tên
     biến), chỉ một câu không có trong bản thật — A2-04, vì đó là câu đã sửa ở đợt 1. Số dòng ghi kèm đều đúng (±3).
   - **Ca thử nhãn lạ** (`prompt/thu_nhan_la.py`, 24 ca, mã thật trong kho, không mạng): em chạy lại trong kho — trùng kết quả tác tử con. Chính:
     `chot_ha` / `Chot_Ha` ×1,5 không qua bộ soát · `CHOT_HA` ×0,7 · nhãn lạ khác ×1,0 · `["CHOT_HA"]` dạng danh sách bị nối thành nhãn hợp lệ, không
     báo · `verdict` dạng chuỗi văng `AttributeError` · mức phạt hội tụ −1,5 áp cho mọi nhãn có số.
   - **Em đính chính một ý:** ca `verdict` dạng chuỗi — mã bắt lỗi **theo từng model** (`scheduler.py` khối `except Exception` quanh
     `_process_ai_model_result`) ⇒ chỉ lượt của model đó mất số (dòng chẩn đoán `SYSTEM_EXCEPTION`), không phải cả lượt ba model.
   - **Đo trên DB máy chủ** (`prompt/do_nhan_hoa_thuong_1512.py`, chỉ đọc): phép đo nền trước viết hoa nhãn trước khi đếm, nên không trả lời được «đã
     từng xảy ra chưa». Phép mới đếm nguyên chữ: 0 / 2.007 (thô) · 0 / 5.313 (đã lưu). Bốn model ML ghi `verdict` dạng chuỗi vào `analysis_text` —
     đó là bộ ghi ML, không đi qua đường đọc nhãn của lượt AI, không phải ca lỗi.
   - **Điều khó trong bảng:** dòng khoá nhãn — tác tử con nghiêng N-i (luôn `CHOT_HA`, bộ soát tự hạ) vì 05 → 14/12 không model nào tự trả SKIP; đổi nhãn
     một model kéo theo mức phạt hội tụ của model khác · ngưỡng S51–S53 phải đổi đồng bộ bốn chỗ trong `gpt_analyzer.py` · trần MB (T1/T2/T3) chạm điều
     anh GIỮ ở QD-094 · câu «FOCUS VÀO THỨ» phải đi cùng khối lịch sử L3.
2. **Thử chạy đồng thời FU-539** (tác tử con dựng; em soát mã):
   - **Cách dựng:** chép `web/backend` vào thư mục tạm; hai luồng thật gọi đúng `_sync_auto_update` (job cào chính) và `_run_bo_sung_dai_job` (lượt bổ
     sung); nguồn giả dùng bộ đọc thật trên trang thật đã lưu ngày 12/12; chấm bằng hàm thật rồi chấm lại trên bản chép DB cuối để so; khoá mạng; xoá
     5/5 thư mục tạm; `scheduler.py` trong kho sha `42624287ff805250` trước và sau.
   - **Ba lối nặng** — em mở mã soát từng dòng trích:
     - **R1 (MN · MT):** job cào chính đọc danh sách đài và soát khoá «đã dò» **một lần ở đầu** (`scheduler.py:1452-1460`), rồi ghi đài nó coi là mới
       (`1474-1481`) bằng `INSERT OR REPLACE` (`database.py:2370`). Lượt bổ sung ghi + dò + bật cờ «đã dò» trong lúc đó ⇒ job cào chính ghi đè đài đã
       dò. Chấm cuối vẫn khớp vì có `force_reverify=True` (`1488-1490`), nhưng nội dung đã dò bị đổi sau khi dò.
     - **R2 (MB):** MB một đài ⇒ job cào chính đi nhánh cào lần đầu (`1584-1592`), ghi không đọc lại ⇒ ghi đè; cổng MB chấm không `force`
       (`1892-1893`) nên khoá số-đài (`database.py:2902-2916`) giữ kết quả cũ ⇒ `predictions` lệch DB cuối 2/4 dòng, `final_bundles` khớp.
     - **R3 (ba miền):** lượt bổ sung soát cờ «job chính đang chạy» chỉ ở đầu (`2757`); khe giữa đọc lại (`2823`) và ghi (`2828`); dò (`2852`/`2854`)
       không soát lại cờ «đã dò». Khe tự nhiên chỉ vài phần nghìn giây; bộ thử nới bằng trễ 6 giây ⇒ chứng minh **có lối sai**, chưa đo xác suất.
   - **Ba rủi ro nhẹ:** chấm lại sau khi miền đã dò · giờ tạo đổi sau khi dò · cờ `{miền}_updated` đứng 0 sau ghi dở (chỉ bật khi lúc đầu DB trống,
     `2835-2836`) nên trang theo dõi báo «cờ cũ».
   - **Lần chạy đầu báo nhầm C6_MB rủi ro** — lỗi của bộ thử (`{}` bị coi là rỗng nên lấy nhầm ảnh cuối), đã sửa và chạy lại toàn bộ (400 giây).
   - **Chưa thử:** mất điện / tiến trình bị giết giữa lúc ghi · đĩa đầy · DB bị khoá · nhiều tiến trình · `POST /api/update/{region}` ·
     `_delayed_rescrape_job` · các hàm chốt sổ thật · khe tự nhiên.
3. **Lượt tự nhiên tối 15/12** (hai đường đọc riêng):
   - **Bộ đọc** `fu539/doc_tu_nhien_539d.py` (đọc 17:10 · 18:10 · 19:10 · 19:51): xếp loại từng lượt bổ sung từ dòng nhật ký thật — cả 6 lượt «đủ ngay —
     không cào» · `system_alerts` SCRAPE_* 0 · nhật ký cảnh báo 0 Traceback · crontab 3 dòng · 5/5 job bổ sung.
   - **Đường đọc riêng** `fu539/doi_chieu_tho_539_1512.py` (đọc 17:19 · 18:18 · 19:17 · 19:51), không lấy kết luận ĐẠT của bộ đọc làm bằng chứng:
     - A. nội dung giải từng đài: MN 3 đài × 18 số · MT 2 đài × 18 số · MB 1 đài × 27 số, đuôi đặc biệt và giải tám khớp;
     - B. so **từng cột** hai bảng số chốt với bản chụp của chính nó (17:18 · 18:01): cột số đổi 0; chỉ cột trạng thái trúng đổi sau giờ xổ. Lúc 17:18 → 18:01
       có 7 dòng MB `rerun_post_mn` được thay bằng `rerun_post_mt` — đó là lượt chạy lại MB **trước** hạn chốt 17:58, đúng thiết kế, không phải FINAL đổi;
       công cụ nay ghi rõ miền + nguồn chạy và cảnh báo khi bản chụp làm trước hạn chốt của miền;
     - C. nhật ký tiến trình: đủ 6 dòng `[BO_SUNG_DAI_SKIP]`, cùng PID;
     - D. tiến trình đang phục vụ: PID 4045961 cả ngày, khởi động 12:28:44.
   - **Bộ cào 539c v3** (`chi_thi_1412/fu539c3/kiem_tu_nhien_539c3.py`, đọc 18:50): MN nguồn xskt 3 đài · MT xskt 2 đài · MB xsdp 1 đài (một nguồn duy
     nhất có số) · 0 lỗi · 0 lần thử lại · 0 «không ghi vì thiếu».
   - **So với bản chụp số chốt của bộ đọc** (MN 15:50 · MT 17:00 · MB 18:00): đổi số 0 · mất 0 · dòng mới 0 ở cả ba miền.

## 4. Hướng xử lý và vì sao chọn

- **Giao hai việc nặng cho tác tử con chạy song song**, em soát lại khẳng định nặng nhất trên mã trước khi báo: cả hai việc chỉ đọc mã / chạy trên bản
  chép, đầu vào rõ.
- **Không sửa prompt, không sửa mã, không cài:** QD-104 (d) ghi «không cài»; bản vá khoá miền đổi cơ chế đang chạy ⇒ cần mã QD riêng + phiếu cài.
- **Đo thêm trên DB máy chủ** thay vì để «chưa biết» trong bảng prompt: một phép chỉ đọc trả lời được câu «lỗi nhãn đã từng làm lệch phiếu chưa».
- **Đổi tên đề xuất của bộ thử chạy đồng thời từ E1–E3 thành K1–K3:** FU-539 đã có E1–E3 từ V11366 (E2 = cảnh báo ngày Tết) — trùng tên dễ khiến anh
  trả lời nhầm mục.
- **Lượt tự nhiên đọc bằng hai đường riêng** theo đúng chỉ thị 15/12: không lấy PASS của bộ đọc làm bằng chứng duy nhất.

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | bảng từng câu trước / sau (tác tử con) + một dòng kết quả đo thêm | `chi_thi_1512/prompt/BANG_TUNG_CAU_TRUOC_SAU_20261215.md` |
| 2 | chép hai script tác tử con từ thư mục nháp vào kho (đổi đường dẫn cứng sang đường tương đối) rồi chạy lại | `prompt/thu_nhan_la.py` · `_out.txt` · `prompt/kiem_bang_tung_cau.py` · `_out.txt` |
| 3 | đo nhãn nguyên chữ trên DB máy chủ (chỉ đọc) | `prompt/do_nhan_hoa_thuong_1512.py` · `_out.txt` (kho riêng) |
| 4 | thử chạy đồng thời 35 ca (tác tử con) + ghi chú đổi tên K1–K3 + đổi chữ dòng gỡ về | `chi_thi_1512/fu539/DONG_THOI_539_20261215.md` · `thu_dong_thoi_539.py` · `_out.txt` · `_out.json` |
| 5 | đọc lượt tự nhiên tối 15/12 bằng bộ đọc + bản chụp số chốt | `fu539/doc_tu_nhien_539d_20261215_{1710,1810,1910,1945}_out.txt` · `fu539/chup_final_20261215_{1550,1700,1800}.json` |
| 6 | đường đọc riêng (nội dung giải · so từng cột · nhật ký tiến trình · PID) + bộ thử 7 ca | `fu539/doi_chieu_tho_539_1512.py` · `doi_chieu_tho_539_20261215_{1719,1818,1917,1951}_out.txt` · `doi_chieu_tho_chup_20261215_{1718,1801}.json` · `thu_doi_chieu_tho_539.py` · `_out.txt` |
| 7 | đọc bộ cào 539c v3 lượt tự nhiên | `chi_thi_1412/fu539c3/kiem_tu_nhien_539c3_2026-12-15_out.txt` |
| 8 | bốn mặt + sổ theo dõi (FU-539) + bảng việc mở | `chi_thi_1512/ghi_tai_lieu_v11371.py` |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `prompt/kiem_bang_tung_cau.py` | 67 dòng (A-1 33 · A-2 16 · B 6 · C 12) · 1 câu ngoài bản thật (A2-04, câu đã sửa) + 8 tên mã cố ý · 0 dòng lệch số dòng ghi · phụ lục chạy exit 0 |
| `prompt/thu_nhan_la.py` (24 ca, mã thật trong kho) | trùng kết quả tác tử con: `chot_ha` ×1,5 không qua bộ soát · `CHOT_HA` ×0,7 · `verdict` chuỗi ⇒ `AttributeError` |
| `prompt/do_nhan_hoa_thuong_1512.py` (DB máy chủ, `mode=ro`) | `NHAN_HOA_THUONG=XONG` · nhãn lưu lạ 0 / 5.313 · nhãn thô lạ (model không phải ML) 0 / 2.007 |
| `fu539/thu_dong_thoi_539.py` | `THU_DONG_THOI_539`: mã gốc 17 AN_TOAN · 18 RUI_RO · 0 KHONG_DUNG_DUOC / 35 · mã vá thử 35/35 AN_TOAN · hồi quy 15/15 · `VA_CHAN_DUOC=CO` · thư mục tạm xoá 5/5 · `scheduler.py` sha không đổi |
| `fu539/doc_tu_nhien_539d.py` 4 lượt | `TU_NHIEN_539D_1710=DAT` · `_1810=DAT` · `_1910=DAT` · `_1945=DAT` |
| `fu539/thu_doi_chieu_tho_539.py` | `THU_DOI_CHIEU_THO=DAT (7/7)` |
| `fu539/doi_chieu_tho_539_1512.py` 19:51 | cột số đổi 0 ở cả hai bản chụp · 6 dòng `[BO_SUNG_DAI_SKIP]` · PID 4045961 |
| `kiem_tu_nhien_539c3.py` 18:50 | `TU_NHIEN_539C3=DAT` |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11371_20261215.md` sau khi chạy |

Phiếu cài: không áp dụng vì không cài gì. Mọi phép đọc máy chủ mở DB `mode=ro` và chỉ đọc nhật ký.

## 7. Vướng vấp

- **Hai script của tác tử con nằm ở thư mục nháp** (ngoài kho) ⇒ số trong bảng không tái lập được từ kho (RM-11). Em chép vào kho, đổi đường dẫn cứng sang
  đường tương đối, chạy lại — kết quả trùng.
- **Bảng prompt ghi «chưa biết 06 → 14/12»** vì phép đo nền viết hoa nhãn trước khi đếm. Em đo thêm bằng phép đếm nguyên chữ thay vì để trống.
- **Lần đo nhãn đầu thiếu mẫu số** — báo «0 ca lạ» mà chưa biết bao nhiêu dòng AI có nhãn thô đọc được. Em thêm cột mẫu số rồi đo lại: 2.007 dòng.
- **Bộ thử chạy đồng thời báo nhầm một ca ở lần chạy đầu** (lỗi bộ thử) — tác tử con đã sửa và chạy lại toàn bộ.
- **Trùng tên đề xuất E1–E3** với FU-539 cũ — đổi thành K1–K3 (mục 4).
- **Số hiệu:** em hẹn số V11371 với phiên Hermes trước khi tạo tệp (sau va chạm V11369 ở V11370).

## 8. Gỡ về

- Mọi tệp bản này là tài liệu, bộ thử hoặc bộ đọc trên máy dev ⇒ xoá tệp / `git revert` là xong.
- Dòng kết quả đo thêm trong bảng prompt và ghi chú K1–K3 trong hồ sơ chạy đồng thời: `git checkout` bản trước.
- Không có gì trên máy chủ phải gỡ.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-539 lượt bổ sung 04:40 + cảnh báo 04:45 sáng 16/12 (hẹn đọc 04:51) | agent | 16/12 |
| FU-539 K1–K3 (khoá miền job cào ↔ lượt bổ sung · cờ cập nhật · hai đường ghi còn lại): **anh** chọn «K1 + K2 thử thêm rồi trình cài» hay «để nguyên» | **anh** — đổi cơ chế đang chạy ⇒ cần mã QD | không gấp (theo lịch hai job không chồng) |
| FU-539 K1: hai nhánh của bản vá chưa chạy tới (hết trần chờ 120 giây · lưới soát lại trước ghi / dò) · soát trên máy chủ dịch vụ chạy đúng một tiến trình | agent — trước khi trình cài | — |
| FU-539 E2 (cảnh báo ngày Tết MB 2027) · tra lại lịch Tết đầu 01/2027 | **anh** quyết E2 · agent tra lại | trước 04/02/2027 |
| prompt: anh chọn theo mẫu «đợt 0 W1 · đợt 1 T2 · #15 B · N-i · A-2 gộp · L3 · đối chứng 360» (thay mẫu «P1 · T2 · L3» của V11367) — hoặc «giữ nguyên» | **anh** — mỗi đợt cần mã QD; mọi lượt gọi AI đối chứng cần anh duyệt | — |
| FU-493: «D3 có · D4 bản chỉ báo có · D2 b» | **anh** | D3 trước 02:00 Chủ Nhật 20/12 |
| FU-493: thử học lại hỏng + hồi phục trên bản chép · 12 mục chưa xác minh của sơ đồ phụ thuộc | agent | trước 20/12 |
| FU-496: anh xem 7 dòng trên trình duyệt · thử gỡ khi lỗi giữa chừng trên bản chép (QD-104 e) | **anh** xem · agent thử | 17/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23) — chỉ thị 2 và 4 của bài anh chuyển | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md` · QD-104 |
| `CODE_DID` | nhãn `chot_ha` lọt bộ soát mà ×1,5 · `verdict` chuỗi chỉ làm mất lượt của một model · job cào chính đọc / soát khoá một lần rồi ghi đè · lượt bổ sung soát cờ chỉ ở đầu · lượt tự nhiên tối 15/12 không đổi số chốt | `thu_nhan_la_out.txt` · `scheduler.py:1452-1490 · 1584-1592 · 2757 · 2823-2854` · `doi_chieu_tho_539_20261215_1951_out.txt` |
| `DOC_SAID` | bảng prompt «06 → 14/12 chưa biết» · tài liệu ghi dịch vụ chạy một tiến trình (`docs/GITHUB_KHO_VA_QUYEN.md:48`) | `BANG_TUNG_CAU_TRUOC_SAU_20261215.md` · `DONG_THOI_539_20261215.md` mục 4 |

**Lệch phải báo:**
- `DOC_SAID` (bảng prompt, bản tác tử con) «chưa biết 06 → 14/12» ≠ phép đo nguyên chữ (0 / 2.007) — đã ghi thêm dòng kết quả vào bảng.
- Bản tóm tắt của tác tử con ghi `verdict` chuỗi làm «cả lượt mất số» ≠ `CODE_DID` (bắt lỗi theo từng model). Thân bảng ghi «lượt mất (dòng chẩn đoán
  rỗng)» — đúng với một model; em ghi rõ ở bảng và ở đây.
- `DOC_SAID` «dịch vụ chạy một tiến trình» chưa soát trên máy chủ — điều kiện để khoá trong bộ nhớ (K1) có tác dụng; phải soát trước khi trình cài.

TanPhatAI cần làm: (1) ghi V11371 vào «00 · Current Control»: bảng prompt từng câu đã xong (67 dòng, 5 đợt, mỗi đợt một mã QD; đối chứng 720–1.440 lượt AI cần anh duyệt) — mẫu trả lời mới «đợt 0 W1 · đợt 1 T2 · #15 B · N-i · A-2 gộp · L3 · đối chứng 360» **thay** mẫu «P1 · T2 · L3»; chỗ hở nhãn viết thường ×1,5 có trong mã nhưng **chưa từng xảy ra** (0 / 2.007, 01/08 → 14/12); (2) FU-539: lượt tự nhiên tối 15/12 đủ và sạch (số chốt không đổi, hai đường đọc); thử chạy đồng thời trên bản chép tìm 3 lối nặng khi hai job chồng giờ — theo lịch không chồng; đề xuất **K1–K3** (khác E1–E3 của V11366) chờ anh, cần mã QD; (3) còn lượt 04:40 / 04:45 sáng 16/12. Không có code đi trước tài liệu trong bản này.
