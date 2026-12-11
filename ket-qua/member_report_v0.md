# Cập nhật đối soát sau vòng 2

Hai E6 8685/8711 đã rút, audit hoạt động còn 139 dòng; baseline MANH là 40/127 = 3,15 E6/10 hộp. Giữ nguyên mục tiêu ≤1,10 đã lưu trước vòng 2. Nội dung v0 bên dưới là kế hoạch/lịch sử tại thời điểm ghi, không sửa ngược các mục tiêu. Xem audit_retractions.csv và member_report_v1.md để biết số hiện hành.

# Báo cáo thành viên v0 · T18

Bảng tổng hợp dưới đây là mốc **90 dòng audit vòng 1** trước khi nhận thêm NAM/DUNG; audit hiện 141 dòng. Riêng baseline Mạnh đã chốt lại sau K2 ở bảng hành động. Mốc 90 dòng gồm: 65 chính, 25 nặng; 31 nguồn T, 59 nguồn PL. Ở mốc lịch sử này có 18/20 snapshot vòng 1; hiện đã nhận đủ 20/20. Số liệu là phạm vi nhật ký đã ghi, gồm các lượt kiểm có AI hỗ trợ và bản sửa offline; chưa thay nghiệm thu độc lập trên CVAT.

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
| VINH | 2 dòng E1 nguồn T trong L1 | Kiểm đầu/đuôi bằng camera trước lưu | E1 nguồn T ≤1 ca trên cùng 6 frame ở vòng 2 |
| DUNG | L2: 10 E2 (7 PL, 3 T), 2 E3, 1 E4; 95 hộp/6 frame | Kiểm Side/Front từng hộp với nền cục bộ | E2 còn tồn sau T ≤5 ca/6 frame, từ baseline 10; xem DUNG-cai-thien.md |
| NAM | 13 E5 nguồn T trên L3 | Quét camera từng frame và đối chiếu hộp còn thiếu | **Đã chốt trước vòng 2:** E5 nguồn T ≤6 ca trên cùng 6 frame L3 ở vòng 2 (baseline 13) |
| KHOI | K2 phát hiện 3 ca E3/E4/E6 còn lại sau K1 L3 | Kiểm kích thước, lớp và nền trên từng hộp trước chuyền | Còn tồn sau K1 ≤1 ca trên cùng L3, đối chiếu vai đổi ở vòng 2 |
| MANH | Sau đủ K2 vòng 1: 42 E6/127 hộp T L5 = 3,31/10 hộp (28 VINH + 14 DUNG) | Kiểm cây, rào và liên kết đúng độ sâu bằng camera trước lưu | Giữ mục tiêu đã đặt ≤1,10 E6/10 hộp; chờ K1/K2 L5 vòng 2 xác nhận kết quả |

Mục tiêu của người khác vẫn là đề xuất trừ khi có xác nhận riêng. Không dùng các ứng viên chưa phân xử làm baseline lỗi xác nhận. Khi đổi K1/K2 phải tách vai, định nghĩa và mẫu số trước khi tính mức đạt.

## Đề xuất guideline

Bốn đề xuất trong `cr_form.csv` đã được Coach duyệt theo xác nhận DUNG ngày 11/12; các số căn cứ sau đây giữ mốc 90 dòng lịch sử. Audit hiện có E6=42, E1=16, E4=4, E2=10 làm căn cứ thảo luận về vật thật, hướng, lớp và đáy. Xem cập nhật duyệt trong guideline_v1.md. Riêng L5 đã áp dụng 35 thao tác thật lên CVAT, gồm sửa hai lỗi xác nhận còn mở, có bảng nối ID; [báo cáo tiếp nhận](MANH-L5-sync-r1.md).
