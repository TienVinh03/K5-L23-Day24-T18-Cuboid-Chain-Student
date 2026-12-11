# Báo cáo script · T18 · Hai vòng

Đo lại ngày 11/12/2026 bằng `checks.py`, đủ **10/10 đầu vào T/K1 mỗi vòng**. Audit hoạt động: vòng 1 **139 dòng** sau rút 2 nhận định E6, vòng 2 **30 dòng**. [Lịch sử đính chính](audit_retractions.csv) giữ nguyên nội dung hai dòng cũ; snapshot r0/r1 không sửa. Kết quả: [vòng 1](script_eval_r1.json), [vòng 2](script_eval_r2.json), [cờ vòng 1](flags_eval_r1.csv), [cờ vòng 2](flags_eval_r2.csv).

## Sáu luật

| Luật | Cờ | Ngưỡng / giới hạn |
| --- | --- | --- |
| R_DAY | E2 | Đáy lệch nền ước lượng >0,30 m; percentile không thay nền thật |
| R_SIZE | E3 | Ngoài dải kích thước lớp và dung sai ±15%; cần đo vật thực |
| R_PTS | E6 | <5 điểm; vật thật thưa điểm vẫn có thể tồn tại |
| R_OVERLAP | E6 | BEV-IoU >0,30 và giao theo z; không tự xóa |
| R_AXIS | E1 | PCA lệch >30° modulo 180°; không xác định đầu/đuôi |
| R_CENTER | E7 | Median điểm lệch >0,30 m; một mặt xe không xác định tâm toàn thân |

## Số đo thực tế

| Vòng | T/K1 đã chạy | Recall | Precision tối thiểu | Audit ngoài mẫu hộp |
| --- | --- | --- | --- | --- |
| 1 | 10/10 | 30/115 = 26.09% | 30/860 = 3.49% | {'E5': 23} |
| 2 | 10/10 | 9/25 = 36.00% | 9/697 = 1.29% | {'E5': 5} |

| Luật | Khớp/cờ vòng 1 | Khớp/cờ vòng 2 |
| --- | --- | --- |
| R_DAY | 21/134 = 15.67% | 9/31 = 29.03% |
| R_SIZE | 6/15 = 40.00% | 0/2 = 0.00% |
| R_PTS | null (mẫu số 0) | null (mẫu số 0) |
| R_OVERLAP | null (mẫu số 0) | null (mẫu số 0) |
| R_AXIS | 3/17 = 17.65% | 0/12 = 0.00% |
| R_CENTER | 0/694 = 0.00% | 0/652 = 0.00% |

Recall dùng lỗi có ID khớp phiên bản đầu vào trước sửa, đếm duy nhất theo snapshot/frame/ID/mã. Không chạy K2 để đo lỗi đã sửa. E5 không có hộp báo ngoài mẫu số recall; `null` khi mẫu số bằng 0. Precision là cận dưới theo audit; cờ chưa khớp audit chưa được coi đồng loạt là báo nhầm. Vòng 2 có ít lỗi và phân bố khác, không suy chênh recall thành hiệu quả nhân quả của script.

Luật có precision tối thiểu cao nhất vòng 1 là R_SIZE 6/15=40%; vòng 2 là R_DAY 9/31=29,03%. R_PTS không bắt E6 có nhiều điểm trên cây/rào, R_AXIS không bắt quay ngược 180°. Vì vậy phải kiểm camera và quét E5 ngoài hộp.

## Ví dụ và cổng QC

- Cờ đúng: R_AXIS ở r1_L4_T s04f22/12403; R_SIZE ở r1_L3_K1 s01f22/3744 và r1_L1_K1 s03f07/6706; R_DAY ở r1_L1_K1 s02f47/6736. Đây là kết quả đối chiếu đã ghi từ lượt kiểm trước, không phải xác nhận Gold.
- Cờ nhầm có bằng chứng: R_AXIS ở s01f22/3713 và s03f07/6702 lấy trục ngang mặt xe; R_DAY s01f18/6744 vòng 2 ước lượng nền cao hơn toàn bộ xe nên giữ nhãn, xem DUNG-QC-followup.md.
- Đính chính: E6 s05f05/8685 và s05f29/8711 bị rút vì cụm điểm kiểm lại có cấu trúc xe sau cây; không dùng camera cây che để tự xóa vật ở phía sau.
- K2 L5 có 91 hộp, 83 cờ (75 R_CENTER, 6 R_DAY, 2 R_AXIS). Giữ thao tác VINH đã Save; hai z K1 mới 8615/16266 chưa tự chép đè. 60 mẫu QC đã xem có 32 ca chờ; cổng vẫn Hold. Không gọi cờ còn mở là đã qua nghiệm thu.

## Tái lập

```powershell
.venv\Scripts\python.exe -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --data-vf data/Data-VF --round 1 --schedule ket-qua/schedule.csv --out ket-qua/script_eval_r1.json --flags-out ket-qua/flags_eval_r1.csv
.venv\Scripts\python.exe -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --data-vf data/Data-VF --round 2 --schedule ket-qua/schedule_r2.csv --out ket-qua/script_eval_r2.json --flags-out ket-qua/flags_eval_r2.csv
```

Code và phân tích có AI hỗ trợ theo yêu cầu nhóm; kiểm bằng ca synthetic và camera/LiDAR, không lấy synthetic thay số đo thực. Môi trường máy lead: Python 3.11.9, CVAT/SDK 2.74.1 theo ngoại lệ phiên bản lead đã thông báo. Kiểm unit và cấu trúc cuối được ghi tại submission_check.json; test công cụ không chứng nhận mọi nhãn đúng.
