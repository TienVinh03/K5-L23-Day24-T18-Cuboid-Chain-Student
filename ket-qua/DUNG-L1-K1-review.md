# L1 · Kiểm K1 bởi DUNG · 2026-12-10

Theo yêu cầu người dùng, dựng bản kiểm local từ Data-VF đã kiểm CRC và `snapshots/r1_L1_T.csv` của Vinh. Task 59/job 72 trên máy Dũng, tài khoản `manhdung28`; đây là cách bàn giao khác quy định máy tác giả trong RULES, cần nhóm/Coach xác nhận cách làm. Không tuyên bố đã sửa task 42 trên máy Vinh.

## Kết quả người kiểm xác nhận

- Đầu vào: 70 hộp/6 frame. Đầu ra `snapshots/r1_L1_K1.csv`: **65 hộp/6 frame**.
- So ID trước/sau: **6 hộp xóa, 9 hộp thay đổi, 1 Truck thêm; 55 hộp không đổi**. Không có Track/Tag hoặc góc nghiêng X/Y khi xuất.
- Audit `audit_log_r1.csv`: 15 dòng do DUNG xác nhận trong phiên kiểm, gồm **8 E1** (7 nặng, 1 chính), **6 E6 chính**, **1 E5 chính**. Audit hiện chỉ chứa phần L1/K1 này, chưa đại diện audit toàn nhóm.
- E1: s02f08 UI box 23/25/27; s03f07 box 40/45/46/48; s05f19 box 56. Mức dựa góc sửa ngắn nhất sau khi người kiểm xác nhận hướng sai; không lấy cờ PCA làm xác nhận ngược đầu.
- E6: s01f18 box 11 (Cyclist); s05f19 box 60/61 (Cyclist), 62 (lớp trước thực tế là Car); s05f39 box 67/68 (Car). Người kiểm xác nhận hộp thừa và xóa.
- E5: s05f19 thêm Truck ID 16166, tâm cách Ego **44,92 m**, mức chính (>30–50 m).
- Có dịch tâm s05f19 UI box 54 (source ID 6719), ngoài các lỗi người kiểm nhắn. Giữ thay đổi đã lưu nhưng chưa tự gán mã lỗi khi chưa có xác nhận. Các box 23/25/27/46 cũng có thay đổi hình học kèm yaw; chưa tự gán thêm E2/E3/E7.

## ID và bàn giao

CVAT local cấp ID khác máy Vinh. `L1_K1_id_map.csv` nối frame + ID nguồn với ID local. Snapshot K1 đã đưa ID của hộp kế thừa về ID nguồn để audit lượt 2 nối đúng snapshot T; hộp mới giữ ID 16166. Bản xuất API nguyên trạng giữ riêng ở `local/L1_K1_current.csv`; ánh xạ ID không sửa nhãn trong CVAT. Khi xuất tiếp từ task local cần áp dụng ánh xạ này, không so trực tiếp ID khác máy.

Script toàn nhóm sinh 73 cờ trên bản T (61 R_CENTER, 9 R_DAY, 2 R_AXIS, 1 R_SIZE). Đây là cờ ứng viên, không phải 73 lỗi xác nhận. PCA không phát hiện đầu/đuôi 180°; trung vị điểm có thể lệch do chỉ thấy một mặt. Các cờ chưa xác minh không được ghi thành lỗi audit. E5 mới không có ID trong snapshot T, nên không đưa vào mẫu số recall của lỗi có hộp để tránh kết luận sai về script.

Nam là K2 L1 vòng 1. Chưa có `r1_L1_K2.csv`, kết quả vòng 2 hay QC5; không coi việc xuất K1 là nghiệm thu lô.
