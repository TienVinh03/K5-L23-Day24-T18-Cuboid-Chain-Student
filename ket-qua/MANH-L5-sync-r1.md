# Mạnh · Tiếp nhận phản hồi K1 L5 · 11/12/2026

Đã pull hồ sơ Vinh ở commit `6f9c701`, lọc L5 trong `VINH-changes-r1.csv` và `VINH-pending-r1.csv`, áp dụng **35 thao tác đã xác nhận** và lưu lên [CVAT task 48/job 46](http://localhost:8080/tasks/48/jobs/46). Task hiện có **100 cuboid Shape**, 0 Track, 0 Tag. Người kiểm K1 theo lịch là **VINH**, người thao tác theo phản hồi là **MANH**, có AI hỗ trợ. Chưa thay xác nhận độc lập của Vinh và chưa thay lượt K2 của Dũng.

## Thao tác đã lưu

| Thao tác | Số ca | Kết quả |
| --- | ---: | --- |
| Xóa E6 | 28 | Cây, bụi, lan can/giá chống hoặc xe hai bánh không người theo phản hồi Vinh |
| Đảo hướng E1 | 5 | Nguồn 8637, 8645, 8658, 8662, 8674; giữ tâm/kích thước, yaw +π rồi chuẩn hóa |
| Đổi lớp và căn Truck | 1 | s04f08, nguồn 8673 → CVAT 8895; Car → Truck; căn toàn thân theo cam05/cam09 và điểm đúng độ sâu |
| Bổ sung Cyclist | 1 | s03f18, ID 8879; scooter giữa có người áo/mũ vàng, chắn gió xanh, khác hai scooter đã có hộp |

Tác giả có 127 hộp → K1 Vinh offline 99 hộp → sau hoàn tất hai lỗi còn mở có 100 hộp: 83 Car, 8 Cyclist, 7 Pedestrian, 2 Truck. R0 và bản T được giữ nguyên để so sánh chi phí và lỗi trước sửa.

| Frame | Số hộp hiện tại |
| --- | ---: |
| s01f30 | 7 |
| s03f18 | 25 |
| s04f08 | 17 |
| s05f05 | 23 |
| s05f29 | 20 |
| s05f38 | 8 |

## Hai lỗi xác nhận còn mở đã sửa

**Cyclist 8879, s03f18:** tâm `(-10.85,-2.07,-0.67)`, dài/rộng/cao `1.90×0.75×1.90 m`, yaw `1.40 rad`. Cam07/cam08 xác nhận người đang lái scooter giữa; hộp bao người và xe. Đầu scooter này hướng +y, ngược hai scooter gần, không sao chép hướng hộp bên cạnh. Có 621 điểm trong hộp; đáy −1,62 m, ước lượng mặt đường cục bộ −1,628 m. Các con số điểm/nền chỉ hỗ trợ kiểm hình học, không tự chứng nhận lớp hoặc hướng.

**Truck nguồn 8673, s04f08:** tâm `(14.28,14.85,-0.57)`, dài/rộng/cao `7.40×2.40×3.24 m`, yaw `1.47 rad`. Cam05/cam09 thấy cabin, thùng hàng kín, cửa sau; kiểm cụm đúng độ sâu để phân biệt xe với rào chắn phía trước. Có 890 điểm trong hộp; đáy −2,19 m, ước lượng nền −2,154 m. Đã đổi từ Car và căn cả thân/cabin; không chỉ đổi tên lớp.

Ảnh đối chiếu, điểm và gói nạp ở `local/vinh-feedback/`, được Git bỏ qua. PDF công khai chỉ dùng bảng/sơ đồ.

## 26 ứng viên còn chờ kiểm/phân xử

[MANH-L5-feedback-r1.csv](MANH-L5-feedback-r1.csv) giữ đủ **61 dòng phản hồi L5**: 33 thay đổi của Vinh + 28 dòng pending. Có 35 dòng `da_luu_CVAT`, 26 dòng `giu_nguyen_cho_K2_phan_xu`. 26 dòng này là nghi vấn, không cộng thành 26 lỗi đã xác nhận.

- Xe ego nguồn 8651, 8652, 8699, 8741: chờ quy tắc ego của nhóm/Coach.
- Người 8644: chờ phân xử bất nhất quy tắc `occluded` R-T18-01.
- Truck 8745 ở s05f05: phần đuôi ít bằng chứng, chưa chốt chiều dài toàn thân.
- Hai ca nghi thiếu bus/van ở s04f08/s05f38: cần xác minh khoảng cách và fit cụm riêng trước khi thêm.
- 18 hộp còn lại bị che, nằm sau cây/xe gần hoặc có cờ đáy chưa xác minh mặt đường: giữ nguyên để K2 đối chiếu đúng độ sâu; không xóa chỉ theo hình chiếu camera hoặc ít điểm.

Nguồn Vinh giữ nguyên trong hai CSV changes/pending; trạng thái nhận xử lý mới nằm trong CSV của Mạnh. Báo cáo Vinh có liên kết cập nhật để phân biệt lịch sử phát hiện với trạng thái hiện tại.

## Snapshot, ID và kiểm chứng

Import Datumaro 3D vào CVAT 2.82.0 cấp lại ID và làm tròn hình học/yaw đến hai chữ số thập phân. Đã đối chiếu bản trước nạp, nạp lại, đọc API máy chủ và kiểm đủ 100 hộp. ID CVAT hiện tại 8848–8947. Không coi ID nguồn cũ là ID đang hiển thị trên CVAT.

- [r1_L5_K1.csv](snapshots/r1_L5_K1.csv): giữ ID nguồn để nối audit/diff, ghi đúng hình học đã lưu. ID mới 8879 lấy từ CVAT thật.
- [L5_K1_id_map.csv](L5_K1_id_map.csv): ánh xạ từng `(frame,source_id)` sang ID CVAT hiện tại.
- SHA256 snapshot K1: `cfd647378d6557e401084c2b967429c0876078908be33342aed8d6b0d3f172b2`.
- [MANH-L5-sync-r1.json](MANH-L5-sync-r1.json): số hộp/lớp, hash, kiểm nền, số cờ và giới hạn. Chữ ký ID/frame/lớp/9 giá trị hình học/occluded khớp API: FNV32 `382831996` ở độ chính xác lưu 0,01 m/rad.
- Đối chiếu với K1 offline nguồn: sau chuẩn hóa làm tròn, chỉ nguồn 8673 đổi lớp/hình học, thêm đúng 8879; 98 hộp khác không đổi. Đã giữ nguyên R0/T và 55 dòng audit không thuộc phản hồi K1 L5.
- Audit vẫn 90 dòng; 35 dòng L5 của VINH được cập nhật thao tác thật của MANH. Hai lỗi E5/E4 đổi `da_sua` từ `khong` sang `co`; không tạo dòng lỗi trùng.
- Sáu luật chạy trên K1: 106 cờ, gồm R_CENTER 82, R_DAY 20, R_AXIS 4. Cyclist mới không có cờ. Truck 8673 còn R_CENTER do điểm phản hồi tập trung trên mặt thùng nhìn thấy; giữ tâm bao toàn thân đã đối chiếu cam05/cam09, không kéo tâm về trung vị một mặt. Các cờ còn lại chuyển K2 kiểm, không đồng nghĩa lỗi đã xác nhận.
- Bộ kiểm công cụ 18/18 đạt khi đặt `PYTHONUTF8=1` cho cả tiến trình con trên Windows. Lần chạy thiếu biến môi trường có lỗi encoding; đã chạy lại toàn bộ đạt. `labkit round-1` còn thiếu L1 K2 và L5 K2; chưa tuyên bố đã đạt checkpoint.

Khi Dũng nhận K2, dùng K1 mới và bảng nối ID. Kiểm 26 ứng viên cùng các cờ script; xuất `r1_L5_K2.csv` và ghi audit theo người kiểm DUNG. Vòng 2 cần guideline được duyệt và kết quả K2 vòng 1; không sao chép K1 sang tệp K2/r2 để điền đủ tên.
