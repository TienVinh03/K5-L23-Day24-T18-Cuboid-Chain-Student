**Cập nhật cuối:** đã xuất K2 91 hộp, nối lại nguồn8690/local7042, khóa phiên bản cho QC5. Các đoạn hướng dẫn dưới đây giữ lịch sử chuẩn bị; kết quả hiện hành ở [báo cáo K2](VINH-L5-r2-K2-check.md). QC5 đang Hold, chưa Release.

# VINH · Task local kiểm K2 L5 vòng 2

Ngày 11/12/2026. Theo yêu cầu của VINH, đã tạo task riêng trên CVAT máy Vinh từ bản **K1 vòng 2 của DUNG** để Vinh làm K2. Tác giả L5 vẫn là MANH; DUNG là người kiểm K1, VINH là người kiểm K2. Đây là bản task local theo yêu cầu lead, không phải task gốc trên máy Mạnh hoặc Dũng; không tự ghi Coach đã duyệt ngoại lệ quy trình.

## Mở và rà nhãn

**[Task 45 / job 45](http://localhost:8080/tasks/45/jobs/45)** · `DAY24-T18-R2-L5-K2-VINH`.

- Nguồn: [r2_L5_K1.csv](snapshots/r2_L5_K1.csv), **88 cuboid Shape / 6 frame**, đều trong 50 m. Không chạy lại mô hình hoặc thay bằng bản tác giả trước K1.
- Đủ 6 PCD và 42 ảnh camera; đã kiểm từng ảnh từ API CVAT.
- 69 Car, 3 Truck, 6 Cyclist, 8 Pedestrian, 2 Bus; không Track/Tag hoặc nghiêng X/Y.
- Từng hộp khớp nguồn về frame, lớp, tâm, kích thước, yaw và occluded sau nối ID.
- [L5_r2_K2_id_map.csv](L5_r2_K2_id_map.csv) nối đủ 88 ID nguồn với ID local; số trên Objects có thể khác số trong audit/snapshot nguồn. Sau khôi phục nguồn 8690, local 7042 thay local 7014 trong bảng nối; bản cũ được giữ ở local.

| Frame CVAT | Mã dữ liệu |
| --- | --- |
| 0 | s01f30 |
| 1 | s03f18 |
| 2 | s04f08 |
| 3 | s05f05 |
| 4 | s05f29 |
| 5 | s05f38 |

Vinh rà theo guideline v1, sửa rồi **Save**. [Báo cáo K1 của Dũng](DUNG-L5-r2-K1.md) ghi 4 ca đã xử lý: hướng 8619, thêm Pedestrian 16457, xóa hai hộp cây 8696/8702. K2 cần kiểm độc lập cả các ca này và toàn bộ 6 frame, không chỉ xem các cờ.

Sáu luật trên đầu vào có **83 cờ**. Cờ là yêu cầu mở kiểm, chưa chứng minh hộp sai. Cần đối chiếu camera/LiDAR và ghi lý do giữ các cờ được xác minh là báo nhầm.

## Các lệnh trên máy Vinh

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 openL5
# Sau khi Save: xuất tạm và chạy check, chưa tạo bản bàn giao cuối.
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 checkL5
# Chỉ sau khi hoàn tất K2 và đối chiếu các ca/audit:
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 exportL5
```

Lệnh hỏi mật khẩu CVAT trong terminal, không lưu mật khẩu. Export dùng bảng nối để giữ ID nguồn; hộp mới dùng ID CVAT mới và có kiểm va chạm ID. Không ghi đè snapshot đã có.

Đã xuất `r2_L5_K2.csv`, bảng cờ và audit vòng 2 với tác giả MANH, người kiểm VINH, lượt3. Bản K2 có91 hộp, nguồn8690 đã khôi phục và nốiID. Hai ca z8615/16266 đã rà thêm nhưng nền bánh còn khuất, giữ nhãn VINH và ghi giới hạn trong báo cáo K2. Bộ nhãn khóa cho QC5; chưa Release.

Nguồn lúc tạo task thuộc commit `26a23b5`; `r2_L5_K1.csv` trên nhánh mới đã thay đổi z của 8615 và 16266. Hash nguồn trong metadata là hash lúc tạo task, không phải hash của K1 đã cập nhật. Baseline local vẫn được giữ nguyên để truy vết.

Baseline bất biến: `local/vinh-L5-r2-K2/baseline-source.csv`; API trước kiểm và backup task nằm cùng thư mục. Các tệp chứa dữ liệu local được Git bỏ qua. Metadata và hash nguồn ở [VINH-L5-K2-setup.json](VINH-L5-K2-setup.json). L1/task 42 và L4/task 44 được giữ nguyên; không dùng lại task 43 đã gỡ.
