# CONVERSATION CONTEXT — V11216 · Tổng hợp 29/11 + G2 soát 38 script cron · 29/11 ~14:05 → ~15:40 ICT

## 1. Owner nói gì — nguyên văn

| giờ (ICT) | nguyên văn | loại |
|---|---|---|
| 29/11 ~13:17 | *«khi nào xong có kết quả rõ ràng chi tiết , đề xuất hoàn hảo nhất báo anh nha em»* | YÊU_CẦU |
| 29/11 ~13:26 | *«ok em anh vẫn đang đợi các phân tích , kiểm tra , báo cáo , đề xuất đây em. Chú ý cần có các báo cáo chi tiết đầy đủ đẩy lên github report luôn nha em»* | YÊU_CẦU |
| 29/11 ~13:46 | *«trang demo anh khong xem được toàn code không ah em không có giao diện ⏎ mật khẩu root là gi phải làm sao em? ⏎ Đợi sau 15h a mới quyết định nha em chờ có đầy đủ kết quả đã»* | CHIA_SẺ + HỎI + ĐỔI_ƯU_TIÊN |

Các yêu cầu trước trong ngày (~11:28 · ~12:06 · ~12:35) đã ghi ở báo cáo V11212 → V11215 và ở sổ tương tác kho riêng.

## 2. Thứ tự thật

1. ~12:10 — khởi chạy đợt soát G2 (workflow 81 agent chỉ đọc): 38 agent soát → 2 phản biện cho mỗi phán quyết «dừng ngay» → 3 agent đối chiếu chéo.
2. Phiên bị ngắt; chạy tiếp từ bộ nhớ đệm (38/38 kết quả soát lấy lại, không chạy lại).
3. ~14:05 — trong lúc chờ: viết `_v11216_g2_tong_hop.py`; chạy khô công cụ crontab trên VPS (18 script ⇒ 26 dòng); kiểm sha256 hai tệp G6 trên VPS = local;
   kiểm trong mã lý do không theo dõi giấy `MT_HYBRID_V1` (`_materialize_experimental_preview_shadow.py:377-382`, `_materialize_hybrid_v1.py:214-215`).
4. 15:16 — đợt soát xong (81/81, 0 lỗi) ⇒ trích bằng chứng: kho riêng `docs/g2_20261129/g2_soat_day_du.json` + `evidence/g2_bang_V11216.md` (đã lọc).
5. Đọc nguyên văn mọi lời phản biện bác + toàn bộ đối chiếu chéo ⇒ tách ba nhóm theo bằng chứng (không theo nhãn máy).
6. Quét máy nhóm A: 16 bảng × 87 mục sổ + 38 script kiểm của sổ + 13 guard ⇒ chỉ `_v10647:152` kiểm độ tươi; đọc `_v11055_kiem_p4` K1–K6 và
   `_v11204_kiem_dot1` K1–K4 ⇒ chỉ kiểm tồn tại.
7. 15:19 — chạy khô lại công cụ với 15 script chốt ⇒ 23 dòng · 73 → 52 · md5 crontab `2c6d55d7` không đổi.
8. Bốn mặt (seq 530) ⇒ commit kho riêng `026355b` (nhánh + master, FF) ⇒ báo cáo này.

## 3. Điều quan trọng nhất cho người đọc sau

- Đây là bản **tổng hợp để owner quyết**, không đổi gì trên máy chủ. Bốn câu cần quyết ở `REPORT_V11216.md` mục 4.3.
- G2 tách hai đợt vì phản biện chứng minh nhiều job **dính** với guard hoặc với bộ máy trong service; dừng thô từng dòng cron sẽ báo động giả hoặc
  kích hoạt lại chính bộ máy định dừng.
- Lý do không theo dõi giấy `MT_HYBRID_V1` là **bằng chứng mã**, không phải ý kiến: lane cần ≥ 3 phiếu AI, mà G3a/G3b đều đưa phiếu AI về 0.

## 4. Cổng báo cáo

`_v11088_cong_cua_so_chon.py --tep` · `_v11085_cong_rut_lai.py --tep` · `_v11083_sinh_dieu_huong.py` · `_v10921_report_gate.py` ① toàn dải và ② `V11216` —
chạy sau khi viết hai tệp này (kết quả trong phản hồi cuối của agent).

## 5. Vấp ở đâu

- Quy tắc gộp phán quyết của đợt soát đẩy 8 mục lên «CẦN XÉT» chỉ vì phản biện «bác» một chi tiết dù vẫn đề xuất dừng — phải đọc nguyên văn từng lời bác.
- Nhãn phản biện kèm mô tả lịch cron ⇒ công cụ trích phải ghép theo cả hai khoá.
- Công cụ crontab chạy trên VPS — lần thử ở máy dev lỗi `FileNotFoundError: crontab`, chuyển sang ssh.
- Lần trích bảng tên đầu tiên bằng regex sót 8 bảng ⇒ in nguyên trường `writes` rồi quét lại bằng danh sách đầy đủ.

## 6. Điều CỐ Ý không làm

- Không sửa crontab trước 18:15 (khung 15:30–18:15 là giờ dự đoán) — áp ở bản kế.
- Không gỡ hàm panel nào trên `/monitoring` — cổng C22 của `_v10900` sẽ báo lệch mỗi ngày; chỉ gắn nhãn «đã dừng» trong đợt G4 (có demo).
- Không tự quyết Câu 1, theo dõi giấy, FU-453, tiền đặt — chỉ khuyến nghị kèm lý do.
- Không chạy khô G3b gần giờ MN (VPS 3,9 GB RAM, không swap) — đợi bề mặt gọn sau G2/G4.

## 7. Câu phải nhớ

Dừng một job không chỉ là xoá một dòng lịch: phải hỏi **ai đang canh nó** (guard sẽ báo động giả) và **ai đang thay nó** (lưới đỡ trong service sẽ tự chạy
lại việc đó). Không trả lời được hai câu này thì chưa được dừng.
