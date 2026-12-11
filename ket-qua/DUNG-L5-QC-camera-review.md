# DUNG · Rà tiếp QC L5 sau hai chỉnh đáy

Đầu vào r2_L5_K1.csv sau hạ 8615 và nâng 16266 theo yêu cầu DUNG. Chạy lại đủ sáu luật: **81 cờ, gồm 72 R_CENTER, 7 R_DAY, 2 R_AXIS**, giảm 2 cờ so với trước. Đây là số cờ, không phải số lỗi xác nhận.

Đã xem 9 ca R_DAY/R_AXIS còn lại bằng Top/Side và hai camera chiếu hộp lớn nhất; 8686/8683/8730 có thêm điểm LiDAR trong hộp chiếu qua calibration với distortion. Ảnh/point cloud giữ trong local. Không dùng riêng hình chiếu hộp để kết luận vật đúng độ sâu.

- Giữ hướng Truck 8745: cam09/cam05 nhìn rõ mặt trước; LiDAR tập trung một mặt cabin, PCA bắt ngang mặt này. Không xoay 90° theo script. Không xác nhận mọi kích thước đều đạt từ quyết định hướng này.
- 8683 và 8730 là xe thật: các điểm chọn chiếu vào phần thân/nóc sedan sau bụi. Không xóa là cây. Nền ngay bánh chưa đủ rõ để hạ/nâng tự động.
- 8686 vẫn mơ hồ vì một mặt hẹp, Buick gần và thực vật che; giữ chờ đối chiếu độ sâu, chưa kết luận E6 hoặc sai hướng.
- 8659/8664/8665: xe thật nhưng bánh bị hàng rào che. 8665 (UI44, s04f08) có hàng điểm đường dưới đáy, là ca ưu tiên cần DUNG xác nhận đường cùng độ sâu trước khi hạ. Không tự lấy percentile làm ground truth.
- 8719: van trắng bị cây che, chưa rõ nền/công năng. 8741: ego, chờ quy tắc phạm vi; không tự chỉnh đáy ego như xe thông thường.

`DUNG-L5-QC-disposition.csv` ghi từng cờ và lý do: 1 cờ hướng có bằng chứng giữ; 80 cờ còn mở (gồm 72 R_CENTER chưa xác minh riêng từng hộp). Không đổi nhãn ở lượt rà này. Bản K1 đã có trên repo nhưng cổng QC chưa đóng; cần bàn giao rõ giới hạn để VINH kiểm K2, không coi là lô Release. Kiểm mẫu QC5 chính thức vẫn đợi đủ bộ K2 và mốc khóa.
