# Chỉ dẫn cho Codex

- Trước khi viết, sửa hoặc rà soát bất kỳ phần nào của báo cáo khóa luận, kể cả đoạn nháp trong cuộc trò chuyện, đọc toàn bộ [quy tắc viết báo cáo](QUY_TAC_VIET_BAO_CAO.md). Dùng tệp đó để xác định bản gốc, nguồn đối chiếu, cách trình bày và các bước kiểm tra áp dụng cho yêu cầu.

- Đọc [README](README.md) và [quy tắc phát triển](DEVELOPMENT_RULES.md) trước khi sửa. Đọc [cấu trúc](PROJECT_STRUCTURE.md) khi làm việc với mã hoặc hiện vật và [kế hoạch](docs/IMPLEMENTATION_PLAN.md) khi thay đổi phạm vi hay trạng thái.
- Xem README để cài và chạy Flask. Chạy bằng `python -m web.app` trong `.venv`, kiểm thử HTTP bằng `tests/check_demo.py` khi server đang chạy. Đọc kết quả kiểm thử trước khi báo chức năng đạt.
- Tự khảo sát, chỉnh sửa trong phạm vi được giao và thực hiện kiểm tra phù hợp. Hỏi nhóm trước khi huấn luyện lại, đổi kiến trúc, thêm phụ thuộc hoặc mở rộng chức năng.
- Giữ thay đổi sẵn có của người dùng, kể cả khi thư mục chưa được Git quản lý.
- Cuối nhiệm vụ, báo tệp đã sửa, kiểm tra đã thực hiện và giới hạn còn lại.
