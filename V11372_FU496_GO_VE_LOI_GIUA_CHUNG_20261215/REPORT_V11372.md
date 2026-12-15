# REPORT V11372 — tối 15/12: FU-496 thử gỡ về khi lỗi giữa chừng trên bản chép (chỉ thị 5) + vá lệnh trả tệp ba pha ở hai bộ cài máy dev

**Ngày:** 15/12/2026 (20:1x → 20:3x) · **Căn cứ:** anh «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 5 của bài TanPhatAI anh chuyển (QD-104 e)
· **Không cài gì lên máy chủ, không khởi động lại, không đổi số, không gọi AI.**

**Tầng từng phần (RM-12):**
- Bài thử gỡ về: `REPORT_PROVEN` **trên bản chép** (thư mục tạm của máy chủ, xoá sau bài thử). Không phải `RUNTIME_PROVEN`: chưa có lần gỡ thật nào.
- Vá lệnh trả tệp: `CODE_PUSHED`, công cụ trên máy dev (hai bộ cài). Không có gì để cài lên máy chủ.
- «Kiểm trang thật theo ảnh»: tầng mã chứng minh được; tầng hiển thị với dữ liệu thật cần anh đăng nhập admin.

## 1. Tóm tắt

- Chỉ thị 5 đòi thử gỡ về FU-496 «khi thiếu tệp / sai băm / lỗi ghi / dừng giữa chừng». V11368 đã thử ca thiếu bản giữ. Bài này thử ba ca còn lại cho
  **cả hai đợt**, trên bản chép, bằng `cp` / `mv` giả gây lỗi ở đúng tệp giữa danh sách (đợt 1 là `main.py`).
- **Mã V11368 trượt 6/14 phép.**
  - Bản giữ **sai băm**: trả sai mà vẫn báo mã 0 (đợt 2 6/6 tệp đổi, đợt 1 11/11 tệp đổi, có cả `main.py` sai). Bộ cài khi đó sẽ khởi động lại dịch vụ với tệp sai.
  - **Lỗi ghi** hoặc **bị giết** khi đang chép tệp thứ k: k−1 tệp đã về bản cũ (3/6 và 5/11, tức nửa cũ nửa mới). Tệp tĩnh có hiệu lực ngay.
  - Chạy lại thì hồi phục đủ.
- **Vá** `lenh_tra_tep()` ở cả hai bộ cài thành **ba pha**:
  1. Soát đủ bản giữ và băm của từng bản giữ.
  2. Chép hết ra `.go_ve` và soát băm; hỏng ở đâu thì xoá hết `.go_ve`.
  3. Lúc đó mới đổi tên.

  Hàm `go_ve()` in thêm nghĩa của mã lỗi. **Mã vá đạt 14/14.** Sai băm, lỗi ghi và bị giết khi đang chép đều để lại 0 tệp đổi.
- **Còn hở:** bị giết đúng lúc đang đổi tên thì vẫn nửa chừng. Chạy lại `--go-ve` hồi phục đủ (đã thử cả hai đợt).
- **Hồi quy:** bài V11368 (R0–R4) và bài V11363 (G1–G3) đều đạt trên bộ cài đã vá. Bản đang phục vụ 14/14 tệp không đổi.
- **Phạm vi thật:** mất điện và đĩa đầy thật **chưa thử**, nên không được viết «gỡ về đã kiểm đầy đủ» (biên bản mục 7).
- **Rà cả họ (RM-07):** hai bộ cài FU-539 cũng trả từng tệp một. `cai_539c3.py` trả 4 tệp, không soát băm; `cai_fu539d.py` trả 3 tệp. Chưa vá; đưa sang
  ba pha trước lần cài FU-539 kế tiếp.

Biên bản: `chi_thi_1512/fu496_go_ve/THU_GO_VE_LOI_GIUA_CHUNG_FU496_20261215.md`.

## 2. Owner yêu cầu gì (OWNER YÊU CẦU — nguyên văn + giờ)

| giờ (VN) | nguyên văn | loại | bản này làm gì |
|---|---|---|---|
| 15/12 18:52:23 | «Xem và xử lý tiếp nha em» | YÊU_CẦU · XÁC_NHẬN | chỉ thị 5 (FU-496); chỉ thị 2 và 4 đã làm ở V11371 |

Kèm bài TanPhatAI anh chuyển (chép ở `chi_thi_1512/BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md`), nguyên văn chỉ thị 5: *«FU-496: kiểm trang thật theo ảnh Owner
đã duyệt; bổ sung thử gỡ về với lỗi giữa chừng. Phân biệt rõ đã thử bản sao, đã cài và đã chạy thật.»* Đoạn D: *«Anh đã duyệt ảnh, không cần hỏi lại quyết
định đó. … chưa chứng minh an toàn nếu mất điện, thiếu dung lượng hoặc lỗi giữa chừng.»* · *«Chỉ báo “gỡ về đã kiểm đầy đủ” theo đúng phạm vi thực sự đã
thử.»* Sổ quyết định: QD-104 (e). Không có lời owner nào khác trong phiên này.

## 3. Đào bới / phát hiện

| # | tra soát | kết quả |
|---|---|---|
| 1 | đọc `lenh_tra_tep()` hai bộ cài (bản V11368) | soát mọi tệp **có** bản giữ, rồi trả từng tệp một (`cp -p` → `.go_ve` → `mv`); **không** soát băm bản giữ |
| 2 | bài thử mã V11368, 5 ca × 2 đợt (20:16:15) | L0 đạt · **L1 sai băm: mã 0, tệp sai được đưa vào** · **L2 lỗi ghi: 3/6 · 5/11 nửa chừng** · **L3 dừng khi chép: 3/6 · 5/11** · L3 / L4 chạy lại hồi phục đủ · tổng 8/14 phép đạt, `TRUOT` |
| 3 | lượt đầu bài thử (20:15:07) | **lỗi ở chính bộ thử**: `cp` / `mv` giả giết được tiến trình (mã 255) nhưng vẫn in thêm «KHONG_GIET» ⇒ L4 «chạy lại» bị chấm trượt oan. Sửa (giết xong thì thoát ngay), chạy lại cả hai mã |
| 4 | bài thử mã vá (20:18:49) | L0 đạt · L1 mã 2, 0 tệp đổi · L2 mã 3, 0 tệp đổi, 0 `.go_ve` · L3 0 tệp đổi, chạy lại hồi phục · L4 3/6 · 5/11 nửa chừng, chạy lại hồi phục · 14/14 `DAT` |
| 5 | chuỗi lệnh mới | `bash -n` qua cả hai đợt; `cd` lỗi ⇒ dừng, không tới vế khởi động lại |
| 6 | hồi quy hai bài cũ trên bộ cài đã vá | bài V11368: R0–R4 `DAT` (R3b nay dừng mã 2, 0/5 tệp bị trả) · bài V11363: G1–G3 `DAT` · ghi ra tệp tên mới |
| 7 | «kiểm trang thật theo ảnh» | ảnh duyệt dựng từ chuỗi `chi_thi_1412/fu496/de_xuat_*.py`; bộ ghép bản cài lấy nguyên các chuỗi đó (`va_fu496_dot1.py:10` · `va_fu496_dot2.py:8`); bộ cài soát sha bản ghép; R0 tối nay 14/14 tệp đang phục vụ = bản ghép. So từng điểm ảnh **không sạch**: mỗi ảnh áp một khung lên nền cũ, còn tệp đang phục vụ chứa nhiều khung cùng lúc |
| 8 | rà cả họ: ~40 tệp có `go_ve` | bốn bộ cài gần nhất còn đang có hiệu lực: `cai_539c3.py` 4 tệp, không soát băm, từng tệp một · `cai_fu539d.py` 3 tệp, có soát băm, từng tệp một · `cai_d7.py` một bước · `cai_g6_nhan.py` một tệp có soát băm. ~35 bộ cài cũ hơn **chưa rà** |
| 9 | bản giữ hai đợt trên máy chủ | đợt 1 11/11 · đợt 2 6/6, mỗi tên đúng một tệp, sha khớp bản cũ (R1) |

## 4. Hướng xử lý và vì sao chọn

| phương án | chọn? | vì sao |
|---|---|---|
| chỉ thêm soát băm vào vòng trả từng tệp | không | chặn được L1 nhưng L2 / L3 vẫn nửa chừng |
| **ba pha: soát hết → chép hết ra tạm và soát → mới đổi tên** | **chọn** | sai băm / lỗi ghi / dừng khi chép ⇒ không đổi tệp nào; khoảng hở còn lại chỉ gồm các lệnh đổi tên; chạy lại được |
| thêm `sync` trước pha đổi tên (cho ca mất điện) | chưa | chưa có cách thử mất điện; thêm lệnh không có phép thử là trái RM-15 ⇒ ghi là việc còn hở |
| vá luôn hai bộ cài FU-539 | chưa | ngoài phạm vi chỉ thị 5; FU-539 đang chờ anh quyết K1–K3; mỗi bộ cài phải có bài thử bản chép riêng ⇒ làm trước lần cài FU-539 kế tiếp |
| dựng lại ảnh từ tệp đang phục vụ để so điểm ảnh | không | phép so không sạch (mục 3 #7); không thay được việc anh nghiệm thu |

## 5. Đã làm gì

| # | việc | tệp |
|---|---|---|
| 1 | bài thử 5 ca × 2 đợt, `cp` / `mv` giả trong thư mục tạm máy chủ | `chi_thi_1512/fu496_go_ve/thu_go_ve_loi_giua_chung_fu496.py` (chỉ kho riêng: gọi máy chủ) |
| 2 | chạy trên mã V11368 rồi trên mã vá | `thu_go_ve_loi_giua_chung_fu496_ma_v11368_out.txt` · `thu_go_ve_loi_giua_chung_fu496_out.txt` |
| 3 | vá `lenh_tra_tep()` ba pha + `y_nghia_ma_go_ve()` + dòng in nghĩa mã lỗi trong `go_ve()` ở hai bộ cài | `fu496_dot1/cai_fu496_dot1.py` · `fu496_dot2/cai_fu496_dot2.py` (bản giữ trước sửa đuôi `.pre_loi_giua_chung_1512` ở thư mục bản giữ máy dev) |
| 4 | hồi quy hai bài cũ, ghi tệp tên mới | `fu496_go_ve/chay_lai_hai_bai_cu_sau_va_ba_pha.py` ⇒ `thu_go_ve_ban_chep_fu496_sau_va_ba_pha_out.txt` · `fu496_dot2/thu_go_ve_hai_dot_sau_va_ba_pha_out.txt` |
| 5 | biên bản: ba trạng thái · bảng kết quả · trước / sau / phiên bản / kiểm · kiểm theo ảnh · rà cả họ · phạm vi thật | `fu496_go_ve/THU_GO_VE_LOI_GIUA_CHUNG_FU496_20261215.md` |
| 6 | bốn mặt + sổ theo dõi (khối FU-496) + bảng việc mở (dòng FU-496, FU-539) + một dòng sổ tương tác | `chi_thi_1512/ghi_tai_lieu_v11372.py` |

**Ba trạng thái (QD-104 e):**

| việc | đã thử bản chép | đã cài | đã chạy thật |
|---|---|---|---|
| gỡ về hai đợt (thiếu bản giữ · sai băm · lỗi ghi · dừng) | ✅ V11368 + V11372 | không có gì để cài (công cụ máy dev) | ⏳ chưa gỡ thật (chưa khung nào bị báo lệch) |
| giao diện hai đợt | — | ✅ 15/12 02:32 · 11:13:39 | ⏳ **anh nghiệm thu chưa** |

## 6. Cổng kiểm

| phép | kết quả |
|---|---|
| `fu496_go_ve/thu_go_ve_loi_giua_chung_fu496.py` (mã vá) | `THU_LOI_GIUA_CHUNG_FU496=DAT` · 14/14 · xoá 10 thư mục tạm còn 0 · bản đang phục vụ không đổi |
| cùng bài, mã V11368 | `THU_LOI_GIUA_CHUNG_FU496=TRUOT` · 8/14 phép đạt (RM-15: bài thử phân biệt được mã cũ / mã mới) |
| `fu496_go_ve/chay_lai_hai_bai_cu_sau_va_ba_pha.py` | `THU_GO_VE_BAN_CHEP_FU496=DAT` · `THU_GO_VE_HAI_DOT=DAT` · `CHAY_LAI_HAI_BAI_CU=DAT` |
| `bash -n` chuỗi lệnh mới | đợt 1 · đợt 2 cú pháp đúng |
| ghi tài liệu · `_v11062 --kiem` · `_v11027` · `kiem_qd101` · `kiem_qd104` · bộ lọc công khai · cổng báo cáo ① ② | điền ở `CONVERSATION_CONTEXT_V11372_20261215.md` sau khi chạy |

## 7. Vướng vấp

- **Lỗi ở chính bộ thử (lượt đầu 20:15:07).** `cp` / `mv` giả đã giết được tiến trình nhưng vẫn in thêm «KHONG_GIET». Kết quả là L3 / L4 bị chú «không giết
  được», và L4 «chạy lại» bị chấm trượt oan. Em sửa rồi chạy lại cả mã cũ lẫn mã mới. Hai đầu ra đã commit đều là lượt sau khi sửa. Đầu ra lượt đầu bị lượt
  sau đè (cùng tên tệp); con số khác duy nhất là L4 «chạy lại» của mã cũ (trượt oan ⇒ đạt).
- Công cụ sửa tệp báo `cai_fu496_dot2.py` «đã đổi trên đĩa kể từ lần đọc». Em soát lại: bản giữ trước sửa trùng HEAD, diff chỉ có thay đổi của em.
- Số V11372: em nhắn phiên Hermes trước, chờ «ok V11372» rồi mới tạo tệp mang số (theo thoả thuận sau vụ trùng số V11369).

## 8. Gỡ về

- Hai bộ cài: `git checkout 9b86e8a -- docs/phien_20261206/chi_thi_1512/fu496_dot1/cai_fu496_dot1.py docs/phien_20261206/chi_thi_1512/fu496_dot2/cai_fu496_dot2.py`
  (hoặc lấy bản giữ đuôi `.pre_loi_giua_chung_1512` ở thư mục bản giữ máy dev). Không có gì trên máy chủ để gỡ.
- Tài liệu: bốn mặt, sổ theo dõi và bảng việc mở chỉ thêm khối / dòng mới ⇒ `git revert` commit bản này.

## 9. Theo dõi tiếp

| việc | ai chặn / chặn ở đâu | hạn |
|---|---|---|
| FU-496: anh xem 7 dòng trên trình duyệt (`fu496_go_ve/THU_GO_VE_VA_DANH_SACH_XEM_FU496_20261215.md` mục 4) — trả lời «FU-496 xem xong, khớp» / «FU-496 lệch khung số …» | **anh** | 17/12 |
| FU-496: mất điện · đĩa đầy thật chưa thử; `sync` trước pha đổi tên chưa thêm (chưa có phép thử) | agent — chỉ khi có cách thử | — |
| FU-539: đưa lệnh gỡ `cai_539c3.py` (4 tệp, không soát băm) · `cai_fu539d.py` (3 tệp) sang ba pha + thử bản chép | agent — trước lần cài FU-539 kế tiếp | — |
| ~35 bộ cài cũ có `go_ve` chưa rà | agent — chỉ khi một bộ cài cũ được dùng lại | — |
| FU-539 lượt bổ sung 04:40 + cảnh báo 04:45 sáng 16/12 (hẹn đọc 04:51) | agent | 16/12 |
| FU-539 K1–K3 · E2 · prompt theo mẫu mới · FU-493 «D3 có · D4 bản chỉ báo có · D2 b» | **anh** (xem REPORT_V11371 mục 9) | như V11371 |
| FU-493: thử học lại hỏng + hồi phục trên bản chép · 12 mục chưa xác minh của sơ đồ phụ thuộc | agent | trước 20/12 |

## Ba lớp nguồn (§62)

| lớp | nội dung | bằng chứng |
|---|---|---|
| `OWNER_SAID` | «Xem và xử lý tiếp nha em» (15/12 18:52:23), chỉ thị 5 của bài anh chuyển | `BAI_TANPHATAI_1512_TOI_NGUYEN_VAN.md:81` · QD-104 (e) |
| `CODE_DID` | lệnh gỡ V11368 không soát băm bản giữ và trả từng tệp một ⇒ sai băm trả sai mà mã 0; lỗi ghi / dừng ⇒ nửa chừng · mã vá ba pha ⇒ 0 tệp đổi ở ba ca, chạy lại hồi phục ở ca đổi tên | `thu_go_ve_loi_giua_chung_fu496_ma_v11368_out.txt` · `thu_go_ve_loi_giua_chung_fu496_out.txt` · `cai_fu496_dot1.py` / `cai_fu496_dot2.py` `lenh_tra_tep` |
| `DOC_SAID` | biên bản V11368 mục 3 «SAU: soát đủ bản giữ trước khi trả … thiếu một bản ⇒ dừng trước khi chép tệp nào» | `THU_GO_VE_VA_DANH_SACH_XEM_FU496_20261215.md` mục 3 |

**Lệch phải báo:**
- `DOC_SAID` (V11368: lệnh gỡ «soát đủ bản giữ trước khi trả») đúng cho ca thiếu bản giữ, nhưng **đọc rộng** thành «gỡ về an toàn» là sai. `CODE_DID` tối nay:
  bản giữ có mặt mà sai băm thì vẫn trả sai với mã 0, và lỗi ghi / dừng vẫn nửa chừng. Biên bản V11368 không sai chữ nào (nó chỉ nói về thiếu bản giữ), nên
  không cần rút lại; bản này ghi rõ phạm vi ở biên bản mới mục 7.

TanPhatAI cần làm: (1) ghi V11372 vào «00 · Current Control»: FU-496 gỡ về đã thử trên bản chép cho thiếu bản giữ (V11368), sai băm, lỗi lệnh chép và tiến trình bị giết giữa chừng (V11372) — mã V11368 trượt 6/14, lệnh trả tệp hai bộ cài đã vá ba pha (14/14); **không** ghi «gỡ về đã kiểm đầy đủ» vì mất điện và đĩa đầy thật chưa thử; (2) FU-496 vẫn chờ anh xem 7 dòng trên trình duyệt (hạn 17/12) — ảnh đã duyệt, không hỏi lại; (3) theo dõi việc đưa lệnh gỡ hai bộ cài FU-539 sang ba pha trước lần cài FU-539 kế tiếp. Không có code đi trước tài liệu trong bản này (bộ cài máy dev sửa cùng phiên, ghi ở biên bản mục 4).
