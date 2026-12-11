# DUNG · Kiểm sơ bộ mẫu L1

Đã kiểm 12 hộp của r2_L1_K2.csv bằng camera chiếu cuboid qua calibration/distortion và Top/Side LiDAR. Lấy 2 hộp ngẫu nhiên mỗi frame bằng seed `DUNG-L1-PRECHECK-12`; manifest/hash và ảnh giữ local/L1_precheck. CSV DUNG-L1-QC-precheck.csv lưu đúng hash nguồn cho từng nhận xét.

Kết quả: **8 ca giữ sơ bộ, 4 ca chờ xác minh**. Không có lỗi mới được chốt chỉ từ lượt xem này; không tương đương 0 lỗi thực hay 12/12 đạt. Chưa thay đổi CVAT/snapshot hoặc thêm lỗi suy đoán vào audit.

| Frame / ID | Cần xác minh tiếp |
| --- | --- |
| s01f18 / 6747 | Hình chiếu chồng xe gần; ít điểm, kiểm đúng vật theo độ sâu và phần bị che. |
| s02f08 / 6760 | Người cạnh xe hai bánh: đứng/dắt hay ngồi/lái, để chốt Pedestrian/Cyclist. |
| s03f07 / 6701 | Xe xa bị xe tải nhỏ/xe gần che; không lấy hình chiếu chồng nhau để chốt lớp và kích thước. |
| s05f39 / 6766 | Van xanh thấy rõ đuôi, chưa đủ công năng chở người/hàng để chốt Car/Truck/Bus. |

Các ca còn lại có vật tương ứng và không phát hiện sai mới chắc chắn trong phần nhìn thấy; vẫn có hạn chế bánh/nền bị hàng rào, bụi hoặc thưa điểm. Không suy kích thước đầy đủ từ một mặt LiDAR.

Đây là kiểm sơ bộ trước khóa nhãn, có AI hỗ trợ. Chưa ghi vào qc5.csv chính thức: chưa có K2 L5, chưa có mốc khóa toàn nhóm hoặc danh sách frame khó của Coach. Mẫu 12 này chưa bảo đảm quota Truck/Bus/frame khó toàn nhóm và chưa gồm quét frame tìm vật thiếu. QA cần phê duyệt mẫu/nguồn trước khi dùng vào nghiệm thu; đổi hash thì phải tái kiểm các hộp bị ảnh hưởng.

## Cập nhật sau khi đồng bộ repo nhóm

Đã nhận thêm cập nhật nhóm tới 13b8c7d trong lúc push kết quả sơ bộ: nhóm hiện có đủ 5 K2, mốc khóa 1e2a075 và mẫu QC5 chính thức 60 hộp, trong đó 10 L1. Nhận định thiếu K2/mốc khóa ở đoạn trên là trạng thái lúc bắt đầu lượt kiểm, đã được cập nhật. `decision.md` vẫn Hold và chưa có ký QA. Mẫu 12 của DUNG là mẫu bổ sung, không thay mẫu chính thức hoặc chữ ký QA; CSV qc5 chính thức không bị sửa trong lượt này.
