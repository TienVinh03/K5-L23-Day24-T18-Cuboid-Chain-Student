# DUNG · Công việc Day 24

## Đã chuẩn bị

- Dự thảo `guideline_v0.md`: 7 Rule ID, mã E1–E8, cần nhóm chốt và thử trên 2 frame.
- `cr_form.csv` đúng schema, chưa có dòng đề xuất vì chưa có audit vòng 1.
- Đã tìm và đọc `docs/GUIDELINE.md` tại repo Day 13 trên máy: bổ sung Car/Truck; phát hiện bất nhất giữa E8 của Day 24 và quy tắc thưa điểm/che khuất của Day 13, đã ghi trong v0 để phân xử.
- Đã tạo `local/frames_L2.txt`, chạy PointPillars CPU trong môi trường Day 14 với cấu hình mặc định (chưa phải cấu hình nhóm chốt); JSON `local/pp_L2.json`, CSV `local/pre_L2.csv`: 197 hộp, đúng 6 frame. Mỗi frame lần lượt theo lịch: 34, 27, 41, 23, 29, 43 hộp. Đây là gợi ý máy, chưa kiểm bằng mắt.
- Dry-run công cụ Day 14 đóng gói thành công 6 frame (14,2 MB), chưa kết nối/tạo task. Tên công cụ sinh: `D14-DAY24-T18-L2-A`.
- `dung_rule_axis.py` là luật ứng viên cho Nam tích hợp; 3 kiểm thử tự tạo đạt. Chạy trên pre-label L2 thật sinh 2 cờ tại `local/axis_flags_L2.csv`; chưa xác minh cờ, precision/recall chưa có. Ngưỡng phụ (20 điểm, tỷ số phương sai 3, bỏ đáy 0,25 m) là heuristic thử nghiệm, chưa được duyệt/chốt theo audit.
- CVAT/SDK 2.82.0 theo lựa chọn người dùng; chi tiết ngoại lệ phiên bản trong `DUNG-L2-setup.md`.

## Làm tiếp theo thứ tự

1. Đối chiếu quy tắc Day 13 về Car/Truck và che khuất; nhóm/Coach chốt điểm mơ hồ trong v0. Ghi kết quả thử 2 frame thực.
2. Tạo/mở task L2 đúng 6 frame: `s05f01 s01f04 s03f59 s04f18 s02f18 s02f44`. Ghi task ID và kiểm camera; giữ r0 sau nạp pre-label.
3. Vòng 1: sửa L2 và xuất `r1_L2_T.csv`; kiểm K1 L1 xuất `r1_L1_K1.csv`; kiểm K2 L5 xuất `r1_L5_K2.csv`. Snapshot dưới `ket-qua/snapshots/`; tự ghi audit sau mỗi lượt.
4. Dựa lỗi thật, cùng nhóm lập ≥3 đề xuất có frame/ID và số liệu vào `cr_form.csv`. Coach duyệt ≥1; sau đó mới tạo guideline v1 với changelog liên kết mã đã duyệt. Chưa có phê duyệt thì giữ quy tắc v0 tương ứng.
5. Đóng góp luật hướng trục cho Nam: thử PCA cụm điểm, loại nền/ca thiếu điểm, so góc modulo 180°; ngưỡng cờ >30° là ứng viên cần kiểm chứng. Không nhận biết ngược đầu 180°, không tự sửa yaw. Đo bằng snapshot T/K1 và audit thật; ca tự tạo ghi riêng. Chưa triển khai luật vào cổng QC khi chưa kiểm chứng và thống nhất.
6. Chốt chỉ số, hành động và mục tiêu cá nhân từ vòng 1 trước vòng 2. Vòng 2: T L2, K1 L5, K2 L1; xuất `r2_L2_T.csv`, `r2_L5_K1.csv`, `r2_L1_K2.csv`; chạy cổng script trước chuyển máy.
7. QC: theo mẫu Mạnh giao, dự kiến kiểm 12 hộp L1 và quét frame tìm E5; soạn nội dung slide 1 bằng số pre-label/accept/edit/delete/missed thực.

## Cập nhật môi trường và task

Người dùng chọn tiếp tục CVAT 2.82 và cung cấp ZIP. Đã kiểm CRC đủ 2.405 tệp; cài SDK 2.82 riêng, tạo task 58/job 71, nạp 197 hộp và giữ `snapshots/r0_L2.csv`. Đã kiểm geometry khứ hồi và tải/đọc đủ 42 ảnh camera. Chi tiết, thứ tự frame và ngoại lệ phiên bản: `DUNG-L2-setup.md`. Các dòng “chờ chọn” phía trên là trạng thái trước cập nhật này.

## Chưa có bằng chứng hoàn thành

Đã có nhãn tác giả vòng 1 do người dùng xác nhận hoàn thành: `snapshots/r1_L2_T.csv`, 95 hộp/6 frame; box 15904 đã đổi sang Bus. Đã sửa 5 hộp về thẳng đứng theo yêu cầu, giữ tâm/kích thước/yaw, sao lưu riêng trước sửa. Task/job đã chuyển cho `manhdung28`. So với r0: 62 giữ, 12 sửa, 123 xóa, 21 thêm (ghép theo công cụ repo, không phải nhật ký thao tác).

Chưa có K1/K2, audit, precision/recall thực, đề xuất đã duyệt hoặc kết quả QC. Các tệp chuẩn bị có hỗ trợ AI dựa tài liệu repo; nhóm cần kiểm lại tiêu chí và tuân theo quyền dùng AI do Coach cho phép.
