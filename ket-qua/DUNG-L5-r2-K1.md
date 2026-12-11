# DUNG · L5 K1 vòng 2

Người dùng xác nhận kiểm xong task 62/job 75. Đầu vào r2_L5_T có 89 hộp. Đầu ra r2_L5_K1 có 88 hộp/6 frame trong 50 m: 1 sửa hướng, 2 xóa, 1 thêm; 86 hộp kế thừa không đổi. API xuất hợp lệ, không nghiêng X/Y. Khôi phục ID nguồn cho hộp kế thừa; người mới giữ ID 16457.

- s01f30 UI5, nguồn 8619: yaw sửa 179°, E1 nặng.
- s03f18 thêm Pedestrian 16457, tâm (-15.26,-13.99), khoảng 20.70 m: E5 nặng.
- s05f05 UI67, nguồn 8702: DUNG xác nhận hộp ôm cây, nhầm thành Car; đã xóa, E6 chính, không phải ego.
- s05f05 UI66, nguồn 8696: DUNG xác nhận hộp ôm cây, nhầm thành Car; đã xóa, E6 chính, không phải ego. Hai ca UI66/67 từng được Mạnh chuyển pending nay có xác nhận trực tiếp của DUNG.

Audit bổ sung 4 dòng, nguồn T biểu thị tồn trên đầu vào tác giả vòng 2, không chứng minh tác giả tạo mới. Có 83 cờ script sau sửa; **QC còn mở**, chưa có xác nhận xử lý/giữ từng cờ của lượt K1. Không gọi snapshot là đã qua cổng. Vinh nhận K2 sau khi xác minh các ca còn mở; chưa dùng để nghiệm thu QC5.

Backup/API, diff và ánh xạ ID nằm trong local, không đưa ảnh VF lên repo.
