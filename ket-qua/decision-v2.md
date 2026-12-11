# QC5 · T18 · v2 · Chờ xác nhận lead và QA

Bản khóa đề xuất `T18-v2-QC5-20261211`, manifest `v2-lock.json`, commit khóa **b5e7feb6ac5a84cfcb7fe2ae824ff6fae7c81a0b**. DUNG yêu cầu triển khai phần chuẩn bị lead/QA; chưa ghi ký thay VINH hoặc MANH. Bản v1 và chữ ký K2 L4 của MANH được giữ nguyên để truy vết.

## Hồ sơ cụ thể để xác nhận

- L1/L2/L3/L5 giữ đúng hash v1. L4 dùng `r2_L4_K2_v2.csv`, 76 hộp, đã có ký nhận K2 của MANH.
- Tổng 421 hộp, 407 trong 50 m. `qc5-v2.csv`: giữ mẫu 60 đã chọn trước; không bốc lại theo kết quả. Cả 10 mẫu L4 có nội dung hộp không đổi, đã kiểm so diff và chuyển hash sang v2.
- Rà bổ sung đủ 11 hộp L4 thêm/sửa bằng camera và LiDAR; nhận xét tại `L4-v2-QC-impact-review.csv`. Giữ kết quả MANH đã ký với các giới hạn vật bị che, ít điểm và một hộp camera-only không điểm LiDAR. Không gọi việc xem ảnh là phép đo độc lập đầy đủ mọi chiều.
- Mẫu chính thức: **34 hộp được ghi đúng, 26 hộp còn pending** (đã tính 6 xác nhận của DUNG), 5 frame quét; còn ca quét chưa phân xử. Thiếu hạn ngạch frame khó Coach: **0/6**; chưa có miễn trừ trong hồ sơ. Gold chưa có.

## Quyết định đề xuất

**Hold** cho đến khi người có trách nhiệm xử lý hoặc xác nhận các điều kiện còn thiếu. Không tự đổi thành Release từ chữ ký K2 L4. Không thay nhãn/hash đã khóa nếu chưa tạo bản kế tiếp và kiểm lại phần ảnh hưởng.

## Xác nhận cần ghi trong phiên làm việc

1. **VINH:** xác nhận dùng bộ 5 snapshot trong v2-lock.json tại b5e7feb làm bản khóa QC mới; xác nhận tình trạng yêu cầu frame khó (Coach cấp danh sách hay miễn có căn cứ).
2. **MANH:** xác nhận quyết định QC5 trên đúng bộ v2, sau xem 26 dòng pending và các ca quét còn mở. Có thể ký Hold ngay nếu chưa phân xử đủ; chỉ ký Release khi điều kiện thực đạt hoặc có điều chỉnh rõ ràng của Coach.

Lead xác nhận: **chưa có**. QA xác nhận quyết định cuối: **chưa có**. Người dùng đã thông báo VINH/MANH có mặt để xác nhận trực tiếp; chưa nhận nội dung xác nhận cụ thể tại lúc lập bản này.
