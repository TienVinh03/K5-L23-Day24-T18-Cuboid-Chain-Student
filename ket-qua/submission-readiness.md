# T18 · Tình trạng hồ sơ nộp

Ngày 11/12/2026. **Đủ cấu trúc hồ sơ để bàn giao bản Hold; chưa đủ căn cứ nghiệm thu Release hoặc chốt toàn bộ điểm.** Tên repo giữ nguyên theo xác nhận lead. Bộ snapshot v1 khóa tại `1e2a0757b7fc8ed403594ae1711359329e18b775`; các báo cáo và kết quả kiểm cuối ở commit tổng hợp sau mốc khóa này.

| Yêu cầu | Bằng chứng | Trạng thái |
| --- | --- | --- |
| Hai vòng snapshot và lịch | 35/35; đủ5 K2; schedule/schedule_r2 | Đủ tệp |
| Audit và guideline | 139/29 dòng;2 kết luận rút có lưu gốc;4 CR duyệt | Đã đối soát theo bằng chứng hiện có |
| Script ≥6 luật, số đo hai vòng | 10/10 T/K1 mỗi vòng; recall30/115 và8/24 | Đã đo |
| Cải thiện thành viên | Báo cáo đủ5 người;1,40/7 được chứng minh theo hồ sơ, phần còn thiếu ghi0 | Chưa chốt điểm Coach |
| QC5 | 60 hộp được rà AI,5frame;32hộp và2ca quét chờ | Hold; cần QA/phân xử |
| Frame khó Coach | Lead xác nhận chưa cấp;0/6 hộp hạn ngạch | Chờ Coach |
| Gold / exit ticket | Chưa có bảng Gold hoặc xác nhận exit ticket | Chờ Coach / thành viên |
| PDF5slide | present.pdf được cập nhật từ số hiện hành;không ảnh VF | Đã chuẩn bị |
| Đồng bộ task tác giả | Có một số CSV offline/task local riêng ở L4/L5 | Không giả xác nhận đã đồng bộ |
| Git / LMS | Commit/push hồ sơ cuối; mỗi thành viên nộp URL fork | Xem submission_check.json; LMS chưa thực hiện |

## Việc còn bắt buộc xác nhận

1. QA/lead rà các dòng `ambiguous_pending=yes`,2ca frame chờ và ký quyết định; xin Coach danh sách frame khó để bổ sung≥6 hộp. Giữ Hold khi chưa đủ.
2. Nhận bảng Gold của Coach trên đúng phiên bản v1; cập nhật gold_report.md và slide, không đưa Gold thô lên fork. Mỗi thành viên hoàn thành exit ticket do Coach chấm.
3. Kiểm/đồng bộ bản offline lên task tác giả khi quy trình lớp yêu cầu, hoặc có xác nhận ngoại lệ; không coi việc đủ CSV là đã có thao tác thật trên tất cả máy.
4. Mỗi thành viên nộp link fork `https://github.com/TienVinh03/K5-L23-Day24-T18-Cuboid-Chain-Student` lên LMS theo hạn lớp. Chưa thao tác LMS trong phiên này.

Kiểm hình thức: `.venv/Scripts/python.exe -X utf8 -m labkit --checkpoint submit`. Kiểm này không kiểm số dòng QC, việc ký, Gold, ca mơ hồ hoặc chất lượng nhãn; kết quả đạt không thay các việc trên. Có thể bàn giao hồ sơ Hold một cách minh bạch; không ghi đã hoàn tất mọi yêu cầu khi các bằng chứng này còn thiếu.
