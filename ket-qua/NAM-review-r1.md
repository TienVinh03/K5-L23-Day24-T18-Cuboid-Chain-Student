# Nam · Kiểm chéo vòng 1 (K2 L1 & xác nhận K1 L2) · 11/12/2026

Người kiểm `NAM` — Vũ Hoàng Nam. Hồ sơ này hoàn tất phần kiểm chéo vòng 1 của `NAM` gồm: (1) kiểm offline K2 cho phần việc **L1** (của `VINH`, qua K1 `DUNG`) trên dữ liệu LiDAR, calibration và ảnh camera Data-VF; và (2) xác nhận, đưa vào `audit_log_r1.csv` 16 dòng phát hiện từ đợt kiểm K1 **L2** (của `DUNG`) đã thực hiện ngày 10/12/2026.

## 1. K2 L1 · Đầu ra offline `r1_L1_K2.csv`

- Đầu vào: `snapshots/r1_L1_K1.csv` gồm **65 hộp / 6 frame** (`s01f18`, `s02f08`, `s02f47`, `s03f07`, `s05f19`, `s05f39`).
- Đầu ra offline: [r1_L1_K2.csv](snapshots/r1_L1_K2.csv) gồm **64 hộp / 6 frame** (xóa 1 hộp, sửa 4 hộp, giữ nguyên 60 hộp, thêm 0 hộp).
- SHA256 đầu ra: `3849caed9149f9be2756d7e980a49255b13af6fb564e0e37e88fc013725265a0`.
- Lưu ý đồng bộ: Kết quả có AI hỗ trợ kiểm offline, giữ nguyên ID nguồn, **chưa đồng bộ vào task 42 / job 42 trên CVAT máy Vinh**.

| Frame / ID | Lỗi | Nguồn | Thao tác sửa trong `r1_L1_K2.csv` | Bằng chứng camera / LiDAR |
| --- | --- | --- | --- | --- |
| `s01f18` / `6756` | E6 chính | PL | Xóa hộp Car | 856 điểm ở `r=11,2 m` nằm hoàn toàn trên dải phân cách bụi cây đỏ và bó vỉa (`cam05`), không có xe thật. |
| `s02f47` / `6736` | E2 chính | PL | Hạ `z` từ `-1,2096` xuống `-1,5626` (giữ `h=1,4808 m`) | 67 điểm ở `r=42,6 m`; đáy hộp `-1,950 m` lơ lửng `+0,353 m` trên nền cục bộ `gz=-2,303 m`, xác nhận trên `cam09`. |
| `s03f07` / `6706` | E3 chính | T | Nới `l` từ `1,2419` lên `1,8000 m` | 438 điểm ở `r=9,2 m`; chiều dài `1,24 m` nhỏ hơn dải Cyclist (`1,6–2,2 m`, `-15%` là `1,36 m`), cắt bánh xe máy điện trên `cam07`. |
| `s03f07` / `6700` | E4 chính | T | Đổi lớp `Car` → `Truck` | `cam01` xác nhận xe van chở hàng kín thùng in chữ vận chuyển hàng hóa (`h=2,08 m`, 1101 điểm); theo `R-T18-05` van chở hàng → Truck. |
| `s03f07` / `6764` | E4 chính | T | Đổi lớp `Car` → `Truck` | `cam01` xác nhận xe tải nhẹ thùng khung sắt chở hàng (`h=2,14 m`, 330 điểm, hộp do T thêm). |

### Cờ script đã xác minh là cờ nhầm (giữ nguyên hộp)

- `s05f39` / `6708` (`R_DAY`, `gap=+0,363 m`): xe đen thật nằm sau dải cây (`cam06`, `z_in=[-1,74, -0,37]`). `ground_z=-2,156 m` lấy theo mặt đường thấp hơn phía làn ego nên báo nhầm; hạ hộp sẽ cắt nóc xe.
- `s05f19` / `6721` (`R_DAY`, `gap=-0,661 m`): xe trắng thật sau dải bụi đỏ (`cam08`, `z_in=[-0,90, +0,10]`). Điểm bụi đỏ nâng `ground_z=-0,734 m` gây cờ nhầm.
- `s03f07` / `6702` (`R_AXIS`): xe con đối diện ego (`cam09`, chỉ có 37 điểm trên kính lái/nắp capo mặt trước), PCA bắt theo trục ngang mặt trước nên báo lệch; `yaw=273,9°` đúng hướng làn đường.

## 2. Xác nhận K1 L2 (tác giả DUNG)

- NAM đã kiểm offline bản `r1_L2_T.csv` (95 hộp) ngày 10/12/2026 và lưu 16 phát hiện vào `local/audit_L2_K1_NAM.csv` (1 E1 nặng, 1 E5 nặng, 1 E5 chính, 1 E4 chính, 2 E3 chính, 10 E2 chính).
- Do không mở trực tiếp task CVAT trên máy Dũng, `r1_L2_K1.csv` được giữ nguyên 95 hộp từ bản T và bàn giao K2 `KHOI` xử lý (`da_sua=khong` ở lượt 2). K2 Khởi đã sửa 13/16 ca trong `r1_L2_K2.csv`.
- Cả 16 dòng K1 L2 của NAM và 5 dòng K2 L1 của NAM đã được ghép vào [audit_log_r1.csv](audit_log_r1.csv) (tổng nhật ký vòng 1: **111 dòng**). Ba ca L2 còn mở từ lượt K1 (`s04f18 #16034` E1, `s04f18` Cyclist E5, `s05f01` Bus E5) cần được rà và xử lý khi bước vào vòng 2.
