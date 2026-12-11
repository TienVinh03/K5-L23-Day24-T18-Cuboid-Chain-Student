# MANH · K2 L4 vòng 2 · CSV/gói import offline

Ngày 11/12/2026. Đầu vào là K1 VINH từ commit `26a23b5`, snapshot SHA256 UTF-8/LF `bb5dbc2f49aec0ca3055b06062b54967bb334cec7fc585338fc90f16ada14caa`. Mạnh yêu cầu làm ngầm, xuất CSV/gói import để đồng bộ sau; sau khi K1 có trên GitHub, Mạnh yêu cầu ưu tiên tốc độ. Đây là lượt rà nhanh có AI hỗ trợ, tập trung ca ưu tiên và lỗi rõ trên camera/LiDAR; chưa hoàn tất quét E5 hoặc nghiệm thu toàn bộ nhãn.

Đầu ra [r2_L4_K2.csv](snapshots/r2_L4_K2.csv): **69 cuboid / 6 frame, đều trong 50 m**. Từ 71 hộp K1: sửa 1, xóa 2, thêm 0, giữ nguyên 68. Giữ ID nguồn và nguyên mọi trường của 68 hộp còn lại. Không thay đổi bản K1 hay audit của VINH.

| Frame / ID nguồn | Thay đổi K2 | Căn cứ |
| --- | --- | --- |
| s04f22 / 12398 | E1 nặng: yaw 1.600585308 → 4.742177962 rad, đảo 180° | Cam09/cam05: mặt trước SUV trắng sau xe xanh/sedan bạc hướng về ego. Giữ tâm/kích thước. Quyết định K2 khác K1; lịch sử nhận định VINH vẫn giữ. |
| s05f46 / 12405 | E6 chính: xóa Cyclist | 43 điểm trong hộp chiếu lên bụi cây/cột trên cam08/cam07 ở 32.9 m; người/xe thật nằm ở vị trí khác phía phải. |
| s05f46 / 12406 | E6 chính: xóa Cyclist | 71 điểm chiếu lên hàng bụi/cột ở 33.6 m trên cam08/cam07, không tạo người+xe tại hình học hộp. |

[Ba thay đổi trước/sau](MANH-L4-r2-K2-changes.csv) được nối thành 3 dòng audit: tác giả KHOI, người kiểm MANH, lượt 3, round 2. E1 có nguồn K1; hai E6 đã có trong T, không khẳng định K1 tạo ra. Sáu luật không bắt đúng mã của cả ba ca này trên đầu vào K1; `co_bi_script_co=khong`. Tổng audit vòng 2 tại mốc bàn giao là 20 dòng, giữ nguyên 17 dòng trước đó.

**Còn 12 dòng cần xác minh**, không phải 12 lỗi đã chốt: [danh sách](MANH-L4-r2-K2-pending.csv). Giữ Car12397 theo K1 để chờ phân xử công năng van; giữ Truck12333 đã đổi lớp/căn ở K1, cần kiểm đủ cabin/thùng. Chưa đủ cơ sở phục hồi Car12388 mà K1 xóa trong 50 m. Các ứng viên người/xe chưa có hộp, đáy12330 và công năng van12404/12410 còn chờ. Không thêm/xóa hộp chỉ để đủ số hoặc hết cờ. Thuộc tính che khuất chưa chốt theo bất nhất R-T18-01.

Cổng script trên K2 còn **64 cờ**: 60 R_CENTER, 1 R_AXIS, 2 R_SIZE, 1 R_DAY; đây là yêu cầu rà tiếp, không phải 64 lỗi xác nhận. R_CENTER dựa median một mặt không đủ chứng minh E7; chưa có Gold. Cờ không giảm sau ba sửa ngữ nghĩa là kết quả thực đo.

[Gói Datumaro3D](imports/r2_L4_K2-Datumaro3D.zip) chỉ chứa `annotations/default.json`; không có BIN/PCD/ảnh/Gold. [Manifest](imports/MANH-L4-r2-K2-manifest.json) và [bảng nối ID nguồn](imports/r2_L4_K2-source-ids.csv) đi kèm. Chưa đồng bộ CVAT; không có ID mới, cột `cvat_id` để trống. Kiểm metadata sáu frame, backup nhãn và đối chiếu công việc mới hơn trước khi Replace trên task L4 nhận bàn giao. Task44/job44 trên máy Vinh đang là bản K1, không mặc định trùng task trên máy Khởi.

**Trạng thái bàn giao: CSV/gói import đã xuất; nhãn chưa khóa, QC5 vẫn Hold.** Có tệp K2 không đồng nghĩa đã kiểm hết vật thiếu hoặc đạt chất lượng. Kết quả kiểm cấu trúc/gói import và các lệnh kiểm repo được ghi ở [verification](MANH-L4-r2-K2-verification.json).
