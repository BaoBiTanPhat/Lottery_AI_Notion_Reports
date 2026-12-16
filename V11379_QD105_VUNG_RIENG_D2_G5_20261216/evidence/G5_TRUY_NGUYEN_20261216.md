# G5 trong prompt AI — hiện có gửi không, nguồn nào cho phép (16/12/2026)

> **Soạn:** agent Claude Code, 16/12/2026 ~12:30 giờ VN, theo QD-105 mục (4) — owner chuyển chỉ thị TanPhatAI: *«làm rõ G5, không quy cho Owner khi
> thiếu nguồn»*; bài TanPhatAI: *«cần chỉ rõ hiện tại hệ có gửi G5 không và nguồn quyết định nào cho phép»*.
> **Tệp này là hồ sơ agent soạn, không phải quyết định của anh.** Không sửa prompt (QD-101 «giữ như QD-094» còn hiệu lực), không xoá G5.

## 1. Trả lời thẳng

**Có — hệ ĐANG gửi G5** (giải năm) cho model AI, nhưng **chỉ của đài miền Nam và miền Trung**. Miền Bắc không có G5 trong tập giải gửi đi.

| bằng chứng (CODE_DID) | thấy gì |
|---|---|
| prompt dump từ hàm đang phục vụ ngày 14/12 (`chi_thi_1512/prompt/prompt_day_du_{MN,MT,MB}_20261214.txt`, V11360 khớp băm trace production 60/60) | dòng 47 cả ba miền: *«- Giải có trong dữ liệu: MN/MT gồm ĐB · G1 · G2 · G5 · G7 · G8; MB gồm ĐB · G1 · G2 (2 số) · G6 (3 số) · G7 (4 số).»* · dòng dạng *«- G5: 7765 → đuôi 65»* cho từng đài MN/MT: prompt MN **6** dòng · MT **9** dòng · MB **11** dòng (prompt MB cũng mang dữ liệu đài MN/MT làm nguồn — mọi dòng G5 trong prompt MB là của đài MN/MT, ví dụ khối «MIỀN NAM (HÔM QUA) — NGUỒN 1») |
| `web/backend/gpt_analyzer.py:912-916` | `_GIAI_THUAN['KHAC'] = (ĐB, G1, G2, G5, G7, G8)` · `_GIAI_THUAN['MB'] = (ĐB, G1, G2, G6, G7)` |
| `web/backend/gpt_analyzer.py:2561` | `('Giải năm', 'G5', '⭐4'),  # P2-H1: Owner SSOT includes G5 for MN/MT` — trong khi chú thích đầu khối ngay trên (`:2537-2539`, «[V2.5b] PRIZE FOCUS») chỉ liệt kê *«MN/MT: ĐB(⭐1) > G8(⭐2) > G7(⭐3) > G1(⭐4) > G2(⭐5)»* — **không có G5** |

## 2. Nguồn nào cho phép — ba tài liệu, nói khác nhau, không cái nào có nguyên văn của anh

| tài liệu (DOC_SAID) | ngày | ghi gì | tự nhận nguồn |
|---|---|---|---|
| `web/backend/gpt_analyzer.py:2561` chú thích «P2-H1» | có từ commit `b43ebc9` **16/03/2026** (commit gộp đầu tiên của kho — dòng có thể còn cũ hơn) | *«Owner SSOT includes G5 for MN/MT»* | «Owner SSOT» — **không dẫn** câu hay mã quyết định nào |
| `.Antigravityrules.md:1242` «PRIZE-SOURCE LOCK RULE» + `CHANGELOG.md` khối V16.3 | **30/03/2026** | *«MN: G1, G2, G5, G7, G8, ĐB · MT: G1, G2, G5, G7, G8, ĐB · MB: G1, G2, G6, G7, ĐB»* · *«MB soi G5/G8 = SAI»* | *«Source: Owner directive — V16.3 business rule lock»* — **không có** nguyên văn lời anh |
| Notion «KNOWLEDGE LOCK — Hệ Quy tắc… (V11014 · 07/08/2026)» §4 «Giải được soi (Owner whitelist)» (đọc chỉ đọc) | **07/08/2026** | MN/MT *«ĐB(⭐1) > G8 > G7 > G1 > G2»* · *«G3–G6 không soi làm đích; G3 chỉ làm nguồn»* · MB *«G7 > ĐB > G6 > G1 > G2»* | «Owner whitelist» — **không có** nguyên văn lời anh |

- **Sổ quyết định** (`docs/OWNER_DECISION_LEDGER.json`, 124 mục): không mục nào chọn G5.
- **Báo cáo trước:** V11297 / V11299 đã ghi *«P2-H1 (G5): chưa xác minh nguồn»*; V11371 bảng từng câu dòng 14 (A1-23) và 15 (B-01) đụng đúng câu tập
  giải này.

### Lệch giữa các lớp (FINDING bắt buộc báo — §62)

1. `DOC_SAID` ≠ `DOC_SAID`: hai tài liệu cùng tự nhận là ý anh nhưng **ngược nhau** — luật 30/03 có G5 cho MN/MT; khoá kiến thức 07/08 ghi MN/MT
   không có G5 làm đích (và chỉ G3 được làm nguồn trong G3–G6).
2. `DOC_SAID` ≠ `CODE_DID` ngay trong một tệp: chú thích đầu khối V2.5b (không G5) và dòng P2-H1 (có G5) ở cùng `gpt_analyzer.py`.
3. `OWNER_SAID`: **không tìm được** lời anh chọn hay bỏ G5 trong kho (sổ tương tác, sổ quyết định, báo cáo). ⇒ **không quy cho anh** — cả «anh chọn
   G5» lẫn «anh bỏ G5» đều chưa có nguồn.

## 3. Đổi hay giữ là việc của anh — và vì sao không tự làm

Bỏ hay giữ G5 là **đổi dữ kiện gửi model** ⇒ model có thể trả lời khác ⇒ thuộc nhóm **đổi hành vi**, phải trình riêng (QD-105 mục (4), QD-101).
Em không đề xuất thêm / bớt G5 để mong trúng hơn (QD-085 G1 đã đóng mục tiêu «nâng tỉ lệ trúng»); câu hỏi ở đây chỉ là **cho đúng ý anh và nhất
quán giữa tài liệu với mã**.

| phương án | đổi gì | ghi chú |
|---|---|---|
| **G5-giữ** | không đổi mã; sửa chú thích P2-H1 thành «G5: chưa truy được nguồn lời owner; giữ theo QD-101 tới khi owner quyết» + ghi một quyết định để hai tài liệu thôi ngược nhau | chỉ đổi chú thích / tài liệu, prompt gửi đi không đổi |
| **G5-bỏ** | bỏ G5 khỏi `_GIAI_THUAN['KHAC']` và `PRIORITY_PRIZES` MN/MT, sửa dòng 47 | đổi prompt ⇒ đợt prompt riêng + mã QD mới + thử trên bản chép + phiếu cài |

**Trả lời gọn:** «G5 giữ» hoặc «G5 bỏ». Chưa trả lời thì hệ giữ nguyên như hôm nay (có G5 cho MN/MT).

TanPhatAI cần làm: ghi vào tài liệu điều khiển «G5 đang được gửi (MN/MT); nguồn lời owner chưa truy được; chờ owner giữ / bỏ» — không ghi G5 là quyết
định của owner.
