# FU-496 · UI1012 — thử gỡ về khi LỖI GIỮA CHỪNG trên bản chép + vá lệnh trả tệp ba pha (15/12/2026 tối)

**Căn cứ:** QD-104 (e), owner duyệt 15/12 18:52:23 («Xem và xử lý tiếp nha em», kèm bài TanPhatAI). Nguyên văn vế (e) trong sổ quyết định:
*«FU-496: ảnh owner ĐÃ duyệt — không hỏi lại; còn kiểm trang thật theo ảnh + thử gỡ về khi thiếu tệp / sai băm / lỗi ghi / dừng giữa chừng; báo tách
đã thử bản chép · đã cài · đã chạy thật.»*

**Không cài gì lên máy chủ.** Bài thử chỉ ghi vào thư mục tạm của máy chủ rồi xoá (10 thư mục, còn 0); không khởi động lại; 14 tệp đang phục vụ so sha
trước và sau: không đổi. Chỗ vá nằm ở **hai bộ cài trên máy dev**: đó là công cụ, không phải mã chạy trên máy chủ (tầng `CODE_PUSHED`).

## 1. Ba trạng thái — tách riêng

| việc | đã thử trên bản chép | đã cài | đã chạy thật |
|---|---|---|---|
| gỡ về khi **thiếu** bản giữ (R3b) | ✅ V11368 15/12 chiều | không có gì để cài (bộ cài là công cụ máy dev) | ⏳ chưa: chưa có lần gỡ thật nào, vì chưa khung nào bị báo lệch |
| gỡ về khi bản giữ **sai băm** / **lỗi ghi** / **dừng giữa chừng** (L1–L4) | ✅ tối nay, cả hai đợt | như trên | ⏳ chưa, cùng lý do |
| hai đợt giao diện | (V11368) | ✅ đợt 1 15/12 02:32 · đợt 2 15/12 11:13:39 | **anh nghiệm thu ⏳ chưa** (7 dòng, mục 5) |

## 2. Cách dựng (`thu_go_ve_loi_giua_chung_fu496.py`)

Mỗi ca dựng một bản chép mới gồm 14 tệp đang phục vụ và bản giữ của hai đợt, trong thư mục tạm máy chủ. Bài thử chạy **đúng** chuỗi `lenh_tra_tep()` của bộ
cài, bỏ vế khởi động lại. Đầu PATH là thư mục `fakebin` chứa `cp` / `mv` giả: chúng chuyển tiếp sang lệnh thật, trừ đúng **lần gọi thứ k** thì gây lỗi.
`loi` trả mã 1 và không chép. `dung` `kill -9` tiến trình đang chạy chuỗi lệnh; nó chỉ giết khi tiến trình cha là bash / sh, để khỏi giết nhầm phiên kết nối.
k = tệp giữa danh sách: đợt 2 k = 4 (`_v87_master_board.py`), đợt 1 k = 6 (`main.py`). Đợt 1 thử trên bản chép đã gỡ sạch đợt 2 trước (đúng thứ tự gỡ).

| ca | gây lỗi | thế nào là an toàn |
|---|---|---|
| L0 | không lỗi (cp / mv giả chỉ chuyển tiếp) | mọi tệp về bản cũ · không còn tệp `.go_ve` |
| L1 | bản giữ của tệp thứ k **sai băm** (thêm một dòng) | mã ≠ 0 và **không** tệp đang phục vụ nào đổi |
| L2 | **lỗi ghi** khi chép tệp thứ k | mã ≠ 0 · không tệp nào đổi · không còn `.go_ve` |
| L3 | **dừng** (kill -9) khi chép tệp thứ k, rồi chạy lại không lỗi | không tệp nào đổi; chạy lại ⇒ hồi phục đủ |
| L4 | **dừng** khi đổi tên tệp thứ k, rồi chạy lại không lỗi | chạy lại ⇒ hồi phục đủ (chốt thứ tự vẫn cho qua) |

## 3. Kết quả — mã V11368 (trước vá) và mã đã vá

| ca | đợt 2 · mã V11368 | đợt 2 · mã vá | đợt 1 · mã V11368 | đợt 1 · mã vá |
|---|---|---|---|---|
| L0 | mã 0 · 6/6 về cũ ✅ | mã 0 · 6/6 ✅ | mã 0 · 11/11 ✅ | mã 0 · 11/11 ✅ |
| L1 sai băm | **mã 0 · 6/6 đổi · 1 tệp sai bị đưa vào** ❌ | mã 2 · 0/6 đổi ✅ | **mã 0 · 11/11 đổi · `main.py` sai bị đưa vào** ❌ | mã 2 · 0/11 đổi ✅ |
| L2 lỗi ghi | mã 1 · **3/6 đổi** (nửa cũ nửa mới) ❌ | mã 3 · 0/6 · `.go_ve` 0 ✅ | mã 1 · **5/11 đổi** ❌ | mã 3 · 0/11 · `.go_ve` 0 ✅ |
| L3 dừng khi chép | mã 255 · **3/6 đổi** ❌ · chạy lại hồi phục ✅ | mã 255 · 0/6 đổi ✅ (3 `.go_ve` không phục vụ) · chạy lại hồi phục ✅ | mã 255 · **5/11** ❌ · chạy lại ✅ | mã 255 · 0/11 ✅ · chạy lại ✅ |
| L4 dừng khi đổi tên | mã 255 · 3/6 đổi · chạy lại hồi phục ✅ | mã 255 · 3/6 đổi · chạy lại hồi phục ✅ | mã 255 · 5/11 · chạy lại ✅ | mã 255 · 5/11 · chạy lại ✅ |
| tổng | **8/14 phép · `TRUOT`** | **14/14 · `DAT`** | (cùng lượt) | (cùng lượt) |

Mã 255 là mã lệnh nối máy chủ trả về khi tiến trình bên máy chủ bị giết. Đầu ra: `thu_go_ve_loi_giua_chung_fu496_ma_v11368_out.txt` (mã cũ, 20:16:15) ·
`thu_go_ve_loi_giua_chung_fu496_out.txt` (mã vá, 20:18:49). Bài thử phân biệt được mã cũ với mã mới (RM-15).

**Điều L1 nghĩa là gì ngoài đời:** bản giữ hỏng hoặc bị thay mà bộ cài cũ vẫn trả về với mã 0. `go_ve()` khi đó chạy tiếp vế khởi động lại với tệp sai
(ở đợt 1 là `main.py`), rồi mới báo TRƯỢT sau khi dịch vụ đã lên lại bằng tệp sai.

Lần chạy đầu của bài thử (20:15:07) có **một lỗi ở chính bộ thử**. `cp` / `mv` giả đã giết được tiến trình (mã 255) nhưng vẫn in thêm dòng «KHONG_GIET»,
nên L3 / L4 bị chú «không giết được» và L4 «chạy lại» bị chấm trượt oan. Em sửa bộ thử (giết xong thì thoát ngay) rồi chạy lại cả hai mã. Hai đầu ra trên là
lượt sau khi sửa.

## 4. Vá lệnh trả tệp (RM-07 — cả hai bộ cài)

| | |
|---|---|
| **TRƯỚC** | `lenh_tra_tep()` (V11368) soát mọi tệp **có** bản giữ, rồi trả **từng tệp một**: `cp -p <bản giữ> <tệp>.go_ve && mv <tệp>.go_ve <tệp>`. Không soát băm bản giữ. |
| **SAU** | ba pha, pha nào hỏng thì thoát luôn (mã ≠ 0 ⇒ `go_ve()` không khởi động lại):<br>**pha 1 (mã 2):** mọi tệp có bản giữ **và** bản giữ đúng băm «cũ» của bảng ghi cứng; chưa chép gì.<br>**pha 2 (mã 3):** chép **hết** bản giữ ra `<tệp>.go_ve`, soát băm từng bản chép; hỏng thì xoá mọi `.go_ve`; tệp đang phục vụ chưa đổi.<br>**pha 3 (mã 4):** chỉ còn các lệnh đổi tên `.go_ve` → tệp thật.<br>`go_ve()` in thêm nghĩa của mã lỗi (`y_nghia_ma_go_ve`); mã 4 hoặc bị ngắt ⇒ «chạy lại `--go-ve` để hoàn tất». Cờ `TRA_HAI_PHA = True` cho bài thử nhận biết mã vá. |
| **PHIÊN BẢN** | 15/12/2026 tối · `fu496_dot1/cai_fu496_dot1.py` · `fu496_dot2/cai_fu496_dot2.py` · bản giữ trước khi sửa ở thư mục bản giữ của máy dev, đuôi `.pre_loi_giua_chung_1512` (trùng HEAD trước sửa) |
| **KIỂM** | chuỗi lệnh mới qua `bash -n` cả hai đợt; `cd` lỗi ⇒ dừng, không tới vế khởi động lại · `thu_go_ve_loi_giua_chung_fu496.py` ⇒ `THU_LOI_GIUA_CHUNG_FU496=DAT` 14/14 (mã cũ 8/14 `TRUOT`) · hồi quy `chay_lai_hai_bai_cu_sau_va_ba_pha.py` ⇒ bài V11368 R0–R4 `DAT` (R3b nay dừng mã 2, 0/5 tệp bị trả) · bài V11363 G1–G3 `DAT` · `CHAY_LAI_HAI_BAI_CU=DAT`; ghi ra tệp tên mới `*_sau_va_ba_pha_out.txt`, không đè tệp `_out` đã commit |

**Không đổi:** máy chủ · số · quyền · giờ chạy · chốt thứ tự gỡ (`chan_go_ve`) · nhánh `--cai` / `--sau-cai` / kiểm trước của hai bộ cài.

**Còn hở, nói thẳng:** bị giết **đúng lúc đang đổi tên** (pha 3, L4) thì vẫn nửa chừng. Khoảng hở nay chỉ gồm các lệnh `mv` liền nhau, trước đây là cả chuỗi
tìm + chép + đổi tên của từng tệp. Chạy lại `--go-ve` hồi phục đủ: đã thử ở L4 cả hai đợt, chốt thứ tự cho qua vì tệp đang là bản cũ hoặc bản đợt này. Sau
L3, tệp `.go_ve` còn sót không được phục vụ, và lần chạy lại xoá chúng trước khi chép.

## 5. «Kiểm trang thật theo ảnh» — máy chứng minh được tới đâu

| tầng | đã chứng minh | bằng chứng |
|---|---|---|
| mã của khung trong ảnh = mã đang phục vụ | ✅ | ảnh duyệt dựng từ HTML / CSS / hàm JS trích nguyên văn từ `chi_thi_1412/fu496/de_xuat_*.py` · bộ ghép bản cài lấy nguyên chuỗi từ chính các tệp đó (`va_fu496_dot1.py:10` · `va_fu496_dot2.py:8`; chỉ đổi chú thích «ảnh chờ owner duyệt» ⇒ mã QD) · bộ cài soát sha bản ghép = bảng ghi cứng · tối nay 14/14 tệp đang phục vụ đúng bản ghép (R0) |
| trang hiện đúng như ảnh với dữ liệu thật, trong trình duyệt admin | ⏳ **anh** | các khung chỉ có dữ liệu khi đăng nhập admin; em không giữ và không giả phiên admin ⇒ 7 dòng ở `THU_GO_VE_VA_DANH_SACH_XEM_FU496_20261215.md` mục 4 |

Em đã cân nhắc dựng lại ảnh từ tệp đang phục vụ rồi so từng điểm ảnh, nhưng không làm, vì phép so đó không sạch. Mỗi ảnh duyệt áp **một** khung lên nền cũ,
còn tệp đang phục vụ chứa **nhiều** khung cùng lúc (ví dụ `settings.html` có cả a3b lẫn «Hiệu quả» B), nên ảnh dựng lại chắc chắn khác ảnh duyệt mà vẫn
không nói được khung nào lệch. Theo QD-104 (e), em không hỏi lại việc duyệt ảnh; việc còn lại là anh **nghiệm thu** trên trang thật.

## 6. Rà cả họ (RM-07) — bộ cài khác trả nhiều tệp

| bộ cài | số tệp trả | soát băm bản giữ | trả | tình trạng |
|---|---|---|---|---|
| `chi_thi_1412/fu539c3/cai_539c3.py` | 4 (`.py` máy chủ) | **không** | từng tệp một, khởi động lại ở cuối | **chưa vá** — cùng lối hở L1–L3; tệp `.py` chỉ có hiệu lực sau khởi động lại, nên nửa chừng không hiện ngay nhưng sẽ hiện ở lần khởi động lại sau |
| `chi_thi_1512/fu539/cai_fu539d.py` | 3 | có (từng tệp) | từng tệp một | **chưa vá** — L1 đã chặn được; L2 / L3 vẫn có thể nửa chừng |
| `chi_thi_1512/d7/cai_d7.py` | 1 (dời tệp đi) | — | một bước | không thuộc lối hở này |
| `chi_thi_1512/g6_nhan/cai_g6_nhan.py` | 1 | có | một tệp | không thuộc lối hở này |

Khoảng 35 bộ cài cũ hơn có hàm `go_ve` nhưng **chưa rà** từng cái. Đó là bộ cài của các lần cài đã xong, nhiều bản đã bị lần cài sau đè lên. Hai bộ cài FU-539
nên dùng cùng hàm ba pha trước khi có lần cài FU-539 kế tiếp (K1–K3 đang chờ anh), kèm bài thử bản chép như trên. Đây là việc của em, ghi ở FU-539.

## 7. Phạm vi thật của lần thử — đừng đọc rộng hơn

Bài TanPhatAI (đoạn D) nêu: *«chưa chứng minh an toàn nếu mất điện, thiếu dung lượng hoặc lỗi giữa chừng»* và *«Chỉ báo “gỡ về đã kiểm đầy đủ” theo đúng
phạm vi thực sự đã thử.»* Vì vậy em ghi rõ:

| tình huống | đã thử? | thử bằng gì | ghi chú |
|---|---|---|---|
| thiếu bản giữ | ✅ V11368 (R3b) | bản chép bỏ một bản giữ | mã vá dừng ở pha 1, 0 tệp đổi |
| bản giữ sai băm | ✅ L1 | thêm một dòng vào bản giữ trên bản chép | mã vá dừng ở pha 1, 0 tệp đổi |
| lỗi ghi khi chép | ✅ L2 | `cp` giả trả mã 1 ở tệp thứ k | **giả lập**: tương đương lệnh chép báo lỗi (vd hết chỗ ở bước chép), **không** phải làm đầy đĩa thật |
| dừng giữa thao tác | ✅ L3 · L4 | `kill -9` tiến trình đang chạy chuỗi lệnh | tương đương tiến trình bị giết / mất kết nối giữa chừng; **không** tương đương mất điện |
| mất điện | ❌ chưa thử | — | không giả lập được trên máy chủ đang chạy. Lệnh ba pha **không** ép ghi xuống đĩa (`sync`) trước khi đổi tên ⇒ sau mất điện, tệp vừa chép có thể chưa nằm trên đĩa; chưa đo |
| đĩa đầy thật | ❌ chưa thử | — | chỉ có giả lập ở L2 |
| khởi động lại sau gỡ bị lỗi | ❌ không thuộc bài này | — | bài thử bỏ vế khởi động lại; `go_ve()` có vòng soát dịch vụ lên lại 3 phút (đã có từ trước) |
| gỡ thật trên máy chủ | ❌ chưa làm | — | không có lý do gỡ: chưa khung nào bị báo lệch |

Danh sách tệp và bản giữ trước cài: bảng `TEP_CO_DINH` của từng bộ cài (11 + 6 tệp, sha bản cũ / bản mới ghi cứng). Bản giữ trên máy chủ đã soát ở R1 tối nay:
đợt 1 11/11, đợt 2 6/6, mỗi tên đúng một tệp, sha khớp bản cũ.

Vì vậy câu đúng là: **gỡ về FU-496 đã thử trên bản chép cho thiếu bản giữ, sai băm, lỗi lệnh chép và tiến trình bị giết giữa chừng.** Không được viết
«gỡ về đã kiểm đầy đủ»: mất điện và đĩa đầy thật chưa thử.
