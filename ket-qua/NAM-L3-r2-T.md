# NAM · L3 vòng 2 · Tác giả

Đầu vào bắt đầu từ bản K2 vòng 1 `snapshots/r1_L3_K2.csv` (92 hộp / 6 frame, trong đó 86 hộp trong phạm vi 50 m; giữ nguyên 6 hộp ngoài 50 m để bảo toàn snapshot). Áp dụng `guideline_v1.md` (ĐX-T18-01..04 đã duyệt) và mục tiêu cải thiện vòng 2 của NAM (quét toàn bộ 6 frame bằng camera/LiDAR để kiểm tra vật thiếu E5).

- Đầu ra offline: [r2_L3_T.csv](snapshots/r2_L3_T.csv) gồm **92 hộp / 6 frame** (86 hộp trong 50 m; giữ nguyên ID nguồn).
- SHA256 đầu ra: `5d4112b40279391c6ea16dfac170e55a235a15475c92ed9c9cc494bd162dc0fc`.
- Ghi chú đồng bộ: **Đã đồng bộ lên task 19 / job 19 trên CVAT local** (`D14-DAY24-T18-L3-A`) ngày 11/12/2026: 92 Shape, 0 Track/Tag (`updated=5, deleted=7, created=19`), đọc lại từ server khớp 100% với `r2_L3_T.csv` (bản sao lưu trước đồng bộ và bảng nối ID lưu tại `local/L3_r2_T_review/`).

## Thay đổi so với `r1_L3_K2.csv` (2 hộp sửa theo cổng QC `R_DAY`)

| Frame / ID | Lớp | Thay đổi | Lý do (camera + LiDAR) |
| --- | --- | --- | --- |
| `s01f22` / `3710` | Car | Nâng `z` thêm `+0,200 m` (giữ `h=1,433 m`) | Hộp có cờ `R_DAY` (`gap=-0,411 m`, đáy `-1,874 m` lún dưới cụm điểm `z_in=[-1,61, -0,44]`). Nâng `z` đưa đáy về `-1,674 m` (`gap=-0,211 m`), vẫn ôm trọn cụm điểm xe. |
| `s01f22` / `3746` | Pedestrian | Đặt `z=-0,100 m`, `h=1,700 m` | Hộp có cờ `R_DAY` (`gap=-0,782 m`, đáy `-1,629 m` lún sâu dưới vỉa hè khi chân người ở `-0,92 m`, đỉnh đầu `+0,31 m`). Sau sửa đáy ở `-0,95 m` (`gap=-0,103 m`), đỉnh `+0,75 m`, hết cờ `R_DAY`. |

## Cổng QC `checks.py` trên `r2_L3_T.csv` và lý do giữ cờ

Chạy đủ 6 luật trên `r2_L3_T.csv` thu được **68 cờ trên 65 hộp** (giảm từ 70 cờ): `R_CENTER=61`, `R_DAY=6`, `R_AXIS=1`, `R_SIZE=0`, `R_PTS=0`, `R_OVERLAP=0`. Chi tiết cờ: [L3_r2_T_flags.csv](L3_r2_T_flags.csv).

- **`R_AXIS` (1 cờ — `s01f22 #3713`):** Giữ nguyên. Đã xác minh trên `cam01` là đuôi SUV có lốp dự phòng, PCA lấy trục ngang mặt đuôi; `yaw=264,8°` khớp làn đường.
- **`R_DAY` (6 cờ — `s01f25 #3666/#3672/#3676`, `s04f07 #3728/#3735`, `s04f50 #3699`):** Giữ nguyên. Đều là xe ở làn dốc hoặc bị che khuất một phần khiến `ground_z` cục bộ thấp hơn mặt đường làn xe; cụm điểm `z_in` của xe nằm sát đỉnh hộp nên hạ hộp sẽ cắt nóc xe.
- **`R_CENTER` (61 cờ):** Giữ nguyên. Cảm biến chỉ thấy một mặt thân xe nên trung vị điểm lệch khỏi tâm hình học; không tự dịch tâm theo median.

## Quét E5 và bàn giao vòng 2

- Đã quét toàn cảnh 7 camera × 6 frame (`s01f22`, `s01f25`, `s02f05`, `s02f28`, `s04f07`, `s04f50`) đối chiếu hình chiếu 86 hộp trong 50 m; không ghi nhận vật rõ ràng bị bỏ sót trong phạm vi 50 m. Kết quả cải thiện E5 vòng 2 chờ kiểm K1/K2 độc lập xác nhận qua `audit_log_r2.csv`.
- **Bàn giao vòng 2 theo `schedule_r2.csv`:** **MANH kiểm K1 L3** (`r2_L3_K1.csv`), sau đó **KHOI kiểm K2 L3** (`r2_L3_K2.csv`).
