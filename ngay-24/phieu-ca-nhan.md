# Phiếu tự kiểm cá nhân · Day 24

**Học viên** Hoàng Quốc Mạnh · **Nhóm** T18

Bài làm dựa trên [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html).

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Mũi tên hướng về cụm đèn đỏ là cuboid ngược đầu (E1). | Cụm đèn hậu đỏ của xe đen lộ ra bên phải ảnh, cạnh kính sau. | Đối chiếu camera rồi xoay mũi tên về đầu xe. Giữ tâm và kích thước nếu khung vẫn ôm đúng thân xe. |
| Sơ đồ · Đáy hộp | Hộp lơ lửng (E2). | Hộp sai vẫn cao bằng hộp đúng nhưng có khe giữa đáy hộp và mặt đường. Trong ảnh thật, bánh sau xe đen chạm nền gạch. | Hạ nguyên hộp theo chiều đứng để giữ chiều cao. Kiểm lại hàng điểm mặt đường ở góc Side trước khi lưu. |
| Sơ đồ · Kích thước và tâm | Hộp giữa quá nhỏ (E3). Hộp phải lệch tâm (E7). | Hộp giữa có tâm trùng thân xe nhưng cắt hai đầu. Hộp phải có kích thước đúng nhưng tâm dịch lên và sang phải. | Nới hai cạnh đang cắt thân xe ở hộp giữa, dời nguyên hộp phải về tâm xe. Với xe đen bị xe xanh che, xem camera từ góc khác hoặc cụm điểm LiDAR để kiểm mép thân. |
| Ảnh Hội An | Gán `Pedestrian` cho người áo tím đang dắt xe đạp. | Người này đi bên cạnh xe, chân đặt trên mặt đường và tay giữ tay lái. Yên xe để trống. | Nếu có thêm ảnh, xem góc ngang từ phía đối diện để thấy rõ vị trí chân và hông so với bàn đạp và yên. |
| Lô A | **Release** · Giao lô. | Có 3/60 lỗi chính, đúng 5%. Mẫu đủ hạn ngạch, đã quét đủ frame và không có lỗi nặng, E5 hay ca chờ. | Ghi quyết định cùng tỷ lệ 3/60 và kết quả quét frame. |
| Lô B | **Rework** · Sửa và kiểm lại. | Khi quét frame, đã xác minh một người ở 22 m chưa có hộp. E5 đã xác minh ở cự ly đến 30 m là lỗi nặng. | Ghi mã frame và vị trí, bổ sung hộp cho người bị sót rồi kiểm lại lô. |
| Lô C | **Hold** · Chờ kiểm. | Có một vật nghi bị bỏ sót, ảnh hiện tại chưa đủ để xác minh và chưa có lỗi khác dẫn tới Rework. | Ghi mã frame và vị trí nghi thiếu. Xem góc camera khác và cụm điểm LiDAR để xác định lớp, khoảng cách và điều kiện gán nhãn trước khi chốt. |

**Sau khi đối chiếu.** Tôi sẽ kiểm cả những chỗ chưa có hộp khi quét frame. Lô B có cùng tỷ lệ 3/60 lỗi chính như lô A, nhưng người bị bỏ sót ở 22 m đủ để yêu cầu sửa và kiểm lại.

## Exit ticket

| Câu | Chọn | Giải thích |
| --- | --- | --- |
| 1 | B | Yaw 10° và 200° có góc lệch ngắn nhất 170°, vượt 90°, tương ứng E1 ngược đầu. |
| 2 | B | K1 làm hộp đúng thành sai kích thước, nên ghi gây thêm một lỗi tại lượt K1. |
| 3 | B | Đồng thuận cao cho biết các lượt giống nhau. Cần đối chiếu Gold để xác định độ đúng. |
