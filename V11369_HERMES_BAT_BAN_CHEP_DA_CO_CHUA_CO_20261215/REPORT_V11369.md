# REPORT V11369 — Bàn giao Hermes tối 15/12: bật bản chép Lottery trên máy thử nghiệm · bổ sung tệp đo kiểm cho Hermes · bảng «đã có / chưa có» theo trang Hermes mục 4

**Ngày:** 15/12/2026 (17:1x → 19:3x) · **Việc HM:** HM-07 (dãy số hiệu riêng của phiên bàn giao Hermes, `docs/ban_giao_hermes/SO_HIEU_HM.md`) ·
**Tầng (RM-12):** bản chép trên **máy thử nghiệm Hermes** = `DEPLOYED` (dịch vụ + crontab đã bật, 3 job cron đã chạy, cào kết quả 15/12 khớp máy thật 6/6);
đường dự đoán của bản chép **chưa** chạy lượt nào (lượt đầu sáng 16/12) ⇒ chưa `RUNTIME_PROVEN` cho phần đó · **máy thật không đổi gì** (không cài, không
khởi động lại, không ghi). **Căn cứ:** D1 owner chốt sáng 15/12 (chép nguyên dữ liệu và cơ chế; khoá riêng do owner cấp sau khi Hermes lên) · owner ~18:58
«chia sẻ hết cho hermes cùng nắm» · QD-104 (owner duyệt 15/12 18:52) · trang Notion «Hermes — Nghiên cứu, học tập và đối chứng» mục 4.

## 1. Tóm tắt

- **Bản chép Lottery trên máy Hermes đã bật** lúc 18:47–18:50 theo phiếu cài 6 mục (`PRJ-INSTALL-CHECKLIST-001`):
  - phủ cây mã máy thật đã làm sạch bí mật (mốc git `H0000b`), dịch vụ chạy (health 200, 0 Traceback, không tự khởi động lại lần nào);
  - crontab 24 dòng; giờ máy là giờ VN nên lịch chép từ máy thật chạy đúng giờ; 3 job đã chạy từ 18:49;
  - kết quả xổ 15/12 bản chép tự cào **khớp máy thật 6/6** (3 đài MN · 2 đài MT · MB).
- **Hermes đã có đủ tài liệu đo kiểm:** thêm khoảng **10,7 nghìn tệp** đo kiểm / backtest / kiểm chứng mà git bỏ qua (574 MB, cổng soát khoá SẠCH) +
  kho báo cáo công khai (610 thư mục V) + bản đồ đọc `BAN_DO_BAO_CAO_DO_KIEM.md` (thứ tự đọc · luật đọc số · thứ không chép và vì sao).
- **QD-104 đã vào bản chép:** sổ quyết định của bản chép và tệp lời dặn đầu phiên của Hermes đều có QD-104 cùng ranh giới của nó.
- **Bảng «đã có / chưa có»** so với trang Hermes mục 4 (mục 3 dưới). Bốn chỗ còn chờ anh (FU-544):
  - kết nối Notion của Hermes mới chỉ dùng công cụ đọc, nhưng **chưa có chặn ghi bằng kỹ thuật**;
  - khoá dự đoán: một khoá OpenRouter chỉ chạy được 1 trong 3 model AI;
  - **chưa có nguồn số chính thức** đi vào bản chép để so Hermes với hệ hiện tại;
  - một việc bảo mật hạ tầng của máy thử nghiệm (chi tiết ở kho riêng).
- **Không làm:** đăng nhập Hermes bằng tài khoản gói Anthropic của anh — trái điều khoản Anthropic, có rủi ro khoá chính tài khoản anh đang dùng.
  Anh đã tự gắn khoá DeepSeek (model `deepseek-flash`) làm khoá vận hành Hermes, đúng D1.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại |
|---|---|---|
| 15/12 ~14:3x | «có mỗi việc cài đặt hermes , đẩy toàn bộ dữ liệu, tài liệu , bàn giao lên hạ tần hermes mà lâu vậy ah. sau đó hermes được cài ai rồi có thể xử lý được rồi mà em. sao lâu vậy» | CHIA_SẺ |
| 15/12 ~14:4x | «anh chưa biết gì về hermes , đăng nhập vào giao diện quản trị điều khiển tương tác như nào hướng dẫn luôn đi» | YÊU_CẦU |
| 15/12 ~14:45 | «chiệu thua nếu dùng như thế thì anh bó tay anh cần giao diện để tương tác em ơi không dùng lệnh được rồi, và anh được biết hermes có giao diện mà em» | YÊU_CẦU |
| 15/12 ~14:57 | «anh đi công việc đây, em làm sao đó thì làm mệt quá đợi lâu quá. có mỗi cài đặt hermes , lên giao diện để anh găng Ai thôi cũng lâu nữa , chuyển tào bộ dữ liệu, tài liệu bàn giao lên thôi mà cũng lâu nữa hết cả ngày rồi .» | CHIA_SẺ |
| 15/12 ~17:2x | «làm sao em anh muốn dùng tài khoản authopic có quota sẵn của anh giờ làm sao em» | HỎI |
| 15/12 ~17:3x | «vậy dùng deep v4.1 flash đi anh có key hãng» | YÊU_CẦU |
| 15/12 ~17:44 | «xong rồi nè em xem thêm dùm anh giờ bắt đầu từ đâu đây nè» | HỎI |
| 15/12 ~18:07 | «xem dùm anh hermer chạy xong chưa? anh chưa quen đang làm quen dần đây , bàn giao cung cấp đầy đủ thông tin , tài liệu, dữ liệu chưa em?» | HỎI |
| 15/12 ~18:58 | «các bản báo cáo phân tích đo kiểm được của phiên kia của số hiệu V em cũng cung cấp đầy đủ nha em , để cho hermer có cái nhìn tổng thể bao quát hơn nữa hệ thống đã làm được gi và làm tới đo đã test nhưng gì đo kiểm ra sao backtesst verify thế nào chia sẻ hết để hermes nắm và có hướng đi đúng đăng nhanh nhất nha em.  , gom hết chia sẻ hết cho hermes cùng nắm nha em» | YÊU_CẦU |

Dòng ~17:18 (yêu cầu về tệp vào giao diện Hermes) chỉ có ở bản kho riêng: nguyên văn có chữ mà bộ lọc công khai bỏ nguyên dòng.
Giờ có dấu «~» là giờ ước: tin nhắn trong IDE không mang giờ. Bốn dòng 14:3x → 14:57 thuộc lượt HM-07 buổi chiều (giao diện web Hermes), ghi lại đây cho đủ
mạch. Chỉ thị đi kèm: bài TanPhatAI anh chuyển 15/12 18:52:23 (chỉ thị 1 «Hermes … lập kế hoạch dữ liệu, dấu thời gian, đo đối chứng và cách ngăn ảnh
hưởng production») và trang Notion Hermes mục 4 — đây là **chỉ thị đề xuất anh chuyển**, không phải lời anh gõ.

## 3. Đào bới / phát hiện

**3.1 Bảng «đã có / chưa có» so với trang Hermes mục 4.** Mọi ô đo bằng lệnh chỉ đọc trên máy Hermes 19:15–19:20 (lệnh + đầu ra ở kho riêng,
`docs/phien_20261215/hermes_vps/kiem_ha_tang_v11369_out.txt`). Trang Notion không được coi là bằng chứng.

| # | hạng mục (mục 4) | trạng thái | bằng chứng | rủi ro / đề xuất |
|---|---|---|---|---|
| 1 | nguồn ĐỌC | ĐÃ CÓ | DB bản chép (chụp máy thật 15/12 ~14:25, đã làm sạch bí mật) · cây mã máy thật · ~10,7 nghìn tệp đo kiểm · kho báo cáo công khai (bản clone) · Notion qua connector | bản chép thiếu dữ liệu máy thật từ 14:25 đến 18:49 (số chốt chính thức 15/12 của ba miền không có) |
| 2 | nguồn GHI trong máy | ĐÃ CÓ | DB bản chép (dịch vụ + cron) · git bản chép (dãy `H0000…`, Hermes dùng dãy `H0001…`) · thư mục làm việc của Hermes (skill, phiên) | — |
| 3 | ghi ra GitHub | KHÔNG CÓ ĐƯỜNG (đúng thiết kế) | git bản chép không có remote, không lưu thông tin xác thực git; kho báo cáo là bản clone chỉ đọc | — |
| 4 | ghi ra máy thật | KHÔNG CÓ ĐƯỜNG (đúng thiết kế) | không có thông tin đăng nhập máy thật nào trên máy Hermes; thử kết nối tới máy thật: hết giờ chờ, bị chặn | — |
| 5 | ghi ra Notion | **CHƯA CÓ chặn kỹ thuật** | connector đã nối; mọi lần gọi tới nay là 3 công cụ ĐỌC (tìm trang · đọc trang); «chỉ đọc» hiện là luật chữ trong lời dặn của Hermes | danh sách đủ công cụ connector cấp: NOT_CHECKED · **đề xuất:** anh đặt kết nối này chỉ có quyền đọc ở phía Notion (FU-544 vế a) |
| 6 | quyền | ĐÃ CÓ một phần | bản chép không có khoá AI, khoá triển khai hay tài khoản quản trị dùng được | quyền chạy của Hermes rộng hơn cần — việc bảo mật hạ tầng chờ xử lý, chi tiết kho riêng (FU-544 vế c) |
| 7 | tài nguyên | ĐÃ CÓ | 2 nhân · RAM 7,9 GB (còn ~6,4 GB) · đĩa 96 GB dùng 15% | hạn mức khoá DeepSeek của anh: NOT_CHECKED (tài khoản của anh) |
| 8 | phiên bản | ĐÃ CÓ | Hermes v1.0.4 · git bản chép `H0000c` · model điều hành `deepseek-flash` | — |
| 9 | lịch | ĐÃ CÓ cho bản chép · CHƯA CÓ cho Hermes | giờ máy = giờ VN · crontab 24 dòng · 3 job đã chạy · Hermes: 0 lịch tự chạy | lượt dự đoán sáng 16/12: 4 ML chạy được hay không NOT_CHECKED; 3 model AI sẽ báo lỗi vì chưa có khoá dự đoán (dự kiến, không phải hỏng) |
| 10 | đường học | CHƯA CÓ vòng hằng ngày | lịch học lại của hệ chép nguyên từ máy thật, chưa chạy lượt nào trên bản chép · Hermes tự ghi 4 tệp skill sau 18:46 · bộ soát skill của Hermes đã chặn 1 lần ghi skill có dấu hiệu nguy hiểm (18:42) | chưa có quy ước tách «Hermes học tri thức» với «học lại model» (trang Hermes mục 1, gạch cuối) — Hermes tự lập khi lên kế hoạch |
| 11 | prompt theo nhà cung cấp (4.2) | BLOCKED trên bản chép | bản chép chưa có khoá AI nên chưa gọi được hãng; dump prompt từ hàm đang phục vụ trên bản chép: NOT_CHECKED | phần mã chính thức do phiên «Đo kiểm tổng lực» giữ |
| 12 | dữ liệu nguồn · đúng thời điểm (4.3) | ĐÃ CÓ một phần | kết quả 15/12 tự cào khớp máy thật 6/6 | dựng lại trạng thái đúng một thời điểm trên bản chép: NOT_CHECKED · khoảng trống 14:25 → 18:49 ở dòng 1 |
| 13 | xung đột hai phiên (4.4) | CHƯA CÓ trên bản chép | kho dev: khoá ghi tự trả (V11365) đang chạy · bản chép: Hermes và agent IDE cùng ghi được, khoá ghi của máy dev không chạy ở đó | **đề xuất:** sau bàn giao, agent IDE chỉ ghi bản chép khi anh bảo, mỗi lần ghi một mốc `H0000x` và ghi vào lời dặn của Hermes (FU-544 vế d) |
| 14 | nguồn số chính thức để đối chứng (trang Hermes mục 3) | **CHƯA CÓ** | bản chép chỉ có số chính thức tới 14:25 ngày 15/12; không có đường đọc nào từ máy thật (đúng thiết kế cô lập) | so Hermes với số chính thức cùng ngày–miền–sản phẩm cần một nguồn đọc số chính thức mỗi ngày — cần anh chọn cách (FU-544 vế b) |
| 15 | khoá dự đoán (D1) | CHỜ ANH | một khoá OpenRouter chỉ phủ `gpt-oss-120b`; Claude và Gemini gọi thẳng hãng (Hermes tự đọc mã và báo đúng điều này) | ba cách: đổi Claude/Gemini sang OpenRouter trên bản chép · thêm khoá hãng · chạy 1 model AI (FU-544 vế b) |
| 16 | kênh chat (D3) | CHƯA CÓ (anh tự dựng) | Hermes báo «Platforms: none configured» | — |

**3.2 Báo cáo đầu tiên của Hermes được đối chiếu và đúng.** Hermes tự khảo sát và báo: thiếu tệp vết dự đoán, dịch vụ và crontab chưa cài, kho báo cáo
chưa clone, tài liệu bàn giao ghi lệch một dòng cấu hình mạng và số dòng crontab, một khoá OpenRouter không đủ cho 3 model AI. Cả năm điểm đều đúng, đã
xử lý (bốn điểm đầu) hoặc đưa vào FU-544 (điểm cuối).

**3.3 Khoảng chênh tài liệu giữa máy dev và máy Hermes trước lượt bổ sung:** tài liệu `docs/` máy dev 5.309 tệp (5.022 git theo dõi · 27 chưa theo dõi ·
260 git bỏ qua) so với 4.997 trên máy Hermes; tệp đo kiểm máy dev 15.404 (321 git theo dõi) so với 1.849. Bản chụp theo `git ls-files` bỏ sót đúng nhóm
anh hỏi — tệp đo kiểm git bỏ qua.

**3.4 Đường đăng nhập «tài khoản Anthropic» trong Hermes:** đọc mã Hermes thấy nó mượn định danh ứng dụng của Claude Code để gọi bằng hạn mức gói
Pro/Max. Trang pháp lý của Claude Code nói hạn mức gói chỉ dùng cho Claude Code và ứng dụng chính hãng ⇒ không dùng.

## 4. Hướng xử lý và vì sao chọn

- **Bật bản chép giống máy thật, không sửa cơ chế** — đúng D1 «dữ liệu và các cơ chế giữ nguyên hermes xem và quy hoạch sau». Chỉ bỏ dòng crontab
  của bảng điều khiển máy thật (không thuộc dự án).
- **Bổ sung theo ba nguồn** (git theo dõi ∪ chưa theo dõi ∪ git bỏ qua), loại thứ không phải tài liệu (cơ sở dữ liệu sống ~352 GB, bản sao phụ,
  tệp nhị phân / mô hình, `.git`) — Hermes cần báo cáo và kết quả đo, không cần thêm bản DB cũ. Mọi tệp qua cổng soát khoá trước khi tải lên.
- **Bản đồ đọc thay vì chép thêm tóm tắt:** anh muốn đầy đủ, không cô đọng ⇒ đưa nguyên tệp, kèm một bản đồ chỉ thứ tự đọc và luật đọc số
  (sổ rút lại trước tiên, RM-12, cửa sổ chọn).
- **Bảng «đã có / chưa có» đo trên máy thật đang chạy**, không chép từ tài liệu bàn giao — chính tài liệu bàn giao đã có hai chỗ lệch (mục 3.2).

## 5. Đã làm gì

1. Mở tệp thông tin vào giao diện Hermes cho anh (tệp chỉ nằm trên máy anh; máy chủ chỉ giữ bản băm).
2. Tra mã Hermes: nhà cung cấp DeepSeek có sẵn; anh tự gắn khoá qua giao diện ⇒ Hermes báo `DEEPSEEK CONNECTED · deepseek-flash`.
3. Đọc báo cáo khảo sát đầu tiên của Hermes, đối chiếu từng điểm (mục 3.2).
4. Lượt cài 18:47–18:50 (sau 18:45, tránh phút :04–:06): tải gói cây mã sạch (khớp sha) → phủ lên bản chép → bật dịch vụ → cài crontab 24 dòng → clone
   kho báo cáo công khai → cào kết quả 15/12 → so với máy thật (chỉ đọc) 6/6.
5. Bổ sung tệp đo kiểm: dựng gói ~10,7 nghìn tệp (574 MB), lớp làm sạch che 9 chỗ trong 8 tệp, cổng soát khoá SẠCH trên thư mục và trên chính gói nén;
   tải lên lúc 19:07, giải nén không đè tệp đã có (tệp đo kiểm trên máy Hermes: 1.849 → 12.438).
6. Cập nhật tài liệu cho Hermes (gói thứ hai, cổng SẠCH): sổ quyết định có QD-104 · bài TanPhatAI 15/12 nguyên văn · bản đồ đo kiểm · lời dặn đầu
   phiên · skill vận hành · sổ theo dõi · SSOT · CHANGELOG. Commit bản chép `H0000c`.
7. Kiểm hạ tầng cho bảng «đã có / chưa có» (mục 3.1).
8. Mở FU-544 cho bốn việc chờ anh. Commit kho riêng HM-07 `9524afe`.

## 6. Cổng kiểm

**Phiếu cài 6 mục** (`docs/phien_20261215/hermes_vps/phieu_cai_ban_chep.md`, kho riêng):

| # | mục | kết quả |
|---|---|---|
| 1 | Quyền | bản chép không có khoá AI, khoá triển khai, tài khoản quản trị dùng được hay quyền ghi GitHub/Notion; ứng dụng không mở ra Internet (thử từ máy dev: không vào được) |
| 2 | Giờ cấm QD-086 C7 | cài 18:47–18:50, sau 18:45; tải gói bổ sung 19:07 (đã đợi qua phút :04–:06); máy thật không bị đụng |
| 3 | Phép kiểm từng thay đổi | T1 sha gói khớp · 0 khoá trong cấu hình bản chép · DB không bị phủ đè · T2 dịch vụ chạy, health 200, 0 Traceback · T3 crontab 24 dòng |
| 4 | Điểm dừng | không chạm điểm dừng nào |
| 5 | Gỡ về | dừng dịch vụ và xoá crontab của bản chép, trả cây mã về mốc `H0000`, đặt lại DB gốc đã làm sạch — ~2 phút; lệnh cụ thể ở phiếu cài |
| 6 | Kiểm sau cài (trên máy đang chạy) | sha gói trên máy đích khớp · tiến trình dịch vụ bật 18:49:21, 0 lần tự khởi động lại · route health thật 200 · crontab 24 dòng |

**Bốn bảng khoá của bản chép** (đếm dòng, so bản gốc lúc chụp): `predictions` 18.172 · `final_bundles` 871 · `model_daily_eval` 18.011 — **bằng bản
gốc**; `lottery_results` 16.081 → 16.087 (+6 dòng tự cào ngày 15/12, khớp máy thật 6/6). Bốn bảng khoá của **máy thật** không bị ghi — lượt này chỉ đọc
máy thật để so kết quả xổ.

**Cổng soát khoá:** `web/backend/_v20261215_kiem_sach_khoa.py` thử chặn ĐẠT · `_lam_sach_ban_chup.py` thử ĐẠT · `_lam_sach_db.py` thử ĐẠT (19:10).

**Cổng quản trị:** điền ở `CONVERSATION_CONTEXT_V11369_20261215.md` mục «Kết quả cổng» sau khi chạy.

## 7. Vướng vấp

- **Bộ stage dòng sổ tương tác dừng:** 4 dòng HM-07 buổi chiều nằm *trước* dòng V11368 phiên khác đã commit, nên tệp không còn dạng «HEAD + đuôi».
  Viết bộ stage mới theo thứ tự trong tệp: giữ mọi dòng HEAD + dòng thêm có «HM-07», bỏ dòng của phiên khác, từ chối nếu dòng HEAD bị sửa.
- **Báo nhầm số với anh:** đã nói lớp làm sạch «che 10 chỗ»; đếm lại là **9 chỗ trong 8 tệp** — đã sửa ở tin kế tiếp.
- **Lệnh nén trên máy dev hiểu nhầm `C:` là máy từ xa** ⇒ thêm cờ chạy tại chỗ.
- **Đoán tên cột SQL sai** khi so kết quả xổ (RM-10) ⇒ đọc cấu trúc bảng trước rồi mới truy vấn.
- **Tưởng Notion nối qua MCP:** `hermes mcp list` rỗng — thật ra nối qua connector hosted; vì vậy chưa liệt kê được đủ công cụ connector cấp (mục 3.1 dòng 5).

## 8. Gỡ về

- **Bản chép:** như phiếu cài mục 5 — dừng dịch vụ + xoá crontab bản chép, trả cây về `H0000`, đặt lại DB gốc đã làm sạch (~2 phút).
- **Tệp đo kiểm bổ sung:** chỉ thêm tệp, không đè tệp có sẵn; muốn bỏ thì xoá theo danh sách tệp của gói (giữ ở máy dev).
- **Kho riêng:** `git revert 9524afe` (HM-07) và commit của bản này.
- **Máy thật:** không có gì để gỡ — không đổi.

## 9. Theo dõi tiếp

| mục | việc | ai chặn | hạn |
|---|---|---|---|
| FU-544 vế a | đặt kết nối Notion của Hermes chỉ có quyền đọc (phía Notion) | anh | 18/12 |
| FU-544 vế b | khoá dự đoán (OpenRouter / khoá hãng / 1 model AI) + cách đưa số chính thức hằng ngày vào bản chép để đối chứng | anh chọn | 18/12 |
| FU-544 vế c | việc bảo mật hạ tầng máy thử nghiệm (chi tiết kho riêng) | agent làm sau khi anh gật | 18/12 |
| FU-544 vế d | luật ghi bản chép giữa agent IDE và Hermes | agent ghi vào lời dặn Hermes khi anh gật | 18/12 |
| — | lượt dự đoán đầu tiên của bản chép sáng 16/12: đọc lại log dịch vụ, xác nhận 4 ML chạy, 3 AI báo lỗi thiếu khoá đúng dự kiến | agent / Hermes | 16/12 |
| — | lượt học lại đầu tiên của bản chép (theo lịch chép từ máy thật) | agent / Hermes | sau lượt đầu |
| — | một việc bảo mật của máy thật (mục vận hành máy chủ, đã có từ trước) | anh | theo mục sẵn có |

## Ba lớp nguồn (§62)

| lớp | nội dung | nguồn |
|---|---|---|
| `OWNER_SAID` | «khóa sẽ sử dụng các khóa riêng , 1 khóa vận hành hermers để điều hành chẳng hạn và 1 khóa của openrouter để dự đoán cho 3 model chẳng hạn» (D1, sáng 15/12) · «gom hết chia sẻ hết cho hermes cùng nắm nha em» (~18:58) | sổ tương tác owner |
| `CODE_DID` | mã dự đoán gọi Claude và Gemini thẳng hãng, chỉ `gpt-oss-120b` đi qua OpenRouter · connector Notion của Hermes mới gọi 3 công cụ đọc, không có chặn ghi kỹ thuật được kiểm · dịch vụ bản chép bật 18:49:21, 0 Traceback · 24 dòng crontab | `gpt_analyzer.py` (đường gọi từng model) · `kiem_ha_tang_v11369_out.txt` (kho riêng) |
| `DOC_SAID` | lời dặn Hermes + skill vận hành: «Notion (CHỈ ĐỌC — §57.1)» · phiếu cài mục 6: «… khoá trong cửa sổ dòng lệnh Hermes = 0» | `.hermes.md` · `phieu_cai_ban_chep.md` mục 6 |

**Lệch phải báo:**
- `OWNER_SAID` (1 khoá OpenRouter cho 3 model) ≠ `CODE_DID` (chỉ 1/3 model đi qua OpenRouter) ⇒ FU-544 vế b; Hermes cũng tự tìm ra điểm này.
- `DOC_SAID` («Notion chỉ đọc») mới là luật chữ, `CODE_DID` chưa có chặn kỹ thuật ⇒ FU-544 vế a.
- `DOC_SAID` phiếu cài mục 6 (khoá trong Hermes = 0) đã cũ: anh gắn khoá DeepSeek lúc 17:3x làm khoá **vận hành Hermes** — đúng D1. Cấu hình bản chép
  vẫn 0 khoá dự đoán.

TanPhatAI cần làm: (1) ghi V11369 vào «00 · Current Control»: bản chép Lottery trên máy Hermes **đã bật** (dịch vụ + crontab 24 dòng, tầng DEPLOYED trên máy thử nghiệm), máy thật không đổi; (2) trang «Hermes — Nghiên cứu, học tập và đối chứng» mục 4: dùng bảng «đã có / chưa có» ở REPORT_V11369 mục 3.1 thay cho các ô NOT_CHECKED tương ứng — ô nào bảng ghi NOT_CHECKED / BLOCKED thì giữ nguyên chữ đó; (3) theo dõi FU-544 (bốn vế chờ anh, hạn 18/12); (4) code đi trước tài liệu: không có chỗ nào — mọi việc lượt này đã vào sổ tương tác (các dòng HM-07) và sổ số hiệu HM.
