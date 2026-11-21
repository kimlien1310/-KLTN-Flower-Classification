# Quy tắc viết báo cáo khóa luận – Nhận diện 102 loài hoa bằng CNN

Tệp này dùng khi soạn, sửa và rà soát đề cương hoặc báo cáo khóa luận của đề tài **“ỨNG DỤNG NHẬN DIỆN LOÀI HOA QUA ẢNH BẰNG CNN”**.

Báo cáo Word, đề cương và tài liệu ôn tập có mục đích riêng. Áp dụng phần quy tắc chung cho cả ba và chọn đúng mẫu cho từng loại tài liệu.

## 1. Chọn bản gốc và nguồn đối chiếu

- Đọc yêu cầu mới nhất của nhóm và nhận xét đã được giảng viên hướng dẫn (GVHD) xác nhận. Xác định trước tài liệu, mục cần sửa và những phần liên quan.
- Lấy báo cáo khóa luận phiên bản hiện hành làm bản gốc khi cập nhật. Giữ bố cục, văn phong, tên đề tài và nội dung nghiên cứu của bản đó. Khi cần sửa thông tin sai, đối chiếu với dữ liệu, mã nguồn hoặc nguồn gốc rồi giải thích thay đổi lúc bàn giao.
- Dùng mẫu của Khoa Công nghệ Thông tin, Trường Đại học Công nghiệp Thành phố Hồ Chí Minh cho định dạng báo cáo chính thức và hướng dẫn của GVHD cho trình tự nghiên cứu. Dùng đề cương đã được chốt để đối chiếu mục tiêu và phạm vi. Nếu mẫu khoa và cách trình bày đang dùng khác nhau, ghi rõ điểm khác và xác nhận cách áp dụng trước khi thay đổi hàng loạt.
- Đối chiếu thông tin triển khai với mã nguồn Python, các Kaggle Notebook, checkpoint mô hình và mã nguồn ứng dụng web tương ứng. Đối chiếu số liệu với hồ sơ huấn luyện, file kết quả đánh giá và các biểu đồ thực nghiệm.
- Xem liên kết bản báo cáo trong [README.md](README.md). Khi thư mục có báo cáo mới hơn, xác nhận phiên bản hiện hành trước khi chỉnh sửa.
- Kiểm tra các đường dẫn tài liệu thực tế trong repository, không tự giả định rằng README, thư mục kết quả hoặc các file hướng dẫn đã tồn tại.

## 2. Văn phong và thuật ngữ

- Viết tiếng Việt là chính, bằng lời của sinh viên đã đọc nguồn và hiểu cách nhóm thực hiện. Mỗi đoạn tập trung vào một ý. Ưu tiên câu có chủ thể, hành động và kết quả cụ thể. Dùng “nhóm” nhất quán trong phần trình bày nghiên cứu.
- Giải thích khái niệm bằng câu dễ đọc trước khi đưa công thức hoặc chi tiết cài đặt. Diễn giải bài báo theo câu hỏi, phương pháp nghiên cứu, kết quả, kết luận và phần nhóm vận dụng. Giữ nguyên tên tác giả, tên bài báo và các tên riêng cần tra cứu.
- Lần đầu dùng thuật ngữ, viết tiếng Việt trước rồi ghi tên tiếng Anh hoặc chữ viết tắt trong ngoặc khi cần. Những lần sau dùng thống nhất cách gọi đã chọn. Giải nghĩa chữ viết tắt trong phần tóm tắt nếu cần để phần này có thể đọc độc lập. Lập danh mục thuật ngữ viết tắt theo mẫu khoa.
- Giữ nguyên tên riêng, tên thuật toán, bộ dữ liệu, mô hình và các định danh cần đối chiếu với mã nguồn, ví dụ Oxford 102 Flowers, EfficientNet-B0, MobileNetV2, TensorFlow/Keras, Grad-CAM và `class_id`. Diễn giải vai trò của chúng bằng tiếng Việt.
- Đưa lịch thực hiện, thời điểm chạy thí nghiệm và thông tin phiên bản vào hồ sơ kỹ thuật hoặc phần tiến độ. Trong nội dung chính, tập trung vào thiết kế, cách thực hiện, bằng chứng và kết quả nghiên cứu.
- Chọn động từ theo trạng thái có bằng chứng. Dùng “dự kiến” cho kế hoạch, “đã triển khai” cho chức năng có trong phiên bản được mô tả và “kết quả cho thấy” cho số liệu thực nghiệm đã xác minh.
- Không trình bày mục tiêu nghiên cứu như kết quả thực nghiệm đã đạt được. Không ghi chức năng ứng dụng web đã hoàn thành nếu chưa có mã nguồn hoặc bằng chứng kiểm thử.

| Cách gọi ưu tiên | Tiếng Anh hoặc ký hiệu khi cần đối chiếu |
| --- | --- |
| Mạng nơ-ron tích chập | Convolutional Neural Network (CNN) |
| Phân loại ảnh | Image Classification |
| Bộ dữ liệu Oxford 102 loài hoa | Oxford 102 Flowers |
| Học chuyển giao | Transfer Learning |
| Trích xuất đặc trưng | Feature Extraction |
| Tinh chỉnh mô hình | Fine-tuning |
| Mô hình có trọng số huấn luyện trước | Pretrained Model |
| Tập huấn luyện, tập xác thực, tập kiểm thử | Training, Validation, Test |
| Chia dữ liệu phân tầng | Stratified Split |
| Tăng cường dữ liệu trực tuyến | Online Data Augmentation |
| Độ chính xác | Accuracy |
| Độ chính xác trung bình theo lớp | Mean Class Accuracy (MCA) |
| Độ chính xác dự đoán dương tính | Precision |
| Độ bao phủ mẫu đúng của lớp | Recall |
| Điểm F1 trung bình theo lớp | Macro-F1 |
| Độ chính xác trong năm dự đoán cao nhất | Top-5 Accuracy |
| Ma trận nhầm lẫn | Confusion Matrix |
| Bản đồ kích hoạt theo gradient | Grad-CAM |
| Dữ liệu trong phân phối | In-Distribution (ID) |
| Dữ liệu ngoài phân phối | Out-of-Distribution (OOD) |
| Xác suất Softmax lớn nhất | Maximum Softmax Probability (MSP) |
| Điểm năng lượng | Energy Score |
| Diện tích dưới đường ROC | AUROC |
| Tỷ lệ dương tính giả tại TPR 95% | FPR95 |
| Phân tích loại bỏ hoặc thay đổi thành phần có kiểm soát | Ablation Study |
| Mô hình đối chứng | Baseline Model |
| Điểm dự đoán | Confidence Score |
| Thời gian suy luận | Inference Time |

## 3. Nội dung theo loại tài liệu và theo chương

- **Đề cương.** Nêu câu hỏi nghiên cứu, phương pháp dự kiến, tiêu chí đánh giá, phạm vi, sản phẩm và tiến độ. Giữ mẫu đề cương của GVHD nếu được chọn làm bản gốc. Phân biệt dữ liệu đã kiểm tra, thiết kế đã chốt và phần đang đề xuất.

- **Tóm tắt báo cáo.** Trình bày bài toán nhận diện 102 loài hoa, bộ dữ liệu Oxford 102 Flowers, phương pháp EfficientNet-B0 kết hợp Transfer Learning, các kết quả chính đã xác minh và kết luận trong phạm vi nghiên cứu. Đồng bộ số liệu, thuật ngữ và kết luận giữa bản tiếng Việt và Abstract tiếng Anh.

- **Chương 1 – Tổng quan và đặt vấn đề.** Nêu bối cảnh, lý do chọn đề tài, vấn đề cần giải quyết, mục tiêu, câu hỏi nghiên cứu và phạm vi. Xác định đầu vào là ảnh hoa và đầu ra là kết quả phân loại trong 102 lớp. Làm rõ các thách thức do sự tương đồng giữa các loài hoa, dữ liệu huấn luyện hữu hạn và sự khác biệt giữa ảnh nghiên cứu với ảnh thực tế. Trình bày những nghiên cứu liên quan của Jia và Djoas, phân biệt nội dung kế thừa với đóng góp riêng của nhóm.

- **Chương 2 – Cơ sở lý thuyết.** Giải thích bài toán phân loại ảnh, CNN, phép tích chập, hàm kích hoạt, pooling, Batch Normalization, Dropout, Softmax, quá trình huấn luyện, kiểm soát quá khớp và tăng cường dữ liệu. Trình bày Transfer Learning, cấu trúc EfficientNet-B0, MBConv, Squeeze-and-Excitation và mô hình MobileNetV2 khi cần đối chiếu. Giải thích các chỉ số đánh giá, Grad-CAM và phương pháp cảnh báo OOD. Với mỗi công thức, giải thích ý nghĩa của biến và cách sử dụng trong đề tài.

- **Chương 3 – Dữ liệu và phương pháp nghiên cứu.** Trình bày bộ dữ liệu Oxford 102 Flowers gồm 8.189 ảnh thuộc 102 lớp, quy trình kiểm tra dữ liệu, phương pháp chia phân tầng 80/10/10, tiền xử lý và Online Data Augmentation. Mô tả bốn mô hình M0, M1, M2, M3, cấu hình huấn luyện, Feature Extraction, Fine-tuning và cách lựa chọn checkpoint. Trình bày giao thức thực nghiệm TN1, TN2, TN3, phương pháp đánh giá, phân tích Grad-CAM, MSP và Energy Score. Mô tả đủ chi tiết để có thể đối chiếu với mã nguồn và tái lập thực nghiệm.

- **Chương 4 – Thực nghiệm và phân tích kết quả.** Mô tả môi trường, cấu hình huấn luyện, các mô hình đối chứng và tiêu chí lựa chọn mô hình. Trình bày kết quả trên tập Test theo các câu hỏi nghiên cứu RQ1–RQ4. So sánh Accuracy, MCA, Macro-F1, Top-5 Accuracy và mức độ ổn định qua các seed. Phân tích kết quả Data Augmentation, Fine-tuning, Precision, Recall, F1-score theo lớp và ma trận nhầm lẫn. Trình bày Grad-CAM, đánh giá OOD bằng AUROC và FPR95, các hạn chế và nhận xét dựa trên số liệu thực tế.

- **Phần triển khai ứng dụng web.** Góp ý GVHD đang xử lý yêu cầu Chương 5 và Kết luận; dùng bố cục này cho bản làm việc G01–G10 theo yêu cầu mới của nhóm. Trình bày giao diện, backend Flask, quy trình tải ảnh, kiểm tra đầu vào, tiền xử lý, nạp mô hình EfficientNet-B0 và trả kết quả Top-1, Top-5. Nêu cách ánh xạ tên hoa tiếng Việt, tên khoa học và hiển thị điểm dự đoán. Trình bày kết quả kiểm thử và thời gian phản hồi theo bằng chứng thực tế; không coi bản làm việc là bản nộp khi còn góp ý và chưa nghiệm thu phân trang.

- **Tài liệu ôn tập và seminar.** Giữ số tham chiếu theo phiên bản báo cáo đang dùng để tra cứu. Có thể thêm ví dụ tính toán Accuracy, Precision, Recall, F1-score, Top-5, AUROC, FPR95; câu hỏi bảo vệ về CNN, EfficientNet-B0, Transfer Learning, Fine-tuning và Grad-CAM. Ghi rõ phiên bản báo cáo được sử dụng làm nguồn.

## 4. Trích dẫn và liêm chính học thuật

- Đặt trích dẫn sát nhận định cần nguồn. Mở bài báo gốc hoặc tài liệu chính thức và kiểm tra tác giả, năm, tiêu đề, nơi công bố, DOI hoặc URL. Ghi rõ bản công bố trước (preprint) nếu sử dụng.
- Với lý thuyết nền tảng về CNN, EfficientNet, Transfer Learning, Grad-CAM và OOD, sử dụng tài liệu khoa học phù hợp. Khi đối chiếu kết quả thực nghiệm, phải ghi rõ bộ dữ liệu, giao thức đánh giá và điều kiện thí nghiệm.
- Phân biệt đóng góp của tác giả bài báo với phương pháp nhóm kế thừa hoặc điều chỉnh. Không mô tả EfficientNet-B0 của nhóm là một kiến trúc mới được cải tiến từ E-VGG16 của Jia.
- Khi trình bày nghiên cứu Jia, ghi rõ công trình sử dụng E-VGG16 kết hợp Decision Fusion. Nhóm chỉ tham khảo bài toán, bộ dữ liệu và phương pháp đánh giá, không kế thừa trực tiếp kiến trúc E-VGG16.
- Khi trình bày nghiên cứu Djoas, làm rõ nội dung kế thừa gồm họ EfficientNet, Transfer Learning, Fine-tuning, Data Augmentation và định hướng xây dựng ứng dụng web. Không tự khẳng định Djoas sử dụng chính xác EfficientNet-B0 nếu bài báo không xác nhận.
- Khi dẫn kết quả từ công trình khác, không so sánh trực tiếp như hai thí nghiệm cùng điều kiện nếu bộ chia dữ liệu, mô hình hoặc giao thức đánh giá khác nhau.
- Ghi nguồn dưới hình, bảng hoặc sơ đồ sử dụng từ tài liệu khác hoặc được vẽ lại từ nguồn đó. Giữ nguyên tên tài liệu trong ngôn ngữ gốc ở danh mục.
- Kiểm tra trích dẫn hai chiều. Mọi số tham chiếu trong thân bài phải dẫn đến đúng tài liệu; mỗi tài liệu trong danh mục phải có vị trí sử dụng hoặc lý do xuất hiện theo yêu cầu của khoa.
- Khi cập nhật cục bộ, giữ hệ thống trích dẫn `[n]` và thứ tự của bản báo cáo hiện hành, trừ khi có yêu cầu điều chỉnh.
- Không sao chép nguyên văn nội dung bài báo, báo cáo hoặc khóa luận khác rồi trình bày như nội dung tự viết.

## 5. Công thức, dữ liệu và kết quả thực nghiệm

- Dùng Equation của Word ở định dạng chỉnh sửa được (OMML). Dùng cấu trúc toán học thật cho phân số, căn, tổng, véc-tơ, ma trận, chỉ số trên/dưới và các ký hiệu toán học. LaTeX có thể dùng làm đầu vào soạn thảo, sau đó chuyển thành công thức Word.
- Định nghĩa biến, tập chỉ số, ý nghĩa công thức và cách tính các chỉ số gần vị trí xuất hiện. Khi thay đổi ký hiệu, cập nhật đồng thời công thức, bảng ký hiệu và phần giải thích.
- Giữ nhất quán ký hiệu ảnh đầu vào, nhãn thực tế, nhãn dự đoán, logits, Softmax và các tham số mô hình.
- Phân biệt nhãn toán học từ 1 đến 102 với chỉ số lớp trong mã nguồn từ 0 đến 101. Ánh xạ tên hoa phải thống nhất giữa dữ liệu, kết quả thực nghiệm, ứng dụng web và Phụ lục A.
- Sử dụng bộ dữ liệu Oxford 102 Flowers gồm 8.189 ảnh thuộc 102 lớp. Bộ dữ liệu được chia phân tầng 80% Train, 10% Validation và 10% Test, seed chia dữ liệu là 42.
- Không thay đổi bộ chia dữ liệu giữa các mô hình nếu mục đích là so sánh trực tiếp trong cùng giao thức.
- Chỉ áp dụng Online Data Augmentation lên tập Train. Tập Validation dùng để lựa chọn cấu hình, còn tập Test phục vụ đánh giá độc lập.
- Phân biệt bốn mô hình:

  - M0: CNN tự xây dựng với bốn khối tích chập.
  - M1: EfficientNet-B0 khởi tạo ngẫu nhiên.
  - M2: EfficientNet-B0 pretrained ImageNet.
  - M3: MobileNetV2 pretrained ImageNet.

- M2 là mô hình nghiên cứu chính, sử dụng hai giai đoạn Feature Extraction và Fine-tuning.
- Giữ đúng thông tin về cấu hình tiền xử lý, kích thước đầu vào, phạm vi mở khóa backbone, learning rate và các callback theo hồ sơ huấn luyện thực tế.
- Phân biệt các thí nghiệm:

  - TN1: So sánh mô hình và mức độ ổn định qua seed.
  - TN2: Đánh giá ảnh hưởng của Online Data Augmentation.
  - TN3: Đánh giá ảnh hưởng của phạm vi Fine-tuning.

- Các seed huấn luyện được trình bày trong báo cáo là 42, 52 và 62. Không đánh đồng seed chia dữ liệu với seed huấn luyện.
- Mỗi kết quả thực nghiệm phải có khả năng truy vết đến mã nguồn hoặc notebook, cấu hình, seed, checkpoint và file kết quả tương ứng.
- Chỉ sử dụng kết quả đã đo hoặc đã xác minh. Nếu thiếu số liệu, ghi “chưa đo”, “chưa có số liệu” hoặc “cần xác minh”. Các giá trị giả định chỉ sử dụng để minh họa và phải ghi rõ.
- Khi trình bày kết quả Accuracy, MCA, Precision, Recall, Macro-F1 và Top-5 Accuracy, ghi rõ tập dữ liệu, mô hình, seed và phương pháp tổng hợp.
- Khi tổng hợp nhiều seed, nêu giá trị trung bình, độ lệch chuẩn và khoảng tin cậy hoặc phép kiểm định nếu có thực hiện.
- Phân biệt chênh lệch theo điểm phần trăm với tỷ lệ cải thiện tương đối. Tính chênh lệch từ giá trị gốc trước khi làm tròn.
- Khi phân tích ma trận nhầm lẫn, làm rõ những lớp hoa có Recall thấp, các cặp lớp thường bị nhầm lẫn và nguyên nhân có thể ảnh hưởng đến kết quả.
- Khi sử dụng Grad-CAM, trình bày ảnh đầu vào, bản đồ nhiệt, ảnh chồng và phần phân tích vùng ảnh được mô hình chú ý. Không khẳng định Grad-CAM chứng minh tuyệt đối cách mô hình đưa ra quyết định.
- Khi đánh giá OOD, phân biệt ảnh thuộc 102 lớp (ID), ảnh hoa ngoài danh mục (Near-OOD) và ảnh không phải hoa (Far-OOD) theo dữ liệu thực nghiệm.
- So sánh MSP và Energy Score bằng AUROC và FPR95, ghi rõ tập đánh giá và chiều của điểm số.
- Không khẳng định hệ thống có thể phát hiện chính xác mọi ảnh ngoài danh mục. Phân biệt kết quả nghiên cứu OOD với tính năng cảnh báo đã được kiểm chứng trong ứng dụng web.
- Mục tiêu của đề tài là Accuracy và MCA từ 90%, Macro-F1 từ 0,90 và Top-5 Accuracy từ 97%. Phải đối chiếu kết quả thực tế trước khi kết luận đạt hoặc chưa đạt.
- Không xóa, thay thế hoặc tự tạo số liệu thực nghiệm để làm kết quả đẹp hơn. Giữ lại cả kết quả thấp và các trường hợp nhận diện sai để phân tích.

## 6. Định dạng và kiểm tra Word

- Báo cáo chính thức gồm bìa, các trang đầu, nội dung, tài liệu tham khảo và phụ lục trong một tệp `.docx`. Giữ các thành phần, logo, đầu trang, chân trang và cách đánh số trang theo mẫu được chọn.
- Báo cáo sử dụng khổ A4, font Times New Roman. Cỡ chữ nội dung chính là 13 pt, căn đều hai bên và giãn dòng theo mẫu báo cáo của khoa.
- Giữ nguyên lề trang, khoảng cách đoạn, định dạng chương và các cấp tiêu đề của bản báo cáo hiện hành nếu chưa có yêu cầu thay đổi.
- Tên chương viết in hoa, in đậm và sử dụng Heading phù hợp. Các tiểu mục phải đúng cấu trúc đánh số chương, mục và tiểu mục.
- Dùng số Ả Rập cho phần nội dung chính theo quy định và mẫu được chốt. Việc hiển thị hoặc ẩn số trang ở các trang đầu và phụ lục phải tuân theo định dạng bản hiện hành và yêu cầu của nhóm.
- Dùng chú thích tự động của Word cho bảng và hình khi có thể. Tên bảng đặt phía trên, tên hình phía dưới và căn giữa theo mẫu.
- Đánh số hình, bảng và công thức theo chương. Kiểm tra lại số thứ tự sau khi thêm, xóa hoặc di chuyển.
- Dẫn mỗi bảng và hình trong đoạn văn liên quan. Ghi đơn vị, tên trục, ý nghĩa ký hiệu và nguồn khi cần.
- Các biểu đồ Accuracy, Loss, Macro-F1, Confusion Matrix, Grad-CAM, AUROC và FPR95 phải rõ ràng, đọc được và đúng kết quả thực nghiệm.
- Không tạo hình minh họa bằng AI rồi trình bày như kết quả thực nghiệm. Ưu tiên dùng biểu đồ xuất từ mã nguồn hoặc hình được vẽ bằng công cụ chỉnh sửa trực tiếp khi phù hợp.
- Bảng dài qua nhiều trang cần lặp hàng tiêu đề. Điều chỉnh chiều rộng cột để nội dung không bị tràn hoặc ng
