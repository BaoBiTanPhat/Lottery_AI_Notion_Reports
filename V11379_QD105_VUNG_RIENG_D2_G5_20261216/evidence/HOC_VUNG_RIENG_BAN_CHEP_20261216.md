# FU-493 · QD-105 (1) — HỌC VÀO VÙNG RIÊNG, KIỂM XONG MỚI THAY CẢ BỘ: thử trên bản chép (16/12/2026)

**Tầng (RM-12):** `REPORT_PROVEN` **trên bản chép**: thư mục tạm cô lập trên máy chủ, đã xoá sau khi xong. **BẢN THỬ, CHƯA CÀI.** Không đổi cơ chế
đang chạy, không khởi động lại, không gọi AI. Bộ học lại đang phục vụ trên máy chủ vẫn là bản cũ (băm bản kho = bản đang phục vụ, kiểm lúc dựng).

## 1. Việc là gì

Owner chuyển chỉ thị TanPhatAI 16/12 11:29:46 (QD-105 mục 1), nguyên văn hai câu dưới. Bản kho công khai có thể che hai dòng trích này vì chữ trong
câu; bản đủ ở kho riêng và ở `chi_thi_1612/BAI_TANPHATAI_1612_NGUYEN_VAN.md`.

> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
>
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*

**Lịch học lại hằng tuần giữ nguyên** (Chủ Nhật 02:00, QD-038 · QD-102). Tệp này chỉ thử một cách học khác **trên bản chép**.

**Vì sao cần.** Lượt V11376 (học thật trên bản chép, mã đang chạy + D3) cho thấy: bộ học lại hiện nay ghi **thẳng vào thư mục model đang phục vụ**. Học
chết giữa chừng thì thư mục đó thành **bộ trộn** cũ / mới kèm một tệp 0 byte (ca H2), hoặc một tệp LSTM ghi dở (ca H3b). Không có gì tự trả về.

## 2. Cách làm mới — tóm tắt từng bước

Bản thử: `staging/_v10646_retrain_guard.py` (bộ học lại) + `staging/_v20261215_van_tay_model.py` (kiểm vân tay D4, thêm phép soát thay bộ dở dang).

| bước | làm gì |
|---|---|
| 1 | chụp mốc **trước học** (như D3). Chụp hỏng thì dừng, không học |
| 2 | dọn vùng riêng cũ: giữ **một** vùng hỏng gần nhất để tra |
| 3 | dựng **vùng riêng** `data/hoc_vung_rieng/<giờ>/`: soát đĩa trống trước (cần ≥ ước tính + 2.048 MB), chép mã, model, tệp dữ liệu học, chép DB bằng API sao chép của SQLite từ kết nối **chỉ đọc**; gỡ mọi liên kết trỏ ra ngoài |
| 4 | học **trong vùng riêng**: `_retrain_all.py` rồi LSTM từng miền, thư mục làm việc trong vùng |
| 5 | **kiểm từng model** (12 model): có dòng `training_history` OK trong DB vùng · đủ tệp · khác 0 byte · ghi sau giờ bắt đầu · **nạp thử được**. Ghi băm mọi tệp đã kiểm |
| 6 | **thay cả bộ** chỉ khi 12/12 đạt: soát xung đột (bộ đang phục vụ phải còn đúng như mốc trước học) → nhật ký thay bộ → chép từng tệp sang tên tạm `.vr_tmp`, soát băm khớp lúc kiểm → đổi tên lần lượt → ghi XONG |
| 7 | chuyển `training_history`: thay xong thì chép dòng của vùng sang DB thật; không thay thì ghi FAILED «KHONG_THAY_BO …» cho dòng còn thiếu trong ngày |
| 8 | thay xong: chụp mốc sau học, xoá vùng. Không thay: cảnh báo **RETRAIN_SET_NOT_SWAPPED** (WARNING), bộ đang phục vụ giữ nguyên, giữ vùng để tra |
| 9 | **phục hồi khi chết giữa chừng** (`--phuc-hoi`, và tự chạy đầu mỗi lượt bộ học lại): nhật ký thay bộ còn ở pha chép / đổi tên ⇒ xoá tệp tạm, trả bộ trước học cho đúng những tệp đã đổi, chụp mốc `post_phuc_hoi`, cảnh báo **RETRAIN_SWAP_INTERRUPTED** (CRITICAL); vùng đang học dở ⇒ đánh dấu BO_DO |

**Sửa thêm hai lỗi đã thấy ở V11376 (chỉ trong bản thử):**

- **Đếm lỗi sai khi học chết giữa chừng.** Mã đang chạy đọc tệp kết quả của **lượt trước** nên ghi «1/12» khi thật là 5/12. Bản thử xoá tệp kết quả cũ
  khỏi vùng trước khi học, và đếm theo phép kiểm từng model.
- **LSTM trả rỗng vẫn ghi OK.** `train_lstm` trả rỗng khi thiếu torch hay thiếu tệp dữ liệu (`lstm_model.py:58-69`), mã đang chạy vẫn ghi OK với AUC
  rỗng. Bản thử ghi FAILED.

Cả hai đều là đổi hành vi bộ học lại ⇒ đi cùng gói, cần duyệt khi cài.

## 3. Cô lập

| lớp | bằng chứng |
|---|---|
| lớp chặn nạp vào mọi tiến trình python (`sitecustomize_vung_rieng.py`) | nạp vào **26** tiến trình · **0** dòng `CHAN` (không lần nào định ghi ra ngoài bản chép, mở DB ngoài, gọi mạng) · 2 lần giết giả có chủ ý · 6 lần chặn torch có chủ ý (ca VRL) |
| tài nguyên | giới hạn 1.500 MB + 1 CPU; bộ nhớ lớn nhất ca VR1: **403 MB** |
| liên kết | 0 liên kết trong cây mã và thư mục model chép |
| DB chép | 12,3 giây; đếm bốn bảng bằng nhau (`training_history` 459 · `ml_retrain_guard_log` 225 · `lottery_results` 16.087 · `predictions` 18.205) |
| **trạng thái đang phục vụ trước / sau** | băm 18 tệp model `aa56fe90d3a22b64` · băm danh sách mốc `3641050f867d8d88` · 6 mốc · PID dịch vụ `4045961` — **không đổi cả bốn** |

Chỗ chưa kín như V11376: `torch.save` mở tệp bằng mã C++, không qua sự kiện mở tệp của Python. Với LSTM, chứng cứ là đường lưu suy từ vị trí tệp và băm
18 tệp đang phục vụ không đổi.

## 4. Các ca và kết quả — 72/72 phép đạt

Đầu ra: `dien_tap_vung_rieng_out.txt` · `ket_qua_vung_rieng.json`. Bản chép dựng 11:58, chạy 11:59 → 12:19, xoá 12:21 (giờ VN). Trong bản chép, «đang
phục vụ» = thư mục model của bản chép.

| ca | làm gì | thấy gì | phép |
|---|---|---|---|
| **VR0** | nguyên trạng | kiểm vân tay `CHUA_CO_MOC` · nạp 18/18 | — |
| **VR1** | học lại thật, lượt bình thường | mã 0 · **367,5 giây** · vùng riêng 1.195 MB dựng 6,8 giây · kiểm 12/12 · thay bộ XONG 28 tệp · 18/18 tệp model đổi · mốc sau học khớp 18/18 · `KHOP` · nạp 18/18 · `training_history` 12 dòng OK · tệp kết quả mới `so_loi` 0 · không còn vùng riêng, không còn tệp tạm | **11/11** |
| **VR2** | giết `_retrain_all.py` đúng lúc mở `xgboost_MT.joblib` để ghi **trong vùng riêng** (đối chứng ca H2 của V11376) | mã 1 · kiểm vùng **7/12** · 5 model không đạt đúng tên: MT/xgboost (tệp 0 byte, không nạp được) · MT/random-forest · MB × 3 (chưa tới lượt) · **KHÔNG thay bộ** · bộ đang phục vụ = VR1 18/18 · `KHOP` · không có mốc sau học · cảnh báo RETRAIN_SET_NOT_SWAPPED · dòng OK của VR1 không bị ghi đè · vùng giữ lại để tra | **11/11** |
| **VR3** | giết **cả bộ học lại lẫn tiến trình con** khi đang lưu LSTM MB trong vùng (như mất điện; đối chứng ca H3b) | mã −9 · bộ đang phục vụ = VR1 18/18 · không tệp tạm · không dòng nhật ký nào (chết trước khi ghi) · vùng ở trạng thái DANG_HOC · `--phuc-hoi` mã 0 trong 0,3 giây: đánh dấu vùng BO_DO, **không** trả model nào (không có gì cần trả), xoá vùng hỏng cũ hơn · `KHOP` | **13/13** |
| **VR4** | chết **giữa lúc thay bộ**, sau 6/18 lần đổi tên | bộ đang phục vụ lẫn 6 tệp mới · 12 tệp tạm còn sót · nhật ký ở pha DOI_TEN · kiểm vân tay báo `LECH 6` + **thay bộ dở dang** · `--phuc-hoi` mã 0 trong 1,3 giây: trả đúng 6 tệp về bộ trước học, xoá tệp tạm, nhật ký DA_TRA_VE, chụp mốc `post_phuc_hoi`, cảnh báo **CRITICAL** RETRAIN_SWAP_INTERRUPTED · 18/18 = VR1 · `KHOP` · nạp 18/18 | **12/12** |
| **VR5** | xung đột: một tệp model đang phục vụ bị thay tay trong lúc học | **KHÔNG thay** (`XUNG_DOT`, đúng tệp `random-forest_MN.joblib`) · không nhật ký · không tệp tạm · chỉ tệp thay tay lệch | **8/8** |
| **VR6** | tệp trong vùng bị hỏng **sau** khi kiểm | pha chép bắt được băm lệch (`xgboost_MB.joblib`) ⇒ **KHÔNG thay**, nhật ký HUY_CHEP, không tệp tạm, bộ đang phục vụ không đổi | **6/6** |
| **VRL** | thiếu torch ở tiến trình học LSTM | đầu lượt tự phục hồi (đánh dấu vùng của VR4 BO_DO) · LSTM ba miền **FAILED** («train_lstm tra rong … khong co model moi»), không còn «OK AUC rỗng» · kiểm 9/12 · **KHÔNG thay** · cảnh báo · bộ đang phục vụ = VR1 18/18 | **7/7** |
| **VR7** | gỡ về tay sau một lần thay thành công (trả mốc trước học của VR1) | 28 tệp trả về, 0 lệch băm · 18/18 = nguyên trạng · chụp mốc `post_manual` · `KHOP` · nạp 18/18 | **4/4** |

## 5. So với mã đang chạy (V11376, cùng kiểu hỏng)

| kiểu hỏng | mã đang chạy (V11376) | bản vùng riêng (16/12) |
|---|---|---|
| `_retrain_all` chết khi đang ghi một model (H2 ↔ VR2) | thư mục đang phục vụ **trộn** cũ / mới + **tệp 0 byte**; sổ ghi «1/12», thật 5/12; không tự trả về | thư mục đang phục vụ **không đổi**; đếm **5/12** đúng tên; cảnh báo; vùng giữ để tra |
| bộ học lại chết khi đang lưu LSTM (H3b ↔ VR3) | `lstm_MB.pt` ghi dở không nạp được + 17 tệp mới không có mốc; sổ không có dòng nào | thư mục đang phục vụ **không đổi**; lượt sau (hay `--phuc-hoi`) đánh dấu vùng bỏ dở |
| thiếu torch | LSTM ghi **OK** với AUC rỗng | LSTM ghi **FAILED**, không thay bộ |
| chết giữa lúc thay bộ (VR4) | không áp dụng (mã đang chạy không có bước thay) | bộ lẫn tới khi phục hồi; `--phuc-hoi` trả đúng các tệp đã đổi, cảnh báo CRITICAL |

## 6. Rủi ro còn lại và chỗ chưa thử — không suy ra «an toàn» cho các ca này

1. **Khe đổi tên.** 18 lần đổi tên mất vài phần nghìn giây. Chết đúng lúc đó thì bộ đang phục vụ lẫn tới khi phục hồi. Phục hồi hiện chạy ở **đầu lượt bộ
   học lại kế tiếp** (lượt kiểm 06:30 hằng ngày) hoặc khi gọi `--phuc-hoi`. Lượt học lại chạy Chủ Nhật 02:00; lượt ML buổi sáng chạy **05:00**, tức
   **trước** 06:30 ⇒ nếu chuyện này xảy ra, lượt 05:00 hôm đó sẽ chạy trên bộ lẫn (mỗi tệp vẫn nguyên vẹn, nhưng model và bộ chuẩn hoá có thể khác lượt).
   Cách bịt (chưa làm, cần sửa scheduler): gọi `--phuc-hoi` ngay khi lượt học lại trả về, và trong bước kiểm trước lượt ML 05:00. D4 (nếu cài) báo
   «thay bộ dở dang» ngay lần chạy đầu tiên sau đó.
2. **Mất điện thật · đĩa đầy thật · hệ tệp máy chủ.** Ca VR3 / VR4 giết tiến trình (`SIGKILL` / `os._exit`), không cắt điện. Bản thử có gọi `fsync`
   cho tệp và thư mục, nhưng hành vi khi mất điện thật chưa thử.
3. **Gọi qua lịch chưa thử.** Bản chép gọi thẳng bộ học lại. Qua lịch, scheduler chạy bộ học lại (trần 2.700 giây), chỉ lấy 3 dòng cuối đầu ra làm chi
   tiết nhật ký, rồi ghi bù FAILED cho dòng thiếu trong ngày (`scheduler.py:8286-8316`). Ngày thật không có dòng sẵn, nên nhánh «không thay ⇒ ghi FAILED
   KHONG_THAY_BO cho 12 dòng» chỉ được thử trên máy dev (tệp giả, 12 dòng FAILED), chưa thử trên bản chép thật (VR2 cùng ngày với VR1 nên dòng đã có).
4. **Đĩa.** Mỗi vùng ~1,2 GB. Giữ một vùng hỏng để tra ⇒ lúc học có thể chiếm ~2,4 GB tạm thời. Đĩa máy chủ còn ~17,5 GB lúc dựng (11:58). Bộ học lại tự
   từ chối học khi thiếu chỗ.
5. **Thời gian.** VR1 367,5 giây, so 316,4 giây của H1 (V11376): thêm ~51 giây cho dựng vùng, kiểm và thay. Trần của scheduler 2.700 giây.
6. **Nhãn vùng sau phục hồi thay bộ.** Ở VR4, vùng còn ghi DANG_HOC tới lượt sau mới chuyển BO_DO và được dọn (VRL). Không ảnh hưởng model; chỉ chậm dọn
   một lượt.
7. **Kiểm từng model không xét chất lượng.** Phép kiểm xét tệp và nạp thử, không xét AUC tụt. Một model học xong nhưng kém hơn vẫn được thay.

## 7. Cần anh chọn (khi nào muốn cài)

| câu | lựa chọn | em khuyên |
|---|---|---|
| **VR-a** có dùng cách học vào vùng riêng không | có (cài cùng D3 + D4) / không (giữ D3 + D4 như V11366) | **có**. Đây là cách duy nhất trong các bản thử giữ thư mục đang phục vụ không đổi khi học hỏng |
| **VR-b** thay cả bộ hay thay từng phần | cả bộ (12/12 mới thay, như bản thử) / theo miền (miền nào đủ 4/4 thì thay miền đó) | **cả bộ**: đơn giản, đúng chữ chỉ thị «kiểm xong mới thay nguyên bộ». Giá phải trả: một model hỏng giữ lại cả 11 model tốt (VRL: 9/12 đạt vẫn không thay) |
| **VR-c** có chặn thay khi AUC tụt không | không (như bản thử) / có, với ngưỡng anh đặt | **chưa**: ngưỡng AUC chưa có số đo nền; đặt bừa thì chặn giả |
| **VR-d** có bịt khe đổi tên trước lượt 05:00 không (mục 6.1) | có (sửa thêm scheduler) / không | **có**, cùng lần cài |

Trả lời gọn mẫu: «VR-a có · VR-b cả bộ · VR-c chưa · VR-d có» hoặc «vùng riêng để sau». Cài thì cần **mã QD** (đổi hành vi bộ học lại đang chạy).

## 8. Phiếu cài NHÁP (PRJ-INSTALL-CHECKLIST-001) — chưa cài, chưa có mã QD

| # | mục | nháp |
|---|---|---|
| 1 | quyền | chỉ đổi tệp bộ học lại + tệp kiểm vân tay (+ scheduler nếu VR-d); không mở route mới, không đổi quyền khách / admin, không ghi bảng nào ngoài `training_history` · `ml_retrain_guard_log` · `system_alerts` như nay |
| 2 | giờ cấm | ngoài 05:00–06:30 và 15:00–18:45, tránh phút :04–:06; **xong trước Chủ Nhật 02:00**, không cài trong cửa sổ học lại |
| 3 | phép kiểm riêng | chạy lại bộ ca VR0–VR7 + VRL trên bản chép với đúng tệp sẽ cài; `--check` trên máy chủ sau cài (chỉ báo, không học) |
| 4 | điểm dừng | Traceback khi nạp mô-đun · `--check` lỗi · kiểm vân tay không `KHOP` · đĩa trống < 4 GB · băm 4 bảng khoá lệch bất thường |
| 5 | gỡ về | trả các tệp đã giữ trước cài (cùng thư mục giữ bản cũ của phiếu); nếu có VR-d thì khởi động lại dịch vụ `lottery` và so PID; xoá thư mục `data/hoc_vung_rieng` nếu rỗng |
| 6 | kiểm sau cài | băm tệp trên máy chủ = bản cài · `--check` chạy chính tệp trên máy chủ · đọc nhật ký lượt học lại tự nhiên Chủ Nhật kế tiếp (thay bộ XONG hay KHÔNG, cảnh báo) |

---

TRƯỚC:      bộ học lại ghi thẳng vào thư mục model đang phục vụ; học hỏng ⇒ bộ trộn + tệp hỏng, không tự trả về (V11376 H2 · H3b).
SAU:        bản thử (chưa cài): học trong vùng riêng, kiểm từng model, đủ 12/12 mới thay cả bộ; chết giữa lúc thay ⇒ `--phuc-hoi` trả đúng tệp đã đổi + cảnh báo CRITICAL.
PHIÊN BẢN:  bản thử V11379, 16/12/2026; bộ học lại đang phục vụ không đổi.
KIỂM:       dien_tap_vung_rieng_out.txt «KET_QUA: 72/72 phép ĐẠT · đang phục vụ không đổi=True» · «PHUC_VU_KHONG_DOI=True».

TanPhatAI cần làm: ghi dòng «học vào vùng riêng — chỉ thử trên bản chép, 72/72 phép đạt, CHƯA CÀI» vào bảng trạng thái; không ghi là đã cài hay đã tự phục
hồi trên máy chủ; theo dõi câu trả lời VR-a … VR-d của anh.
