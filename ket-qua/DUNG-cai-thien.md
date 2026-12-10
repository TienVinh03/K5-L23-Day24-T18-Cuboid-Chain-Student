# DUNG · Baseline và mục tiêu trước vòng 2

Chốt ngày 11/12/2026 theo yêu cầu DUNG triển khai kế hoạch cải thiện; chưa có snapshot vòng 2 tại thời điểm chốt. Nguồn: audit vòng 1 và các snapshot L2 T/K1/K2 trên commit 8ffb393. Mục tiêu dưới đây là kế hoạch cá nhân, không phải thay đổi guideline đã được Coach duyệt.

## Baseline L2

95 hộp/6 frame ở cả T, K1 và K2. K1 là bản pass-through theo commit bàn giao; 13 dòng lỗi được KHOI phát hiện tại K2, không suy ra K1 đã kiểm trực quan đầy đủ.

| Mã | Số ca | Nguồn PL | Nguồn T |
| --- | ---: | ---: | ---: |
| E2 sai đáy | 10 | 7 | 3 |
| E3 kích thước | 2 | 0 | 2 |
| E4 lớp | 1 | 0 | 1 |
| Tổng dòng audit | 13 | 7 | 6 |

13 dòng tương ứng 12 hộp duy nhất; hộp 15900 có cả E2 và E3. Không coi số dòng lỗi là số hộp lỗi. Nhãn nguồn PL không miễn trách nhiệm kiểm pre-label của tác giả; cũng không quy cả 13 lỗi là do tác giả tạo mới.

## Mục tiêu cá nhân đã chọn trước vòng 2

- Chỉ số chính: số **E2 còn tồn sau lượt tác giả L2**, được người kiểm xác minh trên cùng 6 frame, tính hộp duy nhất một lần cho E2. Baseline **10 ca/6 frame**; mục tiêu **≤5 ca/6 frame**, giảm ít nhất 50%. Bao gồm cả PL và T; giữ cùng định nghĩa ở hai vòng.
- Hành động: kiểm Side và Front của từng hộp trước lưu; đo đáy `z-h/2` với nền cục bộ; nếu lệch >0,30 m, sửa theo bằng chứng. Không dịch đáy theo một mốc z cố định cho toàn frame. Với nền dốc, vật bị che hoặc ước lượng nền bất thường, xem camera và ghi ca chờ phân xử.
- Checklist bổ sung: kiểm chiều cao Cyclist, chiều rộng Car và lớp xe lớn bằng camera; đây là hành động hỗ trợ, không thay mục tiêu chính sau khi đã biết kết quả.
- Vòng 2 bắt đầu từ K2 vòng 1 đã sửa nên sẽ có lợi thế từ phản hồi. Phép đo phản ánh lỗi còn tồn trong quy trình, không chứng minh riêng tác dụng script hoặc kỹ năng độc lập với người kiểm.
- Khi đo lại, dùng snapshot **r2_L2_T.csv trước K1**, audit tương ứng và cùng phạm vi. Không đo baseline từ T rồi kết quả từ K2 đã sửa. Lịch vòng 2 đổi người kiểm, cần báo hạn chế này.
- Nếu Coach thay phạm vi/ngưỡng, phải chốt lại cơ sở so sánh trước khi làm vòng 2; không so trực tiếp hai phạm vi khác nhau.
- Mức đạt khi có số vòng 2 `n`: `max(0,min(1,(n-10)/(5-10)))`, với giữ nguyên/xấu đi tính 0. Hiện chưa có n, chưa có điểm cải thiện thực tế.

## Chuẩn bị thực hành

Bản K2 trên repo là bản xuất offline của người kiểm, chưa chứng minh task 58 trên máy Dũng đã đồng bộ. Trước khi bắt đầu vòng 2: sao lưu task, đối chiếu ID/hình học và đồng bộ đúng r1_L2_K2.csv; giữ r0, T, K1, K2 vòng 1. Không xuất nhãn K2 vòng 1 thành T vòng 2 để giả lượt thực hành mới.

ĐX-T18-04 về kiểm đáy được thêm vào cr_form.csv và changelog chuẩn bị v1 ở trạng thái cho_duyet. Cần Coach duyệt; chưa áp dụng quy tắc mới. Ba đề xuất cũ và bất nhất che khuất/thưa điểm vẫn chờ duyệt/phân xử.
