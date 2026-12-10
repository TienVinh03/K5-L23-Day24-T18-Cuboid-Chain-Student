# Bàn giao của Mạnh · 11/12/2026

L5 đã đồng bộ phản hồi K1 và sửa hai lỗi xác nhận còn mở, lưu 100 Shape ở task 48/job 46. [Báo cáo đồng bộ](MANH-L5-sync-r1.md). Bộ hồ sơ có **18/35 snapshot**; còn thiếu **17**, giảm từ danh sách cũ 21 sau khi nhận thêm tệp của nhóm. Đây chưa phải bộ output đủ để nghiệm thu bài lab.

## Snapshot thiếu, người phụ trách

Các tệp dưới đây đều nằm trong `ket-qua/snapshots/`. Người phụ trách theo lịch, không phải tên người đang thao tác máy.

| Tệp thiếu | Người xuất sau lượt của mình | Đầu vào phải nhận trước |
| --- | --- | --- |
| r1_L1_K2.csv | NAM | r1_L1_K1 |
| r1_L5_K2.csv | DUNG | K1 L5 mới, 100 hộp và bảng nối ID |
| r2_L1_T.csv | VINH | r1_L1_K2 + guideline vòng 2 được duyệt |
| r2_L1_K1.csv | NAM | r2_L1_T |
| r2_L1_K2.csv | DUNG | r2_L1_K1 |
| r2_L2_T.csv | DUNG | r1_L2_K2 + guideline vòng 2 được duyệt |
| r2_L2_K1.csv | KHOI | r2_L2_T |
| r2_L2_K2.csv | NAM | r2_L2_K1 |
| r2_L3_T.csv | NAM | r1_L3_K2 đã đồng bộ + guideline được duyệt |
| r2_L3_K1.csv | MANH | r2_L3_T |
| r2_L3_K2.csv | KHOI | r2_L3_K1 |
| r2_L4_T.csv | KHOI | r1_L4_K2 đã đồng bộ + guideline được duyệt |
| r2_L4_K1.csv | VINH | r2_L4_T |
| r2_L4_K2.csv | MANH | r2_L4_K1 |
| r2_L5_T.csv | MANH | r1_L5_K2 DUNG + guideline được duyệt |
| r2_L5_K1.csv | DUNG | r2_L5_T |
| r2_L5_K2.csv | VINH | r2_L5_K1 |

Có tệp chưa đồng nghĩa đã kiểm trên CVAT: L3 K2 và L4 K1 của Mạnh là các bản sửa offline cần đồng bộ máy tác giả; L4 K2 Vinh cũng đang offline. K1 L2 Nam có nội dung giống T, cần xác nhận đã kiểm. Không ghi xác nhận của người khác thay họ.

## Phần Mạnh còn phải làm khi có đầu vào

Ba lượt vòng 2: T L5, K1 L3 và K2 L4 như bảng trên; lưu task, chạy script, ghi audit và xuất đúng từng lượt. Baseline E6 L5 hiện 28/127 hộp T; mục tiêu trước vòng 2 ≤1,10 E6/10 hộp. Cập nhật baseline nếu K2 Dũng có thêm lỗi xác nhận trước khi khóa vòng 1.

QA: cần đủ năm `r2_L<n>_K2.csv` đã khóa, guideline v1 được duyệt và frame khó Coach chỉ định. Khi đó chạy `scripts/qc_sample.py`, lấy ≥60 cuboid, ≥10 mỗi phần việc, ≥6 từ frame khó; kiểm và điền `qc5.csv`, quét ít nhất năm frame vào `qc5-frames.csv`, rồi cập nhật quyết định và slide 5. Hai CSV hiện chỉ có header, chưa có kiểm QC5 thật; [decision.md](decision.md) vẫn **Hold**.

## Các đầu ra còn thiếu nội dung thực tế

| Output/việc | Người phụ trách | Trạng thái phải bổ sung |
| --- | --- | --- |
| Duyệt ít nhất một CR, guideline v1, đơn đổi yêu cầu và frame khó | DUNG + Coach; VINH điều phối | Bốn CR đều chờ duyệt; chưa có phê duyệt/đơn/frame khó trong hồ sơ |
| audit_log_r2.csv | Cả nhóm; KHOI gom | Chưa có dòng sự kiện vòng 2 |
| script_report.md và đánh giá vòng 2 | NAM | Vòng 1 đã chạy đủ 10 T/K1; vòng 2 chưa có đầu vào |
| member_report_v1.md | KHOI + từng thành viên | Chưa có kết quả vòng 2, chưa chứng minh cải thiện |
| qc5.csv, qc5-frames.csv, decision.md | MANH + người kiểm được phân | Chờ nhãn cuối, chưa có mẫu đã kiểm |
| gold_report.md | VINH + Coach | Chưa có bảng số Gold; không tự tạo F1/IoU |
| present.pdf | VINH ghép; MANH đã cập nhật 5 slide tiến độ | Có PDF 5 trang số liệu hiện có, còn thiếu kết quả vòng 2/QC5/Gold |
| Fork/Level, quyền nhóm và nộp LMS | VINH; mỗi người tự nộp | Chưa có bằng chứng hoàn tất LMS/Level đúng mẫu tên fork |

Phiếu cá nhân và đáp án exit ticket của Mạnh đã có trong `ngay-24/phieu-ca-nhan.md`; việc Coach thu/nộp riêng không được suy ra từ có tệp. Không tự ghi duyệt của Coach, kết quả kiểm của thành viên khác hoặc dữ liệu Gold để điền đủ hồ sơ.

## Kiểm tra đã thực hiện

- 100 hộp K1 L5 khớp API CVAT; có snapshot, bảng nối ID và SHA256.
- 61 dòng nhận phản hồi L5: 35 thao tác đã lưu, 26 ứng viên giữ nguyên chờ kiểm/phân xử.
- 18/18 unit tests đạt với `PYTHONUTF8=1`.
- Evaluator vòng 1: đủ 10/10 T/K1, 75 lỗi có hộp đối chiếu, khớp 16, 860 cờ, 15 E5 ngoài mẫu hộp. [Số đo](script_eval_r1.json).
- `labkit round-1/qc/submit` chưa đạt vì thiếu đúng các snapshot ở trên; checker hình thức không chứng nhận chất lượng hoặc đã nộp LMS.
