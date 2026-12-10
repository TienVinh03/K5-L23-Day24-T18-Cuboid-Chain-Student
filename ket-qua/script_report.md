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
Chi tiết: [báo cáo revision 01](nam_user_revision_01_report.md).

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
Hướng dẫn và lệnh CMD: [nam_handoff.md](nam_handoff.md).

## Cập nhật đo thực tế ngày 11/12/2026

Đã chạy sáu luật hiện có trên 8/10 snapshot T/K1 của L1–L5. Hai bản còn thiếu là r1_L2_K1.csv và r1_L5_K1.csv. Kết quả là đo một phần vòng 1.

Nguồn số đo nằm trong script_eval_r1_partial.json và flags_eval_r1_partial.csv. Cách tính dùng load_checks và run_rules của scripts/script_eval.py, cùng khóa snapshot/frame/ID/mã lỗi và cách đếm của evaluator. Mỗi snapshot đã có đều được chạy, kể cả khi audit chưa ghi lỗi cho phần việc đó.

| Chỉ số | Tử số / mẫu số | Giá trị |
| --- | --- | --- |
| Snapshot đã chạy | 8/10 | 80% phạm vi T/K1 |
| Recall trên lỗi có hộp đối chiếu được | 4/26 | 15,38% |
| Precision tối thiểu theo audit hiện có | 4/666 | 0,60% |
| E5 ngoài mẫu đối chiếu hộp | 14 dòng | Báo riêng |

Các cờ chưa khớp audit cần được xem lại trước khi kết luận báo nhầm. 14 E5 chưa có ID ở bản trước sửa được báo riêng và được loại khỏi mẫu số recall các lỗi có hộp.

| Luật | Cờ | Khớp audit | Precision tối thiểu |
| --- | ---: | ---: | --- |
| R_DAY | 104 | 0 | 0/104 |
| R_SIZE | 12 | 1 | 1/12 = 8,33% |
| R_PTS | 0 | 0 | null, mẫu số cờ bằng 0 |
| R_OVERLAP | 0 | 0 | null, mẫu số cờ bằng 0 |
| R_AXIS | 12 | 3 | 3/12 = 25% |
| R_CENTER | 538 | 0 | 0/538 |

Trong phạm vi audit hiện có, R_AXIS có precision tối thiểu cao nhất là 3/12. Hai lỗi E4 và 14 lỗi E6 có hộp đối chiếu được đều chưa được script bắt đúng mã. Recall E3 là 1/1, E1 là 3/9. Recall E2/E7 là null vì chưa có audit tương ứng trong mẫu đối chiếu.

### Ca đã đối chiếu camera và điểm

- R_AXIS bắt đúng E1 tại r1_L4_T, s04f22/12403. Trục điểm lệch hướng hộp khoảng 49°, camera thấy đầu xe và đèn trước.
- R_SIZE bắt đúng E3 tại r1_L3_K1, s01f22/3744. Bus cao 2,275 m cắt phần nóc. Bản sửa offline nâng lên 3,35 m và giữ đáy.
- R_AXIS báo nhầm tại r1_L3_K1, s01f22/3713. Camera thấy đèn hậu và lốp dự phòng SUV. PCA lấy trục ngang của mặt đuôi.
- R_PTS bỏ qua hai hộp ma đã xác minh vì hộp chứa 27 và 36 điểm. Camera cho thấy hàng rào hoặc thân cây.

Đã chạy cổng script trên bản L5 T hiện tại gồm 127 hộp, có 128 cờ (92 R_CENTER, 32 R_DAY, 4 R_AXIS). Cờ của Truck còn được giữ và ghi lý do trong MANH-tien-do.md. Các bước này thuộc vòng 1.

### Vòng 2

Hiện có 0/15 snapshot vòng 2 và audit_log_r2.csv có 0 dòng sự kiện. Chưa có số đo vòng 2 để tính recall, precision hoặc cải thiện giữa hai vòng. Cần chạy evaluator trên đủ T/K1 của vòng 2 sau khi nhóm lưu các snapshot đó.

### Kiểm tra môi trường hiện tại

Bộ kiểm tra có trong checkout hiện tại chạy đạt 18/18 ca với Python 3.12 và PYTHONUTF8=1. Các số synthetic và môi trường lịch sử phía trên được giữ theo bản báo cáo NAM trước đó. Các ví dụ thực tế và chỉ số cập nhật ở mục này dùng dữ liệu Data-VF cùng snapshot đã lưu.
