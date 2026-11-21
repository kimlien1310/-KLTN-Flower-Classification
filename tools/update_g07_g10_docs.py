from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
paths=[ROOT/'docs/KET_QUA_G01_G10.md',ROOT/'docs/IMPLEMENTATION_PLAN.md']
original=[p.read_text(encoding='utf8') for p in paths]
backup=ROOT/'outputs/g07_g10_review/documentation_before.json'
if not backup.exists():backup.write_text(json.dumps({p.name:s for p,s in zip(paths,original)},ensure_ascii=False,indent=2),encoding='utf8')
status,plan=original
section='''## Rà soát tiếp G07 và G10 trên dự án ổ D

Phạm vi đợt này: hoàn thiện nội dung G07 và G10 từ bản `41_`, **không chuyển sang G11**, giữ G04 mở. Nhóm đã đồng ý chạy riêng `tools/review_g07_g10_evidence.py` để đối chiếu hồ sơ cũ. Không chạy lại Flask, kiểm thử HTTP, suy luận hoặc huấn luyện M0–M3; không phát sinh phép đo thời gian mới.

Bản hiện hành cho phần sửa của đợt này là [42_BaoCaoKLTN_HoanThien_G07_G10.docx](../42_BaoCaoKLTN_HoanThien_G07_G10.docx). Bản gốc và `41_` được giữ nguyên, có kiểm tra SHA-256. Mã nguồn web, mô hình, ngưỡng, dữ liệu và các JSON thực nghiệm cũ không thay đổi.

| Yêu cầu | Kết quả và bằng chứng | Trạng thái |
| --- | --- | --- |
| G07 — ứng dụng gắn với đề tài | Có Flask, mô-đun suy luận, hiện vật và hồ sơ TC01–TC10; không chỉ có HTML. | Đã có bằng chứng cục bộ |
| G07 — Tóm tắt, MT5, §1.6.3, §3.8 và bố cục | Tóm tắt/Abstract của bản 41 đã có kết quả. Bản 42 sửa các đoạn còn nói web dự kiến, cập nhật bố cục năm chương và thêm dòng MT5 ở Bảng 1.1. | Đã hoàn thiện nội dung |
| G07 — Chương 5 và Kết luận | Bản dựng Word 42 có Chương 5 ở trang vật lý 113–126 (14 trang), Kết luận 127–129 (3 trang). Đây không phải xác nhận mục lục đã cập nhật. | Đã có; G04 vẫn mở |
| G07 — trình bày đóng góp và mã giả | Có Đ1–Đ4, Thuật toán 3.1/3.2/5.1 và công thức 3.1–3.5, 5.1–5.2 ở dạng OMML. Chỉ sửa mô tả web của Đ4 theo bằng chứng và tên dự phòng. | Đã kiểm tra sự hiện diện; kiểm chứng chuyên môn G11 chưa thực hiện |
| G10 — yêu cầu, kiến trúc, API, suy luận, giao diện | Đối chiếu mã web, Bảng 5.1, Thuật toán 5.1 và bảy hình; dùng M2 A1 + FT3 seed 42. | Đã đối chiếu hồ sơ hiện có |
| G10 — TC01–TC02 | web_tests.json ghi HTTP 200, passed=true, warning=false cho cả hai; mã test đưa không cảnh báo vào tiêu chí đạt. Bảng 5.2 bản 42 ghi rõ. TC01 là image_08125.jpg; TC02 là PNG chuyển từ TC01, không phải ảnh độc lập. | Khớp bằng chứng; không cần chạy lại |
| G10 — TC03–TC10 | TC03 so với ảnh xoay thủ công; TC04 alpha; TC05 ảnh xám suy luận được nhưng có cảnh báo; TC06–TC07 dùng ví dụ đã chọn để thử nhánh; TC08–TC10 có lỗi đúng hồ sơ. | 10/10 theo lần chạy đã lưu, không phải lần chạy mới sau chuyển ổ |
| G10 — nhất quán web–notebook | HTTP: Top-5 đúng thứ tự 30/30, sai lệch tối đa 0,000002861. Predictor.infer dùng tf.function: đủ 102 điểm trên 30 ảnh, sai lệch tối đa 0,000002861. Eager cục bộ riêng trước đó: 0,000002563. | Phân biệt ba phạm vi; không khẳng định đã nhận đủ 102 điểm qua HTTP |
| G10 — Bảng 5.3 | Từ 100 dòng http_timings.json, cả 15 giá trị bảng và thống kê web_tests.json đều khớp. Giữ nguyên số liệu; công thức 5.1 dùng xấp xỉ vì handler có chi phí điều phối ngoài các mốc thành phần. | Đã đối chiếu từ số đo thô đã lưu |
| G10 — điều kiện đo | CPU cục bộ, N=100 sau 10 lượt khởi động; tách handler, HTTP và ví dụ trình duyệt. Không kết luận nhanh hơn Bảng 4.8 vì khác điều kiện. | Đã nêu đúng phạm vi |
| Nghiệm thu máy khác | Chưa thực hiện; nhóm sẽ nhờ thành viên khác chạy sau. | Để mở theo xác nhận của nhóm |

Hồ sơ: [evidence_review.json](../outputs/g07_g10_review/evidence_review.json). Các kiểm tra số liệu đều đạt; đây là **rà soát kết quả cũ**, không phải thực nghiệm mới. [Nhật ký sửa Word](../outputs/g07_g10_review/document_revision.json) ghi mã băm nguồn và từng thay đổi.

Giới hạn còn giữ: tên hoa chưa xác minh, revision dữ liệu huấn luyện lịch sử, đánh giá đại diện trên ảnh thực tế và nghiệm thu máy khác. Không tự điền tên hoặc xóa giới hạn để đánh dấu hoàn thành. G04 là bước làm sạch bản nộp/cập nhật danh mục cuối, vẫn để mở.

Phần bên dưới giữ hồ sơ của đợt trước để truy vết. Trạng thái G07/G10 được cập nhật theo bảng trên.

'''
assert '## Rà soát tiếp G07 và G10 trên dự án ổ D' not in status
status=status.replace('# Kết quả xử lý G01–G10\n\n','# Kết quả xử lý G01–G10\n\n'+section,1)
lines=status.splitlines()
for i,line in enumerate(lines):
 if line.startswith('| G07 |'):lines[i]='| G07 | Bản 42 đồng bộ trạng thái web, MT5, §1.6.3, §3.8, bố cục năm chương và dòng MT5 ở Bảng 1.1; có các thành phần G07 yêu cầu. | Đã hoàn thiện phần triển khai/trình bày; không đánh đồng với kiểm chứng chuyên môn G11 |'
 if line.startswith('| G10 |'):lines[i]='| G10 | Đối chiếu mã và hồ sơ cục bộ; TC01/TC02 không cảnh báo; 15/15 số Bảng 5.3 khớp; tách Top-5 HTTP và 102 điểm ở mô-đun. | Đã hoàn thiện nội dung và đối chiếu hồ sơ cục bộ; nghiệm thu máy khác để mở, danh mục cuối thuộc G04 |'
status='\n'.join(lines)+'\n'
status=status.replace('- [Bản văn Chương 5 và Kết luận](NOI_DUNG_CHUONG_5_VA_KET_LUAN.md) để tra cứu; bảng, công thức và hình đầy đủ nằm trong Word.','- [Bản văn Chương 5 và Kết luận đợt trước](NOI_DUNG_CHUONG_5_VA_KET_LUAN.md) phản ánh bản 41; chưa cập nhật các sửa trong bản 42. Dùng bản Word 42 cho nội dung hiện hành của G07/G10.')
plan_section='''## Hoàn thiện G07 và G10 từ hồ sơ hiện có

**Đầu vào:** bản 41, mã web, JSON kiểm thử, 100 số đo thô và tài liệu góp ý. Bản sau rà soát: [42_BaoCaoKLTN_HoanThien_G07_G10.docx](../42_BaoCaoKLTN_HoanThien_G07_G10.docx). Bản gốc và bản 41 giữ nguyên.

**Công việc đã hoàn tất:** đối chiếu từng yêu cầu G07/G10; sửa trạng thái triển khai tại MT5, §1.6.3, §3.8 và bố cục; ghi rõ TC01/TC02 không cảnh báo; kiểm tra toàn bộ Bảng 5.3 từ 100 số đo đã lưu; phân biệt Top-5 HTTP và 102 điểm ở mô-đun; điều chỉnh công thức thời gian theo phạm vi timer. Đã kiểm tra có Đ1–Đ4 cùng thuật toán/công thức G07 nhắc đến, chưa thực hiện kiểm chứng chuyên môn G11.

**Đầu ra:** bản Word 42; outputs/g07_g10_review/evidence_review.json và document_revision.json. Không huấn luyện, không suy luận, không chạy HTTP hoặc đo thời gian mới. Công cụ đối chiếu hồ sơ cũ chỉ được chạy sau khi nhóm đồng ý.

**Tiêu chí đã kiểm tra:** TC01/TC02 có warning=false và đúng tiêu chí test; 15/15 số Bảng 5.3 khớp; hồ sơ Top-5 HTTP đủ 30 ảnh; kiểm tra 102 điểm nêu đúng phạm vi; mã băm mô hình–ngưỡng khớp; bản 41 và hiện vật cũ không đổi. Xem [trạng thái từng yêu cầu](KET_QUA_G01_G10.md).

**Còn mở:** nghiệm thu trên máy khác do thành viên nhóm chạy sau; G04 làm sạch bản nộp/cập nhật danh mục; G11 chưa bắt đầu. Các giới hạn tên hoa và dữ liệu lịch sử không được thay bằng thông tin chưa có bằng chứng.

'''
assert '## Hoàn thiện G07 và G10 từ hồ sơ hiện có' not in plan
plan=plan.replace('# Kế hoạch triển khai và nghiệm thu\n\n','# Kế hoạch triển khai và nghiệm thu\n\n'+plan_section,1)
plan=plan.replace('## Quyết định còn mở','## Điều kiện trước khi chạy thêm thực nghiệm\n\nTrước khi chạy mã tạo/cập nhật kết quả thực nghiệm, báo nhóm tên file/lệnh, mục đích, kết quả dự kiến và ảnh hưởng tới dữ liệu cũ; chờ nhóm đồng ý. Sự đồng ý chạy công cụ đối chiếu hồ sơ cũ không bao gồm suy luận, kiểm thử HTTP hoặc huấn luyện mới.\n\n## Quyết định còn mở',1)
for p,before,after in zip(paths,original,[status,plan]):
 assert p.read_text(encoding='utf8')==before,'Concurrent modification: '+str(p)
 p.write_text(after,encoding='utf8')
print('Updated two requested Markdown files; source contents backed up.')