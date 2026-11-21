# Kiểm thử bản chia sẻ ngày 21/11/2026

Đã chạy Flask từ bản xuất bằng python -B -X utf8 -m web.app. Đã chạy tests/check_demo.py qua runpy, chỉ đổi biến OUT sang migration_validation/http. Dùng môi trường Python sẵn có từ workspace, tắt ghi bytecode. Server đã dừng sau kiểm thử.

- TC01–TC10 đạt 10/10, gồm ảnh hợp lệ, EXIF, alpha, ảnh xám, cảnh báo OOD và tệp lỗi.
- Top-5 HTTP khớp đúng thứ tự 30/30 ảnh với logits lưu sẵn.
- Sai lệch Top-5 tối đa 2.86102294921875e-06. Sai lệch đủ 102 điểm 2.562999725341797e-06.
- Test gốc có 10 lượt warmup và 100 yêu cầu đo phản hồi. Các số đo mới chỉ nằm trong migration_validation/http, phục vụ kiểm thử di chuyển. Bằng chứng nghiên cứu cũ được đối chiếu hash sau test.
- Parse AST toàn bộ Python web/tools/tests có 0 lỗi cú pháp. Notebook được đọc dạng văn bản trong bước quét, chưa thực thi hoặc nghiệm thu mọi ô.
- Đối chiếu SHA-256 10043 tệp nguồn được chọn, 0 thay đổi nguồn. Snapshot kích thước và mtime toàn bộ nguồn phát hiện 0 tệp đổi và 0 tệp thêm. Tệp bản sao có đủ và hash khớp manifest sau khi ghi nhận ba thay đổi đường dẫn/cấu hình có chủ đích.
- Quét mẫu token GitHub, AWS access ID, private key, OpenAI key và tên credential, cả thành viên văn bản ZIP dưới 60 MB, phát hiện 0 mẫu. Mật khẩu tùy ý, nội dung ảnh/nhị phân vẫn cần xem xét thủ công. Word giữ thông tin tác giả và nhận xét theo nguồn.

## Giới hạn

Chưa cài môi trường từ đầu trên máy sạch, chưa thử giao diện trình duyệt, huấn luyện hoặc tái lập toàn bộ thực nghiệm. Web đã thử qua HTTP trong bản xuất có dữ liệu đầy đủ. GitHub ZIP dự kiến có model demo, nhãn, ngưỡng, dùng được với ảnh người nhận sau cài thư viện. Cần nhận thêm dữ liệu riêng để chạy đủ tests/check_demo.py. Chưa tải ZIP thực từ GitHub vì xuất bản chờ nhóm đồng ý.

Notebook dùng dataset Kaggle và cần nhóm chốt các ô chính thức. write_g01_g10_report.py cần bản góp ý GVHD bên ngoài và runtime tài liệu. draw_web_diagrams.py dùng font Windows. check_browser.mjs cần Playwright và Chromium riêng. Công cụ lịch sử có thể có điều kiện chạy một lần, chưa chạy lại. Hai script sửa đường dẫn nằm trong COPY_MANIFEST.json. Thuật toán và bằng chứng giữ theo nguồn.

G04, G24 và G51–G113 giữ trạng thái hồ sơ gốc. Dữ liệu riêng chưa có URL được nhóm xác nhận. Liên kết tương đối được kiểm cuối và ghi ở BROKEN_LINKS.json, hồ sơ lịch sử giữ nguyên nội dung. Chi tiết ở VALIDATION_RESULT.json và migration_validation/http/web_tests.json.
