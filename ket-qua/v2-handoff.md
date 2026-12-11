# Bàn giao chuẩn bị lead và QA · v2

Đã thực hiện: tạo manifest khóa mới có hash/count từng phần; giữ v1; dùng L4 v2 76 hộp đã được MANH ký K2; chuyển mẫu QC cũ sang bộ mới, xác minh 10 mẫu L4 không đổi; rà 11 hộp L4 bổ sung; tính lại tổng QC sau xác nhận của DUNG; chuẩn bị decision-v2.md để lead/QA chốt cụ thể.

Hồ sơ v2: v2-lock.json, qc5-plan-v2.json, qc5-v2.csv, qc5-frames-v2.csv, qc5-review-v2.json, L4-v2-QC-impact-review.csv, decision-v2.md. Không thay artifact v1, không sửa chữ ký hoặc biến kết quả AI thành ký người QA.

Các gói v2 cùng snapshot qua kiểm cấu trúc, unique frame/ID, số hữu hạn/kích thước dương và hash. Còn giữ 14 hộp ngoài phạm vi trong snapshot lịch sử, không tính QC trong 50 m. ID 9000xx L4 là ID offline tạm, chưa giả rằng đã đồng bộ CVAT.

Chờ VINH xác nhận khóa và MANH xác nhận quyết định trên bộ này. PDF/báo cáo tổng hợp cũ chưa được thay để tránh xuất hiện quyết định mới chưa ký; khi hai bên xác nhận, cập nhật thống nhất các bản tổng hợp và slide theo trạng thái cuối.

Cập nhật 11/12/2026: VINH đã xác nhận trực tiếp khóa v2 tại b5e7feb và báo Coach miễn yêu cầu frame khó. Đã ghi vào manifest/plan/review/decision v2, không đổi snapshot. Còn chờ MANH xác nhận quyết định QA trên 26 ca pending và các ca quét mở.

Cập nhật tiếp cùng ngày: MANH xác nhận trực tiếp **Hold** sau khi được giải thích các điều kiện. Đã ghi người xác nhận/quyết định vào decision-v2.md, v2-lock.json và qc5-review-v2.json; giữ nguyên hash 5 snapshot và 26 pending. Phần khóa và quyết định QA đã có xác nhận, không còn chờ ký Hold. Các nhận xét chờ xác nhận phía trên là lịch sử chuẩn bị. Slide/báo cáo v1 không được coi là báo cáo nhãn v2 nếu chưa cập nhật nội dung.
