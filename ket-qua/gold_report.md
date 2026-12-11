# Đối chiếu Gold · T18

Cập nhật 11/12/2026: lead VINH xác nhận **Coach chưa cấp bảng kết quả Gold**. Bộ tham chiếu là đủ 5 snapshot K2 v1 tại commit `1e2a0757b7fc8ed403594ae1711359329e18b775`, 400 hộp trong 50 m; xem [manifest](v1-lock.json). Chưa có số đo chất lượng Gold, không điền 0 thay cho chưa đo và không suy Gold từ audit/script.

| Chỉ số | Kết quả |
| --- | --- |
| Số hộp Gold, TP/FP/FN từng lớp | Chờ Coach |
| F1 từng lớp và trung bình theo số hộp Gold | Chờ Coach |
| Số cặp đúng lớp BEV-IoU ≥0,50 | Chờ Coach |
| Số cặp 0,50≤IoU<0,70 (E7) | Chờ Coach |
| Số ca hướng lệch >90° | Chờ Coach |
| Sai số đáy trung bình (m) | Chờ Coach |
| Sai số tương đối kích thước trung bình | Chờ Coach |

F1 lớp = 2TP/(2TP+FP+FN); F1 trọng số = tổng(F1 lớp × số hộp Gold lớp)/tổng số hộp Gold. Điểm F1 = 15×clamp((F1−0,50)/0,35,0,1). Điểm hướng 4/3/1/0 ứng với 0/1/2/≥3 ca ngược đầu. Sai số đáy và kích thước theo RUBRIC.md, chỉ trên cặp đúng lớp đã ghép. Không tự tính điểm khi thiếu bảng Coach.

Ba quan sát có số hiện có: đã khóa 5/5 snapshot đầu vào; 0 bảng Gold được cấp; 0 cặp dự đoán–Gold đã đo. Đây là số về bằng chứng sẵn có, không phải số lỗi chất lượng. Gold và exit ticket do Coach cung cấp/chấm vẫn chưa hoàn tất; hồ sơ hiện nộp với trạng thái Hold minh bạch.
