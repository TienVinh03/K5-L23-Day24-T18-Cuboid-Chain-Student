# Báo cáo script — NAM / Vũ Hoàng Nam

Trạng thái ngày 2026-12-10: đã triển khai script 6 luật và kiểm tra bằng ca
tự tạo. Sau đó đã tạo task L3 #19, lưu r0 và lượt T vòng 1. **Chưa đo được
trên thực hành hai vòng** vì chưa có đủ snapshot T/K1, audit và guideline
được duyệt. Không dùng kết quả synthetic làm số liệu nhóm.

## Luật và cơ sở ngưỡng

| Rule | Mã cờ | Điều kiện | Cơ sở / hạn chế |
| --- | --- | --- | --- |
| R_DAY | E2 | Đáy lệch mặt đường ước lượng >0.3 m | Giữ starter; mặt đường percentile 5 vùng lân cận, cần >=12 điểm hỗ trợ; dốc có thể gây cờ nhầm |
| R_SIZE | E3 | Kích thước ngoài dải lớp sau dung sai ±15% | Giữ starter; không thay thế đo vật thực tế |
| R_PTS | E6 | <5 điểm trong cuboid | Giữ starter; vật xa/occluded có thể là vật thật |
| R_OVERLAP | E6 | Rotated BEV-IoU >0.3 và giao chiều cao >0 | Ví dụ trong bài lab; cờ cả hai ID, kể cả khác lớp; không tự xóa hộp |
| R_AXIS | E1 | Trục PCA lệch yaw >30 độ modulo 180 độ | Theo ngưỡng lệch hướng; không xác định đầu/đuôi, cần camera |
| R_CENTER | E7 | Median XY cụm điểm lệch tâm hộp >0.3 m | Dấu hiệu kiểm mắt trong bài lab; không phải định nghĩa BEV-IoU với Gold |

R_AXIS và R_CENTER bỏ qua hộp occluded, cần >=20 điểm trong hộp nằm trên
đáy >0.2 m. R_AXIS bỏ qua Pedestrian và yêu cầu eigenvalue lớn >=3 lần
eigenvalue nhỏ, phương sai lớn >1e-8. Đây là các tham số heuristic đề xuất,
chưa được chọn từ audit vòng 1 và chưa được Coach duyệt. Bề mặt nhìn thấy
không nhất thiết nằm ở tâm vật; PCA có thể lệch khi hộp cắt mất cụm điểm.
Không dùng việc thiếu cờ làm bằng chứng hộp đúng hoặc không có vật thiếu E5.

NAM tích hợp cả ba luật mới dưới dạng đề xuất để nhóm kiểm lại. Chưa ghi nhận
DUNG/KHOI đã đóng góp hoặc phê duyệt code thay cho họ.

## Kiểm chứng tự tạo — tách khỏi dữ liệu thực tế

Nguồn ca: `tests/test_nam_checks.py`, không dùng BIN/ảnh/Gold của Coach để sinh ca.

| Ca tự tạo | Kỳ vọng đã kiểm |
| --- | --- |
| Hai hộp đồng tâm, một hộp xoay 45 độ, khác ID/lớp | R_OVERLAP trả E6 cho cả hai |
| Cụm điểm có trục 60 độ trong hộp yaw 0 | R_AXIS trả E1 |
| Cụm điểm có median x=0.5 m trong hộp tâm x=0 | R_CENTER trả E7 |
| Hai hình 4×2 đồng tâm xoay 90 độ | BEV-IoU = 1/3 |
| Cùng footprint nhưng khác z không giao; footprint song song tách rời | Không cờ overlap |
| Trục 180 độ; cụm đẳng hướng/thưa/occluded | Không kết luận sai trục |
| Cụm cân tâm hoặc chỉ có điểm sát đáy | Không cờ lệch tâm |

Integration test tạo 5 phần việc × 2 snapshot T/K1 cho mỗi vòng, mỗi snapshot
có một cờ E7; audit tự tạo chỉ ghi một lỗi. Cả vòng 1 và vòng 2 thu được:
10 snapshot đã chạy, 10 cờ duy nhất, 1 cờ khớp; recall = 1/1,
precision tối thiểu = 1/10. Chín cờ còn lại **chưa được kiểm chứng là cờ nhầm**.
Test còn chạy CLI xuất CSV và kiểm cột rule/mã/frame/ID.

Kiểm tra ngày 2026-12-10: toàn bộ **23 tests pass**, gồm 8 tests mới của NAM
và 15 tests có sẵn. Lệnh: `set "PYTHONUTF8=1"` rồi
`.venv\Scripts\python.exe -m unittest discover -s tests -v`.
Môi trường: Python 3.14, NumPy 2.5.5, Matplotlib 3.11.2, CVAT SDK 2.84.0.
Lần chạy trước khi cài SDK/bật UTF-8 có lỗi import SDK và prelabel subprocess;
lần chạy đầy đủ sau khi chuẩn bị môi trường trả `Ran 23 tests ... OK`.

Checkpoint submit trước khi tạo task chưa đạt: thiếu guideline, hai audit, 35 snapshot,
QC5/quyết định, báo cáo thành viên/Gold, CR form và PDF. Các thiếu hụt này
không được thay bằng dữ liệu synthetic để vượt checker.

Sau khi tạo task, đã có 2/35 snapshot (`r0_L3`, `r1_L3_T`). Chạy QC thực tế
trên 79 cuboid của lượt T: 71 cờ trên 64 hộp, R_CENTER=58, R_DAY=11,
R_AXIS=2. Chưa có audit để đo precision/recall. Xem `nam_annotation_report.md`.

Sau khi NAM sửa tiếp trên CVAT: export được **80 hộp**; thêm 4, xóa 3,
76 ID giữ nguyên. Cùng script phát **74 cờ trên 66 hộp**:
R_CENTER=59, R_DAY=11, R_AXIS=2, R_SIZE=2. Chưa xác minh tất cả cờ và
không gọi các cờ chưa khớp audit là cờ nhầm. Bản tác giả trước được giữ
trong `history/`, bản hiện hành là `snapshots/r1_L3_T.csv`.
Chi tiết: `nam_user_revision_01_report.md` (tệp tham chiếu lịch sử chưa có trong checkout).

Tests không chứng minh chất lượng nhãn hay precision thực tế. Chưa có ví dụ
cờ đúng/cờ nhầm đã xác minh trong CVAT; khi có dữ liệu, bổ sung tối đa
3 ca đúng và 2 ca nhầm, kèm snapshot/frame/box_id/luật, bằng chứng và lý do.

## Kết quả thực hành cần bổ sung

| Vòng | Snapshot T/K1 | Audit so được | Khớp/cờ | Recall | Precision tối thiểu |
| --- | --- | --- | --- | --- | --- |
| 1 | Có T của L3; thiếu các bản còn lại | Chưa đo | Chưa đo | Chưa đo | Chưa đo |
| 2 | Chưa có | Chưa đo | Chưa đo | Chưa đo | Chưa đo |

Chưa xác định luật hiệu quả nhất. Đo trên đủ L1–L5, kể cả phần không có
dòng audit. `luot=2` đối chiếu T, `luot=3` đối chiếu K1; không chạy bản K2
để đo lỗi đã sửa. Giữ `null` khi mẫu số bằng 0, giải thích mẫu số bằng 0;
“chưa đo” ở bảng trên không tương đương kết quả 0 hoặc `null` của evaluator.

JSON của evaluator có `theo_ma_loi` (audit, cờ, khớp, recall, precision tối thiểu)
và `theo_luat` (cờ, khớp, precision tối thiểu). E5 không có ID được báo riêng
trong `audit_ngoai_mau`; không tính vào recall các lỗi hộp so được.

## Quy trình kiểm lại luật do AI hỗ trợ

Code do AI hỗ trợ theo yêu cầu NAM. Nhóm chạy synthetic tests, đối chiếu
ngưỡng với guideline đã duyệt, rồi kiểm từng cờ mới trên dữ liệu local và
camera trước khi dùng làm cổng QC chính thức. Không đổi guideline thay Coach.
Hướng dẫn và lệnh CMD: `nam_handoff.md` (tệp tham chiếu lịch sử chưa có trong checkout).

## Cập nhật đo đủ đầu vào vòng 1 · 11/12/2026

Đã chạy đủ **10/10 snapshot T/K1** L1–L5 với **141 dòng audit vòng 1** (đã gồm K1 L2, K2 L1 của NAM, bản đồng bộ CVAT 100 hộp của `r1_L5_K1.csv` và 28 dòng K2 L5 của DUNG). Hai tệp `script_eval_r1_partial.json` và `flags_eval_r1_partial.csv` chỉ giữ để truy vết lịch sử.

Nguồn hiện hành: [script_eval_r1.json](script_eval_r1.json), [flags_eval_r1.csv](flags_eval_r1.csv). Lệnh thực chạy:

```powershell
.venv\Scripts\python.exe -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --data-vf data/Data-VF --round 1 --schedule ket-qua/schedule.csv --out ket-qua/script_eval_r1.json --flags-out ket-qua/flags_eval_r1.csv
```

| Chỉ số (Vòng 1 — 10/10 T/K1, 141 dòng audit) | Tử số/mẫu số | Giá trị |
| --- | --- | --- |
| Snapshot T/K1 đã chạy | 10/10 | 100% đầu vào đo vòng 1 |
| Recall lỗi có hộp đối chiếu | 30/117 | 25,6% |
| Precision tối thiểu | 30/860 | 3,5% |
| E5 không có hộp ở bản trước sửa | 23 dòng | Báo riêng, ngoài mẫu số recall hộp |

| Luật | Cờ | Khớp audit | Precision tối thiểu |
| --- | ---: | ---: | --- |
| R_SIZE | 15 | 6 | **6/15 = 40,0%** (hiệu quả nhất vòng 1) |
| R_AXIS | 17 | 3 | 3/17 = 17,6% |
| R_DAY | 134 | 21 | 21/134 = 15,7% |
| R_CENTER | 694 | 0 | 0/694 = 0,0% |
| R_PTS | 0 | 0 | `null`, mẫu số cờ bằng 0 |
| R_OVERLAP | 0 | 0 | `null`, mẫu số cờ bằng 0 |

`R_SIZE` có precision tối thiểu cao nhất trên audit hiện có (`6/15 = 40,0%`), `R_DAY` khớp nhiều lỗi nhất (`21/134 = 15,7%`). Recall theo mã lỗi: `E1 = 3/25 (12,0%)`, `E2 = 21/21 (100,0%)`, `E3 = 6/7 (85,7%)`, `E4 = 0/7 (0,0%)`, `E6 = 0/57 (0,0%)`, `E7 = null` (chưa có audit E7). E5 cần quét tìm vật ngoài hộp, không tính vào recall lỗi có ID. Các cờ chưa khớp audit cần kiểm lại, không gọi toàn bộ là cờ nhầm.

### Ca đã đối chiếu camera và điểm

- **Cờ đúng:** `R_AXIS` bắt đúng E1 tại `r1_L4_T`, `s04f22/12403` (lệch ~49°, camera xác nhận đầu xe).
- **Cờ đúng:** `R_SIZE` bắt đúng E3 tại `r1_L3_K1`, `s01f22/3744` (Bus cao 2,275 m cắt nóc → nâng lên 3,35 m) và `r1_L1_K1`, `s03f07/6706` (Cyclist dài 1,24 m cắt bánh xe → nới lên 1,80 m).
- **Cờ đúng:** `R_DAY` bắt đúng E2 tại `r1_L1_K1`, `s02f47/6736` (đáy lơ lửng `+0,353 m` trên mặt đường, xác nhận trên `cam09`).
- **Cờ nhầm:** `R_AXIS` báo nhầm ở `r1_L3_K1`, `s01f22/3713` (PCA lấy trục ngang mặt đuôi SUV) và `r1_L1_K1`, `s03f07/6702` (37 điểm mặt trước xe nên PCA lấy trục ngang).
- **Cờ nhầm:** `R_DAY` báo nhầm ở `r1_L1_K1`, `s05f39/6708` (xe sau dải cây, `ground_z` theo mặt đường thấp hơn phía làn ego) và `s05f19/6721` (điểm bụi đỏ nâng `ground_z`).
- **Bỏ sót:** `R_PTS` bỏ qua các hộp ma trên hàng rào/cây có nhiều hơn 5 điểm (`s02f05/3650`: 27 điểm, `s02f43/12299`: 36 điểm, `s01f18/6756`: 856 điểm). Các ca E1 +180° cần camera vì PCA trục không phân biệt đầu/đuôi.

### Cổng script K1 L5 sau đồng bộ

100 hộp, sáu luật, 106 cờ: `R_CENTER=82`, `R_DAY=20`, `R_AXIS=4`. Cyclist mới 8879 không có cờ. Truck nguồn 8673 còn `R_CENTER` vì điểm tập trung trên mặt thùng nhìn thấy; giữ tâm bao toàn thân đã đối chiếu cam05/cam09, không kéo tâm vào một mặt. [Báo cáo nhận phản hồi](MANH-L5-sync-r1.md) ghi nguyên nhân giữ cờ và 26 ứng viên chuyển K2.

### Vòng 2 và môi trường

Hiện có **2/15 snapshot vòng 2** (`r2_L2_T.csv` của DUNG: 74 cờ trên 73 hộp, xem [DUNG-L2-r2-T.md](DUNG-L2-r2-T.md); và `r2_L3_T.csv` của NAM: sửa 2 cờ `R_DAY`, còn 68 cờ trên 65 hộp đã ghi lý do giữ trong [NAM-L3-r2-T.md](NAM-L3-r2-T.md)). `audit_log_r2.csv` chưa có sự kiện kiểm K1/K2 nên chưa có recall/precision hoặc số cải thiện giữa hai vòng. Cần chạy `script_eval.py` trên đủ 10/10 T/K1 vòng 2 khi nhóm lưu đủ snapshot.

Bộ kiểm công cụ đạt 18/18 với `PYTHONUTF8=1`. Các thử nghiệm synthetic/môi trường lịch sử phía trên được giữ theo báo cáo Nam; chúng không chứng nhận chất lượng mọi nhãn.
