# DUNG · K2 L1 vòng 2

Người dùng kiểm task 63/job 76 và xác nhận hoàn thành. Đầu vào r2_L1_K1.csv có 65 hộp, đầu ra r2_L1_K2.csv có 65 hộp/6 frame trong 50 m; không thêm/xóa, không nghiêng X/Y. Đã khôi phục ID nguồn bằng ánh xạ local, backup bản API riêng trước bàn giao.

Một hộp thay đổi: s01f18, người dùng gọi UI box 9, ID local 16460 → nguồn 6744. Car sai hướng; yaw 4.7325 → 1.600902 rad, góc sửa ngắn nhất 179.427°, E1 nặng. Tâm XY dịch khoảng 0.14 m; chưa tự gán E7 cho thay đổi này. Người dùng xác nhận các hộp còn lại đã kiểm xong.

Audit bổ sung một dòng lượt 3, VINH tác giả/DUNG người kiểm. Đây là lỗi tồn dư qua K1, không kết luận NAM gây thêm. Không coi nhận định 0 E1 ở K1 là kết quả cuối sau K2; cần cập nhật số cải thiện VINH theo đúng nguồn và định nghĩa baseline.

Cổng script sau sửa: **62 cờ: 59 R_CENTER, 2 R_DAY, 1 R_AXIS**. Bản K1 có 61 cờ; **QC còn mở**, cần xác minh cờ đáy phát sinh sau dịch tâm và lý do giữ cờ khác trước khóa lô. `L1_r2_K2_flags.csv` giữ chi tiết; chưa coi cờ tự động là lỗi xác nhận, chưa tuyên bố Release.

Các lượt snapshot vòng 2 của DUNG đã có: T L2, K1 L5, K2 L1. Phần xác minh cổng QC còn mở và kiểm mẫu QC L1 sau khóa nhãn vẫn chưa hoàn tất.
