# NAM · Kiểm K2 vòng 2 phần việc L2 (tác giả DUNG) · 11/12/2026

Người kiểm: `NAM` — Vũ Hoàng Nam (lượt 3 / K2 vòng 2 theo `schedule_r2.csv`). Kiểm offline trên dữ liệu LiDAR, calibration và ảnh camera Data-VF, áp dụng `guideline_v1.md` (`ĐX-T18-01..04` đã duyệt).

- Đầu vào: [r2_L2_K1.csv](snapshots/r2_L2_K1.csv) gồm **95 hộp / 6 frame** (87 hộp trong 50 m + 8 hộp ngoài 50 m; K1 KHOI chuyển tiếp không đổi từ `r2_L2_T.csv`).
- Đầu ra offline: [r2_L2_K2.csv](snapshots/r2_L2_K2.csv) gồm **96 hộp / 6 frame** (88 hộp trong 50 m + 8 hộp ngoài 50 m giữ nguyên; sửa 1 hộp, thêm 1 hộp, giữ nguyên 94 hộp, giữ nguyên toàn bộ ID nguồn).
- SHA256 đầu ra: `90d58da3c78710b2267a28287f2cd884faeed77b99dd231d3060cca4740c7f94`.
- Ghi chú đồng bộ: Bản sửa offline có AI hỗ trợ từ `r2_L2_K1.csv`; cần đồng bộ 2 thay đổi lên task 61 / job 74 trên CVAT máy DUNG nếu tác giả cần lưu trực tiếp trên CVAT local.

## 1. Các lỗi xác minh và đã sửa trong `r2_L2_K2.csv` (2 dòng ghi vào `audit_log_r2.csv`)

| Frame / ID | Lớp | Mã / Mức | Nguồn | Thao tác sửa | Bằng chứng camera & LiDAR |
| --- | --- | --- | --- | --- | --- |
| `s04f18` / `16034` | Car | E1 nặng | PL | Đảo `yaw` từ `4.7182` → `1.5766 rad` (`d = 180°`) | `cam06` xác nhận sedan bạc hướng `+y` (cùng làn oncoming với `16032`, `16023`), bản cũ trỏ mũi tên về đuôi xe (1327 điểm, `r=10,9 m`). `R_AXIS` không bắt được do PCA không phân biệt đầu/đuôi 180°. |
| `s05f01` / `16096` *(mới)* | Bus | E5 chính | PL | Thêm hộp Bus `(0.35, -49.2, -0.7355)`, `l=10.2, w=2.55, h=2.65, yaw=4.7124, occluded=1` | `cam03` xác nhận xe Bus xanh ở làn giữa phía sau xe `16045`; LiDAR có 52 điểm mặt sau tại `y ≈ -44,18 m`, nền cục bộ `-2,06 m`, tâm ở `r = 49,2 m` (dải 30–50 m). Hộp mới không phát sinh cờ nào từ `checks.py`. |

## 2. Xác minh lại ca mở vòng 1 chưa vẽ hộp (chờ phân xử)

- **`s04f18` Cyclist trên `cam09` (người đội mũ đỏ đi xe máy ở làn xe hai bánh):** Kiểm tra lại phép chiếu 3D → `cam09` cho thấy cụm 132 điểm ghi nhận ở vòng 1 thực tế thuộc **hai dãy hàng rào kim loại** (`x = 18,35 m` và `x = 21,30 m`). Trong làn xe hai bánh giữa hai rào (`x ∈ [18,5; 21,2]`, `y ∈ [22; 35]`), xe máy bị che hoàn toàn trong bóng LiDAR của SUV trắng `16023` (**0 điểm LiDAR**, ước lượng khoảng cách `r ≈ 33 m`). Theo `R-T18-02`, không tự dựng hộp 3D không có điểm LiDAR; giữ trạng thái chờ phân xử.

## 3. Xác nhận mục tiêu E2 của DUNG và cổng QC `checks.py`

- **Xác nhận E2 độc lập lượt K2:** Rà toàn bộ 87 hộp đầu vào trong phạm vi 50 m (và 88 hộp sau sửa) trên 6 frame L2: **0 hộp** có sai lệch đáy `|z - h/2 - ground_z| > 0,28 m` (cũng không có cờ `R_DAY`, `R_SIZE`, `R_PTS`, `R_OVERLAP`). Số lỗi **E2 còn tồn sau T/K1 trên 6 frame L2 vòng 2 là 0 ca** (giảm từ baseline 10 ca vòng 1).
- **Cổng QC `checks.py` trên `r2_L2_K2.csv`:** 74 cờ trên 73/88 hộp trong 50 m (`R_CENTER=73`, `R_AXIS=1`, các luật còn lại `= 0`), lưu tại [L2_r2_K2_flags.csv](L2_r2_K2_flags.csv):
  - `R_AXIS` (1 cờ — `s05f01 #16063`, Truck): **Giữ nguyên** (cờ nhầm đã xác minh trên `cam09`; 2584 điểm tập trung mặt đầu cabin xe tải Genlyon phẳng nên PCA bắt theo trục ngang mặt trước, `yaw=4.6984 rad` đúng hướng xe).
  - `R_CENTER` (73 cờ): **Giữ nguyên** do LiDAR chỉ thấy một/hai mặt xe nên trung vị điểm lệch khỏi tâm hình học; không tự dịch tâm theo median.
