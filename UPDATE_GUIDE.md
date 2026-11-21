# Cập nhật bản chia sẻ

1. Chốt yêu cầu G mới, đọc quy tắc và kế hoạch nguồn hiện hành.
2. So sánh SHA-256 nguồn hiện tại với source_sha256 trong UPLOAD_MANIFEST.csv và SEPARATE_DELIVERY_MANIFEST.csv. Đối chiếu EXCLUDE_MANIFEST.csv để nhận biết tệp mới và tệp từng bị loại.
3. Ánh xạ source sang destination theo manifest. README nguồn chuyển thành README_RESEARCH_ORIGINAL.md. README chia sẻ bảo trì riêng. Hai script đã đổi đường dẫn cần giữ thay đổi tương thích khi chép phiên bản mới.
4. Xem trước danh sách tệp mới/sửa, hash cũ/mới, dung lượng và lý do. Nếu cả hai phía đều sửa, đối chiếu thủ công. Tạo bản dự phòng ngoài Git trước khi thay thế. Tệp mất ở nguồn được ghi để nhóm xem xét.
5. Chép từng tệp đã chọn một chiều vào bản xuất, chỉ sửa đường dẫn/config cần thiết tại bản xuất. Kiểm imports, model–ngưỡng, nhãn, templates/static, dữ liệu và liên kết tài liệu.
6. Kiểm bí mật cả notebook output và ZIP, kiểm thử HTTP với đầu ra riêng, kiểm hash nguồn trước/sau, cập nhật manifest và báo cáo. Tệp chưa rõ vai trò ghi cần xác minh.
7. Chỉ sau khi nhóm đồng ý mới thiết lập Git, xem status/diff/staged, commit và push vào repository Private đã chỉ định. Chuẩn bị gói riêng theo manifest và kiểm ZIP trên máy khác.

Mỗi lần cập nhật do nhóm chủ động yêu cầu. Bản xuất hiện tại chưa thiết lập Git. Cơ chế so sánh chỉ lập danh sách, các tệp mất được giữ để xem xét. Project nghiên cứu tiếp tục phục vụ G51–G113 theo kế hoạch nhóm.
