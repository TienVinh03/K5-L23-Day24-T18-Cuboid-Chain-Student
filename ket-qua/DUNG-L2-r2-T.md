# DUNG · L2 vòng 2 · Tác giả

DUNG xác nhận đã kiểm toàn bộ và giữ nguyên nhãn; sau khi thông báo cờ script, DUNG xác nhận đã kiểm camera và Top/Side/Front, gồm Truck s05f01 ID nguồn 16063, và tiếp tục giữ nguyên vì khớp vật. Đây là xác nhận của tác giả, chưa thay kiểm K1/K2 độc lập.

Task 61/job 74, CVAT 2.82 local. Xuất API thành công: 95 cuboid Shape/6 frame, không Track/Tag hoặc nghiêng X/Y. `snapshots/r2_L2_T.csv` khôi phục ID nguồn theo ánh xạ local; so số thực/lớp/thuộc tính với r1_L2_K2: không có thay đổi. Ba khác biệt chuỗi số chỉ là 1.7500 → 1.75 và -0.8910 → -0.891.

Trong 50 m có 87 hộp. Giữ nguyên 8 hộp ngoài phạm vi đã có từ đầu vào để bảo toàn snapshot; không tính chúng trong script hoặc mẫu QC trong phạm vi. Chưa tự xóa vì chưa có chỉ định đối với các hộp này.

Cổng script chạy trên bản T: 74 cờ trên 73 hộp, gồm 73 R_CENTER/E7 và 1 R_AXIS/E1 (s05f01 #16063). Không có cờ R_DAY/R_SIZE/R_PTS/R_OVERLAP. DUNG xác nhận giữ nhãn sau kiểm; lý do giữ là hộp khớp vật trong camera và các view. Trung vị điểm/trục PCA chỉ là heuristic, không dùng chúng để tự dịch tâm hoặc xoay hộp. Không ghi các cờ thành lỗi đã xác minh. File cờ chi tiết: `L2_r2_T_flags.csv`.

Không có lỗi mới được tác giả báo để thêm audit. Chưa kết luận E2 vòng 2 bằng 0 hoặc đạt mục tiêu giảm 50%: phải chờ K1/K2 ghi audit trên bản T. Script không cờ E2 không chứng minh không còn E2 thực.

Bàn giao vòng 2: **KHOI kiểm K1 L2, NAM kiểm K2 L2** theo schedule_r2.csv. Xuất r2_L2_K1.csv rồi r2_L2_K2.csv. DUNG còn vai K1 L5 và K2 L1 ở vòng 2, chờ snapshot đầu vào đúng lượt.
