# Báo cáo thành viên v0 · T18

Cập nhật 11/12/2026 từ **90 dòng audit vòng 1**: 65 chính, 25 nặng; 31 nguồn T, 59 nguồn PL. Có 18/20 snapshot vòng 1, thiếu L1 K2 và L5 K2. Số liệu là phạm vi nhật ký đã ghi, gồm các lượt kiểm có AI hỗ trợ và bản sửa offline; chưa thay nghiệm thu độc lập trên CVAT.

## Mã lỗi theo tác giả

Đếm nguồn T bằng `scripts/audit_report.py`; nguồn PL được báo riêng dù lỗi còn trong nhãn sau lượt tác giả. Số 0 là chưa có dòng audit nguồn T tương ứng, không có nghĩa không sai.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| VINH | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| DUNG | 0 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 6 |
| NAM | 0 | 0 | 1 | 1 | 13 | 3 | 0 | 0 | 18 |
| KHOI | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 3 |
| MANH | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

59 dòng PL: E1=12, E2=7, E4=1, E6=39.

## Lỗi còn tồn sau K1

Đếm lỗi nguồn T/PL được người K2 ghi ở lượt 3. Chưa có dữ liệu Gold để đo lỗi gây thêm do K1; không suy lỗi gây thêm từ khác biệt snapshot.

| K1 | E1 | E2 | E3 | E4 | E6 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| VINH | 0 | 0 | 0 | 0 | 0 | 0 |
| DUNG | 0 | 0 | 0 | 0 | 0 | 0 |
| NAM | 0 | 10 | 2 | 1 | 0 | 13 |
| KHOI | 0 | 0 | 1 | 1 | 1 | 3 |
| MANH | 2 | 0 | 0 | 0 | 0 | 2 |

## Hành động và mục tiêu trước vòng 2

| Thành viên | Baseline đã ghi | Hành động | Mục tiêu / điều kiện so |
| --- | --- | --- | --- |
| VINH | 2 E1 nguồn T L1 | Kiểm đầu/đuôi qua camera trước lưu | Đề xuất ≤1 ca cùng 6 frame; cần Vinh chốt |
| DUNG | 10 E2 L2, gồm 7 PL và 3 T, 95 hộp/6 frame | Kiểm Side/Front từng hộp với nền cục bộ | ≤5 ca/6 frame; đã ghi trước vòng 2 trong DUNG-cai-thien.md |
| NAM | 13 E5 nguồn T L3 | Quét camera mỗi frame, đối chiếu cụm chưa có hộp | Đề xuất ≤6 ca cùng 6 frame; cần Nam chốt |
| KHOI | 3 E3/E4/E6 còn sau K1 L3 | Kiểm kích thước/lớp/vật thật trước chuyền | Đề xuất ≤1 ca; đổi vai vòng 2 nên cần thống nhất cùng cơ sở so |
| MANH | 28 E6 xác nhận trên 127 hộp T L5 = 2,20/10 hộp | Kiểm cây, rào và liên kết đúng độ sâu bằng camera trước lưu | ≤1,10 E6/10 hộp, giảm ≥50%; cập nhật nếu K2 Dũng bổ sung lỗi trước khóa vòng 1 |

Mục tiêu của người khác vẫn là đề xuất trừ khi có xác nhận riêng. Không dùng các ứng viên chưa phân xử làm baseline lỗi xác nhận. Khi đổi K1/K2 phải tách vai, định nghĩa và mẫu số trước khi tính mức đạt.

## Đề xuất guideline

Bốn đề xuất trong `cr_form.csv` đều chờ duyệt. Audit hiện có E6=42, E1=16, E4=4, E2=10 làm căn cứ thảo luận về vật thật, hướng, lớp và đáy. Chưa ghi duyệt của Coach. Riêng L5 đã áp dụng 35 thao tác thật lên CVAT, gồm sửa hai lỗi xác nhận còn mở, có bảng nối ID; [báo cáo tiếp nhận](MANH-L5-sync-r1.md).
