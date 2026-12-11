# QC5 · Nhóm T18 · Tạm giữ lô

**Hold** · Hoàng Quốc Mạnh (`MANH`), QA lead · 11/12/2026

Lịch vòng 2 xác định 30 frame thuộc L1–L5. Hồ sơ hiện có **3/5 snapshot K2 vòng 2 đã có tệp (L1, L2, L4), chưa đủ bộ năm bản đã khóa**, guideline v1 đã ghi nhận bốn đề xuất được Coach duyệt qua DUNG, nhưng chưa có mốc commit khóa bộ nhãn cuối. Coach chưa cung cấp danh sách frame khó trong hồ sơ. Theo bước xác minh phạm vi của QC5, lô đang ở trạng thái Hold.

| Chỉ số T7 | Tiến độ trên bản v1 |
| --- | --- |
| Cuboid duy nhất đã kiểm | 0/60 tối thiểu, yêu cầu ≥10 mỗi phần việc |
| Cuboid ở frame khó của Coach đã kiểm | 0/6 tối thiểu |
| Truck hoặc Bus và dải trên 30–50 m nếu có | Chờ xác minh từ bản v1 |
| Frame đã quét tìm vật thiếu | 0/5 frame dự kiến |
| Tỷ lệ lỗi chính và tỷ lệ frame có E5 xác minh | Chờ có mẫu số |

## Kế hoạch quét frame

Danh sách dự kiến ưu tiên frame ít hộp trong snapshot vòng 1 mới nhất của từng phần việc. Với L5, dùng bản K1 đã đồng bộ để xếp ưu tiên ban đầu. Chốt lại danh sách trên bản v1 trước khi quét và ghi phát hiện vào `qc5-frames.csv`.

| Phần việc | Frame dự kiến | Cuboid trong 50 m ở bản tham chiếu | Nguồn tham chiếu | Người kiểm theo TEAM |
| --- | --- | ---: | --- | --- |
| L1 | `s02f47` | 5 | `r1_L1_K1.csv` | DUNG |
| L2 | `s02f44` | 6 | `r1_L2_T.csv` | NAM |
| L3 | `s04f50` | 7 | `r1_L3_K1.csv` | KHOI |
| L4 | `s05f57` | 3 | `r1_L4_T.csv` | MANH |
| L5 | `s01f30` | 7 | `r1_L5_K1.csv` đã đồng bộ, 100 hộp | VINH |

## Rút mẫu khi khóa bản v1

Chọn seed `T18-QC5`. Công cụ lấy các hộp duy nhất theo phần việc, frame và ID trong phạm vi 50 m. Công cụ ưu tiên hạn ngạch frame khó, Truck hoặc Bus, dải trên 30–50 m và từng phần việc trước khi bù cho đủ 60 hộp. Mỗi hàng trong kế hoạch có trạng thái `unverified` cho đến khi được kiểm bằng LiDAR và camera.

```powershell
python -m scripts.qc_sample --schedule ket-qua/schedule_r2.csv --snapshots ket-qua/snapshots --trap-frames local/coach_trap_frames.txt --seed T18-QC5 --out local/qc5-plan.json
```

Khi kiểm, ghi một dòng cho mỗi cuboid trong `qc5.csv`, dùng mức lỗi cao nhất đã xác minh. Ghi riêng các frame đã quét và lỗi E5 trong `qc5-frames.csv`. Trên bản v1 đã khóa, lỗi nặng trong mẫu hoặc E5 nặng đã xác minh ở cự ly ≤30 m dẫn đến Rework. Khi đủ mẫu và đủ bằng chứng, 3/60 lỗi chính bằng 5%, còn 4/60 vượt ngưỡng.

## Nội dung chuyển cho slide 5

**T18 đang Hold.** Phạm vi dự kiến 30 frame, 5 phần việc. Đã khóa 0/5 snapshot cuối, đã kiểm 0/60 hộp tối thiểu và quét 0/5 frame dự kiến. Chờ kết quả đối chiếu Gold do Coach công bố để ghi F1 theo lớp, số ca ngược đầu và sai số hình học trên cùng bản v1.
