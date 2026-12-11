# DUNG · Chốt bàn giao phần gán nhãn và kiểm

DUNG yêu cầu chốt sau khi hoàn thành các lượt và các chỉnh sửa nêu trong phiên kiểm. Đã có đủ sáu snapshot thuộc trách nhiệm:

| Vòng | Vai / phần việc | Snapshot |
| --- | --- | --- |
| 1 | T L2 | r1_L2_T.csv |
| 1 | K1 L1 | r1_L1_K1.csv |
| 1 | K2 L5 | r1_L5_K2.csv |
| 2 | T L2 | r2_L2_T.csv |
| 2 | K1 L5 | r2_L5_K1.csv |
| 2 | K2 L1 | r2_L1_K2.csv |

Các bản nộp đã giữ ID nguồn qua bảng ánh xạ, audit và bằng chứng thao tác. L5 K1 cuối có 88 hộp/6 frame; đã hạ 8615, nâng Truck 16266 theo yêu cầu và nhận sửa đáy/chiều cao 8664 từ CVAT. DUNG xác nhận **8665 không lơ lửng**, giữ nguyên; không tự sửa vì cờ ground_z.

Kết quả cá nhân L2: NAM báo E2 vòng 2 bằng 0 so baseline 10, mục tiêu ≤5; mức đạt 100% theo định nghĩa và giới hạn trong DUNG-cai-thien.md. Đây không phải điểm toàn nhóm hay Gold.

**Chốt bàn giao sáu lượt của DUNG**, không đồng nghĩa tất cả cờ tự động đã được xác minh. Bảng DUNG-L5-QC-disposition.csv giữ riêng cờ đã sửa/giữ theo xác nhận và ca còn thiếu bằng chứng (nền che khuất, mặt điểm PCA, ego, tâm). Chuyển VINH nhận K2 L5 cùng các giới hạn này; không ghi ca mơ hồ thành cờ nhầm hoặc quyết định Release. Những cờ chưa giải quyết vẫn là điều kiện mở của cổng QC, không được che bằng việc đã có CSV.

Phần nhóm còn phải hoàn tất: ký nhận K2 L5, đủ bộ nhãn cuối và mốc khóa, mẫu QC5/Gold/hồ sơ nộp. DUNG kiểm mẫu L1 theo phân công khi QA chốt bộ mẫu; hiện chưa xác nhận đã làm mẫu QC này hoặc nộp LMS.
