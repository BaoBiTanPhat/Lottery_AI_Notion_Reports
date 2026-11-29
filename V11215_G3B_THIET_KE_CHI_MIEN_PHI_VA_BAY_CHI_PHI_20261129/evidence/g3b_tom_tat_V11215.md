# V11215 — G3b «chỉ model miễn phí»: tóm tắt thiết kế và phản biện

> Bản đầy đủ (7 tệp, có chi tiết hạ tầng máy chủ) chỉ lưu ở kho riêng `docs/g3b_20261129/` — kho công khai không ghi điểm yếu bảo mật.
> 7 agent chỉ đọc: 4 góc tìm hiểu (roster/uỷ quyền · combo-super · bundle/cổng/nhãn/cảnh báo · scheduler/chuỗi AI) → thiết kế → 2 phản biện.

## Thiết kế tối thiểu

| | |
|---|---|
| điểm chặn | trường `status` trong `model_registry` — roster và phiếu đều theo nó; chỉ «bỏ cờ output» thì KHÔNG chặn được lượt gọi |
| thay đổi | 5 LLM đang bỏ phiếu ⇒ `RETIRED` + `output_eligible False` = DỪNG HẲN (§59: pool AI combo-super 5 ⇒ 0); tuỳ chọn thêm 3 model đã bỏ cờ |
| combo-super | không sửa mã — roster rỗng ⇒ chạy top-3 trong 4 ML |
| phiếu | 7 mỗi miền (6 ML + combo-super); combo-no-token không bỏ phiếu từ V10937 |
| vá mã | MB_WATCHDOG (nếu không vá: báo «incomplete» giả mỗi ngày) · nâng phiên bản roster |
| sổ quyết định | 16 phép trôi nếu không sửa cùng commit · 4 phép xanh giả · QD mới thay một phần 8 quyết định cũ |
| luật | sàn §59 «AI ≥ 3» cần câu chữ mới do owner ký · «An toàn cứng 11/11» · PRJ-EXPERIMENT-GATE-001 khoản 1 |
| đổi theo | lane `/nghiem-thu` + DEHERD (khử bầy còn 2 họ) · ~15 đường shadow/chẩn đoán · 5 model rời bảng xếp hạng · số `/du-doan` đổi một số ngày |

## Phản biện

- **Chưa được chạy khô:** 1 lỗi CHẶN về an toàn dữ liệu trong cách chép bản sao · 6 NẶNG (phép phụ thuộc giờ chạy · ngưỡng `incomplete_bundle` sai với
  mã · phép `/choi` không dựng lại chuỗi · một script gọi thẳng API · gỡ về thiếu 2 script · thiếu trần RAM) · 2 NẶNG về người đọc · 15 NHẸ.
- Đếm lại độc lập toàn bộ sổ (87 quyết định): đúng 14 biểu thức + 2 lệnh sẽ trôi — khớp thiết kế.

## Owner quyết sau chạy khô

1a hay 1a+1b · câu chữ sàn §59 · giữ hay bỏ cờ combo-super · chấp nhận số `/du-doan` đổi · 5 model rời bảng xếp hạng.
