# Phiên Day 24 · T18

- Mã nhóm: T18 theo tên repo; chờ đối chiếu mã Coach cấp.
- Lớp/Level: chờ xác nhận.
- Lead: VINH — Vũ Tiến Vinh.
- SEED: `T18`, do lead cung cấp; lưu nguyên dạng chuỗi.
- Thứ tự thành viên khi sinh lịch: `VINH DUNG NAM KHOI MANH`.
- Phân vai và lịch dự kiến: xem `TEAM.md` cùng thư mục.

## Dữ liệu đầu vào

- Nguồn: `Data-VF.zip` trong Downloads trên máy lead, do lead chỉ định.
- Kích thước ZIP: 602.346.287 byte.
- Danh mục ZIP: 2.405 tệp, gồm 300 BIN LiDAR, 2.100 ảnh JPG và 5 `calib.json`, thuộc 5 sequence.
- ZIP có mật khẩu. Đã tìm được bản Data-VF đã giải nén trong thư mục dữ liệu Day 13 trên cùng máy, không dùng nhãn hoặc Gold của bài cũ.
- Đã đối chiếu đủ 2.405 tệp nguồn và bản sao tại `data/Data-VF/` với kích thước và CRC32 trong danh mục ZIP: không thiếu, không lệch.
- Dữ liệu dùng tại `data/Data-VF/`, được Git bỏ qua; không đưa dữ liệu gốc lên fork. Giữ đủ 300 BIN để các script tra chỉ số frame trong từng sequence không bị thay đổi.
- ZIP không chứa danh sách phân công 30 frame hoặc tài liệu chọn frame theo SEED.

## Phạm vi và lịch

Lead đã yêu cầu chọn 30 frame bất kỳ từ 300 frame. Đây là danh sách nhóm tự chọn theo chỉ đạo của lead, không phải danh sách do Coach phân công.

- Cách chọn: lập danh sách 300 ID theo sequence tăng dần, trong mỗi sequence đánh số từ 00 theo tên BIN đã sắp xếp; lấy `random.Random('T18').sample(pool, 30)` bằng Python 3.11. Giữ thứ tự kết quả và chia liên tiếp mỗi 6 ID thành L1–L5.
- Danh sách đầu vào: `local/frames.txt`; các danh sách riêng: `local/frames_L1.txt` đến `local/frames_L5.txt`.
- Bản ánh xạ local: `local/frame_selection.json`, gồm timestamp, đường dẫn BIN, SHA256 BIN và số ảnh camera của từng frame.
- SHA256 danh sách frame (UTF-8, mỗi ID một dòng, LF và có LF cuối): `d694969cc63ddb122858a7a171021dc112ca0b27f6cdc00bc28b3d796aa8b823`.
- Đã sinh `schedule.csv` và `schedule_r2.csv` bằng `scripts/session.py` với thứ tự thành viên nêu trên.
- Frame khó Coach chỉ định: chờ cấp.

| Phần việc | Frame được giao | T | K1 vòng 1 | K2 vòng 1 | Máy tác giả / task ID |
| --- | --- | --- | --- | --- | --- |
| L1 | s02f08 s03f07 s05f39 s05f19 s02f47 s01f18 | VINH | DUNG | NAM | Chưa xác nhận |
| L2 | s05f01 s01f04 s03f59 s04f18 s02f18 s02f44 | DUNG | NAM | KHOI | Chưa xác nhận |
| L3 | s02f05 s01f25 s02f28 s04f50 s01f22 s04f07 | NAM | KHOI | MANH | Chưa xác nhận |
| L4 | s05f57 s05f46 s02f02 s02f34 s02f43 s04f22 | KHOI | MANH | VINH | Chưa xác nhận |
| L5 | s04f08 s05f38 s05f29 s05f05 s03f18 s01f30 | MANH | VINH | DUNG | Chưa xác nhận |

Vòng 2 giữ tác giả và frame, đổi K1/K2 theo lịch trong `TEAM.md`. Thay đổi guideline chỉ áp dụng sau khi được duyệt.

## Kiểm tra đầu vào đã thực hiện

- 30 frame không trùng và tái lập đúng bằng SEED `T18`.
- Đọc được cả 30 BIN dưới dạng float32 XYZI, không có giá trị NaN/Inf; mỗi frame có từ 57.615 đến 69.416 điểm.
- Mỗi frame có đủ 7 ảnh camera cùng timestamp, tổng 210 ảnh; đã kiểm dấu đầu/cuối JPEG, chưa kiểm nội dung bằng mắt.
- Đọc JSON calibration của đủ 5 sequence.
- Lịch hai vòng đúng schema của `labkit`, mỗi phần có 6 frame; tác giả/frame giữ nguyên và K1/K2 đổi chỗ. Các danh sách riêng từng L khớp lịch chung.
- `git check-ignore` xác nhận dữ liệu gốc và danh sách local được bỏ qua.
- `python -X utf8 check_setup.py --data-vf data/Data-VF` chưa đạt kiểm môi trường: Python hiện thiếu module `cvat_sdk` khi mở `export_snapshot.py`. Chưa xác minh phiên bản/đăng nhập CVAT, chưa tạo task và chưa chạy PointPillars.

## Khóa phiên bản trước QC5

- Bộ snapshot v1: chưa có; khi làm xong dùng `snapshots/r2_L<n>_K2.csv` của đủ 5 phần việc.
- Lịch vòng 2: đã có `schedule_r2.csv`; guideline v1 chưa có.
- Commit khóa bản v1: chưa có.
- Quyết định QC5, số Gold và trạng thái nộp LMS: chưa thực hiện.
