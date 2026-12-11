# Bàn giao Mạnh · 11/12/2026

Hiện có **33/35 snapshot**: đủ20/20 vòng1, 13/15 vòng2. Mạnh đã xuất T L5, K1 L3 và K2 L4; các gói offline do Mạnh chọn đồng bộ sau. Các bản sau của thành viên được giữ nguyên; không nạp đè snapshot cũ lên công việc mới.

| Lượt của Mạnh | Đầu ra |
| --- | --- |
| T L5 vòng2 | 89 hộp; DUNG đã nhận và push K1 88 hộp, chờ VINH K2 |
| K1 L3 vòng2 | 93 hộp,87 trong50m; NAM đã báo trạng thái đồng bộ riêng, KHOI nhận K2 |
| K2 L4 vòng2 | 69 hộp từ K1 VINH71; sửa1 E1, xóa2 E6, giữ68 hộp; CSV/gói import, còn12 dòng chờ xác minh |

[Báo cáo K2 L4](MANH-L4-r2-K2.md) · [Gói import](imports/README.md) · [Báo cáo hai lượt trước](MANH-r2-review.md).

## Hai snapshot còn thiếu

| Tệp trong snapshots/ | Người phụ trách | Đầu vào đã có |
| --- | --- | --- |
| r2_L3_K2.csv | KHOI | r2_L3_K1.csv của MANH |
| r2_L5_K2.csv | VINH | r2_L5_K1.csv của DUNG |

## Phần còn lại

- L4 K2: đồng bộ gói khi tiện sau backup/đối chiếu bản mới, kiểm lại12 dòng pending và quétE5. Có snapshot K2 chưa đồng nghĩa nhãn đã khóa hay đạt QC5.
- QA lead MANH: chờ đủ năm bản K2 đã khóa và frame khó Coach; kiểm≥60 cuboid duy nhất,≥10 mỗi phần việc,≥6 từ frame khó, cóTruck/Bus/dải30–50m nếu có; quétít nhất5frame rồi điền haiCSV QC. Hiện chưa có kiểmQC thật, quyết địnhHold.
- Mạnh chờ K2 L5 độc lập để chốt cải thiện. Baseline vòng1 là42/127=3.31 E6/10hộp, giữ mục tiêu≤1.10/10; không tự kết luận cải thiện chỉ từ T.
- Nhóm/Coach còn phân xử các ca công năngvan/ego/occluded, chỉ định frame khó và cung cấp Gold; bốn CR đã được duyệt. NAM đo script, KHOI tổng hợp kết quả, VINH khóa nhãn/ghép PDF cuối. `present.pdf` hiện là bản tiến độ cũ.
- Mỗi thành viên tự nộp URL fork lên LMS/exit ticket theo Coach; có file trong Git không phải bằng chứng đã nộp.

Audit vòng1 giữ141 dòng; vòng2 có20 dòng tại mốc này, gồm3 K2 L4 mới của MANH. Những dòng pending không được tính thành lỗi xác nhận. CSV/gói import chưa phải xác nhận đã lưu CVAT.
