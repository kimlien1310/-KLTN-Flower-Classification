# Kết quả sửa bookmark và trường tham chiếu bản 47

Ngày rà soát: 21/11/2026. Bản nền: [bản 46](46_BaoCaoKLTN_KeThua_G07_G10_KhacPhuc_P0.docx). Bản bàn giao: [bản 47](47_BaoCaoKLTN_Sua_ThamChieu.docx). Bản 46 không bị ghi đè.

## 1. Kết quả và giới hạn

Đã kiểm kê lại đúng **73 trường REF tới 32 tên bookmark thiếu** trên bản 46. Trong nhóm lỗi này không có PAGEREF; PAGEREF của mục lục/danh mục được kiểm tra riêng. Đã phục hồi 32 bookmark tại số chú thích của đúng bảng/hình, giữ nguyên SEQ tự động và mã REF. **51 lượt tham chiếu đủ căn cứ đã được kiểm tra hoạt động sau cập nhật bằng Microsoft Word.**

**Còn 22 trường REF rỗng chưa được nghiệm thu về ý nghĩa dẫn chiếu.** Chúng cùng ghi `REF Bang_4_4 \h`, không có kết quả hiển thị và nằm cuối đoạn không có câu dẫn tương ứng. Đã giữ nguyên mã trường, giữ kết quả rỗng và đặt `fldLock` riêng cho 22 trường này. Việc tạm khóa ngăn F9 tự chèn `4.4` vào cuối các đoạn số liệu; không phải chuyển trường thành chữ tĩnh hoặc xác nhận đích dẫn chiếu đã đúng. Không mở khóa hàng loạt khi chưa quyết định vị trí/cách dẫn. Xem §4.

Sau sửa, **0 trường còn trỏ tới tên bookmark không tồn tại**; bản dựng Word không có thông báo “Lỗi! Không tìm thấy nguồn tham chiếu.” hoặc “Error! Reference source not found.”. Con số 0 này mô tả tính toàn vẹn bookmark, **không đồng nghĩa cả 73 lượt đã hoàn tất về ngữ nghĩa**.

Ba số trang tĩnh ở đầu mục lục vẫn sai sau phân trang; đã ghi cụ thể ở §6 và chưa sửa chúng trong lượt này. G04 vẫn mở; chưa thực hiện P1/P2/G51 trở đi.

| Hạng mục | Trước sửa | Sau sửa |
| --- | ---: | ---: |
| Lượt REF thiếu bookmark | 73 | 0 |
| Tên bookmark đích thiếu | 32 | 0 |
| Lượt được kiểm chứng hoạt động và đúng số đích | — | 51 |
| Trường rỗng cần nhóm quyết định, tạm khóa | 22 | 22 |
| PAGEREF đã đối chiếu với trang đối tượng đích | — | 211/211 |

## 2. Cách xác định và sửa đích

Đối chiếu từng câu dẫn, kết quả cache, tên trường và chú thích thật trong thân bài. Chỉ chọn chú thích đúng kiểu Table Caption/Figure Caption và đúng trường SEQ theo chương; không dùng dòng cùng tên trong danh mục làm đích. Bookmark bao quanh phần số chương và SEQ, ví dụ `4.` + SEQ `12` → `4.12`, để REF không bị rút thành `12` và không lấy cả câu chú thích. Mỗi bookmark mới có ID riêng và điểm kết thúc tương ứng.

Một trường hợp sửa vị trí có căn cứ: tại đoạn mở đầu §3.5.1, câu đã ghi “Bảng 4.1 trình bày cấu hình thực nghiệm” bằng chữ tĩnh nhưng trường REF rỗng nằm cuối đoạn. Đã đưa chính trường đó vào vị trí số `4.1`, giữ nguyên câu chữ. Nhóm 51 gồm 50 trường vốn có kết quả hiển thị và trường Bảng 4.1 vừa đặt lại đúng vị trí.

### 2.1. Danh sách 32 đối tượng đích

P46 là thứ tự đoạn `w:p` trong thân tài liệu 46, tính cả đoạn trong bảng; đây là mốc kỹ thuật cố định để truy vết, không phải số trang.

| Bookmark | P46 của chú thích | Chú thích đối tượng thực tế |
| --- | ---: | --- |
| Bang_1_2 | 536 | Bảng 1.2. So sánh các nghiên cứu liên quan và định hướng nghiên cứu của đề tài |
| Bang_2_1 | 676 | Bảng 2.1. Ví dụ về các phép tăng cường dữ liệu |
| Bang_2_2 | 709 | Bảng 2.2. Các stage của EfficientNet-B0 |
| Bang_3_2 | 928 | Bảng 3.2. Phân bố ảnh Oxford 102 Flowers theo tập dữ liệu. |
| Bang_3_3 | 960 | Bảng 3.3. Quy định xử lý giá trị điểm ảnh theo mô hình. |
| Bang_3_4 | 977 | Bảng 3.4. Chính sách tăng cường dữ liệu A1 trong TN2. |
| Bang_3_5 | 1010 | Bảng 3.5. Kiến trúc CNN M0 và số tham số. |
| Bang_3_7 | 1086 | Bảng 3.7. Cấu hình huấn luyện dùng trong TN1. |
| Bang_3_9 | 1187 | Bảng 3.9. Các phạm vi fine-tuning đã đánh giá trong TN3. |
| Bang_4_1 | 1293 | Bảng 4.1. Cấu hình phần cứng và phần mềm thực nghiệm |
| Bang_4_10 | 1642 | Bảng 4.10. Kết quả so sánh các cấu hình Fine-tuning |
| Bang_4_11 | 1684 | Bảng 4.11. Chỉ số macro của M2 trên tập kiểm thử qua ba seed |
| Bang_4_12 | 1701 | Bảng 4.12. Mười lớp hoa có Recall thấp nhất của mô hình M2 |
| Bang_4_13 | 1775 | Bảng 4.13. Mười cặp lớp hoa có số lần nhầm lẫn cao nhất |
| Bang_4_15 | 1864 | Bảng 4.15. Kết quả phát hiện ảnh ngoài danh mục bằng MSP và Energy |
| Bang_4_4 | 1403 | Bảng 4.4. Kết quả đánh giá các mô hình trên tập kiểm thử Oxford 102 Flowers |
| Bang_4_5 | 1443 | Bảng 4.5. Kết quả Accuracy của mô hình M2 theo từng seed |
| Bang_4_6 | 1473 | Bảng 4.6. Khoảng tin cậy 95% của Accuracy và Macro-F1 bằng bootstrap theo ảnh |
| Bang_4_8 | 1593 | Bảng 4.8. Số tham số, thời gian suy luận CPU và dung lượng tệp mô hình |
| Hinh_1_1 | 459 | Hình 1.1. Minh họa sự đa dạng của ảnh hoa trong Oxford 102 Flowers. Nguồn: VGG Oxford [8]. |
| Hinh_1_2 | 595 | Hình 1.2. Quy trình thực nghiệm và triển khai ứng dụng. |
| Hinh_2_4 | 784 | Hình 2.4. Luồng xử lý của EfficientNet-B0 với đầu phân loại 102 lớp. Tổng hợp từ [9]. |
| Hinh_4_10 | 1822 | Hình 4.10. Mười cặp lớp hoa có số lần nhầm lẫn cao nhất của M2 qua ba seed. |
| Hinh_4_11 | 1827 | Hình 4.11. Chín ảnh M2 dự đoán sai trên tập kiểm thử (seed 42) kèm tên hoa thực tế và dự đoán theo Phụ lục A. |
| Hinh_4_12 | 1834 | Hình 4.12. Grad-CAM của chín ảnh dự đoán đúng (M2, seed 42): ảnh đầu vào sau tiền xử lý, bản đồ nhiệt và ảnh chồng, kèm tên lớp theo Phụ lục A. (a) Ba ảnh đầu. |
| Hinh_4_13 | 1840 | Hình 4.13. Grad-CAM của chín ảnh dự đoán sai (M2, seed 42): ảnh đầu vào sau tiền xử lý, bản đồ nhiệt và ảnh chồng, kèm tên lớp theo Phụ lục A. (a) Ba ảnh đầu. |
| Hinh_4_16 | 1893 | Hình 4.16. Phân bố điểm MSP của ảnh ID, Near-OOD và Far-OOD trên mô hình M2 với seed 42. |
| Hinh_4_19 | 1899 | Hình 4.19. Đường ROC của MSP và điểm Energy (−E) khi so sánh ID với Near-OOD trên mô hình M2 với seed 42. |
| Hinh_4_3 | 1461 | Hình 4.3. Đường cong Loss và Accuracy của mô hình M1 với seed 42. |
| Hinh_4_5 | 1469 | Hình 4.5. Đường cong Loss và Accuracy của mô hình M1 với seed 62. |
| Hinh_4_6 | 1639 | Hình 4.6. So sánh các chỉ số Validation của cấu hình A0 và A1 (trung bình ± độ lệch chuẩn). |
| Hinh_4_7 | 1677 | Hình 4.7. So sánh các chỉ số Validation của FT1, FT2 và FT3 (trung bình ± độ lệch chuẩn). Mốc FT0 được báo cáo ở Bảng 4.10. |

## 3. Kiểm kê đầy đủ 73 lượt trường

Mã R001–R073 theo thứ tự xuất hiện trong bản 46. “Hoạt động” là REF được Word tính lại đúng số đối tượng; “Chờ xem xét” là trường rỗng còn khóa. Cột trang là **trang vật lý PDF bản 47**, gồm cả bìa và phần đầu, khác số in ở chân trang. Ngữ cảnh đầy đủ của mọi dòng nằm trong [hồ sơ JSON](outputs/reference_review/reference_inventory.json).

| Mã | P46 | Mục | Trường đích | Cache bản 46 | Trang vật lý 47 | Trạng thái |
| --- | ---: | --- | --- | --- | --- | --- |
| R001 | 460 | 1.1 Bối cảnh và lý do chọn đề tài | Hinh_1_1 | 1.1 | 30 | Hoạt động; đúng số đích |
| R002 | 519 | 1.4.2 Phạm vi nghiên cứu | Bang_3_2 | 3.2 | 35 | Hoạt động; đúng số đích |
| R003 | 535 | 1.5.3 Đối chiếu mô hình, dữ liệu và cách đánh giá | Bang_1_2 | 1.2 | 37 | Hoạt động; đúng số đích |
| R004 | 589 | 1.6.1 Nghiên cứu tài liệu và tổ chức dữ liệu | Hinh_1_2 | 1.2 | 41 | Hoạt động; đúng số đích |
| R005 | 672 | 2.4.1 Biến đổi ảnh đầu vào | Bang_3_3 | 3.3 | 50 | Hoạt động; đúng số đích |
| R006 | 675 | 2.4.2 Tăng cường dữ liệu và bảo toàn nhãn | Bang_2_1 | 2.1 | 50 | Hoạt động; đúng số đích |
| R007 | 699 | 2.4.2 Tăng cường dữ liệu và bảo toàn nhãn | Bang_3_4 | 3.4 | 51 | Hoạt động; đúng số đích |
| R008 | 765 | 2.5.2 Cấu trúc và lựa chọn EfficientNet-B0 | Bang_2_2 | 2.2 | 52 | Hoạt động; đúng số đích |
| R009 | 785 | 2.5.2 Cấu trúc và lựa chọn EfficientNet-B0 | Hinh_2_4 | 2.4 | 54 | Hoạt động; đúng số đích |
| R010 | 785 | 2.5.2 Cấu trúc và lựa chọn EfficientNet-B0 | Bang_2_2 | 2.2 | 54 | Hoạt động; đúng số đích |
| R011 | 789 | 2.5.3 Điều chỉnh mô hình cho 102 lớp | Bang_3_5 | 3.5 | 54 | Hoạt động; đúng số đích |
| R012 | 812 | 2.5.3 Điều chỉnh mô hình cho 102 lớp | Bang_3_5 | 3.5 | 55 | Hoạt động; đúng số đích |
| R013 | 893 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R014 | 894 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R015 | 895 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R016 | 896 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R017 | 897 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R018 | 898 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R019 | 899 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R020 | 900 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R021 | 901 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 63 | Chờ xem xét; khóa tạm |
| R022 | 902 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R023 | 903 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R024 | 904 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R025 | 905 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R026 | 906 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R027 | 907 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R028 | 908 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R029 | 909 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R030 | 910 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R031 | 911 | 3.2.2 Kiểm tra và tổ chức dữ liệu | Bang_4_4 | (rỗng) | 64 | Chờ xem xét; khóa tạm |
| R032 | 927 | 3.2.3 Phương pháp phân chia dữ liệu | Bang_3_2 | 3.2 | 65 | Hoạt động; đúng số đích |
| R033 | 949 | 3.2.3 Phương pháp phân chia dữ liệu | Bang_3_2 | 3.2 | 65 | Hoạt động; đúng số đích |
| R034 | 959 | 3.3.2 Chuẩn hóa đầu vào theo mô hình | Bang_3_3 | 3.3 | 66 | Hoạt động; đúng số đích |
| R035 | 976 | 3.3.3 Online Data Augmentation | Bang_3_4 | 3.4 | 67 | Hoạt động; đúng số đích |
| R036 | 1006 | 3.3.4 Pipeline nạp dữ liệu | Bang_3_7 | 3.7 | 68 | Hoạt động; đúng số đích |
| R037 | 1051 | 3.4.2 EfficientNet-B0 khởi tạo ngẫu nhiên – M1 | Hinh_4_3 | 4.3 | 69 | Hoạt động; đúng số đích |
| R038 | 1051 | 3.4.2 EfficientNet-B0 khởi tạo ngẫu nhiên – M1 | Hinh_4_5 | 4.5 | 69 | Hoạt động; đúng số đích |
| R039 | 1083 | 3.5.1 Thiết lập huấn luyện chung | Bang_4_1 | (rỗng) | 71 | Hoạt động; đúng số đích |
| R040 | 1085 | 3.5.1 Thiết lập huấn luyện chung | Bang_3_7 | 3.7 | 71 | Hoạt động; đúng số đích |
| R041 | 1105 | 3.5.1 Thiết lập huấn luyện chung | Bang_3_7 | 3.7 | 72 | Hoạt động; đúng số đích |
| R042 | 1112 | 3.5.3 Giai đoạn Fine-tuning | Bang_3_9 | 3.9 | 73 | Hoạt động; đúng số đích |
| R043 | 1112 | 3.5.3 Giai đoạn Fine-tuning | Bang_4_8 | 4.8 | 73 | Hoạt động; đúng số đích |
| R044 | 1183 | 3.6.3 TN2 – Ảnh hưởng của Online Data Augmentation | Bang_3_4 | 3.4 | 77 | Hoạt động; đúng số đích |
| R045 | 1239 | 3.7.4 So sánh MSP và energy | Hinh_4_16 | 4.16 | 81 | Hoạt động; đúng số đích |
| R046 | 1239 | 3.7.4 So sánh MSP và energy | Hinh_4_19 | 4.19 | 81 | Hoạt động; đúng số đích |
| R047 | 1285 | 3.8 Đóng gói mô hình và phương pháp đo hiệu năng | Bang_4_8 | 4.8 | 83 | Hoạt động; đúng số đích |
| R048 | 1286 | 3.8 Đóng gói mô hình và phương pháp đo hiệu năng | Bang_4_8 | 4.8 | 83 | Hoạt động; đúng số đích |
| R049 | 1434 | 4.2.1 Kết quả đánh giá các mô hình trên tập kiểm thử | Bang_4_4 | (rỗng) | 88 | Chờ xem xét; khóa tạm |
| R050 | 1435 | 4.2.1 Kết quả đánh giá các mô hình trên tập kiểm thử | Bang_4_4 | (rỗng) | 88 | Chờ xem xét; khóa tạm |
| R051 | 1442 | 4.2.2 Đánh giá mức độ ổn định qua các seed | Bang_4_5 | 4.5 | 89 | Hoạt động; đúng số đích |
| R052 | 1458 | 4.2.2 Đánh giá mức độ ổn định qua các seed | Hinh_4_3 | 4.3 | 90 | Hoạt động; đúng số đích |
| R053 | 1458 | 4.2.2 Đánh giá mức độ ổn định qua các seed | Hinh_4_5 | 4.5 | 90 | Hoạt động; đúng số đích |
| R054 | 1472 | 4.2.2 Đánh giá mức độ ổn định qua các seed | Bang_4_6 | 4.6 | 93 | Hoạt động; đúng số đích |
| R055 | 1472 | 4.2.2 Đánh giá mức độ ổn định qua các seed | Bang_4_11 | 4.11 | 93 | Hoạt động; đúng số đích |
| R056 | 1614 | 4.2.3 Số tham số và thời gian suy luận | Bang_4_8 | 4.8 | 96 | Hoạt động; đúng số đích |
| R057 | 1614 | 4.2.3 Số tham số và thời gian suy luận | Bang_4_8 | 4.8 | 96 | Hoạt động; đúng số đích |
| R058 | 1637 | 4.3.1 Ảnh hưởng của Data Augmentation | Hinh_4_6 | 4.6 | 97 | Hoạt động; đúng số đích |
| R059 | 1641 | 4.3.2 Ảnh hưởng của phạm vi Fine-tuning | Bang_4_10 | 4.10 | 97 | Hoạt động; đúng số đích |
| R060 | 1641 | 4.3.2 Ảnh hưởng của phạm vi Fine-tuning | Hinh_4_7 | 4.7 | 97 | Hoạt động; đúng số đích |
| R061 | 1770 | 4.4.1 Kết quả Precision, Recall và F1-score theo lớp | Bang_4_12 | 4.12 | 101 | Hoạt động; đúng số đích |
| R062 | 1772 | 4.4.2 Phân tích ma trận nhầm lẫn | Bang_4_13 | 4.13 | 102 | Hoạt động; đúng số đích |
| R063 | 1823 | 4.4.2 Phân tích ma trận nhầm lẫn | Bang_4_13 | 4.13 | 104 | Hoạt động; đúng số đích |
| R064 | 1823 | 4.4.2 Phân tích ma trận nhầm lẫn | Hinh_4_10 | 4.10 | 104 | Hoạt động; đúng số đích |
| R065 | 1825 | 4.4.3 Phân tích các trường hợp dự đoán sai | Hinh_4_11 | 4.11 | 104 | Hoạt động; đúng số đích |
| R066 | 1828 | 4.4.3 Phân tích các trường hợp dự đoán sai | Hinh_4_11 | 4.11 | 104 | Hoạt động; đúng số đích |
| R067 | 1837 | 4.5.1 Phân tích kết quả Grad-CAM | Hinh_4_12 | 4.12 | 106 | Hoạt động; đúng số đích |
| R068 | 1843 | 4.5.1 Phân tích kết quả Grad-CAM | Hinh_4_13 | 4.13 | 108 | Hoạt động; đúng số đích |
| R069 | 1863 | 4.5.3 Khả năng phân biệt theo AUROC và FPR95 | Bang_4_15 | 4.15 | 109 | Hoạt động; đúng số đích |
| R070 | 1903 | 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định | Bang_4_4 | (rỗng) | 113 | Chờ xem xét; khóa tạm |
| R071 | 1945 | 4.6.3 Các trường hợp nhầm lẫn giữa những lớp hoa (RQ3) | Hinh_4_11 | 4.11 | 116 | Hoạt động; đúng số đích |
| R072 | 1948 | 4.6.4 Khả năng giải thích dự đoán và phát hiện ảnh ngoài danh mục (RQ4) | Hinh_4_12 | 4.12 | 116 | Hoạt động; đúng số đích |
| R073 | 1948 | 4.6.4 Khả năng giải thích dự đoán và phát hiện ảnh ngoài danh mục (RQ4) | Hinh_4_13 | 4.13 | 116 | Hoạt động; đúng số đích |

## 4. Danh sách cần nhóm xem xét

**Không tự gán thêm Bảng 4.4 cho 22 đoạn dưới đây.** Tên đích trong mã trường tồn tại trở lại, nhưng chưa chứng minh đây là một dẫn chiếu mà người viết thực sự muốn hiển thị. Đề nghị nhóm chọn: xóa trường rỗng nếu là dấu vết sao chép; hoặc bổ sung câu dẫn và chuyển trường vào vị trí thích hợp sau khi xác nhận đích. Nội dung nghiên cứu của các đoạn hiện được giữ nguyên.

| Mã | Vị trí P46 / mục | Nguyên văn đoạn có trường rỗng ở cuối |
| --- | --- | --- |
| R013 | 893 / 3.2.2 Kiểm tra và tổ chức dữ liệu | Sau khi loại ba ảnh Test, số ảnh còn lại được thống kê theo class_id (chỉ số đầu ra 0–101, ánh xạ tại Phụ lục A). Mỗi dòng dưới đây liệt kê các lớp có cùng số ảnh. |
| R014 | 894 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 3 ảnh/lớp: 35. |
| R015 | 895 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 4 ảnh/lớp: 0, 10, 16, 19, 20, 21, 22, 25, 29, 30, 31, 42, 66, 69, 79, 95. |
| R016 | 896 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 5 ảnh/lớp: 1, 2, 4, 7, 8, 9, 13, 15, 27, 28, 36, 46, 58, 60, 61, 62, 63, 67, 68, 91. |
| R017 | 897 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 6 ảnh/lớp: 3, 14, 17, 34, 37, 39, 44, 47, 52, 65, 70, 86, 87, 99. |
| R018 | 898 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 7 ảnh/lớp: 23, 45, 53, 55, 57, 88, 93, 94, 101. |
| R019 | 899 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 8 ảnh/lớp: 11, 12, 24, 26, 32, 71, 92, 100. |
| R020 | 900 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 9 ảnh/lớp: 5, 6, 18, 48, 50, 51, 80, 85, 98. |
| R021 | 901 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 10 ảnh/lớp: 41, 64, 72, 81. |
| R022 | 902 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 11 ảnh/lớp: 33, 54, 59, 75, 76. |
| R023 | 903 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 12 ảnh/lớp: 56, 83. |
| R024 | 904 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 13 ảnh/lớp: 38, 40, 78, 84, 97. |
| R025 | 905 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 16 ảnh/lớp: 82, 89, 96. |
| R026 | 906 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 17 ảnh/lớp: 74. |
| R027 | 907 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 18 ảnh/lớp: 90. |
| R028 | 908 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 19 ảnh/lớp: 43. |
| R029 | 909 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 20 ảnh/lớp: 73. |
| R030 | 910 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 25 ảnh/lớp: 77. |
| R031 | 911 / 3.2.2 Kiểm tra và tổ chức dữ liệu | 26 ảnh/lớp: 49. |
| R049 | 1434 / 4.2.1 Kết quả đánh giá các mô hình trên tập kiểm thử | Cột cuối báo cáo Accuracy trên 816 ảnh sau khi loại các mã 1676, 4737 và 5191 theo kết quả rà dHash. Các cột còn lại dùng đầy đủ 819 ảnh Test. Mọi giá trị là trung bình ± độ lệch chuẩn mẫu qua ba seed. |
| R050 | 1435 / 4.2.1 Kết quả đánh giá các mô hình trên tập kiểm thử | M1 seed 42 và 52 dừng sau 10 epoch không cải thiện MCA. Riêng seed 62 còn tính giảm Validation Loss khi hòa MCA là cải thiện. Bảng dùng kết quả của lần chạy gốc. Accuracy của M2 ít dao động hơn qua ba seed (SD 0,49 so với 4,48 điểm phần trăm). |
| R070 | 1903 / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định | Theo thứ tự seed 42, 52 và 62, ngưỡng MSP đơn lần lượt là 0,802294, 0,731925 và 0,696108. Ngưỡng Energy đơn là 3,501824, 3,278253 và 2,776173. Các cặp ngưỡng (MSP, Energy) của luật kết hợp lần lượt là (0,654928; 2,038614), (0,568113; 2,011471) và (0,540580; 1,252273). Số liệu trong bảng dùng ngưỡng trước khi làm tròn. |

Nhóm này gồm 19 trường trong danh sách phân bố lớp ở §3.2.2, hai trường trong các đoạn chú giải kết quả §4.2.1 và một trường trong đoạn ngưỡng cảnh báo §4.5.4. Không có số liệu nào bị xóa hay thay đổi.

## 5. Kiểm tra bằng Microsoft Word

1. Tạo bản sao kiểm tra riêng từ 47 tại `outputs/reference_review/47_KiemTra_Truong.docx`, mở bằng Microsoft Word.
2. Chọn toàn bộ và F9; cập nhật toàn bộ ba trường TOC: mục lục, danh mục hình, danh mục bảng. Sau phân trang, cập nhật số trang lần nữa và lưu bản sao.
3. Đối chiếu 51 REF hoạt động: đúng các số đích, gồm Hình 4.12(b) và 4.13(b). 22 trường rỗng vẫn khóa, không xuất hiện số thừa.
4. Đối chiếu 211 PAGEREF với tiêu đề/chú thích đích và số chân trang trên PDF. 210 trường khớp tự động theo văn bản và số trang; trường Tài liệu tham khảo được kiểm tra riêng tại trang vật lý 136 / số in 112 vì cụm từ này cũng xuất hiện trong góp ý. Kết quả: 211/211 khớp.
5. Rà chuỗi báo lỗi trên toàn bộ 168 trang PDF: 0 trang có thông báo lỗi tham chiếu.

Khi cập nhật, phát hiện trường SEQ của chú thích **Bảng 4.7** nằm sau toàn câu, trong khi số `4.7` đã được gõ sẵn. F9 làm hiện thêm `7` sau chữ “kiểm thử”. Đã đưa SEQ vào đúng vị trí số 7 trong `Bảng 4.7`, giữ SEQ hoạt động, giữ nguyên tên và nội dung bảng; đồng bộ cache dòng danh mục tương ứng. Đã mở lại bản kiểm tra cuối và xuất PDF để xác nhận không còn số 7 thừa.

Word chuẩn hóa một số ký tự toán học khi lưu bản kiểm tra. Để bảo toàn công thức, bản cuối lấy lại nguyên cấu trúc 34 OMML từ bản trước cập nhật; không thay đổi công thức nghiên cứu. Sau bước này đã mở lại trong Word và dựng PDF kiểm tra cuối; không lưu thay đổi chuẩn hóa toán học từ Word vào bản bàn giao.

Hồ sơ kiểm tra: [verification.json](outputs/reference_review/verification.json); PDF và PNG nội bộ tại `outputs/reference_review/`. Đã xem ảnh 21 trang vật lý: **11–22, 63–64, 83, 94, 106, 108, 113, 136, 149**, gồm toàn bộ mục lục/danh mục, danh sách lớp, §3.8, chú thích 4.7, hai chú thích Grad-CAM phần b, đoạn ngưỡng và trang đầu Phụ lục A. Đây là kiểm tra bố cục trong phạm vi sửa tham chiếu, **không phải nghiệm thu mọi trang của bản nộp cuối**.

## 6. Mục lục và danh mục còn gì sai

### 6.1. Ba số trang tĩnh chưa được cập nhật

Ba dòng đầu mục lục dùng HYPERLINK với số trang gõ sẵn, không phải PAGEREF. F9 không thể tự tính lại các số đó. Đã xác minh đích thật; chưa thay cấu trúc ba dòng này trong lượt sửa nhóm trường lỗi.

| Dòng ở trang vật lý 11 | Đang ghi | Số in thực tế trong PDF 47 | Trang vật lý đích |
| --- | --- | --- | ---: |
| Danh mục hình ảnh | xii | xv | 18 |
| Danh mục bảng biểu | xiv | xviii | 21 |
| Danh mục các thuật ngữ viết tắt | xv | xx | 23 |

Đây là **ba sai lệch số trang còn mở, không phải ba bookmark bị thiếu**. Hướng xử lý tiếp: chuyển phần số trang của từng dòng thành PAGEREF đến đúng bookmark đã có, rồi cập nhật/kiểm tra lại trước bản nộp.

### 6.2. Những điểm đã kiểm tra và giới hạn

- Mục lục có Chương 5, Kết luận và Phụ lục A. Phụ lục A và Bảng A.1 cùng dẫn số in **125**, trang vật lý **149**; không còn thiếu số trang tại các mục này.
- Danh mục hình có 35 mục chú thích chính, không nhân đôi các phần (b) của Hình 4.12/4.13. Danh mục bảng có 36 mục bảng nghiên cứu/phụ lục; bảng góp ý GV.1/GV.2 không được tự đưa thêm vào danh mục.
- Các mục dài vẫn có xuống dòng theo định dạng kế thừa. Chưa chỉnh thụt lề hay giãn dòng hàng loạt; G04 và nghiệm thu bố cục cuối tiếp tục mở.

## 7. Ảnh hưởng đến phân trang và bảo toàn

Bản dựng P0 của 46 có 171 trang vật lý; bản dựng kiểm tra cuối 47 có **168 trang vật lý**, giảm 3 trang. Hai bản dựng khác trạng thái cập nhật trường/danh mục, nên không quy toàn bộ chênh lệch cho việc thêm bookmark và không dùng 168 làm số trang nộp cuối. Bản 47 đã cập nhật ba TOC và bỏ các chuỗi lỗi tham chiếu khi hiển thị. Số in phần chính bắt đầu từ 1 ở trang vật lý 25; Chương 1 bắt đầu số in 5 tại trang vật lý 29; Phụ lục A bắt đầu số in 125 tại trang vật lý 149.

Các kiểm tra bảo toàn đã đạt:

- Toàn bộ chuỗi văn bản thân báo cáo từ khối góp ý đến hết Phụ lục A khớp bản 46, kể cả các số liệu. Chỉ vị trí field/nguồn số tham chiếu được sửa; nội dung hiển thị nghiên cứu không bị viết lại.
- Nội dung 47 bảng giữ nguyên; hình nhúng giữ nguyên byte, 40 lượt ảnh nhúng không đổi. Không thay dữ liệu thực nghiệm.
- 34 công thức OMML giữ nguyên cây cấu trúc, ký tự và thuộc tính so với bản nền.
- 89 đoạn có chữ đỏ FF0000 và 23 đoạn có chữ xanh 0070C0 giữ nguyên nội dung và nhóm màu. Không thực hiện làm sạch G04 cuối cùng.
- Bản 46 giữ nguyên mã băm. Các phần field/cache, TOC, bookmark và thông tin gói do Word lưu có thay đổi ở bản mới; không khẳng định mọi ZIP part của bản 47 giống bản 46.
- Chỉ chạy mã xử lý/kiểm tra tài liệu, xuất PDF/PNG; không chạy suy luận, HTTP, thực nghiệm, huấn luyện, không thay checkpoint hoặc dữ liệu.
- Đối chiếu lại 73 tệp nguồn có mã băm đã lưu từ đợt P0: 73/73 giữ nguyên. Bằng chứng tại [source_preservation.json](outputs/reference_review/source_preservation.json).

### Mã băm SHA-256

- Bản 46: `db59bd25a60f96df8e5cce74ed473a90f28a1a36422594dc5afbc3a85cc95391`.
- Bản 47: `bde4d6b84f2ba7b0bdaa24ac4c92c72bbe2cda8e91c934413f504cabe7308d53`.

## 8. Trạng thái bàn giao

**Đã hoàn thành phần sửa có đủ căn cứ và kiểm tra Word.** Chưa đóng toàn bộ hạng mục tham chiếu vì còn 22 trường rỗng cần nhóm quyết định và ba số trang tĩnh còn sai. Không xóa các góp ý đỏ/xanh hoặc đánh dấu G04 hoàn thành. Dừng tại đây để nhóm kiểm tra bản 47; chưa chuyển sang P1, P2 hoặc G51 trở đi.
