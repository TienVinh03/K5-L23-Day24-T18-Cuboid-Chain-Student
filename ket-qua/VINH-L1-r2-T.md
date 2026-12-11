# VINH · L1 vòng 2 · Bàn giao tác giả cho NAM K1

Ngày 11/12/2026. VINH thông báo đã rà lại L1, Save trên CVAT và yêu cầu xuất để NAM kiểm. Đã xuất trực tiếp từ [task 42/job 42](http://localhost:8080/tasks/42/jobs/42) trên máy Vinh; bản T này là nhãn người dùng vừa lưu, không phải bản chỉ sửa offline hoặc sao chép bản K2 vòng 1.

- Đầu vào vòng 2: `snapshots/r1_L1_K2.csv`, 64 hộp.
- Đầu ra: [r2_L1_T.csv](snapshots/r2_L1_T.csv), **65 cuboid Shape / 6 frame, đều trong 50 m**, không Track/Tag hoặc nghiêng X/Y.
- Lớp: 50 Car, 5 Bus, 5 Cyclist, 3 Truck, 2 Pedestrian.
- So đầu vào: **sửa 5 hộp, thêm 1 Bus, xóa 0, giữ nguyên 59 hộp**. [Chi tiết trước/sau](L1_r2_T_changes.csv).
- Giữ đủ 64 ID nguồn cũ. Truck nguồn 16166 được CVAT Vinh cấp ID 6868, đã nối về 16166 bằng [L1_r2_id_map.csv](L1_r2_id_map.csv). Bus mới giữ ID 6869.
- SHA256 nội dung UTF-8 chuẩn LF: `bd5e38f622370b978f36adddb9553bb430c30774de043587346b1065e320e5e6`.

## Thay đổi tác giả đã lưu

| Frame / ID nguồn | Thao tác quan sát từ bản xuất |
| --- | --- |
| s01f18 / 6752 | Căn lại tâm, chiều dài và chiều cao Pedestrian; hiện h≈1,467 m. Hết cờ R_DAY, nhưng cần K1 xác minh vật thật và nền cục bộ, xem lưu ý bên dưới. |
| s02f08 / 6689 | Căn tâm, rộng và cao Car; hết cờ R_DAY của đầu vào. |
| s03f07 / 6705 | Căn tâm, rộng và cao Car. |
| s03f07 / 6706 | Căn tâm, dài/rộng/cao và yaw Cyclist; hiện dài≈1,804 m, đã hết cờ R_SIZE phát sinh ở bản nháp ngắn 1,349 m. |
| s05f39 / 6708 | Căn tâm, rộng và cao Car; bản hiện tại không còn cờ R_DAY. |
| s02f08 / 6869 | Thêm Bus ở khoảng cách ngang 45,09 m; K1 cần kiểm vật, lớp và độ khít độc lập. |

Các thao tác trên ghi từ chênh lệch snapshot; chưa tự gán thành lỗi đã xác minh hoặc kết quả cải thiện đạt mục tiêu.

## Cổng script và các ca NAM cần nhận kiểm

Đã chạy đủ sáu luật trên bản T xuất cuối: **61 cờ**, gồm **59 R_CENTER/E7**, **1 R_AXIS/E1** ở `s03f07/6702`, **1 R_DAY/E2** ở `s05f19/6721`. Không có cờ R_SIZE/R_PTS/R_OVERLAP. [File cờ](L1_r2_T_flags.csv) · [Số đo và kiểm tra cấu trúc](L1_r2_T_checks.json).

- `6702`: [NAM-review-r1.md](NAM-review-r1.md) đã giải thích cờ PCA lấy trục ngang mặt trước xe. K1 đối chiếu lại dấu hiệu đầu/đuôi trên camera trước khi giữ hoặc sửa; không xoay theo PCA đơn thuần.
- `6721`: báo cáo vòng 1 ghi nền bị điểm bụi cây làm sai. K1 kiểm nền ngay tại vật; không nâng/hạ theo percentile khi chưa xác minh.
- 59 cờ tâm: phân bố điểm một mặt có thể lệch tâm hình học. Đây là các cờ đang bàn giao để K1 kiểm, chưa được gắn đồng loạt là báo nhầm hoặc lỗi thật.
- **6752, s01f18:** hình chiếu từng chồng lên vùng cây/bụi. Cờ đáy đã hết sau thao tác người dùng, nhưng chưa đủ để chứng minh có Pedestrian thật và đáy đúng. NAM cần ưu tiên xác minh vật bằng nhiều camera và cụm điểm trước khi chốt. Ảnh đối chiếu chỉ giữ local, không đưa lên Git.
- Bus mới 6869 và Cyclist 6706 cần kiểm đủ thân/người/bánh xe trong nhiều view. Không dùng việc qua ngưỡng kích thước làm chứng nhận hình học.

Không kết luận E1 vòng 2 bằng 0 hoặc đạt mục tiêu cá nhân chỉ từ số cờ. Số lỗi còn tồn sau tác giả phải được K1/K2 xác minh và ghi audit.

## Bàn giao

**NAM làm K1 L1 → DUNG làm K2 L1** theo `schedule_r2.csv`. NAM nhận bản T cùng bảng cờ và các ca ưu tiên ở trên, kiểm độc lập, ghi `audit_log_r2.csv` theo lượt 2 rồi xuất `r2_L1_K1.csv`. DUNG nhận bản K1, kiểm lượt 3 rồi xuất `r2_L1_K2.csv`.

Task L1 vẫn ở máy Vinh. Bảng ID nguồn → local dùng để nối audit; URL localhost trong báo cáo chỉ trỏ đúng task khi mở trên máy Vinh. Việc push bản T phục vụ nhận hồ sơ, chưa chứng nhận K1/K2 hoặc đồng bộ lên máy khác đã hoàn tất. Chưa tự ghi dòng audit mang tên NAM hoặc DUNG.
