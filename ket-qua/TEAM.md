**Nguồn số hiện hành:** [submission-readiness.md](submission-readiness.md), [decision.md](decision.md), [member_report_v1.md](member_report_v1.md). Các mốc cũ phía dưới giữ dấu vết tiến trình.

# TEAM · Day 24 · T18

- Mã nhóm: T18 (theo tên repo, cần đối chiếu mã Coach cấp).
- Tên repo hiện tại được lead xác nhận đúng và giữ nguyên; không đổi tên hoặc suy Level từ chuỗi L23.
- Lead: Vũ Tiến Vinh.
- SEED: `T18` (lead cung cấp; giữ nguyên dạng chuỗi).
- Dữ liệu: dùng bản Data-VF đã giải nén từ Day 13, đã đối chiếu đủ 2.405 tệp khớp kích thước và CRC32 với ZIP trong Downloads; đã chép vào `data/Data-VF/`. ZIP vẫn có mật khẩu, không cần giải mã để dùng bản dữ liệu khớp này.
- Trạng thái hiện hành: **35/35 snapshot** (20 vòng1,15 vòng2), audit hoạt động **139/41 dòng**, 4/4 đề xuất duyệt. Đủ5 K2 khóa tại `1e2a075`; QC rà AI60 hộp/5frame, còn32 hộp/2ca quét chờ; **Hold**, chưa ký QA/Gold. Xem [quyết định](decision.md), [hồ sơ nộp](submission-readiness.md). MANH đã ký nhận K2 L4 ứng viên v2 (76 hộp, tệp `_v2`), chờ lead khóa lại; v1 khóa vẫn 69 hộp.
- Môi trường máy Vinh: CVAT và SDK cùng phiên bản `2.74.1`; theo lead, Coach cho phép dùng bản này thay yêu cầu tối thiểu 2.83 trong tài liệu gốc. Dùng Python trong `.venv/` cho công cụ Day 24; PointPillars dùng môi trường Day 14 đã kiểm tra.
- Căn cứ: `README.md`, `docs/lab-day24.html`, `RULES.md`, `RUBRIC.md`, `SUBMISSION.md` và `scripts/session.py`.

## Tiến độ vòng 1 · 11/12/2026

| Phần việc | Bản T | K1 | K2 | Việc còn chờ |
| --- | ---: | --- | --- | --- |
| L1 · VINH | 70 hộp | DUNG: 65 hộp | NAM: 64 hộp | Vòng 2 đủ T/K1/K2, mỗi bản 65 hộp. DUNG K2 sửa hướng 6744, ghi 1 E1; xem [DUNG-L1-r2-K2.md](DUNG-L1-r2-K2.md). |
| L2 · DUNG | 95 hộp | NAM: 95 hộp (chuyển tiếp), đã ghép 16 dòng audit K1 | KHOI: 95 hộp, 13 dòng audit K2 | Vòng 2 có T/K1 95 hộp và NAM K2 96 hộp; xem [NAM-L2-r2-K2.md](NAM-L2-r2-K2.md). |
| L3 · NAM | 80 hộp | KHOI: 93 hộp | MANH: 92 hộp, bản sửa offline | Vòng2 đã đủ T92, K1/K2 cùng93 hộp (87 trong50m); KHOI đã ghi5 E2 tại K2. Đồng bộ máy tác giả vẫn cần xác nhận. Xem [báo cáo vòng 2 Mạnh](MANH-r2-review.md). |
| L4 · KHOI | 85 hộp | MANH: 84 hộp, bản sửa offline | VINH: 84 hộp, bản sửa offline | Vòng 2: KHOI T79 → VINH K1 71 → MANH K2: v1 khóa 69 hộp (rà nhanh). Ứng viên v2 76 hộp đã kiểm tiếp đủ 12/12 ca chờ, thêm 11 dòng audit; MANH đã ký nhận, chưa đồng bộ CVAT, chờ lead khóa lại và rà lại mẫu QC5 L4. [Bàn giao K2](MANH-L4-r2-K2.md). |
| L5 · MANH | 127 hộp | VINH: 100 hộp; MANH đã đồng bộ CVAT | DUNG: 88 hộp, đủ K2 vòng 1 | Vòng 2 có MANH T 89 hộp và DUNG K1 88 hộp; VINH đã xuất K2 91 hộp, đang Hold chờ QC/phân xử. Xem [DUNG-L5-r2-K1.md](DUNG-L5-r2-K1.md). |

**Phản hồi mới của Vinh:** [báo cáo K1 L5/K2 L4](VINH-review-r1.md), [35 thao tác sửa](VINH-changes-r1.csv), [2 lỗi xác nhận chưa sửa và 44 ca nghi vấn](VINH-pending-r1.csv), [kết quả kiểm tra](VINH-test-r1.json). K1 L5 gồm xóa 28 hộp và đảo hướng 5 hộp; K2 L4 đảo hướng 2 hộp. Đây là hồ sơ phát hiện offline có AI hỗ trợ. Riêng L5 đã được MANH tiếp nhận và đồng bộ CVAT theo [báo cáo nhận phản hồi](MANH-L5-sync-r1.md); L4 vẫn chờ máy tác giả. Chưa có xác nhận nghiệm thu độc lập của Vinh.

**Mạnh đã tiếp nhận L5:** đã pull commit `6f9c701`, áp dụng 28 xóa + 5 đảo hướng, thêm scooter `8879` ở `s03f18`, đổi/căn Truck nguồn `8673` ở `s04f08`, lưu CVAT và đối chiếu đủ 100 Shape. [61 dòng phản hồi](MANH-L5-feedback-r1.csv) gồm 35 thao tác đã lưu và 26 ca nghi vấn tại mốc bàn giao K1. Người kiểm theo lịch vẫn là VINH, người thao tác là MANH. [Bảng nối ID nguồn → CVAT](L5_K1_id_map.csv). R0/T giữ nguyên; sau đó DUNG đã bàn giao K2 vòng 1 gồm 88 hộp, xem [DUNG-L5-K2-review.md](DUNG-L5-K2-review.md). MANH đã tiếp nhận làm T vòng 2 offline, xem [báo cáo mới](MANH-r2-review.md).

Audit hoạt động hiện139 dòng vòng1 và41 dòng vòng2 (gồm 11 dòng K2 L4 ứng viên v2); hai E6 được rút có lưu lịch sử. Đã đủ35 snapshot, trong đó K2 L3 của KHOI và K2 L5 của VINH đã có. Các đoạn mô tả kiểm offline phía trên giữ lịch sử, không thay quyết định Hold hiện hành.

## Thành viên và trách nhiệm

Thứ tự cố định dùng khi sinh lịch: **VINH DUNG NAM KHOI MANH**. Bí danh dùng trong lịch, audit và báo cáo lỗi; bảng này dùng để đối chiếu người phụ trách.

| Bí danh | Thành viên | Trách nhiệm chính | Đầu ra phụ trách trong `ket-qua/` |
| --- | --- | --- | --- |
| VINH | Vũ Tiến Vinh | Lead: nhận frame/SEED, điều phối, thống nhất cấu hình pre-label, khóa phiên bản, tổng hợp và bàn giao | `TEAM.md`, `session.md`, `schedule.csv`, `schedule_r2.csv`, tổng hợp `gold_report.md`, ghép `present.pdf`, kiểm hồ sơ Git |
| DUNG | Nguyễn Mạnh Dũng | Guideline owner: thống nhất tiêu chí và E1–E8, gom đề xuất, làm việc với Coach về phê duyệt | `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` |
| NAM | Vũ Hoàng Nam | Script lead: tích hợp luật, hướng dẫn chạy cổng QC, đo script ở hai vòng | `checks.py`, `script_report.md`, kết quả chạy `script_eval.py` |
| KHOI | Lê Văn Khởi | Audit lead: gom nhật ký và snapshot, kiểm frame/ID, phân tích lỗi và cải thiện | `audit_log_r1.csv`, `audit_log_r2.csv`, `snapshots/`, `member_report_v0.md`, `member_report_v1.md` |
| MANH | Hoàng Quốc Mạnh | QA lead: lập mẫu toàn nhóm, chia quét frame tìm vật thiếu, tổng hợp căn cứ quyết định | `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf` |

Vai phụ trách là công việc bổ sung. **Cả năm người đều gán nhãn, làm K1, làm K2 ở cả hai vòng**, tự xuất snapshot sau lượt mình làm và ghi audit ngay khi kiểm. Khởi gom hồ sơ, không làm thay nhật ký của mọi người. Vinh kiểm bàn giao, không thay quyền duyệt thay đổi guideline của Coach.

## Lịch chuyền hai vòng

T là tác giả, K1/K2 là hai người kiểm khác tác giả. Mỗi phần việc có 6 frame riêng, tổng nhóm 30 frame. Theo yêu cầu lead, 30 frame được chọn ngẫu nhiên từ bộ 300 frame bằng `random.Random('T18').sample(...)`, không phải danh sách Coach cấp. Xem frame cụ thể và SHA256 trong `ket-qua/session.md`; giữ nguyên thứ tự khi chạy công cụ.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | VINH | DUNG | NAM | NAM | DUNG |
| L2 | DUNG | NAM | KHOI | KHOI | NAM |
| L3 | NAM | KHOI | MANH | MANH | KHOI |
| L4 | KHOI | MANH | VINH | VINH | MANH |
| L5 | MANH | VINH | DUNG | DUNG | VINH |

| Thành viên | T cả hai vòng | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| VINH | L1 | L5 | L4 | L4 | L5 |
| DUNG | L2 | L1 | L5 | L5 | L1 |
| NAM | L3 | L2 | L1 | L1 | L2 |
| KHOI | L4 | L3 | L2 | L2 | L3 |
| MANH | L5 | L4 | L3 | L3 | L4 |

K1 rồi K2 sang máy tác giả để kiểm trên task CVAT local tại máy đó; không chuyển task sang máy khác. Vòng 2 bắt đầu từ bản K2 vòng 1, giữ tác giả/frame và đảo K1/K2.

Danh sách thật đã lưu vào `local/frames.txt`, kèm `local/frames_L1.txt` đến `frames_L5.txt` và bản ánh xạ nguồn `local/frame_selection.json`. Hai lệnh sau đã được dùng để sinh lịch; có thể chạy lại tại gốc repo với cùng danh sách:

```powershell
python scripts/session.py local/frames.txt VINH DUNG NAM KHOI MANH --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt VINH DUNG NAM KHOI MANH --round 2 --out ket-qua/schedule_r2.csv
```

Đã ghi SEED `T18` do lead cung cấp, SHA256 công cụ in ra và danh sách frame vào `session.md`. Máy tác giả và task ID sẽ điền khi tạo task CVAT. Không dùng frame giả để điền hồ sơ.

## Mốc làm việc và điều kiện bàn giao

Lịch dưới là lịch mẫu 240 phút của repo, không xác nhận giờ học thực tế của lớp.

| Mốc mẫu | Việc phải xong | Người điều phối |
| --- | --- | --- |
| 14:00–14:30 | Nhận frame/SEED, lập lịch; guideline v0 tối đa 1 trang, ít nhất 5 Rule ID đo được; thống nhất E1–E8 | Vinh + Dũng; cả nhóm góp tiêu chí |
| 14:30–14:45 | Chọn chung cấu hình PointPillars theo hướng dẫn; mỗi người tạo/mở task đúng 6 frame, nạp pre-label và giữ r0 | Mỗi tác giả; Vinh điều phối |
| 14:45–15:30 | Vòng 1: T → K1 → K2, mỗi lượt 15 phút; xuất ngay sau lưu, trước khi chuyền máy | Cả nhóm; Khởi kiểm đủ hồ sơ |
| 15:30–16:05 | Hoàn thành ít nhất 6 luật, chạy đánh giá trên mọi phần việc, ghi precision/recall và ví dụ kiểm chứng | Nam tích hợp; cả nhóm góp luật/ca kiểm |
| 16:05–16:25 | Báo cáo điểm yếu có số; mỗi người chốt một hành động và mục tiêu trước vòng 2; gửi ít nhất 3 đề xuất, Coach duyệt ít nhất 1 | Khởi + Dũng |
| 16:25–16:30 | Nhận đơn đổi yêu cầu của Coach; cập nhật guideline/script đã được duyệt và đổi lịch K1/K2 | Dũng + Nam + Vinh |
| 16:30–17:10 | Vòng 2: ba lượt, chạy script trước mỗi lần chuyền; sửa cờ hoặc ghi lý do giữ lại | Cả nhóm; Nam hỗ trợ cổng QC |
| 17:10–17:20 | Khóa bản v1 và mốc commit, kiểm mẫu cuboid và quét frame, ghi quyết định có căn cứ | Mạnh chủ trì; cả nhóm kiểm mẫu |
| 17:20–17:35 | Ghi số Coach chiếu từ Gold, bổ sung 3 nhận xét có số; không đưa Gold gốc lên fork | Vinh tổng hợp; cả nhóm đối chiếu |
| 17:35–18:00 | Trình bày, đủ PDF 5 slide, mỗi người làm exit ticket 3 câu | Vinh ghép bài; mỗi người nộp phần mình |

## Chia sprint script

Ba luật starter là `R_DAY`, `R_SIZE`, `R_PTS`. Nhóm cần thêm ít nhất ba hàm `rule_*`; chọn luật từ lỗi thật vòng 1, không chốt ngưỡng chỉ để đủ số luật.

| Thành viên | Phần đóng góp trong sprint |
| --- | --- |
| NAM | Tích hợp `checks.py`; phụ trách một luật mới phát hiện hộp trùng/chồng lấn; chạy `script_eval.py` hai vòng và viết báo cáo |
| DUNG | Phụ trách một luật mới gắn cờ hướng trục hộp không khớp cụm điểm; ghi rõ kiểm trục không đủ phân biệt đầu/đuôi 180°, vẫn phải xem camera |
| KHOI | Phụ trách một luật mới gắn cờ tâm hộp lệch cụm điểm; kiểm liên kết audit với đúng frame/box ID/snapshot |
| MANH | Đối chiếu cờ với CVAT local và dữ liệu điểm; gom ca đúng, ca nhầm và nguyên nhân, hỗ trợ kiểm chứng từng luật mới |
| VINH | Kiểm luật khớp guideline đã duyệt, cơ sở tính chỉ số và khả năng chạy ở máy tác giả; hỗ trợ ca khó và tích hợp |

Các luật mới ở trên là hướng triển khai ban đầu, có thể thay bằng luật hữu ích hơn theo audit. Cờ là yêu cầu xem lại, không tự kết luận nhãn sai. Mỗi luật mới cần ví dụ bắt đúng; nếu dùng ca tự tạo thì ghi riêng ngoài số đo thực tế.

Đo bằng `scripts/script_eval.py` trên snapshot T và K1 trước lượt kiểm tương ứng của mọi phần việc. Không dùng bản K2 đã sửa để đo lỗi audit. Báo tử số/mẫu số, recall/precision theo mã lỗi, số cờ và precision theo luật; giữ `null` và giải thích khi mẫu số bằng 0. Cờ không khớp audit cần kiểm lại trước khi gọi là cờ nhầm.

## QC5 và cải thiện cá nhân

- Mạnh lập mẫu từ đúng các tệp `r2_L<n>_K2.csv` đã khóa: ít nhất 60 cuboid duy nhất trong 50 m, ít nhất 10 mỗi phần việc, ít nhất 6 thuộc frame khó Coach chỉ định, có Truck/Bus nếu có và có dải trên 30–50 m nếu có. Bốc ngẫu nhiên trong từng nhóm mẫu và ghi seed.
- Mục tiêu chia kiểm ban đầu là 12 hộp mỗi phần việc: Dũng kiểm L1, Nam kiểm L2, Khởi kiểm L3, Mạnh kiểm L4, Vinh kiểm L5. Mạnh điều chỉnh để đủ các hạn ngạch trên; nếu không đủ hộp thì ghi thiếu và trao đổi Coach, không tạo hộp hoặc lặp mẫu để đủ số.
- Chốt trước ít nhất 1 frame mỗi phần việc để quét vật chưa có hộp, ưu tiên cả frame thưa/rỗng; chia người kiểm theo bảng trên và ghi `qc5-frames.csv` riêng.
- Xác minh phạm vi trước; phạm vi chưa rõ thì Hold. Khi đã xác minh: có lỗi nặng trong mẫu hoặc E5 nặng đã xác minh khi quét thì Rework; số liệu mâu thuẫn/thiếu thông tin hoặc thiếu hạn ngạch thì Hold; lỗi chính >5% số hộp kiểm thì Rework; quét chưa đủ hoặc còn ca chờ phân xử thì Hold; còn lại mới Release. Với đủ 60 mẫu và các điều kiện khác đạt: 3 lỗi chính là 5%, 4 lỗi chính vượt ngưỡng.
- Mỗi người tự chọn một điểm yếu từ số vòng 1, một hành động và một mục tiêu khác số ban đầu, chốt trước vòng 2. Khởi gom số trước/sau trên cùng định nghĩa, đơn vị và cơ sở so sánh; không gán trước điểm yếu cho ai khi chưa có dữ liệu.
- Mức đạt cá nhân = `(số vòng 2 - số vòng 1) / (mục tiêu - số vòng 1)`, chặn trong [0, 1]. Giữ nguyên/xấu đi/thiếu số so được tính 0; điểm cải thiện nhóm = 7 × trung bình mức đạt của đủ 5 người.

## Chia nội dung 5 slide

| Slide | Nội dung bắt buộc | Người soạn nội dung |
| --- | --- | --- |
| 1 | Gói frame, pre-label, accept/edit/delete/missed trên một phần việc | Dũng; tác giả cung cấp số thực |
| 2 | Sơ đồ dây chuyền, phân vai, hai lịch kiểm | Vinh |
| 3 | Điểm yếu → hành động → kết quả vòng 2, số trước/sau | Khởi; từng người xác nhận số mình |
| 4 | Luật script, luật hiệu quả nhất, recall/precision có tử số/mẫu số | Nam |
| 5 | Quyết định QC5 và bài học có số từ Gold | Mạnh; Vinh bổ sung số Coach công bố |

Vinh ghép `present.pdf`; mỗi kết luận phải có số. Chỉ dùng bảng, biểu đồ, sơ đồ trong PDF công khai; minh họa dữ liệu bằng CVAT local khi trình bày.

## Checklist lead trước bàn giao

- Khởi đối chiếu đủ **35 snapshot**: 5 r0 gốc + 15 vòng 1 + 15 vòng 2. Tên mỗi phần việc: `r0_L<n>.csv`, `r1_L<n>_T.csv`, `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv`, `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`, tất cả dưới `ket-qua/snapshots/`.
- Dũng kiểm guideline, Rule ID và changelog gắn mã đề xuất đã duyệt. Nam kiểm ít nhất 6 luật và bằng chứng đo. Khởi kiểm hai audit, nguồn lỗi T/K1/PL, mã/mức/bằng chứng và hai báo cáo thành viên. Mạnh kiểm hai CSV QC và quyết định khớp bản v1.
- Vinh kiểm `session.md`, hai lịch, bản `TEAM.md` trong hồ sơ, `gold_report.md` và `present.pdf` đủ 5 slide. Mỗi người tự làm exit ticket.
- Chạy các checkpoint tương ứng; `labkit` chỉ kiểm cấu trúc, không xác nhận nhãn đúng hoặc bài đã nộp:

```powershell
python -m labkit --checkpoint round-1
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
```

- Hồ sơ nộp nằm trong `ket-qua/`. Không đưa BIN/PCD, ảnh camera, ảnh CVAT/BEV, Gold gốc hoặc tài khoản/mật khẩu lên fork. Bản nháp riêng để `local/`.
- Khi sẵn sàng nộp, đối chiếu tên fork Public theo `SUBMISSION.md`, quyền collaborator và danh sách tệp Git; commit/push hồ sơ rồi kiểm truy cập ẩn danh. **Mỗi thành viên tự nộp URL trang chính fork lên LMS** theo hạn Coach. Không coi việc tạo kế hoạch hoặc chạy checker là đã nộp bài.

Bản phân công này chưa xác nhận môi trường CVAT, việc phê duyệt guideline, số đo, QC, Gold, push hoặc LMS đã hoàn thành.
