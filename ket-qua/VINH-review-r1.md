# Vinh · K1 L5 và K2 L4 · 11/12/2026

> Cập nhật tiếp nhận của MANH ngày 11/12/2026: L5 đã đồng bộ CVAT, 99 → 100 hộp sau sửa cả hai lỗi xác nhận còn mở. Xem [báo cáo đồng bộ](MANH-L5-sync-r1.md) và [trạng thái từng ca](MANH-L5-feedback-r1.csv). Phần dưới giữ nguyên hồ sơ phát hiện offline của VINH; L4 chưa đồng bộ ở máy này.

Đã kiểm offline theo yêu cầu của lead VINH bằng snapshot đã push, LiDAR gốc, calibration và camera Data-VF. Có **35 thay đổi trong hai CSV riêng**, **2 lỗi xác nhận chưa sửa** và **44 ca nghi vấn cần kiểm tiếp**. Kết quả có AI hỗ trợ, chưa phải xác nhận nghiệm thu của Vinh; chưa đồng bộ nhãn vào CVAT. Bộ hồ sơ này được bàn giao qua Git để nhóm thấy tiến trình; trạng thái công việc chung ở [TEAM.md](TEAM.md).

## Phạm vi và đầu vào

| Lượt của VINH | Tác giả | Đầu vào | Đầu ra offline | Số hộp trước → sau |
| --- | --- | --- | --- | --- |
| K1 L5, lượt 2 | MANH | `snapshots/r1_L5_T.csv` | [r1_L5_K1.csv](snapshots/r1_L5_K1.csv) | 127 → 99, đều trong 50 m |
| K2 L4, lượt 3 | KHOI, qua K1 MANH | `snapshots/r1_L4_K1.csv` | [r1_L4_K2.csv](snapshots/r1_L4_K2.csv) | 84 → 84, trong đó 79 trong 50 m |

Đối chiếu đủ 6 frame/phần việc, tổng cộng 12 frame và 84 ảnh camera ở mức tổng quan. Rà từng hộp trong phạm vi bằng hai camera có hình chiếu lớn nhất và BEV: 127 hộp L5 + 79 hộp L4 = 206 hộp. Các ca khó được mở thêm camera và biểu đồ Top/Side/Front cục bộ. Năm hộp L4 ngoài 50 m được giữ nguyên và kiểm cấu trúc, không tính là đã kiểm ngữ nghĩa trong phạm vi bài.

Phép kiểm dùng x trái, y sau, z lên; yaw từ +x ngược chiều kim đồng hồ, đơn vị radian; khoảng cách ngang `hypot(x,y)`. Ngưỡng/lớp theo `guideline_v0.md` hiện có. Guideline còn là dự thảo, đặc biệt quy tắc `occluded` và đề xuất loại xe ego chưa được chốt. Không dùng PCA để quyết định đầu/đuôi và không tự dịch tâm/đáy theo percentile điểm.

Ảnh bằng chứng nằm trong thư mục bị Git bỏ qua `local/qc-vinh-r1/`: tổng quan và trang từng hộp trong `L5/`, `L4/`; đối chiếu bảy hướng sửa trong `yaw-before-after.jpg`. Không đưa ảnh VF hoặc point cloud lên Git công khai. Hình chiếu camera là bằng chứng hỗ trợ; các vật bị che vẫn cần kiểm đúng độ sâu.

## K1 L5 · Mạnh

Xóa 28 hộp E6 chính, đảo hướng 5 hộp E1 nặng; giữ nguyên 94 hộp, thêm 0. R0 và bản T được giữ nguyên. E6 dưới đây được chốt bằng hình ảnh vật tương ứng và cụm điểm, không dùng điều kiện ít điểm để tự xóa.

| Frame | ID bị xóa | Bằng chứng chính |
| --- | --- | --- |
| s01f30 | 8622, 8623, 8624, 8625, 8627, 8628, 8629, 8630, 8631 | Cây, giá chống cây, bụi cây; 8630 nằm trên xe hai bánh đỗ không người, không phải Car. |
| s04f08 | 8669, 8670, 8671, 8672 | Cây/bụi và hàng rào, không có người/xe tương ứng tại vị trí hộp. |
| s05f05 | 8685, 8691, 8693, 8694, 8697, 8703 | Bụi đỏ, thân cây sơn trắng và nền; phân biệt với xe thật ở làn phía sau. |
| s05f29 | 8711, 8715 | Hộp bám mặt dải cây sát đường/ego. |
| s05f38 | 8732, 8734, 8735, 8738, 8739, 8740, 8742 | Cây sơn trắng, bụi xanh/đỏ; không có Car hoặc người đi xe tương ứng. |

| Frame / ID | Sửa hướng | Dấu hiệu đầu/đuôi |
| --- | --- | --- |
| s03f18 / 8637 | +180° | cam09/cam05 thấy mặt trước minivan phía sau ego. |
| s03f18 / 8645 | +180° | cam09/cam05 thấy đầu minivan xa phía sau ego. |
| s04f08 / 8658 | +180° | cam03/cam01 thấy mặt trước xe ở làn đối diện phía trước ego. |
| s04f08 / 8662 | +180° | cam03/cam01 thấy kính sau/đèn hậu taxi xanh phía trước ego. |
| s04f08 / 8674 | +180° | cam03/cam01/cam06 và điểm chiếu xác định mặt trước xe ở làn đối diện; tâm khác xe 8664. Độ khít hộp vẫn cần rà khi nhận. |

Hai lỗi xác nhận vẫn còn trong đầu ra, đã ghi audit `da_sua=khong`:

1. **s03f18 — E5 nặng:** scooter giữa có người áo/mũ vàng và chắn gió xanh chưa có hộp. cam07/cam08 thấy ba scooter có người và một xe đạp, trong khi chỉ có ba hộp Cyclist. Cụm khu vực x≈−10,7 m, y≈−2 m nằm trong 30 m. Cần fit đủ người và xe, xác định hướng đầu riêng; chưa thêm tọa độ ước lượng vào snapshot.
2. **s04f08 / 8673 — E4 chính:** Car đang ôm phần đuôi thấp của xe tải xanh, xác nhận bằng cam09/cam05 và điểm trong hộp. Cần đổi Truck và căn lại toàn thân; chưa sửa riêng lớp để che việc hình học còn thiếu.

Các xe buýt/van nghi bị bỏ sót ở s04f08, s05f38 còn cần xác minh range và cụm điểm, nên được ghi là ứng viên E5, chưa cộng vào lỗi xác nhận. Các hộp sau xe gần, xe ego và ca thiếu bằng chứng giữ nguyên để người nhận kiểm tiếp.

## K2 L4 · Khởi

Đảo hướng 2 hộp E1 nặng; giữ nguyên 82 hộp, không thêm/xóa. Giữ các chỉnh sửa K1 của Mạnh: Bus 12389, xóa hộp cây 12299 và hướng Cyclist 12403.

| Frame / ID | Sửa hướng | Bằng chứng |
| --- | --- | --- |
| s02f43 / 12265 | 87,3° → 267,3° | cam03/cam01 thấy đuôi xe đen phía trước ego. Điểm trong hộp chiếu lên xe, mũi hướng cũ chỉ về đuôi. |
| s04f22 / 12398 | 89,4° → 269,4° | cam09/cam05 thấy đầu SUV trắng phía sau taxi xanh; điểm trong hộp chiếu lên mặt trước xe. |

Ca cần ưu tiên khi nhận: s05f46 / 12333 và 12407 (hai xe tải xanh, Car/Truck và khả năng hộp ghép cụm); 12405/12406 (Cyclist hay người đứng/cây); 12404 (công năng van xanh). Chưa sửa các trường hợp này vì liên kết vật, che khuất hoặc công năng chưa chắc.

Người ở mép cam07 của s02f43 có thể trùng 12392 trong cam08; không kết luận có người thứ ba chỉ từ hai hình chiếu. Đây là ứng viên cần đối chiếu, không phải E5 đã xác nhận.

## Audit, test và giới hạn

[VINH-changes-r1.csv](VINH-changes-r1.csv) ghi từng thao tác, ID, giá trị trước/sau và camera. [VINH-pending-r1.csv](VINH-pending-r1.csv) phân biệt 2 lỗi xác nhận chưa sửa với 44 ca nghi vấn; số ca nghi vấn không phải số lỗi đã chốt.

Đợt kiểm Vinh giữ nguyên 40 dòng audit cũ và thêm 37 dòng: 35 đã sửa trong CSV offline, 2 chưa sửa. Khi tích hợp commit L2 `8ffb393`, giữ thêm đầy đủ 13 dòng audit của Khởi, tổng cộng **90 dòng**. Mỗi dòng Vinh nêu AI hỗ trợ, đúng tác giả/người kiểm/lượt, Rule ID, bằng chứng và trạng thái chờ đồng bộ. `da_sua=co` ở các dòng này chỉ áp dụng cho thay đổi đã có trong CSV. Đã tạo lại `audit_report_r1.json` từ nhật ký 90 dòng; số tổng hợp bao gồm các phát hiện offline chưa được người kiểm xác nhận trên CVAT.

| Kiểm tra thực chạy | Kết quả |
| --- | --- |
| `python -X utf8 local/qc-vinh-r1/verify.py` | Exit 0: hai nguồn khớp HEAD; SHA256 không đổi; schema, frame, ID, số hữu hạn và kích thước dương hợp lệ. |
| Đối chiếu thao tác với audit | Đúng 28 xóa + 7 đảo yaw 180°; không thay tọa độ/kích thước/lớp/thuộc tính hoặc dòng khác; mỗi thao tác có đúng một dòng audit. |
| `python -X utf8 -m unittest discover -s tests -v` | **18/18 đạt**, exit 0. Kiểm công cụ, không chứng nhận mọi nhãn đều đúng. |
| Chạy đủ sáu luật `ket-qua/checks.py` trước/sau | L5: 128 → 107 cờ duy nhất. L4: 80 → 80 cờ. Chi tiết ở [VINH-test-r1.json](VINH-test-r1.json), [VINH-flags-r1.csv](VINH-flags-r1.csv). |
| `python -X utf8 -m labkit --checkpoint round-1` | Sau tích hợp L2, exit 1: còn thiếu `r1_L1_K2.csv` và `r1_L5_K2.csv`. |

Luật trục PCA không phát hiện đảo đầu 180°, vì vậy bảy hướng sai trên được phát hiện bằng camera dù số cờ E1 không giảm. Các cờ E2/E7 còn lại là yêu cầu mở kiểm: nền percentile và mặt điểm nhìn thấy có thể lệch so với nền/tâm vật thật. Không xem mọi cờ là lỗi thật, không xem hết cờ là đạt. Báo cáo này đo trước/sau của L5 và L4; chưa tính lại precision/recall toàn nhóm sau khi nhận L2 K1/K2, và chưa rà camera/LiDAR cho các thay đổi L2 mới. Bản K1 L2 hiện giống bản T về nội dung; cần NAM xác nhận đã kiểm, không suy từ sự có mặt của tệp.

## Bàn giao tiếp

Vinh cần xác nhận các sửa đổi và các ca còn mở với camera/LiDAR trước khi ký lượt kiểm. Mạnh nhận hồ sơ, lọc L5 trong changes/pending, áp dụng phản hồi K1 và xử lý các lỗi còn mở trên CVAT của Mạnh; sau khi lưu, xuất lại snapshot K1 và push để Vinh đối chiếu. Ghi rõ VINH là người kiểm, MANH là người thao tác sửa theo phản hồi khi việc này thực sự được thực hiện. Dũng nhận bản đã xác nhận để làm K2 L5. Khởi nhận L4 K2 và danh sách ca cần xác minh. Bản CSV offline giữ ID nguồn; khi đồng bộ phải đối chiếu frame/ID với task tác giả và giữ chỉnh sửa mới hơn nếu có.

Các địa chỉ localhost trên máy tác giả không phải task trên máy lead. Không tạo lại task 43 đã gỡ. Sau nhận L2 từ commit `8ffb393`, hiện có **18/20 snapshot vòng 1** trên đĩa, trong đó các bản offline vẫn cần hoàn tất bàn giao/xác nhận. Chưa dùng trạng thái này để kết luận Release hoặc nghiệm thu QC5.
