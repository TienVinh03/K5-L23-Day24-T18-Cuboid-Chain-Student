# L1 · Đối chiếu bổ sung đúng 10 mẫu QC chính thức

Đã mở đủ QC01–QC10 trong qc5.csv bằng Top/Side và hai camera có hình chiếu rõ nhất (ảnh riêng local/L1_official_precheck). Hai ca 6735/6716 trùng mẫu bổ sung 12 hộp trước đó; tám ca còn lại đã xem thêm. Hash snapshot UTF-8 LF khớp mốc khóa và hash từng dòng QC: 402e3242ade0136db3874ab6983a21d6dc4ed1f8214495a68a906a655ca63a2f.

Kết quả bổ sung: **4 hộp giữ theo phần nhìn thấy, 6 hộp vẫn chờ xác minh**, chi tiết DUNG-L1-QC-official-second-look.csv. Không có lỗi mới đủ chắc để sửa khóa nhãn hoặc thêm audit; không đồng nghĩa 0 lỗi thực. Rà có AI hỗ trợ theo yêu cầu DUNG, chưa là ký QA.

Các ca pending gồm chiều dài/công năng minivan 6679, độ sâu sau xe gần 6689, công năng van 6763, toàn thân Truck xa 16166, phần bị che của 6716 và nền thật sau bụi của 6721. Không tự đoán công năng hoặc nâng/hạ theo percentile không tin cậy. Với 6721, nền script cắt thân xe nên cờ không chứng minh phải nâng hộp.

Không thay qc5.csv, quyết định Hold, hash khóa hoặc chữ ký của người khác. Các nhận xét bổ sung bàn giao QA để phân xử ca còn mơ hồ. Rà đủ mẫu L1 ở mức bằng chứng hiện có; nghiệm thu toàn nhóm vẫn chờ người QA xác nhận, quota frame khó Coach và giải quyết pending theo decision.md. Mẫu hộp không thay quét frame E5.

## Xác nhận của DUNG sau rà

DUNG xác nhận trực tiếp “6 ca kia chuẩn rồi mà”: 6679, 6689, 6763, 16166, 6716, 6721 đúng và giữ nguyên nhãn. Đã cập nhật sáu dòng tương ứng trong qc5.csv thành `dung`, `ambiguous_pending=no`, người kiểm DUNG; giữ nhận xét AI ban đầu làm lịch sử và nối xác nhận mới. Bảng second-look chuyển sáu ca sang confirmed_by_DUNG. Không tự tạo số đo mới hoặc sửa nhãn/hash khóa. Đoạn “không thay qc5.csv” phía trên là trạng thái trước xác nhận này.

Bàn giao MANH ký QA và cập nhật tổng hợp/decision theo đủ điều kiện toàn nhóm. Chưa ký thay QA hoặc tự chuyển Release; các báo cáo tổng hợp cũ cần tính lại từ qc5.csv đã nhận xác nhận người kiểm.
