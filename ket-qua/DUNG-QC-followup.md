# DUNG · Rà cổng QC còn mở

## L1 · K2 vòng 2

Đã xem Top/Side của s01f18/6744 sau sửa yaw. R_DAY dùng ground_z=+1.210 m, trong khi đáy hộp -1.834 m và nóc khoảng -0.337 m. Đường nền do script ước lượng nằm cao hơn toàn bộ cụm điểm xe; không thể dùng cờ này để tự nâng xe hơn 3 m. Trước dịch tâm nhẹ, ground_z không ước lượng được. **Giữ hộp hiện tại đối với cờ R_DAY này**, ghi lỗi ước lượng nền của heuristic; không suy rằng đã đo chính xác nền thật tại bánh xe.

Hai ca s03f07/6702 R_AXIS và s05f19/6721 R_DAY được NAM bàn giao giữ theo camera; K2 DUNG không đổi hai hộp. Đã xem thêm Top/Side của 6721: nền script -0.73 m cắt vào điểm thân xe, phù hợp cảnh báo nền bị bụi ảnh hưởng của NAM. 59 cờ R_CENTER chưa được xác minh độc lập từng hộp ở lượt rà tự động này; không tự coi tất cả là cờ nhầm hoặc đóng toàn cổng.

## L5 · K1 vòng 2

Đã tạo 11 hình Top/Side cho 9 cờ R_DAY và 2 R_AXIS trong local/L5_R2_priority_views. Chưa tự sửa theo percentile/PCA. Các ca cần người kiểm rà nền thật trước tiên:

| Frame / ID nguồn | UI theo task 62 | Cờ | Quan sát / việc tiếp |
| --- | --- | --- | --- |
| s01f30 / 8615 | 1 | E2 | Đáy khoảng -1.86 m so nền script -2.24 m; cần kiểm bánh/đường cục bộ, chưa đủ kết luận hạ hộp. |
| s01f30 / 16266 | theo ID map local | E2 | Đáy khoảng -2.03 m so nền script -1.59 m; có điểm dưới đường nền ước lượng, cần kiểm nền đúng vị trí. |
| s04f08 / 8659 | theo ID map local | E2 | Đáy cao hơn nền script khoảng 0.4 m; cần đối chiếu bánh và camera, không tự hạ. |
| s05f05 / 8745 | theo ID map local | E1 | Cụm điểm tập trung một mặt xe tải; PCA có thể nhận trục ngang. Kiểm cabin/đầu đuôi bằng camera trước khi xoay. |

Các cờ khác vẫn mở. Chỉ 4 hình ưu tiên trên đã được xem trong lượt rà này; việc tạo 11 hình không đồng nghĩa đã xác minh toàn bộ. 72 cờ R_CENTER cần kiểm/ghi quyết định riêng hoặc xác nhận người kiểm có căn cứ cho từng hộp. Không cập nhật QC5 thành đạt từ kết quả chạy script.

## Tiến độ nhóm

Pull tới 463e0a7: có K2 vòng 2 của L1/L2/L3/L4; chưa có r2_L5_K2.csv. Chưa khóa đủ bộ nhãn cuối để chốt mẫu QC5 toàn nhóm. Phần cờ QC và việc ký nhận K2 L5 vẫn cần hoàn tất.
