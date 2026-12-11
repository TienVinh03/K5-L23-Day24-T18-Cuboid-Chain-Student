# Bàn giao của Mạnh · cập nhật vòng 2 · 11/12/2026

Đã có **27/35 snapshot**: vòng 1 đủ 20/20, vòng 2 có 7/15. Mạnh đã làm T L5 và K1 L3 bằng dữ liệu local/camera/LiDAR, xuất **CSV/gói import offline theo lựa chọn của Mạnh, đồng bộ CVAT sau**. [Báo cáo vòng 2](MANH-r2-review.md), [gói import](imports/README.md).

| Output vừa làm | Kết quả |
| --- | --- |
| r2_L5_T.csv | 89 hộp; 4 căn đáy/chiều cao, thêm van đỏ còn thiếu; DUNG nhận K1 |
| r2_L3_K1.csv | 93 hộp, gồm 87 trong 50 m và 6 ngoài phạm vi giữ nguyên; 3 sửa hướng, 1 căn đáy/chiều cao, thêm scooter; KHOI nhận K2 |
| audit_log_r2.csv | 5 lỗi K1 L3 của MANH, ghi rõ sửa offline và chờ đồng bộ |
| audit_log_r1.csv | Khôi phục đúng hai dòng L5 đã sửa về `da_sua=co`; giữ nguyên 139 dòng khác, tổng vẫn 141 |

Hai vật mới dùng **ID tạm 900001/900002**, chưa phải ID CVAT. Không coi có CSV là đã lưu task hoặc đủ chuỗi kiểm trên máy tác giả. R0 và các snapshot đầu vào giữ nguyên.

## Tám snapshot còn thiếu

Tất cả nằm dưới `ket-qua/snapshots/`, người phụ trách theo `schedule_r2.csv`.

| Tệp | Người phụ trách | Phụ thuộc |
| --- | --- | --- |
| r2_L1_K1.csv | NAM | T VINH mới đã có, 65 hộp; NAM nhận K1 |
| r2_L1_K2.csv | DUNG | r2_L1_K1 |
| r2_L2_K2.csv | NAM | K1 KHOI đã có, cần kiểm/xuất K2 |
| r2_L3_K2.csv | KHOI | K1 MANH mới, đồng bộ/xác nhận task NAM trước chuyền |
| r2_L4_K1.csv | VINH | T KHOI đã có, cần kiểm/xuất K1 |
| r2_L4_K2.csv | MANH | Chờ r2_L4_K1 của VINH |
| r2_L5_K1.csv | DUNG | T MANH mới, đồng bộ/xác nhận task 48 trước chuyền |
| r2_L5_K2.csv | VINH | r2_L5_K1 |

## Mạnh còn phụ trách

- Đồng bộ hai gói khi tiện: L5 trên task 48/job 46 máy Mạnh, L3 trên task 19/job 19 máy Nam theo bàn giao Nam. Kiểm metadata/tên frame, so với công việc mới hơn, backup, nạp và đọc lại API; xuất snapshot thực tế/bảng nối ID sau khi máy chủ cấp ID. Hiện người dùng đã chọn đồng bộ sau.
- K2 L4 vòng 2 khi Vinh gửi K1 L4.
- QA lead: khi có đủ năm bản K2 vòng 2 đã khóa và frame khó Coach chỉ định, rút/kiểm ≥60 cuboid (≥10 mỗi phần việc, ≥6 từ frame khó), quét ít nhất năm frame, điền `qc5.csv`/`qc5-frames.csv`, cập nhật quyết định và nội dung slide 5. Hai CSV QC hiện chưa có dòng kiểm thật; quyết định vẫn Hold.
- Chốt cải thiện sau K1/K2 L5 vòng 2. Baseline E6 sau K2 vòng 1 là 42/127 = 3,31/10 hộp; giữ mục tiêu đã đặt ≤1,10/10. Chưa có kiểm độc lập vòng 2 nên chưa chốt số giảm hoặc điểm.

## Việc nhóm/Coach còn thiếu

- Hoàn tất tám snapshot trên, đồng bộ/xác nhận các bản offline và ghi audit đúng từng lượt. Có tệp chưa đồng nghĩa đã kiểm CVAT.
- Đơn đổi yêu cầu/frame khó Coach và phân xử ego/occluded/công năng van còn chưa đủ trong hồ sơ. **Bốn CR đã được duyệt**, không còn ghi thiếu duyệt CR.
- NAM đo script vòng 2 khi đủ đầu vào T/K1; KHOI tổng hợp kết quả/cải thiện từ audit độc lập; VINH khóa bản cuối, tổng hợp Gold Coach công bố và ghép PDF cuối. `present.pdf` hiện là bản tiến độ trước cập nhật này, cần làm mới khi có kết quả vòng 2/QC5/Gold.
- `gold_report.md` chưa có bảng số Gold. Mỗi người vẫn cần nộp URL fork lên LMS và thực hiện thủ tục exit ticket riêng theo Coach; có phiếu trong Git không phải bằng chứng đã nộp.

[MANH-r2-pending.csv](MANH-r2-pending.csv) có 17 dòng giữ lại/ứng viên/phân xử, không phải 17 lỗi đã xác nhận. Các ca thiếu bằng chứng không được tự xóa, tự gán số Gold hay tự ghi duyệt Coach để điền đủ hồ sơ.


Đã ghép commit `bb7c3c7` của VINH: giữ nguyên T L1 mới, các công cụ export và test của Vinh; cập nhật số thiếu theo danh mục thực tế sau ghép.
