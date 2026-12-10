# Mạnh · Kiểm chéo vòng 1 · 11/12/2026

Người kiểm `MANH` — Hoàng Quốc Mạnh. Hai đầu ra dưới đây được sửa offline từ snapshot nhóm đã lưu và được kiểm lại bằng dữ liệu điểm, calibration và ảnh camera Data-VF trên máy Mạnh. Các hộp kế thừa giữ ID nguồn. Cần đồng bộ kết quả lên task của Nam và Khởi để hoàn tất dấu vết lưu/xuất CVAT trên máy tác giả theo lịch lab.

## K2 L3

Đầu vào `snapshots/r1_L3_K1.csv` có 93 hộp, gồm 87 hộp trong 50 m. Đầu ra [r1_L3_K2.csv](snapshots/r1_L3_K2.csv) có 92 hộp, gồm 86 hộp trong 50 m. Đã xóa 1 hộp, sửa 2 hộp, giữ nguyên 90 hộp và thêm 0 hộp.

| Frame / ID nguồn | Lỗi | Sửa trong đầu ra offline |
| --- | --- | --- |
| s02f05 / 3650 | E6 chính | Xóa Car nằm trên hàng rào và dải cây. 27 điểm chiếu vào nền ở cam01/cam07. |
| s01f22 / 3744 | E3 chính | Nới Bus cao từ 2,27518463 lên 3,35 m. Giữ đáy z=-1,72623659 m, tâm z mới -0,05123659 m. Điểm mái trong footprint lên tới z≈1,596 m, đỉnh hộp mới z≈1,624 m. |
| s01f25 / 3747 | E4 nặng | Đổi Pedestrian thành Cyclist. Căn tâm (-18,85; 3,30; -0,585), dài/rộng/cao 2,00 × 0,90 × 1,85 m, yaw 198,697°. Cam08 thấy người đội mũ vàng ngồi trên xe hai bánh, phía đuôi xe quay về sensor. Căn lại footprint theo trục điểm, kiểm cả cam07 bị xe van che. |

Chạy sáu luật trên đầu vào cho 73 cờ, đầu ra cho 70 cờ. R_SIZE đã hết cờ E3 ở Bus 3744. Hai hộp 3744 và 3747 còn cờ R_CENTER do phân bố điểm nhìn thấy lệch tâm, cần người nhận kiểm bằng camera/LiDAR trước khi đổi tâm tiếp.

SHA256 đầu ra là `636ba50b9d5386ae20a6c72dbad26086843c13f889de8f92376ff16435766f0a`.

## K1 L4

Đầu vào `snapshots/r1_L4_T.csv` có 85 hộp, gồm 80 hộp trong 50 m. Đầu ra [r1_L4_K1.csv](snapshots/r1_L4_K1.csv) có 84 hộp, gồm 79 hộp trong 50 m. Đã xóa 1 hộp, sửa 2 hộp, giữ nguyên 82 hộp và thêm 0 hộp.

| Frame / ID nguồn | Lỗi | Sửa trong đầu ra offline |
| --- | --- | --- |
| s02f02 / 12389 | E4 chính | Đổi Car thành Bus. Giữ hình học 12,1224 × 2,8559 × 3,1706 m của xe buýt đỏ có cửa và dãy cửa sổ hành khách. |
| s02f43 / 12299 | E6 chính | Xóa Pedestrian trên thân cây sơn trắng. 36 điểm trong hộp khớp cây ở cam01/cam03/cam07. |
| s04f22 / 12403 | E1 chính | Sửa yaw 268,250° thành 317,049°. Căn footprint 1,90 × 1,10 m, giữ tâm và chiều cao. Cam07/cam08 thấy đầu xe và đèn trước. Trục PCA từ 208 điểm trên đáy xác nhận trục, camera xác định phía đầu. |

Chạy sáu luật trên đầu vào cho 83 cờ, đầu ra cho 80 cờ. R_AXIS đã hết cờ E1 ở Cyclist 12403. Bus 12389 còn cờ R_CENTER cần kiểm thêm khi nhận bản.

SHA256 đầu ra là `05583f6b1a307f3e1d3ec149798adde3840547ff71f1989bcc43ad5c7d84a04c`.

## Audit và bàn giao

Sáu dòng `nguoi_kiem=MANH` trong `audit_log_r1.csv` dùng `da_sua=co` cho thay đổi đã có trong hai CSV offline. Ghi chú từng dòng nêu rõ trạng thái chờ đồng bộ task tác giả. Nguồn lỗi và số lượt giữ theo lịch, L3 là lượt 3 và L4 là lượt 2.

KHOI nhận bản L3 K2, VINH nhận bản L4 K1 để kiểm K2. Giữ bản nguồn và bản sửa khi nhập lại CVAT. Nếu máy tác giả đã có chỉnh sửa mới, đối chiếu theo frame và ID nguồn trước khi đồng bộ để giữ công việc mới của nhóm.

## Đầu vào còn cần cho phần Mạnh vòng 2 và QA

- L5 tác giả vòng 2 bắt đầu từ `r1_L5_K2.csv` sau kiểm của VINH và DUNG.
- K1 L3 vòng 2 bắt đầu từ `r2_L3_T.csv` của NAM.
- K2 L4 vòng 2 bắt đầu từ `r2_L4_K1.csv` sau lượt VINH.
- QC5 dùng bộ K2 vòng 2 của đủ L1–L5, guideline v1, phạm vi đã chốt và danh sách frame khó của Coach.

Các đầu vào trên hiện chưa có trong repo. Số trước/sau giữa hai vòng, kết quả mẫu QC và kết luận Gold sẽ được ghi từ các phiên bản tương ứng khi nhóm cung cấp.
