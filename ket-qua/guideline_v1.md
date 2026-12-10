# Guideline v1 · T18 · Bản chuẩn bị

**Trạng thái chờ duyệt.** Bản này giữ nội dung baseline v0 hiện có. Cả bốn đề xuất trong cr_form.csv đang cho_duyet và chưa có người duyệt. Chưa xác nhận guideline dùng cho vòng 2. Phạm vi ban đầu: vật trong 50 m (`sqrt(x²+y²)`), cuboid Shape; 5 lớp Car, Truck, Bus, Pedestrian, Cyclist. Nguồn: `docs/lab-day24.html` §5 T1, §8.1; `RUBRIC.md`. Bảng dưới là bản một trang nội dung; các điểm chờ chốt phải ghi phân xử, không tự suy diễn.

| Rule ID | Tiêu chí và thao tác kiểm |
| --- | --- |
| R-T18-01 | **Che khuất:** Day 13 §2.7: bật `occluded` khi vật bị vật khác che một phần; không dùng số điểm để suy thuộc tính. Day 24 §8.1 nhắc 15–20% cho E8, nhưng Day 13 dùng mức này cho vật thưa điểm (§2.6). Chờ nhóm/Coach phân xử bất nhất này trước khi chốt v0; ghi bằng chứng camera/LiDAR cho mỗi ca. |
| R-T18-02 | **Thưa điểm / có thật / thiếu vật:** Day 13: thấy khoảng 15–20% thể tích thì vẽ; ít hơn chỉ vẽ khi camera/hình dạng đủ cơ sở. Dưới 5 điểm là cờ E6, không tự xóa. Quét đủ 6 frame/phần việc tìm vật thiếu trong 50 m: E5 nặng ≤30 m, chính >30–50 m. Không đủ bằng chứng: ghi chờ phân xử. |
| R-T18-03 | **Hướng đầu:** đối chiếu đèn, cabin và đầu/đuôi trên camera. Góc lệch lấy theo vòng tròn: `d = abs((yaw - yaw_đúng + 180) % 360 - 180)` độ; đạt khi d≤30°, E1 chính khi 30°<d≤90°, nặng khi d>90°. Trục cụm điểm không phân biệt được đầu/đuôi 180°. |
| R-T18-04 | **Đáy:** đo `z - h/2` với mặt đường cục bộ ở Side/Front; sai lệch tuyệt đối >0,30 m là E2 chính. Di chuyển cả hộp nếu kích thước đang đúng; ghi sai lệch theo mét. Ngưỡng này là mã lỗi audit; mục tiêu điểm Gold trung bình ≤0,20 m là chỉ số khác. |
| R-T18-05 | **Lớp theo Day 13 §1:** bán tải/van chở hàng → Truck; van/minivan/SUV chở người → Car; minibus chở khách → Bus. Người dắt xe → Pedestrian; đang lái/ngồi trên xe hai bánh → Cyclist (hộp gồm người và xe); xe hai bánh không người không vẽ. Ghi lớp trước→sau và bằng chứng camera; E4 chính, Pedestrian↔Cyclist nặng. Ca không rõ công năng: hỏi Coach. |
| R-T18-06 | **Kích thước:** kiểm Top/Side/Front; dài/rộng/cao lệch >15% so với vật hoặc ngoài Bảng 4.3 là E3 chính. Ghi chiều và giá trị trước→sau. Dải starter có dung sai ±15% chỉ là cờ kiểm, không thay phép đo vật thật. |
| R-T18-07 | **Tâm:** đối chiếu cụm điểm ở các view, lệch rõ (dấu hiệu >0,30 m) cần kiểm E7 chính; không dịch tâm chỉ vì thấy một mặt của vật. Với Gold, E7 chính thức là cặp ghép có BEV-IoU trong [0,50; 0,70), không tự tính IoU Gold khi chưa có Gold. |

**Mã lỗi:** E1 sai hướng (chính/nặng theo R03); E2 sai đáy (chính); E3 sai kích thước (chính); E4 sai lớp (chính, Pedestrian↔Cyclist nặng); E5 thiếu vật (nặng ≤30 m, chính >30–50 m); E6 hộp ma (chính, cần xác minh); E7 lệch tâm (chính); E8 che khuất (nhẹ). Chưa thêm E9/E10.

**Bàn giao:** lưu → xuất snapshot đúng lượt → ghi audit frame/box ID, mã lỗi, mức `nang/chinh/nhe`, nguồn PL/T/K1, Rule ID và bằng chứng đo được → chuyển máy. Giữ r0 và ID. Chỉ áp dụng thay đổi có `da_duyet` và người duyệt trong `cr_form.csv`; ghi mã đề xuất ở changelog v1. Thử trên 2 frame trước khi chốt v0; kết quả thử hiện chưa có.

## Changelog chuẩn bị vòng 2

| Mã đề xuất | Nội dung | Trạng thái | Áp dụng |
| --- | --- | --- | --- |
| ĐX-T18-01 | Kiểm hộp trên cây/lan can/ego | cho_duyet | Chờ duyệt |
| ĐX-T18-02 | Kiểm đầu/đuôi qua camera khi bàn giao | cho_duyet | Chờ duyệt |
| ĐX-T18-03 | Kiểm lớp xe lớn và người đi xe | cho_duyet | Chờ duyệt |
| ĐX-T18-04 | Kiểm Side/Front và đáy với nền cục bộ trước bàn giao | cho_duyet | Chờ duyệt |

Đơn đổi yêu cầu phút 145 của Coach chưa có trong hồ sơ. Bất nhất R-T18-01 tiếp tục chờ phân xử. Khi có duyệt, ghi người duyệt và mã đề xuất tương ứng cho từng thay đổi trước khi khóa v1.
