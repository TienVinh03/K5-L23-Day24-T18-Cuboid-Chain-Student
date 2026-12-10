# Đối chiếu Gold · T18

Ngày kiểm hồ sơ 11/12/2026. Coach chưa cung cấp số Gold trong repo. Bộ K2 vòng 2 hiện có 0/5 snapshot, chưa khóa commit bản v1. Chưa có cơ sở tính điểm Gold.

| Chỉ số cần Coach công bố | Trạng thái |
| --- | --- |
| Số hộp Gold từng lớp và TP/FP/FN | Chưa có |
| F1 từng lớp và F1 trọng số số hộp Gold | Chưa có |
| Số cặp đúng lớp với BEV-IoU ≥0,50 | Chưa có |
| Số cặp IoU từ 0,50 đến dưới 0,70, E7 | Chưa có |
| Số ca hướng lệch >90° | Chưa có |
| Sai số đáy trung bình, mét | Chưa có |
| Trung bình sai số tương đối lớn nhất trong 3 chiều | Chưa có |

## Cơ sở tính khi nhận số

F1 từng lớp = 2TP / (2TP + FP + FN). F1 trọng số = tổng(F1_lớp × số hộp Gold_lớp) / tổng số hộp Gold. Điểm F1 = 15 × clamp((F1_trọng_số - 0,50) / 0,35, 0, 1).

Điểm hướng là 4, 3, 1 hoặc 0 khi có tương ứng 0, 1, 2 hoặc từ 3 ca ngược đầu. Điểm đáy/kích thước theo RUBRIC.md cần các cặp ghép đúng lớp và số đo do Coach công bố. Khi không có cặp đúng lớp, cả hai mục hình học bằng 0.

## Ba đối chiếu có số hiện xác định được

1. Có 0/5 snapshot K2 vòng 2 để đối chiếu đúng bản v1.
2. Có 0 bảng số Gold được Coach lưu trong repo tại thời điểm tổng hợp.
3. Có 0 cặp dự đoán–Gold đã tính, nên chưa có F1 hoặc sai số hình học để báo.

Các số 0 ở trên đếm mức sẵn có của bằng chứng. Các chỉ số chất lượng nhãn đang chờ đo. Khi Coach mở Gold, cập nhật cùng commit v1 đã dùng QC5 và ghi ba nhận xét có số từ bảng Coach công bố.
