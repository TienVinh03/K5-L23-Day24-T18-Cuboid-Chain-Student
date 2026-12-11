# Vinh · Chuẩn bị vòng 2 · 11/12/2026

Tài liệu này ghi mốc chuẩn bị môi trường và đồng bộ điểm bắt đầu 64 hộp L1 trên máy Vinh. **Cập nhật sau thiết lập:** VINH đã rà/sửa, Save và yêu cầu xuất; đã bàn giao [r2_L1_T.csv](snapshots/r2_L1_T.csv) gồm 65 hộp cho NAM K1. Xem [báo cáo bàn giao hiện tại](VINH-L1-r2-T.md). Các số 64 hộp dưới đây mô tả baseline trước khi Vinh làm lượt T.

## L1 có thể làm ngay

- CVAT/SDK 2.74.1 đang chạy; giữ phiên bản đã được lead ghi nhận Coach chấp nhận.
- [Task 42 / job 42](http://localhost:8080/tasks/42/jobs/42) có **64 cuboid Shape, 0 Track/Tag**, khớp từng hộp với `snapshots/r1_L1_K2.csv` sau nối ID. Đã kiểm dữ liệu 6 frame và đọc được 42 ảnh camera.
- Trước thiết lập có 68 hộp. Đã cập nhật 13 hộp, xóa 5 hộp và thêm 1 Truck có trong bản K1/K2 của Dũng. Không phát hiện thay đổi live nào ngoài các phiên bản nguồn đã lưu trước khi áp dụng.
- Backup task đầy đủ, đã kiểm ZIP: `local/vinh-round2-setup/task42-before-round2.zip` (14.980.375 byte). Snapshot/API trước và sau nằm cùng thư mục, được Git bỏ qua.
- 63 ID kế thừa giữ nguyên trên máy chủ. Truck nguồn `16166` tại `s05f19` được CVAT máy Vinh cấp ID `6868`; [L1_r2_id_map.csv](L1_r2_id_map.csv) giữ đủ 64 ánh xạ. Lệnh xuất dưới đây tự chuyển ID local về ID nguồn để nối các vòng.
- Bản r0/T/K1/K2 vòng 1 giữ nguyên. Không có mật khẩu trong tệp cấu hình.

Thứ tự frame trên CVAT: `s01f18`, `s02f08`, `s02f47`, `s03f07`, `s05f19`, `s05f39`.

## Cách làm trên máy Vinh

Tại terminal PowerShell ở gốc repo:

```powershell
# Mở job L1, kiểm và sửa đủ 6 frame theo guideline_v1.md, sau đó Save.
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 open

# Xuất bản tạm và chạy sáu luật, không ghi hoàn thành lượt T.
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 check

# Chỉ chạy sau khi đã hoàn thành lượt T và Save trên CVAT.
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 export
```

Lệnh check/export hỏi mật khẩu CVAT trong terminal, không lưu mật khẩu. Lệnh export tạo `ket-qua/snapshots/r2_L1_T.csv` và `ket-qua/L1_r2_T_flags.csv`; từ chối ghi đè snapshot đã có. Kiểm lại cờ và ghi lý do giữ cờ trước khi bàn giao **NAM kiểm K1 L1, DUNG kiểm K2 L1**. Lệnh không commit/push hoặc ký nghiệm thu tự động.

Có thể gọi trực tiếp công cụ xuất mới:

```powershell
.\.venv\Scripts\python.exe scripts/export_snapshot.py --host http://localhost:8080 --user tienvinh --task 42 --id-map ket-qua/L1_r2_id_map.csv --out ket-qua/snapshots/r2_L1_T.csv
```

`--id-map` chỉ đổi ID, không sửa nhãn/hình học. Hộp mới do Vinh thêm giữ ID CVAT mới. Nếu ID mới trùng ID nguồn sau nối, công cụ dừng trước khi ghi để tránh ghép nhầm hộp.

## Bộ ảnh kiểm L1 và K1 L4

Mở `local/vinh-round2-setup/START-HERE.html` trên máy Vinh: đủ tổng quan 7 camera/frame, trang từng hộp với hai camera và BEV, liên kết file cờ. Ảnh nằm trong `local/`, không được đưa lên Git công khai. Bộ ảnh là mốc chuẩn bị, không tự cập nhật theo thay đổi CVAT về sau.

- **L1:** 64 hộp trong 50 m; cổng đầu vào có 63 cờ (58 R_CENTER, 4 R_DAY, 1 R_AXIS).
- **K1 L4:** đầu vào `r2_L4_T.csv` của Khởi có 79 hộp, gồm 74 hộp trong 50 m; 61 cờ R_CENTER. Đã chuẩn bị ảnh/cờ đủ 6 frame. Dùng `powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 reviewL4` để mở hướng dẫn local và chạy lại cờ.
- Task L4 vẫn nằm trên máy Khởi. Chưa nhập/ghi đè task L4 trên CVAT máy Vinh, chưa tuyên bố xong `r2_L4_K1.csv`. Bản kiểm cần đồng bộ và xuất theo quy trình nhóm đã ghi nhận.
- **K2 L5:** chờ đầu vào `r2_L5_K1.csv` sau lượt T của Mạnh và K1 của Dũng; chưa tạo tệp K2 để điền chỗ trống.

Cờ chỉ yêu cầu kiểm thêm. R_CENTER thường chịu ảnh hưởng do chỉ thấy một mặt vật; không dịch tâm theo median. R_DAY cần xác minh mặt đường cục bộ. Đầu/đuôi cần dấu hiệu camera, PCA không phân biệt đảo 180°.

## Kiểm chứng thiết lập

- Đã đọc lại API sau đồng bộ và đối chiếu đủ 64 hộp với baseline K2 theo frame/ID nguồn, lớp, tọa độ/kích thước/yaw/occluded.
- Backup ZIP không lỗi CRC; 42 ảnh camera đọc được; các snapshot L1 vòng 1 không đổi.
- Bộ test công cụ đạt **20/20**, gồm hai ca mới kiểm xuất nối ID và ngăn va chạm ID; kiểm cú pháp PowerShell đạt.
- Việc rà nhãn vòng 2, xác nhận các ca mơ hồ, audit lượt kiểm và bàn giao vẫn do người làm thực hiện. Thiết lập này chưa thay xác nhận chất lượng hoặc hoàn thành QC5/Gold.
