# VINH · K2 L5 vòng 2 · Đã xuất snapshot

Ngày 11/12/2026. VINH đã rà/sửa và Save trên task45/job45. AI hỗ trợ xuất, nối ID, đối chiếu dữ liệu và hoàn thiện hồ sơ theo yêu cầu lead. Đầu ra [r2_L5_K2.csv](snapshots/r2_L5_K2.csv) **91 hộp / 6 frame**, đều trong 50 m. Bản xuất khớp bản kiểm sau khôi phục, khóa tại `1e2a0757b7fc8ed403594ae1711359329e18b775`; [metadata](L5_r2_K2_checks.json). Đây là snapshot K2 cho QC, không phải quyết định Release.

- Đầu vào lúc tạo task là 88 hộp K1 DUNG tại commit 26a23b5. So ID: 51 sửa, 4 thêm, 1 xóa, 36 giữ nguyên; không coi mọi thao tác là lỗi audit. [Bảng thay đổi](L5_r2_K2_changes.csv).
- VINH khôi phục Car s05f05 nguồn8690 bằng local7042; tâm mới 49,897 m, nối lại ID nguồn và không cộng E5/E6 do đổi ID. 90 hộp khác không đổi trong lần khôi phục. Local7014 là ID cũ; số7000 từng hỏi là nhầm.
- Hai hộp mới7038/7039 khôi phục nguồn8685/8711 đã bị xóa theo phản hồi AI vòng1; đã rút hai kết luận E6, giữ nguyên snapshot lịch sử. Không quy thành thiếu mới do MANH.
- Hai E5 mới7040 (Car,9,45m,nặng) và7041 (Truck,39,08m,chính) đã ghi audit lượt3 theo quyết định VINH thêm. Hình học/đầu đuôi/occluded còn giới hạn, không tự cộng thêm E2/E3/E8.
- Nguồn8741 bị xóa là ego: ghi quyết định phạm vi còn mở, không ghi E6. Hai thay đổi z K1 DUNG push sau tạo task (8615/16266) khác bản VINH đã Save; giữ dữ liệu reviewer đã lưu, không tự trộn hoặc khẳng định bên nào đúng khi chưa đo nền cục bộ.
- Cổng script:83 cờ (75 R_CENTER,6 R_DAY,2 R_AXIS). [Các ca chờ](L5_r2_K2_pending.csv). QC độc lập toàn nhóm đã rà60 hộp, giữ Hold vì thiếu frame khó và còn mơ hồ; xem decision.md. Việc xuất snapshot không đóng các ca này hoặc giả đồng bộ máy MANH.

Ảnh/point cloud/backup chỉ ở local, không đưa lên Git. Task riêng trên máy Vinh theo yêu cầu lead; chưa tự ghi Coach đã duyệt ngoại lệ quy trình dùng task khác máy tác giả. Nguồn gốc và hash lúc tạo task giữ ở VINH-L5-K2-setup.json.

## Rà thêm hai ca khác bản K1 mới

Đã xem lại cam09/cam05 và Top/Side/Front trên chính K2 đã khóa cho s01f30/8615 và16266; ảnh chỉ ở `local/submission-check/priority-L5/`. Đây là hai ca ưu tiên ngoài mẫu60, không cộng vào mẫu hoặc thay quota frame khó.

- **8615:** cụm điểm có cấu trúc Car sau dải cây. Đáy K2 khoảng−1,841 m; các điểm thấp khoảng−2,2 m chủ yếu nằm ngoài footprint, phía làn/vùng cây bên cạnh. Chưa chứng minh đó là nền tại bánh xe, nên không chép thao tác hạ z K1 mới chỉ để khớp percentile. Giữ nhãn VINH; nền ngay bánh và occluded còn cần xác minh.
- **16266:** có hình dạng pickup/Truck và điểm cabin/thùng; đáy K2 khoảng−1,893 m, có điểm thấp gần−1,9 m. Nâng theo K1 mới làm đáy lên khoảng−1,589 m, có nguy cơ cắt các điểm thấp của xe. Giữ nhãn VINH; không coi nền−1,59 m từ heuristic là ground truth. Chưa chốt sai số đáy thật vì bánh bị cây che.

Hai quan sát hỗ trợ quyết định không trộn nhãn theo commit mới hơn; chưa đóng E2 bằng phép đo nền chắc chắn và chưa ghi hai ca là cờ nhầm đã xác minh toàn bộ.

## Cập nhật nhóm trong lúc tổng hợp

Đã ghép commit0316f7b của DUNG: K1 nguồn8664 sửa z/h; DUNG xác nhận giữ8665. K2 của VINH đã có hình học8664 riêng (z−1,333871; h1,847743), không bị chép đè. Snapshot khóa1e2a075 giữ nguyên. Audit mới8664 được giữ nguyên nguồn/lượt, nâng tổng audit vòng2 lên30 và đo lại script trên K1 cập nhật. Số hiện hành:9/25 recall,9/697 precision tối thiểu. DUNG chưa ký mẫu QC5 L1; không ghi như đã kiểm thay.
