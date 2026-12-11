# NAM · Kiểm K1 vòng 2 phần việc L1 (tác giả VINH) · 11/12/2026

Người kiểm: `NAM` — Vũ Hoàng Nam (lượt 2 / K1 vòng 2 theo `schedule_r2.csv`). Kiểm offline độc lập trên LiDAR, calibration và ảnh camera Data-VF, áp dụng `guideline_v1.md` (`ĐX-T18-01..04` đã duyệt) và đối chiếu đầy đủ các ca ưu tiên tác giả bàn giao trong [VINH-L1-r2-T.md](VINH-L1-r2-T.md).

- Đầu vào: [r2_L1_T.csv](snapshots/r2_L1_T.csv) gồm **65 cuboid Shape / 6 frame** (đều trong phạm vi 50 m).
- Đầu ra: [r2_L1_K1.csv](snapshots/r2_L1_K1.csv) gồm **65 cuboid Shape / 6 frame** (giữ nguyên toàn bộ 65 hộp sau khi xác minh camera và LiDAR; không thêm/xóa/sửa hộp).
- SHA256 đầu ra: `94c7cdb14ed908defaefa45a7557fd032135ec35f42157eec68e29e0d881cf3c`.
- Audit vòng 2 (`audit_log_r2.csv`): **0 dòng lỗi mới** ở lượt K1 L1 (không phát hiện lỗi xác minh E1–E8 còn tồn sau bản T; chờ K2 DUNG kiểm độc lập).

## 1. Xác minh 6 hộp tác giả chỉnh sửa / thêm mới

| Frame / ID | Lớp | Số đo LiDAR | Kết quả kiểm camera & LiDAR |
| --- | --- | --- | --- |
| `s01f18` / `6752` | Pedestrian | `r=36,6 m`, 23 điểm, `gap=-0,241 m`, `h=1,47 m` | **Đạt (vật thật).** `cam03` xác nhận người đi bộ mặc áo tối màu đi trên lối sau hàng cây; cụm 22–23 điểm LiDAR tập trung đúng tại tâm hộp `(-11,55; -34,67)` (độ lệch chiếu ~25 px trên `cam03` là sai khác thời điểm camera–LiDAR ở 36,6 m). Đáy lệch `-0,241 m` trong ngưỡng `±0,30 m`. |
| `s02f08` / `6869` | Bus *(mới)* | `r=45,1 m`, 165 điểm, `gap=-0,001 m`, `lwh=(11,80; 3,11; 3,25)` | **Đạt.** `cam09` xác nhận xe Bus thật phía sau xe hatchback đỏ; khung ôm khít nóc/sườn/đáy, `yaw=264,2°` đúng hướng xe. |
| `s03f07` / `6706` | Cyclist | `r=9,1 m`, 448 điểm, `gap=+0,160 m`, `lwh=(1,80; 0,82; 1,63)` | **Đạt.** `cam07` xác nhận ôm đủ người đội mũ vàng + xe máy điện + hai bánh xe, `yaw=267,6°` đúng hướng di chuyển. |
| `s02f08` / `6689` | Car | `r=29,0 m`, 29 điểm, `gap=-0,026 m` | **Đạt.** `cam01` xác nhận xe con phía sau Mercedes đen, hết cờ `R_DAY`. |
| `s03f07` / `6705` | Car | `r=38,9 m`, 26 điểm | **Đạt.** `cam01` xác nhận xe con phía xa làn trái, kích thước và hướng khớp làn. |
| `s05f39` / `6708` | Car | `r=14,8 m`, 908 điểm, `gap=+0,081 m` | **Đạt.** `cam06` xác nhận xe tối màu sau dải cây, hết cờ `R_DAY`. |

## 2. Xác minh cổng QC `checks.py` (61 cờ giữ nguyên)

Chạy đủ 6 luật trên `r2_L1_K1.csv` thu được **61 cờ** (lưu tại [L1_r2_K1_flags.csv](L1_r2_K1_flags.csv)): `59 R_CENTER`, `1 R_AXIS`, `1 R_DAY`; `0` cờ `R_SIZE`, `R_PTS`, `R_OVERLAP`.

- **`s03f07 / 6702` (`R_AXIS`):** **Giữ nguyên (cờ nhầm).** `cam09` xác nhận xe con đối diện phía sau Hyundai đỏ (`r=20,7 m`, 37 điểm tập trung trên mặt kính lái/capo nên PCA lấy trục ngang); `yaw=273,9°` đúng hướng làn.
- **`s05f19 / 6721` (`R_DAY`, `gap=-0,661 m`):** **Giữ nguyên (cờ nhầm).** `cam08` xác nhận xe con trắng sau dải bụi đỏ (`r=22,2 m`, 237 điểm, `z_in=[-0,90; +0,10]`); điểm bụi đỏ làm `ground_z=-0,73 m` cao giả tạo.
- **59 cờ `R_CENTER`:** **Giữ nguyên.** LiDAR chỉ thấy một mặt thân xe nên trung vị điểm lệch khỏi tâm hình học; không tự dịch tâm theo median.
- Kiểm tra thêm `s02f47 / 6734` (`gap=+0,285 m`): vẫn trong ngưỡng `≤0,30 m`, không phải E2.

## 3. Ghi nhận cải thiện & bàn giao K2

- Ở lượt kiểm K1 vòng 2 trên đủ 6 frame L1: **0 ca E1** còn tồn (baseline vòng 1 của VINH là 2 ca E1 nguồn T; cần **DUNG kiểm K2** xác nhận độc lập trước khi chốt mức đạt).
- **Bàn giao K2 vòng 2:** **DUNG** nhận [r2_L1_K1.csv](snapshots/r2_L1_K1.csv), kiểm lượt 3, ghi `audit_log_r2.csv` (nếu có phát hiện) và xuất `r2_L1_K2.csv`.
