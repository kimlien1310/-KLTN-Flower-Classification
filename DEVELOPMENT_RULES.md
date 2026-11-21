# Quy tắc phát triển

## Mã và phạm vi

- Đọc điểm vào và mã liên quan trước khi sửa. Ưu tiên dùng lại notebook, checkpoint và kết quả đã có. Hỏi nhóm trước khi đổi dữ liệu, kiến trúc, quy trình huấn luyện, công nghệ hoặc phạm vi demo.
- Trong Python, dùng `snake_case` cho hàm và biến. Đặt logic suy luận trong mô-đun dùng chung để Flask và kiểm thử gọi cùng một luồng. Giữ mã xử lý yêu cầu tập trung vào đọc đầu vào và trả kết quả.
- Khi sửa tiền xử lý hoặc ánh xạ, đối chiếu kích thước 224 × 224, cách giải mã ảnh, khoảng giá trị đầu vào và thứ tự 102 lớp với notebook của checkpoint. Khi sửa cảnh báo, ghi rõ phương pháp, chiều điểm và nguồn ngưỡng trong cấu hình hoặc tài liệu liên quan.

## Lỗi, cấu hình và dữ liệu

- Kiểm tra tệp thiếu, định dạng ngoài danh sách hỗ trợ và lỗi giải mã trước khi suy luận. Trả thông báo dễ hiểu cho người dùng. Ghi chi tiết lỗi máy chủ vào nhật ký và giữ đường dẫn nội bộ, stack trace, nội dung ảnh và thông tin bí mật ngoài phản hồi.
- Đọc đường dẫn hiện vật và ngưỡng từ cấu hình chạy. Kiểm tra checkpoint và bảng nhãn khi khởi động, báo rõ hiện vật thiếu hoặc không tương thích. Giữ token Kaggle và thông tin xác thực ở biến môi trường hoặc Kaggle Secrets.
- Giữ nguyên dữ liệu gốc, bộ chia và kết quả đã công bố. Khi xuất kết quả mới, ghi nguồn, seed, bộ chia và checkpoint. Chỉ dùng ảnh kiểm thử được phép chia sẻ trong mã nguồn.

## Git và kiểm tra

- Khi Git đã được thiết lập, xem trạng thái trước khi sửa, kiểm tra diff sau khi sửa và chỉ đưa tệp liên quan vào commit. Giữ các thay đổi sẵn có của người dùng. Loại secrets, ảnh tải lên và bản sao hiện vật lớn khỏi phần thay đổi đưa vào Git.
- Với Markdown, kiểm tra đích của liên kết, đối chiếu lệnh với cấu hình và ghi rõ lệnh hoặc quy trình chưa thử.
- Với notebook hoặc suy luận, chạy nhóm ô hay tác vụ đã thay đổi trên ảnh mẫu nếu có đủ môi trường và hiện vật. Đối chiếu đầu ra, thứ tự Top-5 và tên hoa với kết quả tham chiếu.
- Với web, kiểm tra qua giao diện hoặc API bằng ảnh hợp lệ và tệp lỗi. Khi thay đổi cảnh báo, thử thêm ảnh trong và ngoài danh mục. Khi thay đổi luồng nhận diện hoặc đo hiệu năng, ghi cấu hình máy và điều kiện đo.

## Khi cập nhật tài liệu

- Cập nhật README khi đổi cách cài, chạy hoặc sử dụng. Cập nhật cấu trúc khi đổi điểm vào hoặc vị trí hiện vật. Cập nhật kế hoạch khi đổi phạm vi, trạng thái hoặc tiêu chí nghiệm thu.
