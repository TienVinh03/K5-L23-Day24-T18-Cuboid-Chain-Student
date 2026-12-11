# VINH · Task local để rà K1 L4 vòng 2

Ngày 11/12/2026. Theo yêu cầu trực tiếp của lead VINH, đã tạo bản task L4 riêng trên CVAT máy Vinh để Vinh rà và sửa. Nguồn là bản tác giả vòng 2 của KHOI; đây không phải task CVAT gốc trên máy Khởi. Cách kiểm này khác quy trình trên máy tác giả ghi trong repo; hồ sơ ghi đúng nơi thao tác, không tự ghi Coach đã duyệt ngoại lệ.

**Cập nhật sau kiểm:** VINH đã sửa/Save và giải thích hai quyết định lớp/hướng; đã xuất [r2_L4_K1.csv](snapshots/r2_L4_K1.csv), 71 hộp, kèm [báo cáo bàn giao MANH K2](VINH-L4-r2-K1.md). Các số 79 hộp dưới đây mô tả baseline trước khi Vinh kiểm. Local mới 6949 đã nối về nguồn 12398 thay local 6928 trong bảng ID hiện tại.

## Mở task và rà nhãn

- **[Task 44 / job 44](http://localhost:8080/tasks/44/jobs/44)**, tên `DAY24-T18-R2-L4-K1-VINH`.
- Dùng nguyên [r2_L4_T.csv](snapshots/r2_L4_T.csv): **79 cuboid Shape**, 0 Track/Tag; 74 hộp trong 50 m và 5 hộp ngoài 50 m giữ nguyên từ nguồn.
- Đủ 6 point cloud và 42 ảnh camera; từng ảnh đã đọc kiểm tra từ CVAT. Không chạy lại PointPillars hoặc thay bằng nhãn dự đoán khác.
- Đã đối chiếu đủ 79 hộp với API: frame, lớp, tâm, dài/rộng/cao, yaw và occluded khớp bản tác giả sau nối ID.
- [L4_r2_K1_id_map.csv](L4_r2_K1_id_map.csv) nối ID nguồn của Khởi với ID CVAT mới. Số hiện trong Objects có thể khác ID nguồn trong audit; dùng bảng này để đối chiếu.

| Frame CVAT | Mã dữ liệu |
| --- | --- |
| 0 | s02f02 |
| 1 | s02f34 |
| 2 | s02f43 |
| 3 | s04f22 |
| 4 | s05f46 |
| 5 | s05f57 |

Vinh mở job, rà theo guideline v1, sửa rồi **Save**. Thay đổi được giữ trên task local này, không sửa task của Khởi hoặc L1 của Vinh.

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 openL4
# Sau khi Save: xuất tạm và chạy cờ, chưa chốt K1.
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 checkL4
# Sau khi hoàn tất lượt kiểm và đã đối chiếu audit:
powershell -ExecutionPolicy Bypass -File .\scripts\vinh_round2.ps1 exportL4
```

## Ghi các ca Vinh phát hiện sau khi sửa

Đã giữ bản trước kiểm bất biến ở `local/vinh-L4-r2-K1/baseline-source.csv`, API trước kiểm ở `annotations-before-review.json` và backup task `task-before-review.zip`. Các tệp này chứa dữ liệu local, được Git bỏ qua. Thông tin task và hash nguồn ở [VINH-L4-K1-setup.json](VINH-L4-K1-setup.json).

Khi Vinh sửa và Save, xuất lại với bảng nối ID rồi so với baseline trên để xác định **thêm, xóa, đổi lớp, xoay, thay tâm/kích thước/đáy/occluded**. Bản xuất có ID nguồn cho hộp kế thừa; hộp mới dùng ID CVAT mới, có kiểm va chạm ID trước khi ghi.

Chênh lệch cho biết thao tác đã xảy ra, chưa tự chứng minh mã lỗi/mức lỗi. Ví dụ xóa hộp ngoài phạm vi không tự là E6; sửa yaw kèm đổi kích thước không tự thành hai lỗi. Audit phải nêu đúng frame/ID, bằng chứng, nguồn và lý do người kiểm xác nhận. Các ca chưa rõ sẽ hỏi Vinh hoặc ghi chờ phân xử.

Đầu ra: `r2_L4_K1.csv`, cờ kiểm và audit vòng 2 (`tac_gia=KHOI`, `nguoi_kiem=VINH`, `luot=2`), sau đó bàn giao **MANH kiểm K2 L4**. Bản K1 đã được xuất theo cập nhật ở đầu tài liệu; các ca còn khác nhận định chuyển K2 kiểm độc lập, chưa phải nghiệm thu cuối.
