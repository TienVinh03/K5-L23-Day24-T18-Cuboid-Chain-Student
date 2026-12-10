# DUNG · L5 K2 · 11/12/2026

Người dùng kiểm trực tiếp task 60/job 73 trên CVAT local, xác nhận hoàn thành. Bản import ban đầu là K1 99 hộp; trong lúc kiểm, repo cập nhật K1 thành 100 hộp. Đã đối chiếu và tích hợp: giữ scooter 8879 áo vàng theo cam07/cam08; Truck 8673 dùng bản mới của Mạnh (7.40 × 2.40 × 3.24 m) sau so camera cam05/cam09 và LiDAR. Bản người dùng sửa Truck hẹp 1.77 m chưa phủ thân xe.

Kết quả `snapshots/r1_L5_K2.csv`: **88 hộp/6 frame, trong 50 m**, không nghiêng X/Y. Giữ ID nguồn cho hộp kế thừa; ánh xạ ID local trong `L5_K2_id_map.csv`. Giữ bản API và backup riêng trong local.

Người dùng xóa 14 hộp nhầm cây và 3 hộp Ego (UI 24/25 tại s03f18, 68 tại s05f05). Ba hộp Ego là quyết định phạm vi của người dùng, chưa ghi E6 đã được Coach duyệt. Có 8 sửa hướng; Truck 8745 nới dài; thêm 5 vật trong phạm vi. Truck mới 16269 ở s05f29 cách 60.54 m đã xóa theo chỉ định, không tính E5 trong phạm vi.

Vật mới 16267 tại s03f18 được đổi Cyclist → Pedestrian sau đối chiếu camera thấy người cạnh xe đạp và người dùng đồng ý; giữ hình học người dùng vẽ, **cần rà hộp bao riêng người, không bao xe đạp**, chưa coi ca này đã khít hình học. Đây là vật khác scooter 8879, không dùng để đóng ca scooter cũ lần thứ hai.

Audit bổ sung 28 dòng xác nhận từ phiên kiểm: 14 E6 cây, 8 E1, 1 E3 và 5 E5. Không đếm lại E4 Truck đã sửa trong K1 mới; không lặp E5 scooter 8879. Nguồn PL của lỗi trên hộp kế thừa đang ghi tạm, cần phân biệt tồn dư T/K1 bằng chuỗi snapshot, không coi K1 gây thêm khi chưa có bằng chứng. Các thay đổi tâm/kích thước kèm yaw không tự suy thành mã lỗi mới.

Chưa có Gold/QC5 hoặc xác nhận ngoại lệ quy trình kiểm trên máy riêng. Ca hình học Pedestrian và quy tắc Ego còn mở; snapshot là bàn giao K2 với giới hạn nêu trên, không phải quyết định Release.
