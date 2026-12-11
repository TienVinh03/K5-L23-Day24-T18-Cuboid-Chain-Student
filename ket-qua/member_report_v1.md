# Báo cáo thành viên v1 · T18

Cập nhật 11/12/2026. Đủ 35/35 snapshot, audit hoạt động vòng 1=139 dòng và vòng 2=29 dòng. [Đính chính hai E6](audit_retractions.csv) rút 8685/8711; baseline MANH cập nhật từ 42 xuống 40, giữ nguyên mục tiêu ≤1,10/10 đã đặt, không nới đích sau khi thấy kết quả. Số lỗi là số đã xác minh theo nhật ký, không thay Gold hoặc chứng minh mọi vùng đều đã kiểm.

| Người | Baseline và đích đã lưu | Số vòng 2 hiện có | Cơ sở / hạn chế | Mức đạt dùng tạm |
| --- | --- | --- | --- | --- |
| VINH | E1 nguồn T L1: 2; đích ≤1 | 0 dòng nguồn T hiện được ghi; E1 6744 ghi PL | Mục tiêu trong v0 là đề xuất, chưa có xác nhận trước vòng 2; chưa chốt độ phủ | 0 |
| DUNG | E2 L2: 10; đích ≤5 / 6 frame | 0 theo báo cáo K2 NAM rà 6 frame | Đạt 100% theo xác nhận trong NAM-L2-r2-K2.md; còn giới hạn QC15 | 1 |
| NAM | E5 nguồn T L3: 13; đích ≤6 | 1 E5 đã ghi; còn ca quét chưa rõ cự ly | Chưa đủ phủ E5 để chốt số cuối; không suy ít audit là hết thiếu | 0 |
| KHOI | Tồn sau K1 L3: 3; đích ≤1 | Vòng 2 đổi K1 L3 sang MANH | Khác vai, chưa có cơ sở so cùng định nghĩa cho cá nhân | 0 |
| MANH | E6 L5: 40/127=3,15 trên 10; đích ≤1,10 | 2/89=0,225 trên 10 hộp T vòng 2 | Tạm giảm theo audit, còn ca E6/độ sâu chưa phân xử; chưa chốt mức đạt | 0 |

Công thức RUBRIC: clamp((kết quả−baseline)/(mục tiêu−baseline),0,1). Với DUNG: clamp((0−10)/(5−10),0,1)=1. Các mục thiếu xác nhận mục tiêu trước vòng 2, thiếu độ phủ hoặc khác cơ sở so giữ 0 theo quy tắc thiếu số liệu. Điểm cải thiện được chứng minh theo hồ sơ hiện có là **7×(0+1+0+0+0)/5 = 1,40/7**, chưa phải điểm Coach chấm. Riêng DUNG dựa xác nhận kiểm offline của NAM, không tách tác dụng học cá nhân khỏi việc thừa hưởng sửa K2 vòng 1; QC15 L2/15913 còn cần đối chiếu E2/E3, nếu có bằng chứng mới phải cập nhật mức đạt.

Ba nhận xét có số: (1) 139 dòng audit vòng 1 và 29 vòng 2; không dùng chênh số dòng để tự kết luận giảm lỗi vì mẫu/nguồn khác nhau. (2) Có 400 hộp trong 50 m ở v1, 273 trong 30 m; 14 hộp ngoài phạm vi được bảo toàn trong CSV nhưng không tính QC. (3) QC đã rà AI 60 hộp/5 frame, còn 32 hộp và 2 ca quét chờ; nhóm chưa Release.

Hành động còn lại: DUNG thống nhất quy tắc ca mơ hồ và xin frame khó; NAM kiểm lại cờ/lỗi với đúng snapshot; KHOI đối soát các ca chờ và số đo cải thiện; MANH ký quyết định QA sau rà; VINH giữ mốc phiên bản, cập nhật Gold từ Coach, nộp link fork theo hạn lớp. Không ghi các thành viên đã ký hoặc hoàn thành exit ticket khi chưa có bằng chứng.
