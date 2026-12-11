# VINH · K1 L4 vòng 2 · Bàn giao MANH K2

Ngày 11/12/2026. VINH đã rà/sửa, Save trên [task 44/job 44](http://localhost:8080/tasks/44/jobs/44) ở máy Vinh và xác nhận lý do cho hai ca lớp/hướng được hỏi lại. AI hỗ trợ xuất, nối ID, kiểm cấu trúc và đối chiếu thay đổi; các nhận định của Vinh được ghi đúng nguồn xác nhận. Task này là bản local riêng theo yêu cầu lead, không phải task gốc trên máy Khởi; chưa tự ghi Coach đã duyệt thay đổi quy trình.

## Snapshot và thay đổi

- Đầu vào [r2_L4_T.csv](snapshots/r2_L4_T.csv) của KHOI: **79 hộp**, gồm 74 hộp trong 50 m.
- Đầu ra [r2_L4_K1.csv](snapshots/r2_L4_K1.csv): **71 cuboid Shape / 6 frame, đều trong 50 m**; không Track/Tag hoặc nghiêng X/Y.
- Theo ID nguồn: **45 hộp sửa, 8 hộp xóa, 0 hộp thêm, 26 hộp giữ nguyên**. Đây là số thao tác, không phải 53 lỗi đã xác minh. [Trước/sau từng hộp](L4_r2_K1_changes.csv).
- Trong 8 hộp xóa, **5 hộp ngoài 50 m** là `12390`, `12391`, `12394`, `12408`, `12409`; ghi loại khỏi phạm vi, không cộng E6. Hai ca trong phạm vi `12210`, `12228` có đối chiếu hỗ trợ E6; `12388` ở 49,28 m cần MANH xác minh riêng.
- Hộp local **6949** được vẽ lại thay local **6928**, cùng vị trí/kích thước với nguồn **12398** và sửa yaw. Đã nối về **12398**, không đếm thành một E5 và một E6. [Bảng nối ID trên máy Vinh](L4_r2_K1_id_map.csv); bảng nối ban đầu được lưu riêng trong local.
- SHA256 nội dung UTF-8 chuẩn LF: `bb5dbc2f49aec0ca3055b06062b54967bb334cec7fc585338fc90f16ada14caa`.

## Hai quyết định Vinh đã giải thích

| Ca | Quyết định người kiểm | Cách ghi và yêu cầu K2 |
| --- | --- | --- |
| s04f22 / 12397, local 6927 | VINH: “theo ảnh nhìn và guideline thì box đó là car”; giữ đổi Truck → Car. | Audit E4 theo xác nhận VINH. Camera có dấu hiệu van kín; MANH cần phân biệt công năng hàng/khách theo R-T18-05. Chưa coi nhận định của Vinh là phân xử Coach hoặc xác nhận độc lập K2. |
| s04f22 / 12398, local mới 6949 | VINH: “xe đó đang ngược hướng nên tôi đảo hướng”; giữ yaw mới 1,600585 rad. | Audit E1 nặng theo xác nhận VINH: đầu vào 4,701093 rad, góc sửa ngắn nhất 177,645°. Hướng đầu vào kế thừa K2 vòng 1; MANH cần kiểm lại đầu/đuôi cam05/cam09 vì khác nhận định trước. |

Giữ hai thao tác đúng như Vinh đã lưu, không tự đổi lớp hoặc đảo lại hướng trên CVAT. Nếu K2 có bằng chứng khác thì ghi phát hiện ở lượt K2, giữ lịch sử hai phiên bản.

## Audit và cờ

Đã nối **5 dòng K1 L4** vào `audit_log_r2.csv`: 2 E6, 2 E4 và 1 E1. Giữ nguyên 11 dòng trước đó; sau tích hợp thêm 1 dòng K2 L1 của DUNG ở commit `430d0f4`, tổng hiện tại **17 dòng**. Năm dòng L4 có tác giả KHOI, người kiểm VINH, lượt 2. Ghi chú phân biệt xác nhận trực tiếp của Vinh, đối chiếu hình ảnh của trợ lý và các điểm cần K2 phân xử. Không tự ghi mỗi lần kéo cạnh/di chuyển là một lỗi mới.

Cổng sáu luật trên bản K1 cuối: **64 cờ** = 60 R_CENTER, 1 R_AXIS, 2 R_SIZE, 1 R_DAY. Đầu vào T có 61 R_CENTER; số cờ tăng không tự kết luận chất lượng tốt/xấu. [File cờ](L4_r2_K1_flags.csv) · [Số đo và kiểm tra](L4_r2_K1_checks.json).

Ưu tiên K2 trong [L4_r2_K1_pending.csv](L4_r2_K1_pending.csv):

- Hai ca 12397/12398 nêu trên; 12397 còn cờ kích thước sau đổi Car.
- Truck 12333 đã đổi từ Car, nhưng cần kiểm đủ cabin/thùng và phân biệt hai xe tải gần nhau.
- Car 12388 bị xóa ở 49,28 m: chưa đủ cơ sở chốt E6; xem lại bản T và phục hồi nếu có vật thật. Chưa cộng E6/E5 xác nhận cho ca này.
- Cyclist 12242 còn R_AXIS, Car 12330 còn R_DAY, van/Car 12410 còn R_SIZE.
- 60 cờ tâm vẫn cần kiểm độc lập; không kéo tâm theo trung vị một mặt của vật hoặc chỉ để hết cờ.

## Bàn giao

**MANH kiểm K2 L4** từ bản K1 này, ghi `audit_log_r2.csv` lượt 3 và xuất `r2_L4_K2.csv`. Nhận cả snapshot, file cờ, bảng thay đổi và các ca ưu tiên; không coi bản K1 đã xuất là đã đạt QC5 hoặc hết lỗi.

Nguồn của Khởi, baseline/API trước sửa và backup task được giữ nguyên. Các ảnh camera/LiDAR đối chiếu nằm trong `local/vinh-L4-r2-K1/`, không đưa dữ liệu VF lên Git công khai.
