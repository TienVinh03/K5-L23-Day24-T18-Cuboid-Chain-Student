# Mạnh · T L5 và K1 L3 vòng 2 · 11/12/2026

Đã nhận đầu vào GitHub commit `3c9b2d4`, áp dụng guideline v1 có bốn đề xuất đã được Coach duyệt theo xác nhận Dũng. Có AI hỗ trợ, kiểm bằng snapshot, LiDAR và calibration/camera VF local. **Mạnh đã chọn xuất CSV/gói import để đồng bộ sau**; chưa lưu hai lượt này lên CVAT và không điều khiển cửa sổ khi Mạnh làm task khác.

| Lượt | Đầu vào | Đầu ra offline | Số hộp | Người nhận tiếp |
| --- | --- | --- | --- | --- |
| T L5 · MANH | `r1_L5_K2.csv` của DUNG | [r2_L5_T.csv](snapshots/r2_L5_T.csv) | 88 → **89**, đều ≤50 m | DUNG kiểm K1 L5 vòng 2 |
| K1 L3 · MANH | `r2_L3_T.csv` của NAM | [r2_L3_K1.csv](snapshots/r2_L3_K1.csv) | 92 → **93**, gồm 87 ≤50 m và 6 ngoài phạm vi giữ nguyên | KHOI kiểm K2 L3 vòng 2 |

Đã xem 7 camera × 12 frame ở mức toàn cảnh, 174 hộp nguồn trong phạm vi bằng ảnh chiếu cuboid/điểm từ các hướng có thể thấy. Mở thêm ảnh chiếu điểm cho cờ đáy, vật bị che và ca sai hướng; các ca chưa đủ bằng chứng chuyển pending. Sáu hộp L3 >50 m chỉ kiểm cấu trúc/giữ nguyên, không tính là đã kiểm nhãn trong phạm vi. Đây là rà offline, không phải nghiệm thu QC5 hoặc đối chiếu Gold.

## T L5 · năm thao tác

| Frame / ID nguồn | Sửa trong CSV | Bằng chứng và giới hạn |
| --- | --- | --- |
| s03f18 / 8637 | Giữ XY/yaw; `z=-0.50`, `h=2.20 m`; đáy −1,11 → −1,60 m | Cam09/cam05 và điểm đúng mặt trước minivan thấy bánh dưới hộp cũ, điểm nóc tới z≈0,56 m; vừa nới chiều cao vừa căn đáy, không hạ cả hộp làm cắt nóc. Nền cục bộ khoảng −1,65 m. |
| s03f18 / 8638 | `z=-0.58`, `h=1.95 m`; đáy −1,255 → −1,555 m | Cam07/cam08 thấy bánh xe đạp dưới đáy cũ; giữ nóc khoảng 0,395 m, so nền khoảng −1,59 m. |
| s03f18 / 8645 | `z=-0.27`, `h=2.06 m`; đáy −0,77 → −1,30 m | Minivan xa cùng hướng 8637, điểm thân xuống −1,14 m và nóc lên 0,73 m; cam09 hỗ trợ liên kết. Giữ XY/yaw, chuyển K1 kiểm thêm phần bị che. |
| s03f18 / 8653 | `z=-0.62`, `h=1.90 m`; đáy −1,275 → −1,57 m | Cam07/cam08 và điểm bánh scooter hồng tới −1,46 m; giữ nóc khoảng 0,33 m. |
| s05f05 / **900001 tạm** | Thêm Car minivan đỏ/trắng | Cam01/cam03 cùng thấy xe chưa có hộp riêng, mặt sau ở y≈−31,2 m. Tâm `(-3.25,-33.20,-0.95)`, `4.40×1.95×1.95 m`, yaw 4,71 rad, cách 33,36 m; 164 điểm trong hộp. Đáy −1,925 m so nền khoảng −1,96 m. Phần đầu ít điểm; K1 kiểm chiều dài 4,40 m và công năng chở khách/hàng để chốt lớp Car/Truck, không suy từ màu sơn. |

Không tự xóa 8686/8696/8702 chỉ vì hình chiếu trùng Buick gần. Đã tách đúng độ sâu: 8686 có 94 điểm thành một mặt gần bụi đỏ, một hướng camera bị xe gần che; chưa đủ xác nhận toàn bộ cụm là nền. 8696 có điểm trên cao, 8702 thưa điểm phía sau xe; giữ và chuyển K1 xác minh vật/nền thay vì ghi E6 đã chốt. 8730 còn thấy roof/thân xe sau bụi đỏ trên cam06, không gọi hộp ma từ ảnh bị che. Hộp ego 8741 giữ theo đầu vào, chờ quy tắc phạm vi; phê duyệt ĐX-01 không tự loại mọi ego.

Các thay đổi tự kiểm lượt T ghi trong [MANH-r2-changes.csv](MANH-r2-changes.csv), không tạo audit giả `luot=1` hoặc gán DUNG đã kiểm. Việc K1/K2 xác nhận lỗi còn tồn vòng 2 vẫn chưa có.

## K1 L3 · năm lỗi đã sửa offline

| Frame / ID nguồn | Mã / mức | Sửa | Bằng chứng |
| --- | --- | --- | --- |
| s01f22 / 3751 | E1 nặng | Yaw 0 → π | Cam01/cam03 thấy người áo xanh trên scooter, mặt yếm/tay lái/bánh trước bên trái ảnh; hướng cũ chỉ vào phần sau. Giữ tâm và kích thước. |
| s01f22 / 3752 | E1 nặng | Yaw 0 → π | Scooter người áo đen bên cạnh cũng hướng đầu sang trái; giữ hình học và đảo đầu. Hai hộp vẽ tay từ vòng 1 được kế thừa, không kết luận NAM gây thêm lỗi. |
| s04f07 / 3734 | E1 nặng | Yaw +π, chuẩn hóa [0,2π) | Cam09/cam05 và điểm đúng độ sâu xác nhận kính lái/đèn trước minivan phía sau ego; hướng cũ chỉ ngược đầu. |
| s04f50 / 3699 | E2 chính | `z=-0.795`, `h=1.88 m`; đáy −1,305 → −1,735 m | Cam01/cam03 và điểm thấp đúng SUV trắng cho thấy bánh/thân dưới bị cắt; giữ nóc 0,145 m, so nền khoảng −1,73 m. Đây là ca không giữ cờ R_DAY theo lý do chung của bản T. |
| s04f50 / **900002 tạm** | E5 nặng | Thêm Cyclist người và scooter trắng | Cam06 thấy người đội mũ đỏ trên xe, tay ở tay lái, một chân chống đất; điểm x≈13,6–14,1 m tách khỏi rào trước và tường phẳng x≈15,5 m sau. Cam05 bị lan can che, đối chiếu thêm để xác nhận độ sâu/che khuất. Tâm `(13.75,-3.00,-1.05)`, `1.95×0.75×1.75 m`, yaw 1,57 rad, occluded=1, cách 14,07 m; 147 điểm. |

Đã thêm đúng **5 dòng** vào [audit_log_r2.csv](audit_log_r2.csv): 4 nặng, 1 chính; người kiểm MANH, lượt 2, tác giả NAM, trạng thái đã sửa trong CSV và chờ đồng bộ máy NAM. E5 để trống ID ở thời điểm phát hiện, ID thêm tạm nằm trong ghi chú. Không gán ID CVAT chưa được máy chủ cấp.

## Cổng script và pending

| Lượt | Cờ trước → sau | R_DAY sau | R_SIZE | R_PTS | R_OVERLAP | R_AXIS sau | R_CENTER sau |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L5 K2 vòng 1 → T vòng 2 | 90 → **87** | 11 | 0 | 0 | 0 | 3 | 73 |
| L3 T → K1 vòng 2 | 68 → **67** | 5 | 0 | 0 | 0 | 1 | 61 |

Giảm cờ không chứng minh đã hết lỗi. [r2_L5_T_flags.csv](r2_L5_T_flags.csv) và [r2_L3_K1_flags.csv](r2_L3_K1_flags.csv) ghi trạng thái/lý do giữ từng cờ. R_AXIS ở SUV 3713 lấy trục ngang mặt đuôi có lốp dự phòng nên giữ hướng camera. R_CENTER thường phản ánh một mặt nhìn thấy, không tự dịch tâm về median. Các ca nền/độ sâu chưa rõ chuyển kiểm tiếp; không gọi toàn bộ là cờ nhầm đã xác minh.

Riêng lượt K1 L3: có 4 lỗi có ID đối chiếu trước sửa, script khớp đúng mã 1 E2; 3 E1 ngược đầu không bị PCA phát hiện. Recall trên mẫu lỗi hộp của lượt này 1/4; precision tối thiểu theo audit 1/68. E5 không có hộp được báo riêng. Đây không phải số toàn nhóm vòng 2.

[MANH-r2-pending.csv](MANH-r2-pending.csv) phân biệt ứng viên với lỗi xác nhận. Scooter xa phía trước ở s02f28 có cụm ứng viên khoảng 58–59 m, không thêm E5 trong 50 m khi chưa có cụm người/xe riêng ở đúng phạm vi. Các xe/điểm bị che vẫn cần K2 kiểm, đặc biệt 3676/3762/3740. Chưa giải quyết thay Coach về ego, occluded hoặc chức năng van 16270/8719.

## Hai dòng audit vòng 1

Đã đối chiếu commit Mạnh `fce7005` và bàn giao K2 Dũng: sửa lại đúng hai dòng `VINH/L5` bị quay về cũ sau ghép nhánh — E5 s03f18 (scooter 8879) và E4 s04f08/8673 (Truck). Khôi phục `da_sua=co` và ghi chú đồng bộ đã có bằng chứng. Giữ nguyên 139 dòng còn lại, không thêm lỗi trùng; audit vòng 1 vẫn 141 dòng.

## Nhận gói và bước còn lại

[Thư mục imports](imports/README.md) có hai ZIP annotation-only, manifest SHA256 và bảng ID nguồn. Cột ID CVAT để trống; 900001/900002 là ID tạm offline. Sau đồng bộ, đọc lại nhãn máy chủ, xuất snapshot thực tế và bảng nối ID rồi mới xác nhận bàn giao trên CVAT. DUNG nhận K1 L5, KHOI nhận K2 L3. Mạnh còn K2 L4 vòng 2 khi VINH gửi K1 L4.

Baseline E6 của Mạnh sau đủ K2 vòng 1: **42 ID E6 xác nhận / 127 hộp T = 3,31 E6/10 hộp** (28 từ VINH, 14 từ DUNG). Giữ mục tiêu đã đặt trước lượt này **≤1,10/10 hộp**, không nới mục tiêu sau tự kiểm. Chưa có K1/K2 L5 vòng 2 nên chưa chốt số E6 còn tồn, mức cải thiện hoặc điểm. Hai CSV này không thay bộ nhãn cuối đã khóa, QC5 hay Gold.


## Kiểm tra đã chạy trước push

- 20/20 unit tests đạt sau ghép cập nhật Vinh với `PYTHONUTF8=1` cho cả tiến trình con.
- Kiểm dữ liệu đạt: chỉ đúng bốn hộp cập nhật và một hộp thêm ở mỗi lượt; không xóa hộp nguồn. Hai dòng audit vòng 1 được khôi phục, 139 dòng khác không đổi. Sáu hộp L3 ngoài 50 m giữ nguyên toàn bộ giá trị.
- Hai ZIP chỉ có `annotations/default.json`; từng vị trí/kích thước/yaw/lớp/occluded/ID nguồn khớp CSV. Manifest SHA256 và bảng nối nguồn đầy đủ, ID CVAT vẫn để trống.
- Đầu vào L3 lấy đúng bytes `r2_L3_T.csv` ở commit 3c9b2d4, SHA256 `a468225c64d56ec4874a3f44c4b0fa84908f1bf5783484bd06288ca53c1f25df`. Khác SHA ghi trong báo cáo Nam cũ; đã đối chiếu dữ liệu T chỉ đổi z của 3710 và z/h của 3746 so K2 vòng 1, không sửa nguồn để ép khớp SHA.
- `labkit round-1` đạt cấu trúc. `labkit submit` chưa đạt vì còn đúng tám snapshot vòng 2; các mẫu QC5/Gold vẫn chưa phải kết quả cuối.
- [MANH-r2-verification.json](MANH-r2-verification.json) chứa số đo trước/sau, phạm vi đánh giá script riêng K1 L3 và trạng thái kiểm chứng. Công cụ không chứng nhận tất cả nhãn đúng hoặc đã lưu CVAT.


Khi push, đã ghép cập nhật T L1 của Vinh ở commit `bb7c3c7` thay vì ghi đè remote. Đầu vào hai lượt của Mạnh không đổi. Hồ sơ sau ghép có 27/35 snapshot, còn tám snapshot vòng 2.
