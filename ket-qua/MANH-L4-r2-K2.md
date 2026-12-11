# MANH · K2 L4 vòng 2 · CSV/gói import offline

Ngày 11/12/2026. Đầu vào là K1 VINH từ commit `26a23b5`, snapshot SHA256 UTF-8/LF `bb5dbc2f49aec0ca3055b06062b54967bb334cec7fc585338fc90f16ada14caa`. Mạnh yêu cầu làm ngầm, xuất CSV/gói import để đồng bộ sau; sau khi K1 có trên GitHub, Mạnh yêu cầu ưu tiên tốc độ. Đây là lượt rà nhanh có AI hỗ trợ, tập trung ca ưu tiên và lỗi rõ trên camera/LiDAR; chưa hoàn tất quét E5 hoặc nghiệm thu toàn bộ nhãn.

Đầu ra [r2_L4_K2.csv](snapshots/r2_L4_K2.csv): **69 cuboid / 6 frame, đều trong 50 m**. Từ 71 hộp K1: sửa 1, xóa 2, thêm 0, giữ nguyên 68. Giữ ID nguồn và nguyên mọi trường của 68 hộp còn lại. Không thay đổi bản K1 hay audit của VINH.

| Frame / ID nguồn | Thay đổi K2 | Căn cứ |
| --- | --- | --- |
| s04f22 / 12398 | E1 nặng: yaw 1.600585308 → 4.742177962 rad, đảo 180° | Cam09/cam05: mặt trước SUV trắng sau xe xanh/sedan bạc hướng về ego. Giữ tâm/kích thước. Quyết định K2 khác K1; lịch sử nhận định VINH vẫn giữ. |
| s05f46 / 12405 | E6 chính: xóa Cyclist | 43 điểm trong hộp chiếu lên bụi cây/cột trên cam08/cam07 ở 32.9 m; người/xe thật nằm ở vị trí khác phía phải. |
| s05f46 / 12406 | E6 chính: xóa Cyclist | 71 điểm chiếu lên hàng bụi/cột ở 33.6 m trên cam08/cam07, không tạo người+xe tại hình học hộp. |

[Ba thay đổi trước/sau](MANH-L4-r2-K2-changes.csv) được nối thành 3 dòng audit: tác giả KHOI, người kiểm MANH, lượt 3, round 2. E1 có nguồn K1; hai E6 đã có trong T, không khẳng định K1 tạo ra. Sáu luật không bắt đúng mã của cả ba ca này trên đầu vào K1; `co_bi_script_co=khong`. Tổng audit vòng 2 tại mốc bàn giao là 20 dòng, giữ nguyên 17 dòng trước đó.

Lượt rà nhanh (commit `26209ea`) để lại 12 dòng cần xác minh và 64 cờ script. **Bản 69 hộp này là bản lead VINH đã khóa v1 cho QC5** ([v1-lock.json](v1-lock.json), commit `1e2a075`, hash `22ca3dd6…`). Tệp [r2_L4_K2.csv](snapshots/r2_L4_K2.csv), [cờ](L4_r2_K2_flags.csv) và [gói import](imports/r2_L4_K2-Datumaro3D.zip) đi kèm được giữ nguyên để mẫu QC5 hiện có vẫn hợp lệ.

## Kiểm tiếp 12 ca chờ · ứng viên v2

Đầu vào là bản rà nhanh 69 hộp ở commit `38ba7ed`. Kết quả lưu thành **ứng viên v2** trong các tệp `_v2` riêng, chưa được khóa. Cả **12/12 ca đã có kết luận**: 8 ca sửa, 4 ca giữ nguyên. Chi tiết và bằng chứng từng ca có trong [pending](MANH-L4-r2-K2-pending.csv) (cột `resolution`, `evidence`, `case_id` L4-P01…P12).

| Ca | Kết luận |
| --- | --- |
| L4-P01 s04f22/12397 | Đổi Car → Truck vì van có khoang hàng kín. Đây là quyết định K2 khác K1 của VINH; không ghi là Coach đã duyệt. |
| L4-P02 s04f22/12398 | Hạ cả hộp, đáy từ -1.060 xuống -1.580 m theo nền đường đã fit; giữ chiều cao. Bật occluded. |
| L4-P03 s05f46/12333 | Giữ Truck, nới rộng 1.85 → 2.15 m. Chênh 13.7%, chỉ ghi là tinh chỉnh, không tính E3. |
| L4-P04 s02f02/12388 | Phục hồi Car mà K1 đã xóa, ở 49.28 m. Bật occluded. Ghi E5 chính. |
| L4-P05 s02f34/12242 | Giữ yaw 271°. R_AXIS là cờ nhầm. |
| L4-P06 s05f46/12330 | Giữ đáy. R_DAY lấy nhầm nền bồn cây. |
| L4-P07 s05f57/12410 | Giữ Car vì đây là van chở người. R_SIZE chỉ vượt ngưỡng 0.8%. |
| L4-P08 s05f46/12404 | Giữ Car vì đây là van chở người. |
| L4-P09 s05f46/12348 | Giữ Car, bật occluded, không xóa. |
| L4-P10–P12 s04f22, s02f34 | Thêm 6 vật thiếu: 4 Pedestrian và 2 Cyclist, ID tạm 900003–900008. Ghi E5 chính. |

Đầu ra [r2_L4_K2_v2.csv](snapshots/r2_L4_K2_v2.csv): **76 cuboid / 6 frame**, gồm Car 58, Truck 3, Bus 1, Pedestrian 8, Cyclist 6. SHA256 `6538fde9edb5d5b318c7be9380c085cc8a655b4280c8d40d241806c4ec232a02` khớp [manifest v2](imports/MANH-L4-r2-K2-v2-manifest.json); [bảng nối ID](imports/r2_L4_K2_v2-source-ids.csv). [Bảng thay đổi](MANH-L4-r2-K2-changes.csv) có 15 dòng. Audit vòng 2 thêm 11 dòng L4, nâng tổng lên **38 dòng**.

Cổng script trên v2 còn **62 cờ** ([L4_r2_K2_v2_flags.csv](L4_r2_K2_v2_flags.csv)): 58 R_CENTER, 1 R_AXIS, 1 R_DAY, 1 R_SIZE, 1 R_PTS. Cờ là yêu cầu rà tiếp, không phải lỗi đã xác nhận. Các cờ R_AXIS 12242, R_DAY 12330 và R_SIZE 12410 đã được kiểm và giữ nguyên hộp. R_PTS 900008 đúng thực tế: hộp có 0 điểm LiDAR, chỉ được fit theo hai camera và điểm chạm nền. Cần giữ hạn chế này khi làm QC5/Gold.

[Gói Datumaro3D v2](imports/r2_L4_K2_v2-Datumaro3D.zip) chỉ chứa `annotations/default.json` (SHA256 `efb51edd…dcbcc`). Chưa đồng bộ CVAT, nên cột `cvat_id` để trống. Sáu ID 9000xx là ID tạm offline. Trước khi Replace trên task L4 nhận bàn giao, cần kiểm metadata sáu frame, backup nhãn và đối chiếu với công việc mới hơn. [Verification](MANH-L4-r2-K2-verification.json) chỉ ghi kết quả của lượt rà nhanh.

## Ký nhận K2

**Đã ký nhận lượt K2 L4 vòng 2** · Hoàng Quốc Mạnh (`MANH`), người kiểm K2 và QA lead · 11/12/2026

MANH xác nhận đã xem lại 12 kết luận ở trên và chấp nhận bản 76 hộp `r2_L4_K2_v2.csv` làm đầu ra K2 L4 vòng 2, đề nghị dùng cho bản khóa kế tiếp. Phần phân tích có AI hỗ trợ. Chữ ký này không có nghĩa là:

- nhãn đã đồng bộ hoặc lưu trên CVAT;
- nhãn cuối đã khóa;
- Coach hoặc Gold đã phân xử;
- bản khóa v1 đã đổi. v1 vẫn là bản 69 hộp;
- QC5 được Release. QC5 vẫn **Hold** theo [decision.md](decision.md).

Để dùng v2, lead VINH cần tạo bản khóa mới có hash v2, rồi rà lại các hộp QC5 của L4 bị ảnh hưởng. Các hộp bị ảnh hưởng là 12397, 12398, 12333, 12348, hộp phục hồi 12388 và sáu ID tạm 900003–900008. Riêng s05f57 đã được quét QC5 trên v1.
