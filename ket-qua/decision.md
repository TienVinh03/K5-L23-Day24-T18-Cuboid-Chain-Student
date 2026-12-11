# QC5 · T18 · Hold

**Cập nhật phiên bản hiện hành:** bộ v2 đã được VINH xác nhận khóa và MANH xác nhận **Hold** trong chat ngày 11/12/2026. Xem [quyết định v2](decision-v2.md) và [manifest v2](v2-lock.json). Nội dung bên dưới giữ lại làm hồ sơ QC của v1; các câu “chưa ký QA” ở bản v1 không mô tả trạng thái quyết định v2.

Ngày 11/12/2026. Kết quả rà AI hỗ trợ theo yêu cầu lead VINH; **chưa có ký nghiệm thu của QA lead MANH**. Quyết định đề xuất là **Hold**, không phải Release. Người ký xác nhận còn để trống.

## Phiên bản và phạm vi

Khóa đầu vào v1 tại commit `1e2a0757b7fc8ed403594ae1711359329e18b775`; [manifest hash](v1-lock.json). Đủ 5 bản K2, 414 hộp lưu trong CSV, 400 hộp có tâm ≤50 m trên 30 frame. L2 có 8 và L3 có 6 hộp ngoài 50 m được giữ trong snapshot lịch sử nhưng không lấy vào mẫu QC. Tên repo hiện tại được lead xác nhận giữ nguyên. L4/L5 là các lượt có bản offline/task local riêng, không mặc định đồng bộ task tác giả.

## Mẫu đã rà

Seed `T18-QC5`; chọn mẫu trước khi xem từng hộp. [Kế hoạch](qc5-plan.json), [60 dòng kiểm](qc5.csv), [5 dòng quét frame](qc5-frames.csv), [số đo](qc5-review.json).

| Tiêu chí | Kết quả |
| --- | --- |
| Cuboid đã rà AI | 60; L1=10, L2=13, L3=16, L4=10, L5=11 |
| Truck/Bus và dải >30–50 m | 2 hộp xe lớn; 16 hộp xa |
| Frame khó do Coach chỉ định | 0/6 hộp; lead xác nhận chưa được cấp danh sách |
| Quan sát trên hộp | 28 chưa thấy lỗi rõ; 32 còn chờ xác minh |
| Frame đã quét | 5/5 theo kế hoạch; 2 frame có ứng viên chưa chốt cự ly |
| Lỗi chính/nặng đã xác minh trong mẫu | 0 ở lượt rà này; không suy thành toàn mẫu đạt |
| Frame có E5 đã xác minh | 0/5; còn 2 ca chờ, không suy không có vật thiếu |
| Ký nghiệm thu QA / Gold | Chưa có / Coach chưa cấp |

## Căn cứ Hold và bước tiếp

Theo §8.5 đề bài, thiếu hạn ngạch frame khó và còn ca chưa phân xử dẫn đến Hold. `ambiguous_pending=yes` không được tính là hộp đúng; 0 lỗi xác nhận là giới hạn bằng chứng, không phải chứng nhận tỷ lệ lỗi 0%. Hình ảnh đã xem gồm hai camera phù hợp và Top/Side/Front từng hộp (một số hộp chỉ có một camera dùng được), cùng overview 7 camera/BEV cho mỗi frame quét; tệp ảnh chỉ ở local.

Ưu tiên QC15 L2/15913 (đáy/kích thước SUV), QC49 L4/12403 và QC51 L5/16267 (tư thế người và xe), QC56–57 L5/8665/8668 (đáy/nóc sau rào). Đây là ứng viên, chưa tính thành E2/E3/E4 đã xác nhận. L3/s04f50 và L4/s05f57 cần định vị ứng viên chưa có hộp chiếu rõ để xác minh trong 50 m. Ca ego 8741 và che khuất R-T18-01 tiếp tục chờ quy tắc/phân xử.

Sau khi Coach cấp frame khó: bổ sung ≥6 hộp từ đúng frame, giữ phần đã rà để truy vết; kiểm/ghi quyết định cho các dòng mơ hồ; QA đối chiếu rồi ký. Nếu sửa nhãn, tạo phiên bản và hash mới, rà lại các hộp bị ảnh hưởng trước quyết định. Gold chỉ cập nhật từ bảng Coach công bố trên chính bộ v1 này. Không dùng hồ sơ Hold làm bằng chứng lô đã được nghiệm thu Release.
