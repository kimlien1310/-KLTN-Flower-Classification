# Kế hoạch triển khai và nghiệm thu

## Hoàn thiện G07 và G10 từ hồ sơ hiện có

**Đầu vào:** bản 41, mã web, JSON kiểm thử, 100 số đo thô và tài liệu góp ý. Bản sau rà soát: [42_BaoCaoKLTN_HoanThien_G07_G10.docx](../42_BaoCaoKLTN_HoanThien_G07_G10.docx). Bản gốc và bản 41 giữ nguyên.

**Công việc đã hoàn tất:** đối chiếu từng yêu cầu G07/G10; sửa trạng thái triển khai tại MT5, §1.6.3, §3.8 và bố cục; ghi rõ TC01/TC02 không cảnh báo; kiểm tra toàn bộ Bảng 5.3 từ 100 số đo đã lưu; phân biệt Top-5 HTTP và 102 điểm ở mô-đun; điều chỉnh công thức thời gian theo phạm vi timer. Đã kiểm tra có Đ1–Đ4 cùng thuật toán/công thức G07 nhắc đến, chưa thực hiện kiểm chứng chuyên môn G11.

**Đầu ra:** bản Word 42; outputs/g07_g10_review/evidence_review.json và document_revision.json. Không huấn luyện, không suy luận, không chạy HTTP hoặc đo thời gian mới. Công cụ đối chiếu hồ sơ cũ chỉ được chạy sau khi nhóm đồng ý.

**Tiêu chí đã kiểm tra:** TC01/TC02 có warning=false và đúng tiêu chí test; 15/15 số Bảng 5.3 khớp; hồ sơ Top-5 HTTP đủ 30 ảnh; kiểm tra 102 điểm nêu đúng phạm vi; mã băm mô hình–ngưỡng khớp; bản 41 và hiện vật cũ không đổi. Xem [trạng thái từng yêu cầu](KET_QUA_G01_G10.md).

**Kiểm tra bố cục:** Đã mở Word, xuất PDF và kiểm tra các trang sửa của G07, Chương 5 cùng Kết luận; đồng bộ Hình 1.2 và mã giả 5.1. Đây là kiểm tra trong phạm vi sửa, không phải nghiệm thu toàn bộ bản nộp. Xem nhật ký và PDF tại `outputs/g07_g10_review/`.

**Còn mở:** nghiệm thu trên máy khác do thành viên nhóm chạy sau; G04 làm sạch bản nộp/cập nhật danh mục; G11 chưa bắt đầu. Các giới hạn tên hoa và dữ liệu lịch sử không được thay bằng thông tin chưa có bằng chứng.

## Cập nhật theo góp ý GVHD ngày 20/11/2026

G01–G10 gồm các đoạn nhãn, nhận xét tổng quát và yêu cầu web. G07/G10 bao gồm Flask, Chương 5 và Kết luận. Xem [tài liệu góp ý](PHAN_TICH_GOP_Y_GVHD_20_11_2026.md). Mốc 30/11/2026 và cấu trúc năm chương là yêu cầu mới trong tệp góp ý.

Đã triển khai mã Flask và luồng suy luận M2 seed 42. Đã xác minh Top-1 và tập Top-5 trên 819/819 ảnh Test, sai lệch Softmax lớn nhất 0,0000148 so với TN4. Đã tạo logits Validation và ngưỡng từ ID Validation, cùng kết quả ba luật qua ba seed. HTTP đạt 10/10 ca; Top-5 khớp thứ tự 30/30 ảnh; đã kiểm thử các luồng giao diện. Bản Word làm việc có Chương 5 và Kết luận. Xem [kết quả G01–G10](KET_QUA_G01_G10.md), không đánh dấu toàn bộ báo cáo hoàn tất khi còn G04 và các góp ý chuyên môn tiếp theo.

Đã rà dHash 64 bit với δ=5, phát hiện 6 cặp giao tập và kiểm tra trực quan ảnh đối chiếu. Đây là phân tích bổ sung theo góp ý, chưa thay bộ chia hoặc mô hình gốc. Kết quả nằm ở `outputs/g01_g10`.

## 1. Thực nghiệm

**Trạng thái:** Hoàn thành theo xác nhận của nhóm. Kết quả đã lưu và chưa được chạy lại trong lượt soạn tài liệu.

- **Đầu vào:** Oxford 102 Flowers với 8.189 ảnh thuộc 102 lớp, bộ chia phân tầng 80/10/10.
- **Công việc:** Huấn luyện và đánh giá CNN tự xây dựng (M0), EfficientNet-B0 khởi tạo ngẫu nhiên (M1), EfficientNet-B0 pretrained ImageNet (M2) và MobileNetV2 pretrained ImageNet (M3).
- **Đầu ra:** Notebook, checkpoint, báo cáo, bảng và biểu đồ thực nghiệm, gồm phân tích Grad-CAM và đánh giá MSP/Energy. Xem [danh mục hiện vật](../PROJECT_STRUCTURE.md).
- **Tiêu chí nghiệm thu hồ sơ:** Truy được Accuracy, MCA, Precision, Recall, Macro-F1, Top-5 Accuracy và ma trận nhầm lẫn về kết quả nguồn. Đối chiếu bộ chia lưu sẵn và các hình Grad-CAM với báo cáo trước khi bàn giao.
- **Đối chiếu còn mở:** Xác định mã và cấu hình bootstrap cho Bảng 4.6, kết quả Validation của ba checkpoint FT0 và tệp `.keras` dùng để đo dung lượng ở Bảng 4.8.

## 2. Xác minh hiện vật cho suy luận

**Trạng thái:** Đã nạp checkpoint, thiết lập TensorFlow 2.21.0 và Keras 3.13.2 trong `.venv`, xác minh suy luận với TN4 và hiệu chỉnh ba luật cảnh báo trên Validation riêng từng seed. Bản demo dùng M2 A1 + FT3 seed 42.

- **Đầu vào:** Notebook đối chiếu, checkpoint M2 A1 + FT3, bảng tên hoa, manifest và dự đoán mẫu.
- **Công việc:** Chốt checkpoint demo, ưu tiên kiểm tra ứng viên FT3 seed 42. Đối chiếu manifest với bộ chia lưu sẵn, kiểm tra độ phủ lớp và ảnh trùng giữa các tập. Nạp M2 với tiền xử lý 224 × 224, đối chiếu thứ tự lớp, tên hoa và Top-5 trên ảnh mẫu. Chọn MSP hoặc Energy và ngưỡng cho checkpoint dựa trên kết quả OOD.
- **Đầu ra:** Bộ hiện vật định danh rõ và cấu hình suy luận có thể kiểm chứng.
- **Tiêu chí hoàn thành:** Checkpoint nạp được, cho 102 đầu ra, ánh xạ đủ 102 lớp và khớp mẫu tham chiếu. Phương pháp, ngưỡng, chiều điểm cảnh báo và cách hiển thị tên còn thiếu được chốt.

## 3. Xây dựng demo Flask

**Trạng thái:** Đã triển khai và kiểm thử cục bộ qua API cùng Chrome. Chưa nghiệm thu trên máy của thành viên khác hoặc tải nhiều người dùng.

- **Đầu vào:** Mô hình, ánh xạ và cấu hình suy luận đã xác minh.
- **Công việc:** Xây giao diện tải ảnh, kiểm tra định dạng và tính hợp lệ, gọi M2 và hiển thị tên loài, tên tiếng Việt theo bảng, tên khoa học, điểm dự đoán và Top-5. Hiển thị cảnh báo theo quy tắc đã chốt.
- **Đầu ra:** Demo Flask với giao diện HTML, CSS và JavaScript.
- **Tiêu chí hoàn thành:** Ảnh hợp lệ trả đúng dữ liệu qua giao diện, ảnh lỗi có thông báo phù hợp và cảnh báo khớp với cấu hình khi thử ảnh mẫu.

## 4. Kiểm thử và bàn giao

Khi cập nhật báo cáo bàn giao, áp dụng [quy tắc viết báo cáo khóa luận](../QUY_TAC_VIET_BAO_CAO.md).

**Trạng thái:** Đã kiểm thử cục bộ và có bản Word làm việc; chưa hoàn tất nghiệm thu trên máy khác, toàn bộ góp ý và cập nhật danh mục cuối.

- **Đầu vào:** Demo chạy được, ảnh mẫu và hồ sơ thực nghiệm.
- **Công việc:** Kiểm thử với ảnh hợp lệ, tệp lỗi, ảnh hoa ngoài danh mục và ảnh không phải hoa. Đo riêng thời gian suy luận, phản hồi API và phản hồi trình duyệt, tách lần nạp mô hình đầu tiên khỏi các lượt đã nạp. Xác minh môi trường, lệnh chạy và hướng dẫn trên máy demo.
- **Đầu ra:** Demo, mã huấn luyện, đánh giá và suy luận, checkpoint M2, bảng ánh xạ, kết quả và biểu đồ, báo cáo, hướng dẫn và kết quả kiểm thử.
- **Tiêu chí hoàn thành:** Thành viên khác chạy được demo theo README, kiểm tra được các ca nghiệm thu và truy được số liệu báo cáo về hiện vật bàn giao.

## Điều kiện trước khi chạy thêm thực nghiệm

Trước khi chạy mã tạo/cập nhật kết quả thực nghiệm, báo nhóm tên file/lệnh, mục đích, kết quả dự kiến và ảnh hưởng tới dữ liệu cũ; chờ nhóm đồng ý. Sự đồng ý chạy công cụ đối chiếu hồ sơ cũ không bao gồm suy luận, kiểm thử HTTP hoặc huấn luyện mới.

## Quyết định còn mở

- Xác nhận notebook và nhóm ô chính thức theo từng thí nghiệm. Bản demo hiện chốt checkpoint M2 A1 + FT3 seed 42, có mã băm trong hiện vật.
- Góp ý mới yêu cầu so sánh ba luật MSP, Energy và kết hợp. Demo dùng luật kết hợp hiệu chỉnh chỉ trên ID Validation. Ghi hạn chế dựa trên kết quả thật.
- Đã dùng cột **Tên dùng trên web**, ghi rõ tên tiếng Việt/khoa học chưa xác minh. Cần nhóm kiểm tra và hoàn thiện các tên còn thiếu trước bản nộp.
- Xác nhận máy demo, phiên bản môi trường, ngày demo, ngày nộp và phân công hai thành viên. Giả định lập kế hoạch là chạy Flask cục bộ.


## Cập nhật G24/P2 ngày 21/11/2026

Bản làm việc mới nhất là [Word 51](../51_BaoCaoKLTN_RaSoat_P2.docx), kế thừa [Word 50](../50_BaoCaoKLTN_HoanThien_G24.docx). PDF cuối có 168 trang, đã xem từng trang và kiểm đủ 51 REF/214 PAGEREF. Trạng thái **chờ nhóm nghiệm thu**. G24 còn mở một phần, G04 vẫn mở. Xem [kết quả G24](../KET_QUA_HOAN_THIEN_G24.md) và [kết quả P2](../KET_QUA_RA_SOAT_P2.md) để đọc bằng chứng và giới hạn. Hiện vật kiểm tra nằm trong ../outputs/g24_p2_review/, gồm 51_review_final.pdf và ảnh trong render51final/. G51–G113 tiếp tục theo đợt được nhóm giao sau. Các thí nghiệm tùy chọn vẫn tạm hoãn.
