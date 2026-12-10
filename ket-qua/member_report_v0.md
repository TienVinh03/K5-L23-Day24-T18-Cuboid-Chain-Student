# Báo cáo thành viên v0 · T18

Ngày tổng hợp 11/12/2026. Nguồn là audit vòng 1 hiện có, gồm 40 dòng, 23 lỗi chính và 17 lỗi nặng. Có 23 dòng nguồn T, 17 dòng nguồn PL. Ba lỗi được phát hiện sau K1 ở L3. Hồ sơ còn thiếu 6 snapshot vòng 1, nên các số đếm phản ánh phạm vi đã ghi.

## Mã lỗi theo tác giả

Bảng đếm nguồn T theo scripts/audit_report.py. Các dòng PL được báo riêng.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| VINH | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| DUNG | 0 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 6 |
| NAM | 0 | 0 | 1 | 1 | 13 | 3 | 0 | 0 | 18 |
| KHOI | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| MANH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

17 dòng PL gồm E1=6, E6=11. Số 0 ở bảng biểu thị chưa có dòng audit nguồn T cho mã đó trong hồ sơ hiện tại.

## Lỗi còn tồn sau K1

| K1 | E3 | E4 | E6 | Tổng | Gây thêm được xác minh |
| --- | ---: | ---: | ---: | ---: | --- |
| VINH | 0 | 0 | 0 | 0 | Chờ Gold |
| DUNG | 0 | 0 | 0 | 0 | Chờ Gold |
| NAM | 0 | 0 | 0 | 0 | Chờ Gold |
| KHOI | 1 | 1 | 1 | 3 | Chờ Gold |
| MANH | 0 | 0 | 0 | 0 | Chờ Gold |

## Hành động và mục tiêu đề xuất

Các mục tiêu dưới đây chờ thành viên xác nhận trước vòng 2. Mẫu số phải được giữ theo cùng định nghĩa khi đo trước/sau.

| Thành viên | Bằng chứng vòng 1 | Hành động | Mục tiêu đề xuất |
| --- | --- | --- | --- |
| VINH | 2 dòng E1 nguồn T trong L1 | Kiểm đầu/đuôi bằng camera trước lưu | E1 nguồn T ≤1 ca trên cùng 6 frame ở vòng 2 |
| DUNG | L2: 10 E2 (7 PL, 3 T), 2 E3, 1 E4; 95 hộp/6 frame | Kiểm Side/Front từng hộp với nền cục bộ | E2 còn tồn sau T ≤5 ca/6 frame, từ baseline 10; xem DUNG-cai-thien.md |
| NAM | 13 E5 nguồn T trên L3 | Quét camera từng frame và đối chiếu hộp còn thiếu | **Đã chốt trước vòng 2:** E5 nguồn T ≤6 ca trên cùng 6 frame L3 ở vòng 2 (baseline 13) |
| KHOI | K2 phát hiện 3 ca E3/E4/E6 còn lại sau K1 L3 | Kiểm kích thước, lớp và nền trên từng hộp trước chuyền | Còn tồn sau K1 ≤1 ca trên cùng L3, đối chiếu vai đổi ở vòng 2 |
| MANH | 6 ca phát hiện trong hai lượt kiểm, L5 chưa có audit K1/K2 | Kiểm cây, lan can, ego và ghi đủ các cờ được giữ | Chờ baseline lỗi E6 L5 từ người kiểm, dự kiến giảm 50% khi baseline >0 |

Việc đổi K1/K2 ở vòng 2 làm thay đổi người nhận vai. Khi so cải thiện cá nhân cần tách theo vai và mẫu số, hoặc chốt cùng bộ hộp để so. Các mục tiêu khác vai ở trên cần nhóm thống nhất cơ sở so sánh trước khi sử dụng.

## Đề xuất guideline

- 14 E6 trong 40 dòng audit làm căn cứ ĐX-T18-01 về cây, hàng rào và ego.
- 9 E1 trong 40 dòng audit làm căn cứ ĐX-T18-02 về kiểm hướng đầu bằng camera.
- 2 E4 trong 40 dòng audit làm căn cứ ĐX-T18-03 về lớp xe lớn và người đi xe.

Ba đề xuất đang cho_duyet trong cr_form.csv. Chưa có người duyệt trong hồ sơ.

Cập nhật riêng DUNG ngày 11/12: thêm 13 dòng audit L2, tổng audit hiện 53 dòng. Các tổng khác ở đầu báo cáo là bản tổng hợp 40 dòng trước cập nhật này. Chi tiết: `DUNG-cai-thien.md`.
