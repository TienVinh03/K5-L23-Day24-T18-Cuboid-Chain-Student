# Gói đồng bộ các lượt của Mạnh · vòng 2

Theo lựa chọn của Mạnh, đây là **CSV/gói import offline, chưa đồng bộ CVAT**. Ba ZIP chỉ chứa `annotations/default.json`, không có BIN, PCD, ảnh camera, ảnh BEV hoặc Gold. Không dùng sự tồn tại của ZIP làm bằng chứng đã lưu trên CVAT.

| Lượt | Snapshot | Gói Datumaro 3D 1.0 | Máy/task nhận |
| --- | --- | --- | --- |
| T L5 | `../snapshots/r2_L5_T.csv`, 89 hộp | [r2_L5_T-Datumaro3D.zip](r2_L5_T-Datumaro3D.zip) | Máy Mạnh, task 48/job 46; đối chiếu K2 Dũng trước nạp |
| K1 L3 | `../snapshots/r2_L3_K1.csv`, 93 hộp | [r2_L3_K1-Datumaro3D.zip](r2_L3_K1-Datumaro3D.zip) | Máy Nam, task 19/job 19 theo bàn giao Nam; xác minh metadata 6 frame |
| K2 L4 | `../snapshots/r2_L4_K2.csv`, 69 hộp | [r2_L4_K2-Datumaro3D.zip](r2_L4_K2-Datumaro3D.zip) | Task L4 nhận bàn giao; máy Vinh task44/job44 hiện có K1, kiểm metadata trước nạp |

1. Giữ backup nhãn hiện có trên task tác giả và kiểm xem có sửa mới hơn các snapshot đầu vào trong manifest hay không. Đối chiếu đúng sáu tên frame `sSSfII`; ZIP không chứa point cloud để tạo task mới.
2. Trên đúng task, chọn **Upload annotations → Datumaro 3D 1.0 → Replace** sau khi đã đối chiếu/ghép công việc mới hơn. Gói chứa toàn bộ nhãn của lượt tương ứng; Append sẽ gây hộp trùng.
3. Sau nạp, lưu, đọc lại nhãn máy chủ và kiểm frame/lớp/hình học/occluded. CVAT có thể cấp lại ID và làm tròn số; xuất snapshot thực tế, cập nhật bảng nối ID trước khi chuyền lượt.
4. Hai tệp `*-source-ids.csv` giữ ID nguồn và thứ tự annotation trong từng frame. Cột `cvat_id` hiện để trống có chủ đích. **900001 và 900002 là ID tạm offline**, lần lượt cho van L5 và scooter L3; chưa phải ID CVAT.
5. VINH/DUNG/KHOI vẫn nhận vai theo lịch; gói này không xác nhận thay người kiểm lượt sau.

[MANH-r2-manifest.json](MANH-r2-manifest.json) ghi SHA256 đầu vào/đầu ra/ZIP, số hộp, các frame và trạng thái `synced_to_cvat=false`. Hình học trong ZIP khớp CSV, kể cả sáu hộp L3 ngoài 50 m được giữ nguyên để bảo toàn nguồn; các hộp đó không được tính là đã kiểm ngữ nghĩa trong phạm vi lab.

K2 L4 có manifest riêng [MANH-L4-r2-K2-manifest.json](MANH-L4-r2-K2-manifest.json), bảng nối 69 ID nguồn và không có ID mới. Đây là bản rà nhanh còn 12 dòng chờ xác minh; chưa khóa nhãn/QC5. Không nạp lại gói T L5 lên bản K1 mới hơn của DUNG nếu chưa đối chiếu/ghép công việc mới.
