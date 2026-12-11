# Day 24 · Hoàng Quốc Mạnh (`MANH`) · T18

Ngày cập nhật 11/12/2026.

## Bàn giao L5 vòng 1

Task `DAY24-T18-L5-MANH` ID 48, job 46 trên máy Mạnh. Đã lưu các chỉnh sửa và đối chiếu snapshot với API annotation của CVAT. Hiện task đang ở bản K1 tiếp nhận phản hồi Vinh, 100 Shape; bản T 127 Shape bên dưới là mốc tác giả được giữ nguyên. [Mở job L5](http://localhost:8080/tasks/48/jobs/46)

- Bản gốc `snapshots/r0_L5.csv` có 128 Shape.
- Bản tác giả `snapshots/r1_L5_T.csv` có 127 Shape, gồm 96 Car, 23 Cyclist, 7 Pedestrian và 1 Truck. Cả hai bản có 0 Track và 0 Tag.
- SHA256 bản T hiện tại là `4522c69940d82bc209568520fbf668c6ed9dcecc48e35ea3a3625ef1daee5b91`.
- Đã loại 5 hộp ma, căn lại xe tải, tách hộp gộp thành hai người và thêm ba người đi bộ ở xa. [Ánh xạ thay đổi](MANH-L5-changes.csv)

| Frame | Số hộp sau lượt T |
| --- | ---: |
| s01f30 | 16 |
| s03f18 | 24 |
| s04f08 | 21 |
| s05f05 | 29 |
| s05f29 | 22 |
| s05f38 | 15 |
| **Tổng** | **127** |

## Các ca vừa sửa

| Ca | Kết quả đã lưu | Căn cứ và điều cần K1 kiểm |
| --- | --- | --- |
| Truck s05f05 | ID mới 8745, tâm (-0,15; 11,20; -0,10), dài/rộng/cao 4,20 × 2,65 × 3,20 m, yaw 4,71 rad | Các điểm trên mặt trước, nóc cabin và cam09/cam08 xác nhận xe tải. Đáy -1,70 m, đỉnh 1,50 m. Chiều dài dựa trên phần thân nhìn thấy tới khoảng y=13,15 m. Đuôi ít bằng chứng, cần K1 kiểm lại chiều dài. |
| Hai người đi sát nhau s03f18 | Thay hộp gộp 8650 bằng 8743 và 8744 | Hai cụm 36 và 47 điểm khớp hai người trên cam01/cam07. Đáy cả hai là -1,97 m, khớp mặt đường lân cận. Kích thước lần lượt 0,80 × 0,65 × 1,80 m và 0,90 × 0,65 × 1,94 m. |
| Ba người đi bộ ở xa s03f18 | Thêm 8746, 8747 và 8748 | Camera cam06/cam01 cho thấy ba người riêng. Có lần lượt 26, 12 và 13 điểm thân sau khi lọc mặt đường và nền xa. Khoảng cách ngang khoảng 38,6–39,1 m. Bật occluded cho người giữa bị che. |

ID 8650 và 8701 được thay bằng hộp mới khi nạp bổ sung, sau đó xóa hộp cũ. Các hộp kế thừa khác giữ ID. Ảnh chiếu điểm, bản trước sửa và dữ liệu nguồn được giữ trong `local/evidence-manh/`.

Công cụ cost so r0 với bản T hiện tại cho 121 hộp giữ, 1 hộp sửa, 6 hộp xóa và 5 hộp thêm, chi phí 7,3. Đây là kết quả ghép hình học của công cụ ở lượt tác giả. Đếm theo ID cho 121 hộp kế thừa, 7 ID cũ được bỏ và 6 ID mới.

## Cổng script và kiểm chứng

Chạy `checks.py` trên bản T sau lưu cho 127 hộp trong 50 m, có 128 cờ gồm 92 R_CENTER, 32 R_DAY và 4 R_AXIS. Các cờ cần người kiểm đối chiếu camera và LiDAR. Các hộp người mới đều qua sáu luật. Truck 8745 còn cờ R_AXIS và R_CENTER do cụm điểm tập trung trên mặt trước, chuyển K1 kiểm hướng và tâm cùng chiều dài ước lượng.

Đã chạy bộ kiểm tra repo, đạt 18/18 ca. `git diff --check` đạt. Khi bàn giao, VINH làm K1 L5 và DUNG làm K2 L5 theo lịch.

## Kiểm vòng 1 trên L3 và L4

Đã sửa 6 ca trong hai CSV offline `r1_L3_K2.csv` và `r1_L4_K1.csv`, giữ ID nguồn và cập nhật `da_sua=co` trong [audit vòng 1](audit_log_r1.csv). Cần đồng bộ các CSV này lên task máy Nam/Khởi. [Báo cáo kiểm chéo vòng 1](MANH-review-r1.md)

| Vai của Mạnh | Đầu vào đã kiểm | Hộp ≤50 m | Cờ script | Phát hiện xác minh |
| --- | --- | ---: | ---: | --- |
| K1 L4 | r1_L4_T.csv | 80 | 83 | 3 chính gồm E1, E4, E6 |
| K2 L3 | r1_L3_K1.csv | 87 | 73 | 2 chính gồm E3, E6 và 1 nặng E4 |

R_SIZE bắt đúng E3 ở s01f22/3744, hộp Bus cắt phần nóc. R_AXIS bắt đúng E1 ở s04f22/12403, yaw lệch khoảng 49° theo camera và trục cụm điểm. R_AXIS báo nhầm ở s01f22/3713 vì PCA lấy trục ngang của mặt đuôi SUV. Hai hộp ma xác minh vẫn chứa 27 và 36 điểm. Đối chiếu đúng cả mã lỗi và ID, script bắt 2/6 ca trong lượt rà này. Đánh giá toàn vòng cần đủ các snapshot T/K1 và audit của nhóm.

## Cải thiện cá nhân và QC5

Chỉ số đề xuất là lỗi E6 do K1/K2 xác minh trên mỗi 10 hộp ở bản L5 sau tác giả. Hành động vòng 2 là kiểm camera tại các cụm sát cây, lan can và nắp ca-pô, kể cả khi hộp có nhiều điểm. Mục tiêu dự kiến giảm 50% khi số vòng 1 lớn hơn 0. Chốt số đích từ audit L5 vòng 1 trước khi mở vòng 2.

Đã có hai mẫu CSV QC, quyết định Hold, kế hoạch quét 5 frame và công cụ rút mẫu ghi seed. [Quyết định QC5](decision.md)

Phần nghiệm thu phụ thuộc 5 snapshot K2 vòng 2, guideline v1 và danh sách frame khó của Coach. Hai bản sửa L3/L4 offline đã hoàn tất. Phần còn chờ gồm đồng bộ task máy tác giả, nhận bản K2 L5 vòng 1 để làm vòng 2, nhận r2_L3_T và r2_L4_K1 để làm lượt kiểm vòng 2, rồi nhận bộ nhãn cuối nhóm để thực hiện QC5.

## Nguồn và môi trường

Dùng cấu hình Day14 của Mạnh với score_thr=0,40, min_points=5, passes=4 và range_m=50 vì cấu hình chung T18 chưa có trên máy. Đã đối chiếu kích thước/CRC32 của 6 BIN và 42 JPEG L5 với ZIP Coach. CVAT và SDK cùng phiên bản 2.82.0, cần ghi nhận chấp nhận phiên bản này với Coach do tài liệu gốc yêu cầu tối thiểu 2.83.

Datumaro import làm tròn hình học và góc đến hai chữ số thập phân. Snapshot ghi giá trị máy chủ sau nạp và lưu.

## Tiếp nhận K1 L5 từ Vinh · 11/12/2026

Đã thực hiện 35 thao tác: 28 xóa hộp ma, 5 đảo hướng, đổi/căn lại Truck 8673 và bổ sung Cyclist 8879. CVAT task 48/job 46 có 100 Shape, 0 Track/Tag; snapshot K1 khớp API sau nạp. Còn 26 ca nghi vấn giữ nguyên, có danh sách từng ca và lý do. VINH vẫn là người kiểm K1, MANH thao tác theo phản hồi, DUNG còn lượt K2. [Báo cáo và kiểm chứng](MANH-L5-sync-r1.md).

Baseline đề xuất trước vòng 2 của Mạnh là **28 E6 đã xác nhận/127 hộp T = 2,20 E6 trên 10 hộp**, mục tiêu ≤1,10/10 hộp (giảm ít nhất 50%). Đây là baseline K1 đã ghi audit; cần cập nhật nếu K2 DUNG phát hiện thêm E6 trước khi khóa vòng 1. Không tính 26 ứng viên là lỗi xác nhận.

[Danh sách đầu ra còn thiếu và người phụ trách](MANH-ban-giao.md).


## Vòng 2 · T L5 và K1 L3 · 11/12/2026

Theo lựa chọn của Mạnh, đã kiểm và xuất **CSV/gói import để đồng bộ sau**, không điều khiển cửa sổ khi người dùng làm task khác. L5 T 88→89 hộp (4 căn đáy/chiều cao và thêm van đỏ); L3 K1 92→93 hộp (3 đảo hướng, 1 căn đáy/chiều cao, thêm scooter trong 30 m). Có 87 hộp L3 trong 50 m và 6 hộp ngoài phạm vi giữ nguyên.

Đã thêm 5 dòng audit K1 L3 và sửa lại hai dòng trạng thái audit L5 vòng 1 về `da_sua=co`, không đổi 139 dòng khác. ID mới 900001/900002 tạm offline, cột ID CVAT để trống. [Báo cáo đầy đủ](MANH-r2-review.md), [gói import và bảng nối ID](imports/README.md).

Baseline chốt sau đủ K2 L5 vòng 1 là 42 E6/127 hộp T = 3,31/10 hộp, gồm 28 VINH và 14 DUNG. Giữ mục tiêu đã đặt ≤1,10/10 hộp; chưa có K1/K2 L5 vòng 2 nên chưa chốt cải thiện. Còn K2 L4 vòng 2 chờ VINH, đồng bộ hai gói lên đúng task tác giả, rồi QC5 khi có đủ bản cuối nhóm.

## K2 L4 vòng2 · 11/12/2026

Đã nhận K1 VINH commit26a23b5 và xuất69 hộp CSV/gói import theo yêu cầu rà nhanh, làm ngầm. Sửa1 E1, xóa2 E6, thêm3 audit lượt3; giữ68 hộp khác nguyên trường. Còn12 dòng chờ xác minh và chưa hoàn tất quétE5, chưa đồng bộ CVAT/khóa nhãn. [Báo cáo](MANH-L4-r2-K2.md), [tiến độ hiện tại](MANH-ban-giao.md) thay các trạng thái chờ K1 L4 ở những mốc lịch sử phía trên.
