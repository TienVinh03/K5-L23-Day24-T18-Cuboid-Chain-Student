# DUNG · Thiết lập L2 · 2026-12-10

- Người dùng chỉ định `D:/VinUni/LAB/D24/Data-VF.zip`. Đã đối chiếu toàn bộ 2.405 tệp tại `D:/VinUni/LAB/D13/Data-VF`: khớp kích thước và CRC32 danh mục ZIP, không thiếu/lệch. Dùng trực tiếp bản đã giải nén này; không đưa dữ liệu gốc vào Git.
- Theo chỉ định người dùng, dùng server CVAT **2.82.0**, SDK **2.82.0** trong `.venv/` riêng. Đây là ngoại lệ so với yêu cầu từ 2.83 của tài liệu Day 24. Chưa xác nhận Coach chấp nhận ngoại lệ; `check_setup.py` của repo vẫn từ chối phiên bản 2.82, không sửa bộ kiểm để báo đạt giả.
- Task: **58**, tên `D14-DAY24-T18-L2-A` do công cụ Day 14 sinh. Job: **71**. URL: <http://localhost:8080/tasks/58/jobs/71>.
- Đã nạp 197 cuboid Shape, bỏ qua 0; không có track/tag. Năm lớp task theo công cụ Day 14. Pre-label dùng cấu hình mặc định, chưa xác nhận là cấu hình nhóm chốt.
- Snapshot gốc từ API: `snapshots/r0_L2.csv`, 197 hộp, có ID CVAT. Kiểm tra khứ hồi frame/lớp/tọa độ/kích thước/yaw khớp CSV pre-label đến 5 chữ số thập phân. Chưa sửa tay và chưa có `r1_L2_T.csv`.
- Đã tải context images từ API của đủ 6 frame: 7 ảnh/frame, tổng 42 ảnh; Pillow verify tất cả ảnh thành công. Đây là kiểm khả năng tải/đọc ảnh, chưa đánh giá nội dung bằng mắt trên UI.

| Chỉ số frame trong task CVAT | Mã frame | Số hộp pre-label |
| --- | --- | ---: |
| 0 | s01f04 | 27 |
| 1 | s02f18 | 29 |
| 2 | s02f44 | 43 |
| 3 | s03f59 | 41 |
| 4 | s04f18 | 23 |
| 5 | s05f01 | 34 |

CVAT sắp tên frame khi upload; tập 6 frame khớp lịch L2. Công cụ nạp/xuất ánh xạ mã frame sang chỉ số task, không dùng vị trí trong lịch để gắn nhãn.

Tiếp theo: chốt guideline với nhóm/Coach, kiểm bằng mắt và sửa từng frame; lưu rồi xuất `r1_L2_T.csv` trước khi Nam kiểm K1, Khởi kiểm K2. Không dùng snapshot r0 để giả kết quả đã gán nhãn hoặc đã nghiệm thu.

## Bàn giao tác giả vòng 1

Người dùng đã xác nhận label xong; snapshot `snapshots/r1_L2_T.csv` có **95 hộp/6 frame**, giữ ID CVAT. Box 15904 đã được người dùng đổi Car → Bus. Theo yêu cầu, trợ lý đặt góc X/Y của 5 hộp 16086, 15904, 16079, 15923, 16051 về 0, không đổi tâm/kích thước/yaw; có backup local trước sửa và kiểm API sau sửa. Khi đổi Bus, box 15904 bị lưu lại góc nghiêng nên đã chỉnh thẳng lại trước xuất cuối.

So sánh bằng `scripts/prelabel.py cost` với r0: **62 giữ, 12 sửa, 123 xóa, 21 thêm**; chi phí quy ước 63,9 so với 95 nếu vẽ từ đầu, tiết kiệm 32,7%. Các số là kết quả ghép hình học/lớp theo công cụ, không chứng minh nhãn đúng hay thay thế audit của người kiểm. Chưa có snapshot K1/K2.

Snapshot CSV trên Git dùng cho nhóm xem và đối chiếu. Task 58/job 71 hiện thuộc và giao cho `manhdung28`; đường dẫn localhost chỉ mở được tại máy tác giả. Theo RULES, Nam kiểm K1 rồi Khởi kiểm K2 trên máy này và xuất snapshot ngay sau từng lượt.
