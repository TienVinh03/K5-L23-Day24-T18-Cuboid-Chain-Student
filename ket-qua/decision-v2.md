# QC5 · T18 · v2 · Hold đã xác nhận

Bản khóa `T18-v2-QC5-20261211`, manifest `v2-lock.json`, commit khóa **b5e7feb6ac5a84cfcb7fe2ae824ff6fae7c81a0b**. VINH đã xác nhận khóa; MANH đã xác nhận quyết định **Hold** trực tiếp trong chat ngày 11/12/2026. Bản v1 và chữ ký K2 L4 của MANH được giữ nguyên để truy vết.

## Hồ sơ cụ thể để xác nhận

- L1/L2/L3/L5 giữ đúng hash v1. L4 dùng `r2_L4_K2_v2.csv`, 76 hộp, đã có ký nhận K2 của MANH.
- Tổng 421 hộp, 407 trong 50 m. `qc5-v2.csv`: giữ mẫu 60 đã chọn trước; không bốc lại theo kết quả. Cả 10 mẫu L4 có nội dung hộp không đổi, đã kiểm so diff và chuyển hash sang v2.
- Rà bổ sung đủ 11 hộp L4 thêm/sửa bằng camera và LiDAR; nhận xét tại `L4-v2-QC-impact-review.csv`. Giữ kết quả MANH đã ký với các giới hạn vật bị che, ít điểm và một hộp camera-only không điểm LiDAR. Không gọi việc xem ảnh là phép đo độc lập đầy đủ mọi chiều.
- Mẫu chính thức: **34 hộp được ghi đúng, 26 hộp còn pending** (đã tính 6 xác nhận của DUNG), 5 frame quét; còn ca quét chưa phân xử. Yêu cầu 6 mẫu frame khó đã được Coach miễn theo xác nhận trực tiếp của VINH ngày 11/12/2026. Gold chưa có.

## Quyết định QA

**Hold** cho đến khi người có trách nhiệm xử lý hoặc xác nhận các điều kiện còn thiếu. Không tự đổi thành Release từ chữ ký K2 L4. Không thay nhãn/hash đã khóa nếu chưa tạo bản kế tiếp và kiểm lại phần ảnh hưởng.

## Xác nhận cần ghi trong phiên làm việc

1. **VINH:** xác nhận dùng bộ 5 snapshot trong v2-lock.json tại b5e7feb làm bản khóa QC mới; xác nhận tình trạng yêu cầu frame khó (Coach cấp danh sách hay miễn có căn cứ).
2. **MANH:** xác nhận quyết định QC5 trên đúng bộ v2, sau xem 26 dòng pending và các ca quét còn mở. Có thể ký Hold ngay nếu chưa phân xử đủ; chỉ ký Release khi điều kiện thực đạt hoặc có điều chỉnh rõ ràng của Coach.

**Lead đã xác nhận:** Vũ Tiến Vinh (`VINH`), 11/12/2026, trực tiếp trong chat: “tôi là vinh tôi đồng ý. coach miễn yêu cầu frame khó.” Phạm vi đồng ý là bộ 5 snapshot v2 tại b5e7feb và miễn yêu cầu frame khó do VINH báo từ Coach. Hash nhãn không thay đổi.

**QA đã xác nhận: Hoàng Quốc Mạnh (`MANH`), 11/12/2026 — Hold.** Người tham gia tự xác định là Mạnh, sau khi được giải thích phạm vi miễn trừ và lý do giữ lô đã xác nhận “ok hold nhé”. Đây là xác nhận quyết định Hold qua chat, không phải chứng thư/chữ ký số hoặc xác nhận 26 ca đã đúng.

26 dòng pending và các ca quét còn mở tiếp tục chờ xác minh/phân xử. Yêu cầu frame khó đã miễn theo VINH báo từ Coach; không mở rộng miễn trừ sang các ca này. Gold chưa có. Khi đủ bằng chứng, QA có thể lập quyết định kế tiếp; sửa nhãn phải khóa hash mới và rà phần ảnh hưởng. Không dùng bản Hold làm chứng nhận Release.
