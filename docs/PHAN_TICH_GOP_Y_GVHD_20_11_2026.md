# Góp ý của GVHD cho báo cáo nhận diện hoa

Trạng thái xử lý cập nhật sau khi lập tài liệu: xem [kết quả G01–G10](KET_QUA_G01_G10.md). Phần trích dẫn góp ý dưới đây được giữ nguyên để đối chiếu, không được dùng như trạng thái hoàn thành hiện tại.

Bản gốc là [40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx](<C:/Users/dinhl/Downloads/40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx>), SHA-256 `1466d476ca3edccca9caecc18a2b6494f07b13c032a8c909d1d53b3073628e62`. Khối nhận xét trong tệp ghi góp ý cho bản báo cáo ngày **18/11/2026**. Tài liệu tổng hợp này được lập ngày **20/11/2026**. Ngày lập tài liệu không được dùng làm ngày GVHD gửi góp ý.

Kế hoạch thực hiện nằm tại [Kế hoạch chỉnh sửa](#kế-hoạch-chỉnh-sửa). Bảng phân công xử lý nằm tại [Bảng tổng hợp góp ý](#bảng-tổng-hợp-góp-ý). Phần cuối giữ [toàn văn chữ đỏ](#phụ-lục-toàn-văn-chữ-đỏ).

## Cách GVHD góp ý

GVHD sửa và bổ sung nội dung trên một bản báo cáo đầy đủ. Tệp dùng màu chữ để chỉ dẫn:

- **Chữ đỏ** là nhận xét và hướng dẫn để sinh viên hiệu chỉnh, gồm khối tổng hợp trước Chương 1 và các ý tại từng mục. Thực hiện xong thì xóa khỏi bản nộp.
- **Chữ xanh dương** là đoạn GVHD viết lại, sửa trực tiếp hoặc đề xuất chèn. Cần đọc kỹ, điền dữ liệu thật vào `[…]`, đối chiếu mã nguồn và kết quả, sau đó chuyển màu đen khi chốt.
- Các số liệu chưa có bằng chứng phải ghi cần xác minh. Đoạn mẫu dùng thì đã hoàn thành chỉ được sử dụng sau khi có kết quả tương ứng.


Có **113 đoạn chứa chữ đỏ** và **227 đoạn chứa chữ xanh dương**. Mã G01–G113 giữ cách đánh số của tài liệu phân tích ban đầu, gồm cả tiêu đề và từng ô bảng góp ý, để tra cứu nhất quán. Đây là số đoạn màu, không phải 113 yêu cầu chuyên môn độc lập. Mã X ghi các đoạn xanh. Mốc P là số thứ tự đoạn kỹ thuật trong XML, dùng để tìm đúng vị trí khi chưa có số trang dựng lại.

## Bản báo cáo GVHD đã đọc

Khối nhận xét đánh giá báo cáo đã có thiết kế và kết quả thực nghiệm M0–M3 qua ba seed, bootstrap, McNemar, ablation, phân tích lỗi theo lớp, Grad-CAM và OOD. GVHD ghi bản đang đọc dài 123 trang, phần chính Chương 1–4 khoảng 83 trang. Các con số trang này được trích từ nhận xét và chưa được dựng lại để xác nhận.

GVHD xác định ứng dụng web và Kết luận còn thiếu, đồng thời bổ sung bằng chữ xanh khung Chương 5, Kết luận, Đ1–Đ4, các thuật toán 3.1, 3.2, 5.1 và công thức mới. Vì vậy, khung chương đã có trong bản góp ý vẫn cần mã triển khai, kết quả kiểm thử và số đo thật để hoàn thành.

Bản góp ý mới yêu cầu cấu trúc năm chương và hoàn thành trước **30/11/2026**. Cần cập nhật kế hoạch dự án theo yêu cầu mới khi nhóm bắt đầu thực hiện. Tài liệu này dùng nội dung tệp đính kèm làm căn cứ cho góp ý, và không gán các kết quả web trong đoạn mẫu thành kết quả đã đạt.

## Tóm tắt nhận xét tổng quát

### Đánh giá chung và thay đổi phạm vi được đề nghị

GVHD đánh giá tích cực thiết kế bốn mô hình qua ba seed, bootstrap, McNemar, ablation, phân tích theo lớp, Grad-CAM và OOD. Khoảng thiếu chính là ứng dụng web, Chương 5 và phần Kết luận. Hạn 30/11/2026, cấu trúc năm chương, ngân sách trang và lịch công việc được ghi trong khối nhận xét. Đây là yêu cầu trong bản góp ý mới, cần đối chiếu với nhóm khi cập nhật quy tắc dự án vốn mô tả bản bốn chương trước đó. Tài liệu này chỉ phân tích và chưa thay đổi quy tắc hoặc triển khai các đề xuất.

### Vấn đề chuyên môn và bằng chứng còn thiếu

- Kiểm tra M1 dùng khởi tạo ngẫu nhiên thật sự, khác biệt dừng sớm seed 62, và kiểm định ghép cặp M2–M1.
- Rà ảnh gần trùng giữa các tập bằng dHash, xác minh trực quan ứng viên, đánh giá lại trên tập Test sau loại và công bố đúng mẫu số.
- Đối chiếu số MCA/Top-5 từ log theo seed, bổ sung FT0. Nếu thiếu tệp đánh giá, cần suy luận checkpoint tương ứng.
- Hiệu chỉnh MSP và Energy chỉ trên ID Validation. Đánh giá ba luật tại ngưỡng cố định trên ID Test, Near-OOD và Far-OOD trước khi chọn luật dùng cho web.
- Mô tả checkpoint, backbone và BN bằng mã giả phù hợp đúng callback đã dùng. Khẳng định trong đoạn xanh phải được kiểm tra với mã nguồn.
- Grad-CAM định lượng theo mặt nạ là lựa chọn. GVHD khuyên rút gọn nếu thiếu thời gian, giữ công thức để duy trì số hiệu.

### Phần thiếu và lỗi hình thức

Cần hoàn thiện yêu cầu, kiến trúc, API, mô-đun suy luận, ảnh chụp, TC01–TC10 và số đo thời gian/độ lệch suy luận của web. Bổ sung Kết luận theo MT1–MT5. Sửa cấp mục tổng kết Chương 4 thành 4.7, tên Bảng 4.11, đoạn trống, danh mục viết tắt và phiên bản Python theo môi trường gốc. GVHD đã đổi số tham khảo theo IEEE và cung cấp bảng chuyển số ở cuối tệp.

### Lộ trình GVHD đề xuất

| Thời gian trong góp ý | Công việc | Đầu ra |
| --- | --- | --- |
| 19–20/11 | Rà dHash, McNemar M2–M1, tính Bảng 4.10 từ log | Cập nhật 3.2.2, 4.2.2 và 4.3.2 |
| 21/11 | Chọn ngưỡng trên ID Validation, đánh giá tại ngưỡng cố định | Mục 3.7.6, 4.5.4 và Bảng 4.16 |
| 21–25/11 | Xây Flask theo Thuật toán 5.1 và bảng nhãn | Demo và ảnh giao diện thật |
| 25–26/11 | TC01–TC10, tính nhất quán và thời gian phản hồi | Kết quả kiểm thử và các bảng Chương 5 |
| 26–28/11 | Chương 5, Kết luận, Tóm tắt/Abstract và thì động từ | Bản hoàn chỉnh |
| 29/11 | Rà soát và gửi GVHD xem lần cuối | Bản chuẩn bị nộp 30/11 |
| Tùy thời gian | Chạy lại M1 seed 62 với cùng quy tắc dừng | Kết quả và ghi chú cập nhật nếu có |

Các mốc trên là lịch GVHD đề xuất trong tệp. Cần đối chiếu tiến độ thực tế của nhóm trước khi coi một mốc đã hoàn thành.

## Phần chữ xanh GVHD viết sẵn

| Vị trí | Nội dung |
| --- | --- |
| Tóm tắt, Abstract và MT5 | Câu mẫu về web đã tích hợp, cảnh báo, kiểm thử và độ trễ. Những chỗ trống phải dùng kết quả thật. |
| Bảng 1.1, mục 1.5.4 và 1.7.2 | Gợi ý thêm bằng chứng cho MT5, bốn đóng góp Đ1–Đ4 và bố cục năm chương. |
| 3.2.2 | Cách tính dHash, khoảng cách Hamming (3.1), ngưỡng δ và các ô điền số cặp nghi trùng. |
| 3.5 | Quy tắc chọn checkpoint (3.2), Thuật toán 3.1 về FE–FT và BN. |
| 3.7.6 | Công thức (3.3)–(3.5) và Thuật toán 3.2, chọn ngưỡng theo ID Validation và luật kết hợp MSP–Energy. |
| 4.5.4 | Bảng 4.16 so sánh ba luật tại ngưỡng cố định. Số liệu còn trống. |
| 4.7 | Tiêu đề tổng kết Chương 4 đã đổi cấp mục theo góp ý. |
| Chương 5 | Khung 5.1–5.6, kiến trúc Flask, API, Thuật toán 5.1, giao diện, Bảng 5.2 với TC01–TC10, phép đo (5.1)–(5.2), Bảng 5.3 về độ trễ. |
| Kết luận và hướng phát triển | Khung kết quả MT1–MT5, Đ1–Đ4, hạn chế và hướng phát triển, còn chỗ cần điền. |
| Tài liệu tham khảo và Phụ lục A | Chỉnh số trích dẫn và ví dụ định dạng IEEE theo bảng đổi số trong nhận xét đỏ. |

Phần viết sẵn là bản nháp để hoàn thiện bằng mã và số liệu thật. Các điểm như thời gian ước lượng, tỷ lệ chấp nhận ID, điều kiện chọn checkpoint, số bảng và cách đo cần được kiểm chứng trước khi chấp nhận toàn bộ nội dung. Toàn văn chữ xanh được giữ trong khối đối chiếu phía dưới.

## Bảng tổng hợp góp ý

**P0** cần xử lý sớm vì chi phối kết quả hoặc demo. **P1** cần hoàn thiện trước khi chốt nội dung. **P2** là biên tập, nhãn cấu trúc hoặc kiểm tra cuối. Phân mức là đề xuất của tài liệu này.

| Mã góp ý | Vị trí | Nội dung cần chỉnh sửa | Hướng xử lý cụ thể | Mức độ ưu tiên |
| --- | --- | --- | --- | --- |
| G01 | TÓM TẮT — P0062 | Đồng bộ Tóm tắt khi web hoàn thành | Chỉ thay câu kết bằng đoạn xanh sau khi chạy được Flask, có kết quả TC01–TC10 và thời gian đo thật. | P1 |
| G02 | ABSTRACT — P0067 | Đồng bộ Abstract | Dịch câu kết theo Tóm tắt cuối cùng, kiểm tra cùng số ca đạt và cùng đơn vị thời gian. | P1 |
| G03 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0352 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G04 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0353 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G05 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0354 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G06 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0355 | Ghi nhận đánh giá chung | Giữ cơ sở thực nghiệm được đánh giá tích cực. Các số trang trong góp ý là nhận xét của GVHD tại thời điểm đọc, cần cập nhật sau dàn trang. | P2 |
| G07 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0356 | Hoàn thành web, Chương 5 và Kết luận | Lập đầu ra chạy demo, hồ sơ kiểm thử, Chương 5 và kết luận theo MT1–MT5. Giữ hạn 30/11/2026 là mốc trong góp ý. | P0 |
| G08 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0357 | Ưu tiên tận dụng hiện vật | Kiểm kê checkpoint, dự đoán và logits thực sự có. Nếu thiếu logits Validation, chạy suy luận với checkpoint để xuất. Chỉ xem chạy lại M1 seed 62 là lựa chọn có điều kiện. | P0 |
| G09 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0358 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G10 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0359 | CM1 / Ứng dụng web | Xây Flask và /predict, /health theo phần xanh, hoàn thành sơ đồ, API, giao diện, kiểm thử và đo CPU ở Chương 5. Dùng kết quả thật để điền chỗ trống. | P0 |
| G11 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0360 | CM2 / Đóng góp và mã giả | Đối chiếu Đ1–Đ4 với bằng chứng. Kiểm tra Thuật toán 3.1 với callback thực tế, Thuật toán 3.2 với phép tính ngưỡng và Thuật toán 5.1 với mã API. | P0 |
| G12 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0361 | CM3 / Ngưỡng cảnh báo cố định | Chọn ngưỡng riêng theo seed chỉ từ ID Validation. So MSP, Energy và luật kết hợp trên cùng Test và OOD, báo TPR/FPR từng nhóm, Cov và Acc_A ở Bảng 4.16. | P0 |
| G13 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0362 | CM4 / Kiểm tra M1 | Xác minh weights=None trong đúng mã tạo M1, rà Train–Test, tính McNemar M2–M1 theo image_id cho ba seed. Ghi khác biệt dừng seed 62 dưới Bảng 4.4. Chỉ chạy lại nếu có thời gian và được nhóm quyết định. | P0 |
| G14 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0363 | CM5 / Ảnh gần trùng | Tạo dHash 64 bit từ ảnh xám 9×8, chốt δ và ghi cách chọn. Rà Train–Test, Train–Validation, xem ảnh ứng viên, lưu cặp được xác nhận. Tính lại Accuracy trên tập Test sau loại, kèm số ảnh mỗi lớp còn lại và kết quả gốc. | P0 |
| G15 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0364 | CM6 / Validation và Test | Nêu chênh lệch 98,21% và 95,97%, việc chọn mô hình trên Validation có thể gây lạc quan. Dùng Test làm kết quả chính. Chưa coi chênh lệch là phép chứng minh duy nhất cho nguyên nhân. | P1 |
| G16 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0365 | CM7 / Bảng 4.10 | Tính mean và SD MCA/Top-5 từ giá trị theo seed, ghi nguồn tệp. Với FT0 dùng kết quả của checkpoint Feature Extraction tương ứng, suy luận lại nếu chưa lưu kết quả. | P0 |
| G17 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0366 | CM8 / Grad-CAM theo mặt nạ | Ưu tiên rút 2.7.2 còn đoạn ý tưởng, giữ công thức (2.19) theo góp ý và chuyển phép đo định lượng sang hướng phát triển nếu chưa thực hiện. | P1 |
| G18 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0367 | CM9 / Kết luận | Dùng khung xanh, điền số liệu đã xác minh và đánh giá MT1–MT5. Các kết quả web, rà trùng và luật kết hợp chỉ được ghi hoàn thành sau khi có đầu ra. | P1 |
| G19 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0368 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G20 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0369 | HT1 / Bố cục năm chương | Dùng dàn ý năm chương do GVHD bổ sung cho lần hiệu chỉnh này, sau đó cập nhật mục lục và danh mục khi nội dung ổn định. | P1 |
| G21 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0370 | HT2 / Tổng kết Chương 4 | Kiểm tra tiêu đề 4.7 và Heading cấp 2. Xóa bản trùng 4.6.6 nếu còn, cập nhật dẫn chiếu. | P2 |
| G22 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0371 | HT3 / Trạng thái triển khai | Rà các vị trí được liệt kê, thay thì động từ sau khi từng chức năng có bằng chứng, dẫn đến Chương 5. | P1 |
| G23 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0372 | HT4 / Tên Bảng 4.11 | Đổi tên tại bảng và danh mục thành “Chỉ số macro của M2 trên tập kiểm thử qua ba seed”, giữ số liệu đã xác minh. | P2 |
| G24 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0373 | HT5 / Trích dẫn IEEE | Lấy bảng đổi số của GVHD làm mốc. Kiểm tra hai chiều số dẫn–mục nguồn, URL cụ thể và thông tin tác giả, năm, DOI. Giữ bản đối chiếu để tránh dùng số cũ. | P1 |
| G25 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0374 | HT6 / Dàn trang và môi trường | Rà đoạn trống theo danh sách. Lấy phiên bản Python từ đầu ra của đúng lần thực nghiệm nếu có, không dùng phiên bản máy khác thay thế. Bổ sung đủ các viết tắt được yêu cầu. | P1 |
| G26 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0375 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G27 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0376 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G28 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0377 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G29 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0378 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G30 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0379 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G31 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0380 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G32 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0381 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G33 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0382 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G34 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0383 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G35 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0384 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G36 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0385 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G37 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0386 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G38 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0387 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G39 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0388 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G40 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0389 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G41 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0390 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G42 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0391 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G43 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0392 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G44 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0393 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G45 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0394 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G46 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0395 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G47 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0396 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G48 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0397 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G49 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0398 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G50 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0399 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G51 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0400 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G52 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0401 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G53 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0402 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G54 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0403 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G55 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0404 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G56 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0405 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G57 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0406 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G58 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0407 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G59 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0408 | Ngân sách trang do GVHD đề xuất | Đọc cùng hàng của Bảng GV.1. Dùng làm mốc phân bổ nội dung, kiểm tra tổng số trang sau khi hoàn thiện và theo mẫu khoa. | P2 |
| G60 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0409 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G61 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0410 | Tổ chức góp ý | Giữ nội dung này trong tài liệu theo dõi. Xóa khối góp ý khỏi bản nộp sau khi các yêu cầu được xử lý. | P2 |
| G62 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0411 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G63 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0412 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G64 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0413 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G65 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0414 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G66 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0415 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G67 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0416 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G68 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0417 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G69 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0418 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G70 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0419 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G71 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0420 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G72 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0421 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G73 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0422 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G74 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0423 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G75 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0424 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G76 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0425 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G77 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0426 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G78 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0427 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G79 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0428 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G80 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0429 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G81 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0430 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G82 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0431 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G83 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0432 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G84 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0433 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G85 | Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1 — P0434 | Lộ trình do GVHD đề xuất | Đọc cùng hàng của Bảng GV.2. Đối chiếu ngày và đầu ra với tiến độ thực tế, giữ việc chạy lại M1 là tùy chọn có điều kiện. | P1 |
| G86 | CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.3.1 Mục tiêu nghiên cứu — P0464 | MT5 | Áp dụng đoạn xanh dưới góp ý, duy trì trạng thái chưa hoàn thành cho kiểm thử chưa chạy. Đối chiếu với Chương 5 và Kết luận cuối. | P0 |
| G87 | Chương 1 / 1.3.2 / ngay sau Bảng 1.1 — P0495 | Bảng 1.1 / MT5 | Thêm hàng MT5 đúng bốn cột theo câu gợi ý, dẫn kiểm thử và công thức Chương 5. | P1 |
| G88 | CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.5.4 Khoảng trống nghiên cứu và đóng góp của đề tài — P0564 | Đóng góp Đ1–Đ4 | Dùng phần xanh làm bản nháp. Đối chiếu từng khẳng định “đã rà”, “được tích hợp”, “được kiểm thử” với đầu ra thật trước khi chấp nhận. | P1 |
| G89 | CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.7.2 Bố cục khóa luận — P0599 | Bố cục khóa luận | Dùng phần xanh mô tả đủ năm chương và Kết luận, đồng bộ tiêu đề thực tế và mục lục. | P2 |
| G90 | CHƯƠNG 2 CƠ SỞ LÝ THUYẾT / 2.7.2 Tỷ lệ năng lượng trong vùng hoa và giới hạn — P0848 | Rút phần mặt nạ | Thực hiện lựa chọn ở CM8 và giữ số (2.19), cập nhật các dẫn đến phép đo chưa làm. | P1 |
| G91 | CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.2.2 Kiểm tra và tổ chức dữ liệu — P0880 | Rà ảnh nghi trùng | Theo CM5, lưu cả cặp ứng viên và quyết định trực quan. Điền δ và số lượng thực tế vào phần xanh, báo rõ quy tắc loại ảnh khỏi Test. | P0 |
| G92 | CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.1 Thiết lập huấn luyện chung — P1056 | Phiên bản Python | Kiểm tra nhật ký môi trường hoặc chạy lệnh trên đúng môi trường thực nghiệm còn lưu. Nếu thiếu lịch sử phiên bản, ghi cần xác minh. | P1 |
| G93 | CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning — P1087 | Thuật toán 3.1 | So sánh công thức chọn checkpoint và mã giả với mã callback M2. Kiểm tra patience, min_delta, cách phá hòa và so sánh FE–FT trước khi mô tả là quy tắc đã dùng. | P1 |
| G94 | CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.4 Huấn luyện các mô hình khởi tạo ngẫu nhiên — P1119 | Giới hạn so sánh pretrained | Đồng bộ 4.2 và 4.6.1 với CM4, chỉ mô tả kết quả các lần chạy và kiểm định ghép cặp thực sự đã tính. | P1 |
| G95 | CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.5 Chỉ số đánh giá cảnh báo — P1216 | Mục 3.7.6 / Thuật toán 3.2 | Thực hiện CM3, lưu ngưỡng và chiều điểm cùng seed/checkpoint, chốt cách tính phân vị và so sánh < ở ngưỡng. | P0 |
| G96 | CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.2.1 Kết quả đánh giá các mô hình trên tập kiểm thử — P1404 | Bảng 4.4 và diễn giải | Thêm ghi chú M1 seed 62. Bổ sung kết quả sau loại nghi trùng theo protocol đã chốt, kèm mẫu số, giữ kết quả gốc và giới hạn so sánh. | P0 |
| G97 | CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.2.2 Đánh giá mức độ ổn định qua các seed — P1541 | McNemar M2–M1 | Ghép cùng image_id, xác nhận nhãn thật khớp, tính số ảnh chỉ từng mô hình đúng và p hai phía theo từng seed, thêm cặp so sánh vào bảng. | P0 |
| G98 | CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.3.2 Ảnh hưởng của phạm vi Fine-tuning — P1625 | MCA và Top-5 FT0–FT3 | Lấy giá trị gốc từ log đánh giá hoặc suy luận checkpoint, tính mean/SD ba seed trước khi làm tròn. Chưa đủ nguồn thì giữ cần xác minh. | P0 |
| G99 | CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.4.1 Kết quả Precision, Recall và F1-score theo lớp — P1648 | Tên Bảng 4.11 | Áp dụng HT4 ở bảng và mọi dẫn chiếu. | P2 |
| G100 | CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.4.1 Kết quả Precision, Recall và F1-score theo lớp — P1649 | Chênh lệch Validation–Test | Thực hiện CM6, dùng giá trị chưa làm tròn nếu tính chênh lệch chính xác. Phân biệt chọn cấu hình với đánh giá cuối. | P1 |
| G101 | CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.2 Kết quả đánh giá ảnh ngoài danh mục — P1849 | Mục 4.5.4 | Điền Bảng 4.16 từ kết quả Thuật toán 3.2. Chốt lại thứ tự 4.5.3/4.5.4 vì góp ý vừa yêu cầu số 4.5.4 vừa đặt trước mục Hạn chế. | P0 |
| G102 | CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.7 Tổng kết chương — P1904 | Mục 4.7 | Tiêu đề đã xuất hiện bằng chữ xanh, kiểm tra cấp Heading và dẫn mục lục. | P2 |
| G103 | CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB — P1908 | Chương 5 | Hoàn thiện demo Flask đơn giản theo CM1, dùng mã, ảnh chụp và kết quả thật để thay chỗ trống. | P0 |
| G104 | CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.1 Phân tích yêu cầu — P1911 | Mục 5.1 | Viết yêu cầu chức năng, phi chức năng và use case theo những chức năng thực sự triển khai, liên kết MT5 và bộ kiểm thử. | P1 |
| G105 | CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống — P1914 | Mục 5.2 | Vẽ sơ đồ kiến trúc và tuần tự theo Flask /predict, tệp .keras, nhãn CSV và ngưỡng JSON. Chốt trường request/response và HTTP status theo Bảng 5.1. | P1 |
| G106 | CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo — P1934 | Mục 5.3 | Triển khai Thuật toán 5.1 với resize cạnh ngắn 256, cắt giữa 224 và miền [0,255]. Kiểm tra RGB/EXIF/alpha, ánh xạ và stable log-sum-exp. | P0 |
| G107 | CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.4 Giao diện ứng dụng — P1953 | Mục 5.4 | Chụp bốn trạng thái giao diện sau khi chạy thật, chọn ví dụ có dự đoán tham chiếu và ghi kết quả thật. | P1 |
| G108 | CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng — P1955 | Mục 5.5 | Chạy TC01–TC10, đối chiếu Softmax và Top-5 trên cùng ảnh với notebook. Đo 100 yêu cầu sau 10 lượt khởi động theo phần xanh, lưu số đo thô. | P0 |
| G109 | CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng — P2041 | Báo cáo hiệu năng và nhất quán | Ghi cấu hình máy, Δ lớn nhất, số ảnh Top-5 khớp và số ca đạt. So thời gian suy luận với 43,654 ms/ảnh trong bối cảnh phần cứng khác nhau. Xác minh chỗ dẫn Bảng 5.4 vì khung hiện có Bảng 5.3. | P1 |
| G110 | KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN / đầu phần — P2045 | Kết luận và hướng phát triển | Dùng các mục xanh sau góp ý, điền kết quả MT1–MT5 và giới hạn. Các mở rộng chỉ đưa vào hướng phát triển. | P1 |
| G111 | TÀI LIỆU THAM KHẢO — P2055 | Đổi số tài liệu tham khảo | Bảo toàn toàn bộ bảng đổi số ở phụ lục góp ý này. Áp dụng số mới cho mọi chỗ dẫn, kể cả lời mới chèn và Phụ lục A. | P1 |
| G112 | TÀI LIỆU THAM KHẢO — P2056 | Định dạng IEEE | Chuẩn hóa theo ví dụ xanh [9], kiểm tra dữ kiện từng tài liệu gốc trước khi bổ sung, giữ các số mới. | P2 |
| G113 | TÀI LIỆU THAM KHẢO — P2058 | URL nguồn tên hoa | Mở đích hyperlink hiện có để xác minh, ghi URL trang cụ thể và ngày truy cập cho nguồn tương ứng với số mới. Nguồn chưa đủ chứng minh taxon phải ghi cần xác minh. | P1 |

## Kế hoạch chỉnh sửa

| Giai đoạn | Công việc | Đầu ra và điều kiện hoàn thành |
| --- | --- | --- |
| 1. Chốt bằng chứng | Xác định checkpoint/seed, bộ chia, nhãn, dự đoán, logits và log. Xác minh M1 weights=None, môi trường và callback. | Có danh mục hiện vật và các mục thiếu được đánh dấu cần xác minh. |
| 2. Rà dữ liệu và bổ sung thống kê | Thực hiện dHash, đánh giá Test sau loại theo quy tắc công bố, McNemar M2–M1 và Bảng 4.10 từ log. | Các số có tệp nguồn, mẫu số và cách tổng hợp qua seed, giữ kết quả gốc. |
| 3. Hiệu chỉnh cảnh báo | Chỉ dùng ID Validation để chọn ngưỡng. Chạy ba luật theo Thuật toán 3.2, xuất Bảng 4.16. | Có ngưỡng gắn seed/checkpoint, kết quả ID/OOD, luật chọn và giới hạn được giải thích. |
| 4. Xây Flask | Thực hiện API, nạp mô hình một lần, tiền xử lý và ánh xạ đúng, giao diện Top-5 và cảnh báo theo Chương 5. | Demo xử lý ảnh hợp lệ và lỗi, có ảnh chụp giao diện thật. |
| 5. Kiểm thử và đo | Chạy TC01–TC10, đo Δ và Top-5 cùng ảnh, đo 100 yêu cầu sau 10 warm-up trên cấu hình máy được ghi lại. | Có kết quả từng ca, dữ liệu độ trễ, trung bình/trung vị/p95 và tỷ lệ đạt thật. |
| 6. Viết lại nội dung | Đối chiếu Đ1–Đ4, các thuật toán, Tóm tắt/Abstract, MT5, Chương 5 và Kết luận. | Các câu ở thì hoàn thành chỉ còn ở phần có bằng chứng, mọi `[…]` cần điền được xử lý. |
| 7. Biên tập và kiểm tra cuối | Chuẩn hóa IEEE theo số mới, chú thích, mục 4.7, danh mục, đoạn trống. Chuyển xanh thành đen và bỏ nhận xét đỏ khi chốt. | Cập nhật trường và kiểm tra bản hiển thị cuối, xác nhận số trang/chú thích/đích trích dẫn. |

Lịch trong tệp nguồn phân công 19–20/11 cho rà trùng/McNemar/log, 21/11 cho ngưỡng, 21–25/11 cho Flask, 25–26/11 cho kiểm thử, 26–28/11 cho viết, 29/11 cho rà cuối và 30/11 cho nộp. Tại ngày lập tài liệu 20/11/2026, cần kiểm tra tiến độ thực tế trước khi xác nhận lịch này. Ước lượng “nửa ngày”, “dưới 10 phút” và “1–2 giờ GPU” là ước lượng của GVHD trong nhận xét, chưa được đo lại.

## Các điểm cần kiểm chứng

1. **Dữ liệu có sẵn.** Tệp nhận xét nói đã có logits. Cần kiểm kê logits của ID Validation, ID Test và OOD ở từng seed. Nhãn dự đoán hoặc cờ Top-5 đúng không đủ để tính ngưỡng Energy.
2. **Ngưỡng kết hợp.** Mỗi ngưỡng ở phân vị 2,5% hỗ trợ kiểm soát tỷ lệ từ chối trên mẫu hiệu chỉnh theo luật hợp. TPR 95% trên Test vẫn phải đo. Cần chốt phép nội suy phân vị, xử lý điểm bằng nhau, cỡ mẫu và số học.
3. **Tập sau loại nghi trùng.** Định nghĩa δ, phạm vi cặp, điều kiện loại ảnh và việc loại sau xác minh trực quan phải được ghi rõ. Bộ chia gốc tiếp tục làm mốc kết quả TN1.
4. **Mã giả huấn luyện.** Kiểm tra min_delta và patience thực tế trước khi khẳng định Thuật toán 3.1 là bản sao của quy trình đã chạy. Không đổi lịch sử thí nghiệm theo mã giả mới.
5. **Validation–Test.** Góp ý chỉ ra tính lạc quan khi chọn cấu hình trên Validation. Chênh lệch số liệu chưa tách riêng được tất cả nguyên nhân, nên trình bày giới hạn suy luận.
6. **Đánh số mục mới.** Câu “thêm 4.5.4 ngay trước Hạn chế” cần sắp lại thứ tự các mục 4.5.3/4.5.4. Góp ý tổng quan nhắc Bảng 5.2–5.4, còn phần xanh thấy Bảng 5.1–5.3. Cần thống nhất vị trí bảng kết quả nhất quán web–notebook.
7. **Nguồn tham khảo.** Các số trong góp ý HT5 có chỗ dùng lại phạm vi số cũ. Đối chiếu bảng đổi số toàn văn trong phụ lục toàn văn chữ đỏ của tài liệu này trước khi sửa URL. Không tự đổi lại thứ tự cũ.
8. **Thông tin phiên bản.** Cần nhật ký gốc để xác minh Python 3.13.16. Mô tả “Kaggle thường dùng” trong lời góp ý chưa thay thế được bằng chứng phiên bản của lần chạy.
9. **Bộ kiểm thử.** TC01/TC02 trong khung xanh kỳ vọng ảnh thuộc lớp không bị cảnh báo. Một số ảnh ID vẫn có thể bị từ chối theo ngưỡng. Cần chọn ca minh họa xác định và báo cả tỷ lệ từ chối ID trên tập đánh giá.
10. **Tính thời gian.** Thuật toán yêu cầu T_up, T_dec, T_pre, T_inf và T_post. Xác định ranh giới đo ở server/client để báo đúng T_resp, đặc biệt phần truyền tệp. Giữ log thời gian và điều kiện kết nối.

## Hồ sơ đối chiếu màu chữ và công thức

Đã duyệt toàn bộ 3100 đoạn XML của thân báo cáo, gồm đoạn trong bảng, các công thức OMML, mục lục, tài liệu tham khảo và Phụ lục A. Có 113 đoạn chứa chữ đỏ `FF0000` và 227 đoạn chứa chữ xanh dương `0070C0`. Mỗi đoạn chứa chữ đỏ được gán một mã G theo đúng thứ tự XML. Mã cũng được cấp cho tiêu đề và từng ô của hai bảng góp ý để bảo toàn đủ chữ đỏ, vì vậy số mã lớn hơn số yêu cầu chuyên môn độc lập.

Ký hiệu **P0001** là số thứ tự đoạn trong `word/document.xml`, đếm cả đoạn rỗng và đoạn trong ô bảng. Đây là mốc kỹ thuật để tìm lại nội dung, không phải số trang in. Vị trí chương/mục được ghi theo tiêu đề và ngữ cảnh thật. Tài liệu chưa dựng lại Word để xác nhận số trang, màu hiển thị theo theme hoặc chữ nằm bên trong ảnh raster.

Đã kiểm tra chữ đỏ/xanh được định dạng trực tiếp ở các phần XML văn bản khác trong DOCX. Kết quả kiểm kê các run có chữ nằm trong phần thân tài liệu. Các màu xanh `176589`, `17556B` là nhóm màu khác và không tự động được coi là góp ý của giảng viên. Tệp không có phần `word/comments.xml`.

khối đối chiếu chữ xanh ghi đầy đủ các đoạn chữ xanh dương để truy vết nội dung đã chèn và các mẫu cần điền. Những số dẫn tài liệu màu xanh cũng được giữ trong kiểm kê, tránh đánh đồng tất cả chữ xanh với nhận xét. Các công thức mới dùng OMML. Dưới đây là chuỗi ký hiệu tuyến tính trích từ OMML để nhận diện, cần đọc cấu trúc phân số/tổng trong Word khi triển khai.

| Đoạn | Chuỗi ký hiệu OMML |
| --- | --- |
| P0882 | `dHa,b=k=1641hka≠hkb` |
| P1089 | `e*=argmine∈E*Lvale, E*=argmaxeMCAvale` |
| P1219 | `τm=QαSmx:x∈Dval, m∈MSP,E` |
| P1221 | `wx=1SMSPx<τMSP ∨ SEx<τE` |
| P1223 | `Cov=ANID, AccA=1Ax∈A​1yx=yx` |
| P2013 | `Tresp=Tup+Tdec+Tpre+Tinf+Tpost` |
| P2015 | `Δ=maxx∈Smaxc∈Ypcwebx-pcnbx` |

- 113 mã G tương ứng 113 đoạn chứa chữ đỏ, giữ thứ tự xuất hiện.
- 227 mã X tương ứng 227 đoạn chứa chữ xanh dương.
- Kiểm kê run có văn bản và màu định dạng trực tiếp trong các phần XML được ghi dưới đây. Số run có thể lớn hơn số đoạn do một câu bị chia thành nhiều run.

- `word/document.xml#FF0000` có 196 run chứa chữ.
- `word/document.xml#0070C0` có 341 run chứa chữ.

Tài liệu được tạo bằng cách đọc XML và đối chiếu ngữ cảnh của báo cáo. Chưa kiểm tra ảnh chụp hoặc bản dựng từng trang. Việc quy lời nhận xét cho GVHD dựa trên lời giới thiệu trong chính tệp, chưa xác thực danh tính tác giả qua chữ ký hay lịch sử chỉnh sửa.

<details>
<summary>Toàn văn 227 đoạn chữ xanh dương theo thứ tự xuất hiện</summary>

Mỗi khối là nguyên văn phần xanh `0070C0` ở một đoạn, theo thứ tự xuất hiện. Với đoạn chỉ tô xanh số trích dẫn, ngữ cảnh rút gọn được ghi riêng để định vị. Chữ xanh là nội dung gợi ý hoặc sửa trực tiếp, chưa phải bằng chứng kết quả đã đạt.

### X001 — P0063

**Vị trí** — TÓM TẮT.

```text
Gợi ý viết lại: Mô hình được chọn đã được tích hợp vào ứng dụng web Flask có cảnh báo ảnh ngoài danh mục theo luật kết hợp MSP và điểm năng lượng; ứng dụng vượt qua […]/10 ca kiểm thử chức năng với thời gian phản hồi trung vị […] ms trên CPU.
```

### X002 — P0465

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.3.1 Mục tiêu nghiên cứu.

```text
Gợi ý viết lại: MT5. Xây dựng ứng dụng web (Flask) cho phép tải ảnh và trả về Top-5 loài hoa với tên hiển thị ưu tiên tiếng Việt đã đối chiếu, sau đó đến tên khoa học và nhãn tiếng Anh; tích hợp cảnh báo ảnh ngoài danh mục tại ngưỡng cố định; kiểm thử chức năng, tính nhất quán suy luận và thời gian phản hồi (Chương 5).
```

### X003 — P0565

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.5.4 Khoảng trống nghiên cứu và đóng góp của đề tài.

```text
Gợi ý viết lại: Từ khoảng trống trên, khóa luận có bốn đóng góp chính:
```

### X004 — P0566

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.5.4 Khoảng trống nghiên cứu và đóng góp của đề tài.

```text
Đ1. Giao thức so sánh có kiểm soát. Bốn mô hình M0–M3 được huấn luyện với ba seed trên cùng một bộ chia phân tầng 80/10/10 cố định, đã rà ảnh gần trùng giữa các tập theo (3.1). Kết quả được báo cáo kèm khoảng tin cậy bootstrap theo ảnh và kiểm định McNemar ghép cặp, cho phép tách dao động do seed với dao động do mẫu kiểm thử.
```

### X005 — P0567

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.5.4 Khoảng trống nghiên cứu và đóng góp của đề tài.

```text
Đ2. Bằng chứng ablation về học chuyển giao EfficientNet-B0. Khóa luận định lượng ảnh hưởng của tăng cường dữ liệu trực tuyến (A0/A1) và phạm vi mở khóa backbone (FT0–FT3) khi giữ BN đóng băng, từ đó chọn cấu hình A1 + FT3 bằng quy trình hai giai đoạn và quy tắc chọn checkpoint (3.2) (Thuật toán 3.1).
```

### X006 — P0568

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.5.4 Khoảng trống nghiên cứu và đóng góp của đề tài.

```text
Đ3. Luật cảnh báo ảnh ngoài danh mục kết hợp hai điểm. Thực nghiệm cho thấy MSP và điểm năng lượng cho kết quả trái chiều: Energy tốt hơn trên hoa ngoài danh mục (Near-OOD), MSP tốt hơn trên ảnh không phải hoa (Far-OOD). Khóa luận đề xuất luật cảnh báo kết hợp hai ngưỡng, ngưỡng được hiệu chỉnh chỉ trên ảnh Validation trong danh mục theo (3.3)–(3.4), và đánh giá tại ngưỡng cố định theo (3.5) (Thuật toán 3.2).
```

### X007 — P0569

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.5.4 Khoảng trống nghiên cứu và đóng góp của đề tài.

```text
Đ4. Ứng dụng web nhận diện hoa có kiểm chứng. Mô hình được tích hợp vào ứng dụng Flask với bảng ánh xạ 102 lớp sang tên hiển thị tiếng Việt có nguồn đối chiếu (Phụ lục A). Ứng dụng được kiểm thử chức năng, kiểm tra nhất quán suy luận giữa web và môi trường huấn luyện theo (5.2) và đo thời gian phản hồi theo (5.1) (Thuật toán 5.1, Chương 5).
```

### X008 — P0600

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.7.2 Bố cục khóa luận.

```text
Gợi ý viết lại: Ngoài phần mở đầu, khóa luận gồm năm chương và phần kết luận. Chương 1 trình bày bối cảnh, bài toán, mục tiêu, câu hỏi nghiên cứu, các nghiên cứu liên quan và đóng góp của đề tài. Chương 2 trình bày cơ sở lý thuyết về CNN, học chuyển giao, EfficientNet-B0, các chỉ số đánh giá, Grad-CAM và cảnh báo ngoài danh mục. Chương 3 mô tả dữ liệu, quy trình huấn luyện hai giai đoạn (Thuật toán 3.1), thiết kế thực nghiệm và luật cảnh báo (Thuật toán 3.2). Chương 4 trình bày kết quả thực nghiệm và thảo luận theo RQ1–RQ4. Chương 5 trình bày thiết kế, xây dựng và kiểm thử ứng dụng web (Thuật toán 5.1). Phần Kết luận tổng hợp kết quả, đóng góp, hạn chế và hướng phát triển.
```

### X009 — P0881

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.2.2 Kiểm tra và tổ chức dữ liệu.

```text
Gợi ý viết lại: Để rà ảnh trùng hoặc gần trùng, mỗi ảnh được thu nhỏ về 9 × 8 điểm ảnh xám và mã hóa thành chuỗi dHash 64 bit h(a), trong đó bit thứ k bằng 1 khi điểm ảnh bên trái sáng hơn điểm ảnh bên phải liền kề. Khoảng cách Hamming giữa hai ảnh a và b được tính theo công thức (3.1).
```

### X010 — P0882

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.2.2 Kiểm tra và tổ chức dữ liệu.

```text
	(3.1)
```

### X011 — P0883

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.2.2 Kiểm tra và tổ chức dữ liệu.

```text
Trong công thức (3.1), h_k(a) là bit thứ k của mã dHash và 𝟙[·] bằng 1 khi điều kiện đúng. Một cặp ảnh thuộc hai tập khác nhau được xem là nghi trùng khi d_H(a, b) ≤ δ, với δ = […] (thường chọn 5–8). Các cặp nghi trùng giữa Train–Test và Train–Validation được kiểm tra trực quan. Kết quả ghi nhận […] cặp nghi trùng Train–Test, trong đó […] cặp trùng thực sự. Accuracy của M0–M3 trên tập Test sau khi loại các ảnh trùng là […] (Bảng 4.4, cột bổ sung).
```

### X012 — P1088

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
Gợi ý viết lại: Gọi MCA_val(e) và L_val(e) là MCA và hàm mất mát trên tập xác thực tại epoch e. Checkpoint được chọn theo công thức (3.2): ưu tiên MCA cao nhất, nếu nhiều epoch có cùng MCA thì chọn epoch có hàm mất mát nhỏ nhất.
```

### X013 — P1089

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
	(3.2)
```

### X014 — P1090

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
Quy tắc (3.2) được dùng thống nhất cho cả hai giai đoạn và để so sánh checkpoint cuối của giai đoạn trích xuất đặc trưng với giai đoạn tinh chỉnh. Thuật toán 3.1 tóm tắt toàn bộ quy trình huấn luyện M2.
```

### X015 — P1091

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
Thuật toán 3.1. Huấn luyện hai giai đoạn và chọn checkpoint cho M2
```

### X016 — P1092

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
Đầu vào: D_train, D_val; backbone B khởi tạo ImageNet; chính sách tăng cường A1; tập khối mở khóa U = {block5, block6, block7, top_conv}; η_FE = 10⁻³, η_FT = 10⁻⁵; số epoch tối đa E_FE, E_FT; độ kiên nhẫn P
```

### X017 — P1093

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
Đầu ra: checkpoint θ*
```

### X018 — P1094

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
1:	Tạo mô hình f(x) = Dense₁₀₂(Dropout(GAP(B(x, training = False))))
```

### X019 — P1095

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
2:	// Giai đoạn 1 – Feature Extraction
```

### X020 — P1096

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
3:	Đóng băng toàn bộ B; chỉ đầu phân loại được cập nhật
```

### X021 — P1097

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
4:	θ_FE ← HUẤN_LUYỆN(f, A1(D_train), D_val, AdamW(η_FE), E_FE, P)
```

### X022 — P1098

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
5:	// Giai đoạn 2 – Fine-tuning
```

### X023 — P1099

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
6:	Nạp θ_FE; mở khóa các lớp thuộc U, trừ các lớp BatchNormalization
```

### X024 — P1100

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
7:	Biên dịch lại f với bộ tối ưu mới AdamW(η_FT)
```

### X025 — P1101

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
8:	θ_FT ← HUẤN_LUYỆN(f, A1(D_train), D_val, AdamW(η_FT), E_FT, P)
```

### X026 — P1102

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
9:	θ* ← checkpoint tốt hơn giữa θ_FE và θ_FT theo quy tắc (3.2)
```

### X027 — P1103

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
10:	return θ*
```

### X028 — P1104

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
Thủ tục HUẤN_LUYỆN(f, D_tr, D_v, opt, E, P):
```

### X029 — P1105

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
11:	best ← (−∞, +∞); chờ ← 0
```

### X030 — P1106

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
12:	for e = 1 to E do
```

### X031 — P1107

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
13:	Cập nhật f trên các lô của D_tr bằng opt với hàm mất mát (2.5)
```

### X032 — P1108

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
14:	Tính MCA_val(e) theo (2.11) và L_val(e) trên D_v
```

### X033 — P1109

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
15:	if MCA_val(e) > best.MCA or (MCA_val(e) = best.MCA and L_val(e) < best.L) then
```

### X034 — P1110

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
16:	Lưu checkpoint; best ← (MCA_val(e), L_val(e)); chờ ← 0
```

### X035 — P1111

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
17:	else chờ ← chờ + 1; if chờ ≥ P then break
```

### X036 — P1112

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
18:	Giảm tốc độ học theo ReduceLROnPlateau trên L_val
```

### X037 — P1113

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
19:	return checkpoint đã lưu
```

### X038 — P1115

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

```text
Điểm then chốt của Thuật toán 3.1 là backbone luôn được gọi với training = False và các lớp BN không được mở khóa (dòng 1 và dòng 6), nhờ đó thống kê BN học từ ImageNet không bị phá vỡ bởi các lô nhỏ của dữ liệu hoa [22]. Với FT3, số tham số được cập nhật ở giai đoạn 2 là […] trên tổng 4.180.233 tham số.
```

### X039 — P1217

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng
```

### X040 — P1218

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
Gợi ý viết lại: Kết quả AUROC và FPR95 không cho biết ứng dụng sẽ cảnh báo thế nào tại một ngưỡng cụ thể. Mặt khác, ngưỡng không được chọn trên chính tập Test hoặc tập OOD dùng để báo cáo. Vì vậy, ngưỡng của mỗi điểm S_m được chọn chỉ trên ảnh trong danh mục của tập Validation, bằng phân vị mức α theo công thức (3.3).
```

### X041 — P1219

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
	(3.3)
```

### X042 — P1220

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
Trong công thức (3.3), S_MSP(x) là MSP theo (2.20), S_E(x) = −E_OOD(x) là điểm năng lượng theo (2.23), Q_α là phân vị mức α. Với một điểm đơn lẻ, α = 0,05 bảo đảm khoảng 95% ảnh ID của Validation được chấp nhận, tương ứng điểm vận hành của FPR95. Do MSP và Energy bổ sung cho nhau (mục 4.5.2), luật cảnh báo kết hợp được định nghĩa theo công thức (3.4).
```

### X043 — P1221

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
	(3.4)
```

### X044 — P1222

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
Ảnh bị cảnh báo (w(x) = 1) khi ít nhất một trong hai điểm thấp hơn ngưỡng. Để tỷ lệ chấp nhận ảnh ID của luật kết hợp vẫn xấp xỉ 95%, mỗi ngưỡng dùng α = 0,025. Ngoài TPR và FPR theo (2.21)–(2.22) tại ngưỡng cố định, khóa luận báo cáo độ phủ Cov và độ chính xác trên các ảnh ID được chấp nhận Acc_A theo công thức (3.5).
```

### X045 — P1223

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
	(3.5)
```

### X046 — P1224

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
Trong công thức (3.5), A là tập ảnh ID của Test không bị cảnh báo, N_ID = 819. Thuật toán 3.2 trình bày toàn bộ quy trình. Ba luật được so sánh: chỉ MSP (α = 0,05), chỉ Energy (α = 0,05) và luật kết hợp (α = 0,025 cho mỗi điểm); kết quả trình bày ở mục 4.5.4.
```

### X047 — P1225

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
Thuật toán 3.2. Hiệu chỉnh ngưỡng và luật cảnh báo kết hợp MSP + Energy
```

### X048 — P1226

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
Đầu vào: mô hình M2 đã huấn luyện f; tập xác thực D_val (chỉ ảnh ID); mức α; các tập đánh giá ID_test, Near-OOD, Far-OOD
```

### X049 — P1227

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
Đầu ra: τ_MSP, τ_E; TPR, FPR theo từng nhóm; Cov, Acc_A
```

### X050 — P1228

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
1:	// Bước 1 – hiệu chỉnh ngưỡng, chỉ dùng ảnh ID của Validation
```

### X051 — P1229

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
2:	for each x in D_val do
```

### X052 — P1230

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
3:	z ← f(x); S_MSP(x) ← max_c softmax(z)_c theo (2.20); S_E(x) ← −E_OOD(x) theo (2.23)
```

### X053 — P1231

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
4:	τ_MSP ← Q_α({S_MSP(x)}); τ_E ← Q_α({S_E(x)}) theo (3.3)
```

### X054 — P1232

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
5:	// Bước 2 – áp dụng ngưỡng cố định trên dữ liệu đánh giá
```

### X055 — P1233

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
6:	for each x in ID_test ∪ Near-OOD ∪ Far-OOD do
```

### X056 — P1234

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
7:	Tính S_MSP(x), S_E(x); w(x) ← luật cảnh báo (3.4)
```

### X057 — P1235

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
8:	TPR ← tỷ lệ ảnh ID_test có w = 0; FPR_near, FPR_far ← tỷ lệ ảnh OOD có w = 0, theo (2.21)–(2.22)
```

### X058 — P1236

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
9:	A ← {x ∈ ID_test : w(x) = 0}; tính Cov và Acc_A theo (3.5)
```

### X059 — P1237

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.6 Luật cảnh báo tại ngưỡng cố định cho ứng dụng.

```text
10:	return τ_MSP, τ_E, TPR, FPR_near, FPR_far, Cov, Acc_A
```

### X060 — P1850

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
4.5.4 Đánh giá cảnh báo tại ngưỡng cố định
```

### X061 — P1851

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Gợi ý viết lại: Ngưỡng được chọn trên 819 ảnh Validation theo (3.3) với M2 ở từng seed. Bảng 4.16 so sánh ba luật cảnh báo trên ID Test, Near-OOD và Far-OOD tại ngưỡng cố định, theo các chỉ số (2.21), (2.22) và (3.5).
```

### X062 — P1852

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Bảng 4.16. Kết quả cảnh báo tại ngưỡng cố định (trung bình ± độ lệch chuẩn qua ba seed)
```

### X063 — P1853

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Luật cảnh báo
```

### X064 — P1854

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
TPR ID (%)
```

### X065 — P1855

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
FPR Near-OOD (%)
```

### X066 — P1856

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
FPR Far-OOD (%)
```

### X067 — P1857

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Cov (%)
```

### X068 — P1858

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Acc_A (%)
```

### X069 — P1859

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Chỉ MSP (α = 0,05)
```

### X070 — P1860

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X071 — P1861

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X072 — P1862

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X073 — P1863

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X074 — P1864

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X075 — P1865

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Chỉ Energy (α = 0,05)
```

### X076 — P1866

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X077 — P1867

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X078 — P1868

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X079 — P1869

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X080 — P1870

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X081 — P1871

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Kết hợp (3.4) (α = 0,025)
```

### X082 — P1872

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X083 — P1873

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X084 — P1874

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X085 — P1875

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X086 — P1876

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
[…]
```

### X087 — P1877

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.4 Đánh giá cảnh báo tại ngưỡng cố định.

```text
Luật kết hợp được kỳ vọng giữ FPR thấp trên cả hai nhóm OOD, vì mỗi nhóm có ít nhất một điểm phân biệt tốt. Các em nhận xét dựa trên số liệu thật: luật nào có FPR lớn nhất trên mỗi nhóm thấp nhất, TPR thực tế có gần 95% hay không, và Acc_A tăng bao nhiêu so với Accuracy 95,97% khi bỏ các ảnh bị cảnh báo. Luật được chọn sẽ được dùng trong ứng dụng ở Chương 5.
```

### X088 — P1903

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.7 Tổng kết chương.

```text
4.7 Tổng kết chương
```

### X089 — P1907

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB.

```text
CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB
```

### X090 — P1909

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB.

```text
Chương này trình bày việc tích hợp mô hình M2 (A1 + FT3) vào ứng dụng web nhận diện hoa, gồm phân tích yêu cầu, kiến trúc hệ thống, mô-đun suy luận và cảnh báo, giao diện và kết quả kiểm thử.
```

### X091 — P1910

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.1 Phân tích yêu cầu.

```text
5.1 Phân tích yêu cầu
```

### X092 — P1912

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.1 Phân tích yêu cầu.

```text
Yêu cầu chức năng gồm: (YC1) tải một ảnh từ máy tính hoặc điện thoại; (YC2) hiển thị ảnh đã tải và loài hoa dự đoán; (YC3) hiển thị danh sách Top-5 kèm tên hiển thị, tên khoa học và điểm dự đoán; (YC4) cảnh báo khi ảnh có dấu hiệu ngoài 102 lớp; (YC5) thông báo lỗi rõ ràng khi tệp không hợp lệ. Yêu cầu phi chức năng gồm: thời gian phản hồi trung vị trên CPU không quá […] ms, dung lượng tệp tối đa 10 MB, hỗ trợ JPG, PNG và WEBP, kết quả suy luận trên web trùng với kết quả trong môi trường thực nghiệm.
```

### X093 — P1913

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
5.2 Kiến trúc hệ thống
```

### X094 — P1915

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Ứng dụng gồm ba thành phần. Giao diện HTML, CSS và JavaScript gửi ảnh lên máy chủ bằng yêu cầu POST. Máy chủ Flask kiểm tra tệp, gọi mô-đun suy luận và trả kết quả dạng JSON. Mô-đun suy luận nạp mô hình, bảng nhãn và ngưỡng cảnh báo một lần khi khởi động để tránh chi phí nạp lại ở mỗi yêu cầu.
```

### X095 — P1916

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Bảng 5.1. Đặc tả API của ứng dụng
```

### X096 — P1917

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Phương thức
```

### X097 — P1918

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Đường dẫn
```

### X098 — P1919

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Đầu vào
```

### X099 — P1920

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Đầu ra
```

### X100 — P1921

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
GET
```

### X101 — P1922

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
/
```

### X102 — P1923

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
—
```

### X103 — P1924

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Trang giao diện chính
```

### X104 — P1925

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
POST
```

### X105 — P1926

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
/predict
```

### X106 — P1927

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
multipart/form-data, trường image
```

### X107 — P1928

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
JSON: top1, top5 [{tên hiển thị, tên khoa học, điểm}], warning, message, time_ms
```

### X108 — P1929

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
GET
```

### X109 — P1930

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
/health
```

### X110 — P1931

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
—
```

### X111 — P1932

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

```text
Trạng thái mô hình đã nạp, model_id
```

### X112 — P1933

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
5.3 Mô-đun suy luận và cảnh báo
```

### X113 — P1935

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
Mô-đun suy luận thực hiện Thuật toán 5.1. Bước tiền xử lý dùng đúng quy tắc của tập Test ở mục 3.3.1 để tránh sai lệch giữa môi trường huấn luyện và môi trường phục vụ. Chỉ số đầu ra của mô hình được đổi sang mã Oxford rồi mới tra tên hiển thị theo Phụ lục A, vì thứ tự lớp của nguồn Hugging Face khác thứ tự mã Oxford (mục 3.2.2).
```

### X114 — P1936

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
Thuật toán 5.1. Xử lý yêu cầu nhận diện ảnh hoa trên ứng dụng web
```

### X115 — P1937

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
Đầu vào: tệp ảnh F từ trình duyệt; mô hình f (A1 + FT3) nạp một lần khi khởi động; ngưỡng τ_MSP, τ_E từ Thuật toán 3.2; bảng nhãn L (Phụ lục A)
```

### X116 — P1938

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
Đầu ra: phản hồi JSON gồm Top-5, cờ cảnh báo, thông báo lỗi (nếu có) và thời gian xử lý
```

### X117 — P1939

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
1:	if F rỗng or đuôi tệp ∉ {jpg, jpeg, png, webp} or |F| > 10 MB then return lỗi 400 kèm thông báo
```

### X118 — P1940

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
2:	try img ← giải mã F; xoay theo EXIF; chuyển sang RGB (bỏ kênh alpha, nhân bản ảnh xám)
```

### X119 — P1941

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
3:	catch return lỗi 422 “Không đọc được ảnh”
```

### X120 — P1942

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
4:	x ← CẮT_GIỮA₂₂₄(ĐỔI_CỠ_CẠNH_NGẮN₂₅₆(img)), kiểu float32 trong [0, 255]   ▷ giống hệt pipeline Test
```

### X121 — P1943

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
5:	z ← f(x); p ← softmax(z)
```

### X122 — P1944

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
6:	T₅ ← năm chỉ số lớn nhất của p theo (1.3)
```

### X123 — P1945

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
7:	S_MSP ← max_c p_c; S_E ← log Σ_c exp(z_c); w ← luật (3.4) với τ_MSP, τ_E
```

### X124 — P1946

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
8:	for each c in T₅ do
```

### X125 — P1947

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
9:	k ← L.mã_Oxford[c]; thêm (L.tên_hiển_thị[k], L.tên_khoa_học[k], p_c) vào danh sách kết quả
```

### X126 — P1948

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
10:	if w = 1 then thông báo “Ảnh có thể không thuộc 102 loài hoa được hỗ trợ”
```

### X127 — P1949

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
11:	return JSON {top1, top5, cảnh_báo = w, thông_báo, thời_gian_ms}
```

### X128 — P1951

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

```text
Để kiểm tra tính nhất quán, một tập S gồm […] ảnh Test được suy luận đồng thời trong notebook thực nghiệm và qua API. Sai lệch lớn nhất giữa hai véc-tơ điểm Softmax được tính theo công thức (5.2) trong mục 5.5; ứng dụng được xem là nhất quán khi Δ < 10⁻⁴ và Top-5 trùng nhau trên mọi ảnh.
```

### X129 — P1952

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.4 Giao diện ứng dụng.

```text
5.4 Giao diện ứng dụng
```

### X130 — P1954

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
5.5 Kiểm thử ứng dụng
```

### X131 — P1956

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Bảng 5.2. Các ca kiểm thử chức năng
```

### X132 — P1957

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Mã
```

### X133 — P1958

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Đầu vào
```

### X134 — P1959

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Kết quả mong đợi
```

### X135 — P1960

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Kết quả thực tế
```

### X136 — P1961

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Đạt
```

### X137 — P1962

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC01
```

### X138 — P1963

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh JPG thuộc 102 lớp
```

### X139 — P1964

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Top-5, không cảnh báo
```

### X140 — P1965

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X141 — P1966

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X142 — P1967

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC02
```

### X143 — P1968

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh PNG thuộc 102 lớp
```

### X144 — P1969

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Top-5, không cảnh báo
```

### X145 — P1970

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X146 — P1971

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X147 — P1972

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC03
```

### X148 — P1973

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh điện thoại có thẻ EXIF xoay
```

### X149 — P1974

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh đúng hướng, kết quả như ảnh đã xoay tay
```

### X150 — P1975

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X151 — P1976

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X152 — P1977

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC04
```

### X153 — P1978

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh PNG có kênh alpha
```

### X154 — P1979

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Chuyển RGB, dự đoán bình thường
```

### X155 — P1980

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X156 — P1981

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X157 — P1982

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC05
```

### X158 — P1983

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh xám một kênh
```

### X159 — P1984

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Chuyển RGB, dự đoán bình thường
```

### X160 — P1985

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X161 — P1986

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X162 — P1987

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC06
```

### X163 — P1988

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh hoa ngoài danh mục
```

### X164 — P1989

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Hiển thị cảnh báo
```

### X165 — P1990

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X166 — P1991

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X167 — P1992

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC07
```

### X168 — P1993

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Ảnh không phải hoa
```

### X169 — P1994

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Hiển thị cảnh báo
```

### X170 — P1995

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X171 — P1996

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X172 — P1997

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC08
```

### X173 — P1998

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Tệp .txt đổi đuôi .jpg
```

### X174 — P1999

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Lỗi 422 “Không đọc được ảnh”
```

### X175 — P2000

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X176 — P2001

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X177 — P2002

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC09
```

### X178 — P2003

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Tệp lớn hơn 10 MB
```

### X179 — P2004

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Lỗi 400 về dung lượng
```

### X180 — P2005

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X181 — P2006

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X182 — P2007

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
TC10
```

### X183 — P2008

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Gửi biểu mẫu không có tệp
```

### X184 — P2009

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Lỗi 400 yêu cầu chọn ảnh
```

### X185 — P2010

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X186 — P2011

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X187 — P2012

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Thời gian phản hồi của một yêu cầu được phân rã theo công thức (5.1), trong đó T_up là thời gian nhận tệp, T_dec là thời gian giải mã ảnh, T_pre là thời gian tiền xử lý, T_inf là thời gian suy luận của mô hình và T_post là thời gian tra nhãn và tạo JSON. Mỗi thành phần được đo bằng time.perf_counter trên N = 100 yêu cầu sau 10 yêu cầu khởi động.
```

### X188 — P2013

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
	(5.1)
```

### X189 — P2014

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Tính nhất quán giữa ứng dụng và notebook thực nghiệm được đo bằng sai lệch lớn nhất Δ theo công thức (5.2), với p^web và p^nb là véc-tơ điểm Softmax của cùng ảnh x thu được qua API và trong notebook.
```

### X190 — P2015

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
	(5.2)
```

### X191 — P2016

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Bảng 5.3. Thời gian phản hồi của ứng dụng trên CPU (ms, N = 100)
```

### X192 — P2017

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Thành phần
```

### X193 — P2018

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Trung bình
```

### X194 — P2019

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Trung vị
```

### X195 — P2020

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
Phân vị 95%
```

### X196 — P2021

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
T_up + T_dec
```

### X197 — P2022

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X198 — P2023

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X199 — P2024

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X200 — P2025

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
T_pre
```

### X201 — P2026

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X202 — P2027

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X203 — P2028

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X204 — P2029

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
T_inf
```

### X205 — P2030

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X206 — P2031

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X207 — P2032

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X208 — P2033

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
T_post
```

### X209 — P2034

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X210 — P2035

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X211 — P2036

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X212 — P2037

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
T_resp (5.1)
```

### X213 — P2038

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X214 — P2039

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X215 — P2040

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

```text
[…]
```

### X216 — P2042

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.6 Tổng kết chương.

```text
5.6 Tổng kết chương
```

### X217 — P2043

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.6 Tổng kết chương.

```text
Chương 5 đã xây dựng ứng dụng web tích hợp mô hình M2 và luật cảnh báo kết hợp. Ứng dụng đạt […]/10 ca kiểm thử chức năng, sai lệch suy luận so với môi trường thực nghiệm Δ = […], thời gian phản hồi trung vị […] ms trên CPU. Kết quả cho thấy mô hình có thể vận hành trong ứng dụng tra cứu hoa qua ảnh ở quy mô thử nghiệm.
```

### X218 — P2044

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
```

### X219 — P2046

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
1. Kết quả đạt được
```

### X220 — P2047

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
Khóa luận đã xây dựng và đánh giá hệ thống nhận diện 102 loài hoa của Oxford 102 Flowers bằng học chuyển giao EfficientNet-B0. Về MT1, dữ liệu được tổ chức theo bộ chia phân tầng 80/10/10 cố định, tách biệt theo mã ảnh và đã rà ảnh gần trùng (phát hiện […] cặp). Về MT2, M2 (A1 + FT3) đạt Accuracy 95,97 ± 0,49%, MCA 95,53 ± 0,40%, Macro-F1 95,56 ± 0,40% và Top-5 Accuracy 99,76 ± 0,24% trên 819 ảnh Test qua ba seed, ổn định hơn EfficientNet-B0 học từ đầu và cao hơn MobileNetV2 pretrained 2,32 điểm phần trăm. Về MT3, lỗi tập trung ở các lớp ít ảnh Test và các cặp gần nhau về hình thái như Trà – Malva, Mõm sói – Đậu thơm. Về MT4, Grad-CAM cho thấy vùng kích hoạt chủ yếu nằm trên bông hoa ở các ảnh minh họa; MSP và Energy cho kết quả trái chiều giữa Near-OOD và Far-OOD, và luật kết hợp tại ngưỡng cố định đạt […]. Về MT5, ứng dụng web Flask đã được xây dựng, đạt […]/10 ca kiểm thử với thời gian phản hồi trung vị […] ms.
```

### X221 — P2048

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
2. Đóng góp của khóa luận
```

### X222 — P2049

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
Khóa luận có bốn đóng góp Đ1–Đ4 đã nêu ở mục 1.5.4: giao thức so sánh có kiểm soát nhiều seed kèm kiểm định thống kê; bằng chứng ablation về tăng cường dữ liệu và phạm vi fine-tuning (Thuật toán 3.1); luật cảnh báo kết hợp MSP và Energy hiệu chỉnh trên Validation (Thuật toán 3.2); và ứng dụng web có kiểm chứng nhất quán và thời gian phản hồi (Thuật toán 5.1).
```

### X223 — P2050

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
3. Hạn chế
```

### X224 — P2051

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
Kết quả dựa trên một bộ chia cố định và ba seed; một số lớp chỉ có 4–9 ảnh Test nên chỉ số theo lớp còn dao động lớn. Grad-CAM mới được phân tích trực quan trên 18 ảnh. Tập Near-OOD chỉ gồm ba nhóm hoa và tập Far-OOD có độ phân giải thấp. Ứng dụng mới được kiểm thử ở quy mô thử nghiệm, chưa đánh giá trên ảnh hoa chụp thực tế tại Việt Nam.
```

### X225 — P2052

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
4. Hướng phát triển
```

### X226 — P2053

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN.

```text
Các hướng phát triển gồm: đánh giá theo nhiều bộ chia (k-fold) và theo bộ chia chính thức của Oxford 102 Flowers; đo định lượng Grad-CAM bằng tỷ lệ năng lượng trong mặt nạ hoa (2.19) trên toàn tập Test; hiệu chỉnh xác suất bằng temperature scaling và thử các phương pháp phát hiện OOD khác như ODIN hoặc khoảng cách Mahalanobis; mở rộng danh mục với các loài hoa phổ biến ở Việt Nam; chuyển mô hình sang TensorFlow Lite để chạy trực tiếp trên điện thoại.
```

### X227 — P2057

**Vị trí** — TÀI LIỆU THAM KHẢO.

```text
Gợi ý viết lại: M. Tan and Q. V. Le, “EfficientNet: Rethinking model scaling for convolutional neural networks,” in Proc. 36th Int. Conf. Machine Learning (ICML), vol. 97, 2019, pp. 6105–6114.
```

</details>

## Phụ lục: toàn văn chữ đỏ

Mỗi khối dưới đây giữ nguyên chuỗi chữ đỏ, gồm dấu câu, số liệu, dấu `[…]`, lỗi gõ nếu có và bảng đổi số tài liệu tham khảo. Các ô bảng GV.1/GV.2 được liệt kê theo thứ tự hàng rồi cột như cấu trúc tệp. Văn bản trong khối là trích dẫn nguồn.

### G01 — P0062

**Vị trí** — TÓM TẮT.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Câu cuối cần sửa khi ứng dụng đã xong (không để “giai đoạn tiếp theo”). Gợi ý câu thay thế:
```

### G02 — P0067

**Vị trí** — ABSTRACT.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Sửa câu cuối của Abstract tương ứng với Tóm tắt.
```

### G03 — P0352

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN (bản báo cáo ngày 18/11/2026)
```

### G04 — P0353

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Chỉ dẫn đọc bản góp ý.

```text
Cách đọc: Phần chữ đỏ là góp ý để các em tự hiệu chỉnh; phần chữ xanh dương là đoạn cô viết lại hoặc đề xuất chèn trực tiếp. Sau khi sửa xong, các em xóa toàn bộ phần đỏ (kể cả khối nhận xét này), đổi chữ xanh về màu đen và cập nhật lại Mục lục, Danh mục hình, Danh mục bảng (chọn toàn bộ, nhấn F9).
```

### G05 — P0354

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
1. Đánh giá chung
```

### G06 — P0355

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Báo cáo được viết cẩn thận, giọng văn khoa học, thận trọng khi diễn giải. Thiết kế thực nghiệm tốt so với mặt bằng khóa luận: bốn mô hình (M0–M3) × ba seed trên cùng bộ chia cố định, có khoảng tin cậy bootstrap, kiểm định McNemar, thí nghiệm ablation (tăng cường dữ liệu, phạm vi fine-tuning), phân tích theo lớp, Grad-CAM và đánh giá OOD bằng MSP/Energy. Bản hiện tại dài 123 trang, phần chính (Chương 1–4) khoảng 83 trang.
```

### G07 — P0356

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Tuy nhiên, tên đề tài là “Ứng dụng nhận diện loài hoa qua ảnh bằng CNN” nhưng ứng dụng web chưa được xây dựng: Tóm tắt, MT5, mục 1.6.3, 3.8 đều ghi “giai đoạn tiếp theo/dự kiến”. Báo cáo cũng chưa có Chương 5 về ứng dụng và chưa có phần Kết luận. Đây là hai việc bắt buộc phải xong trước 30/11/2026. Ngoài ra, đề tài thuộc ngành KHMT nên cần nêu rõ đóng góp khoa học và trình bày thuật toán chính bằng mã giả; cô đã viết sẵn Đ1–Đ4 (mục 1.5.4), Thuật toán 3.1, 3.2, 5.1 và các công thức (3.1)–(3.5), (5.1)–(5.2).
```

### G08 — P0357

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Về tính khả thi: khối lượng còn lại vừa sức trong 11 ngày nếu các em không huấn luyện thêm mô hình mới. Các việc cô đề nghị chỉ dùng checkpoint và logits đã lưu (rà trùng ảnh, ngưỡng cảnh báo cố định, McNemar M2–M1) cộng với một ứng dụng Flask đơn giản. Những ý tưởng nâng cao (Grad-CAM định lượng trên toàn tập, k-fold, hiệu chỉnh nhiệt độ, triển khai di động) chỉ đưa vào Hướng phát triển.
```

### G09 — P0358

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
2. Góp ý chuyên môn
```

### G10 — P0359

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM1 – Ứng dụng web (bắt buộc). Xây dựng ứng dụng Flask theo Thuật toán 5.1 và viết Chương 5 theo dàn ý cô đã chèn sau Chương 4 (14–16 trang): yêu cầu, kiến trúc, API, mô-đun suy luận, giao diện, kiểm thử (Bảng 5.2), thời gian phản hồi (5.1) và kiểm tra nhất quán web–notebook (5.2).
```

### G11 — P0360

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM2 – Đóng góp khoa học và thuật toán. Mục 1.5.4 hiện chỉ liệt kê việc đã làm. Cô viết lại thành bốn đóng góp Đ1–Đ4 có thể kiểm chứng. Ba thuật toán chính: 3.1 (huấn luyện hai giai đoạn và chọn checkpoint theo (3.2)), 3.2 (hiệu chỉnh ngưỡng và luật cảnh báo kết hợp MSP + Energy), 5.1 (xử lý yêu cầu nhận diện trên web). Không cần thêm thuật toán khác.
```

### G12 — P0361

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM3 – Cơ chế cảnh báo chưa được kiểm chứng tại ngưỡng cố định. AUROC/FPR95 chỉ đo khả năng tách, chưa phải hiệu năng của ứng dụng. Kết quả hiện có cho thấy MSP tốt trên Far-OOD còn Energy tốt trên Near-OOD, đây chính là cơ sở cho một luật kết hợp hai ngưỡng. Ngưỡng phải chọn chỉ trên tập Validation ID theo (3.3) (không dùng ảnh OOD, không dùng Test) rồi báo cáo trên Test + OOD theo (3.4)–(3.5), mục 4.5.4 mới. Việc này chỉ cần logits, làm trong khoảng nửa ngày.
```

### G13 — P0362

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM4 – Kết quả M1 cần được kiểm tra. EfficientNet-B0 học từ đầu (M1) đạt 97,80% ở seed 42, cao hơn M2 pretrained cùng seed (96,46%); trong khi M1 seed 62 chỉ đạt 89,99% và lại dùng quy tắc dừng sớm khác hai seed còn lại. Học từ đầu trên khoảng 6.500 ảnh mà vượt mô hình pretrained là bất thường, các em cần: (i) xác nhận M1 thực sự dùng weights=None; (ii) rà ảnh trùng/gần trùng giữa Train và Test (CM5); (iii) bổ sung McNemar M2–M1 theo từng seed; (iv) nếu kịp, chạy lại M1 seed 62 với cùng quy tắc dừng (khoảng 1–2 giờ GPU), nếu không kịp thì ghi chú rõ dưới Bảng 4.4. Phần thảo luận không nên kết luận M2 “vượt trội” M1, chỉ nên nói M2 ổn định hơn.
```

### G14 — P0363

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM5 – Rò rỉ do ảnh gần trùng. Oxford 102 Flowers có nhiều ảnh chụp liên tiếp cùng một cây; chia ngẫu nhiên 80/10/10 dễ đưa các ảnh gần trùng vào cả Train và Test, làm Accuracy lạc quan. Dùng dHash 64 bit và khoảng cách Hamming (3.1) để rà, báo cáo số cặp nghi trùng và Accuracy trên Test sau khi loại các ảnh đó (không cần huấn luyện lại).
```

### G15 — P0364

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM6 – Chênh lệch Validation–Test. FT3 đạt 98,21% trên Validation nhưng M2 chỉ đạt 95,97% trên Test. Các em cần nêu rõ đây là thiên lệch lạc quan do chọn cấu hình và checkpoint trên cùng tập Validation, nên chỉ số Test mới là kết quả báo cáo chính.
```

### G16 — P0365

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM7 – Bảng 4.10 ghi các cột “TB” “đọc từ Hình 4.7”. Số liệu trong bảng phải tính từ log, không đọc từ biểu đồ; bổ sung MCA và Top-5 của FT0.
```

### G17 — P0366

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM8 – Mục 2.7.2 và công thức (2.19) định nghĩa tỷ lệ năng lượng trong vùng hoa nhưng cả báo cáo không tính. Hoặc tính trên 18 ảnh minh họa (mặt nạ có sẵn trong bộ dữ liệu), hoặc rút 2.7.2 còn một đoạn ngắn và chuyển sang Hướng phát triển. Cô khuyên chọn cách thứ hai nếu thiếu thời gian.
```

### G18 — P0367

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– CM9 – Kết luận và hướng phát triển chưa có. Cô đã viết bản nháp sau Chương 5, các em điền số liệu thật vào các chỗ […].
```

### G19 — P0368

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
3. Góp ý hình thức
```

### G20 — P0369

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– HT1. Bố cục mới gồm 5 chương và phần Kết luận (cô đã viết lại mục 1.7.2). Sau khi sửa phải cập nhật Mục lục, Danh mục hình, Danh mục bảng.
```

### G21 — P0370

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– HT2. Mục “4.6.6 Tổng kết chương” phải là mục cấp 2 “4.7 Tổng kết chương” (cô đã sửa trực tiếp).
```

### G22 — P0371

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– HT3. Khi ứng dụng đã xong, đổi toàn bộ các câu “sẽ…”, “dự kiến…”, “thuộc giai đoạn triển khai” (Tóm tắt, Abstract, MT5, 1.6.3, 1.7.1, 3.2.2, 3.8, 4.6.6) sang thì đã hoàn thành và dẫn tới Chương 5.
```

### G23 — P0372

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– HT4. Tên Bảng 4.11 không khớp nội dung: bảng chứa chỉ số macro, không phải kết quả theo từng lớp. Đổi thành “Chỉ số macro của M2 trên tập kiểm thử qua ba seed”.
```

### G24 — P0373

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– HT5. Tài liệu tham khảo: cô đã đánh số lại theo thứ tự trích dẫn lần đầu (kiểu IEEE) và sửa trực tiếp mọi trích dẫn trong bài, kể cả Phụ lục A; bảng đối chiếu số cũ → số mới ở đầu mục Tài liệu tham khảo. Các em thống nhất một định dạng (IEEE) cho tất cả mục và bổ sung URL đầy đủ cho các mục chỉ ghi tên miền ([17] và [49]–[93]).
```

### G25 — P0374

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
– HT6. Xóa các đoạn trống thừa (sau MT5, sau 1.3.2, sau Bảng 1.1, cuối 1.4.2, trước 2.4, sau Bảng 2.1…). Kiểm tra lại phiên bản “Python 3.13.16” ở mục 3.5.1. Danh mục viết tắt cần có đủ MSP, OOD, ID, FPR95, MCA, TPR, FPR, API.
```

### G26 — P0375

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
4. Dự kiến số trang sau khi chỉnh sửa
```

### G27 — P0376

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Bảng GV.1. Ngân sách trang đề xuất
```

### G28 — P0377

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Phần
```

### G29 — P0378

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Hiện tại
```

### G30 — P0379

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Đề xuất
```

### G31 — P0380

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Nội dung chính cần thêm/bớt
```

### G32 — P0381

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Chương 1
```

### G33 — P0382

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
15
```

### G34 — P0383

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
15–16
```

### G35 — P0384

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Đ1–Đ4, MT5 hoàn chỉnh, bố cục 5 chương
```

### G36 — P0385

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Chương 2
```

### G37 — P0386

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
17
```

### G38 — P0387

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
16–17
```

### G39 — P0388

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Rút gọn 2.7.2 nếu không tính (2.19)
```

### G40 — P0389

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Chương 3
```

### G41 — P0390

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
19
```

### G42 — P0391

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
23–25
```

### G43 — P0392

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
(3.1)–(3.5), Thuật toán 3.1–3.2, mục 3.7.6
```

### G44 — P0393

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Chương 4
```

### G45 — P0394

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
32
```

### G46 — P0395

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
33–35
```

### G47 — P0396

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
McNemar M2–M1, Bảng 4.10 tính lại, mục 4.5.4
```

### G48 — P0397

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Chương 5 (mới)
```

### G49 — P0398

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
0
```

### G50 — P0399

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
14–16
```

### G51 — P0400

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Ứng dụng web, Thuật toán 5.1, (5.1)–(5.2), kiểm thử
```

### G52 — P0401

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Kết luận (mới)
```

### G53 — P0402

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
0
```

### G54 — P0403

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
3–4
```

### G55 — P0404

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Kết quả theo MT1–MT5, đóng góp, hạn chế, hướng phát triển
```

### G56 — P0405

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Tổng phần chính
```

### G57 — P0406

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
≈ 83
```

### G58 — P0407

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
≈ 104–113
```

### G59 — P0408

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Đạt yêu cầu ≥ 80–100 trang
```

### G60 — P0409

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
5. Lộ trình đến hạn nộp 30/11/2026
```

### G61 — P0410

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Bảng GV.2. Kế hoạch hoàn thiện
```

### G62 — P0411

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Thời gian
```

### G63 — P0412

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Công việc
```

### G64 — P0413

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Kết quả
```

### G65 — P0414

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
19–20/11
```

### G66 — P0415

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
dHash rà trùng (3.1); McNemar M2–M1; tính lại Bảng 4.10 từ log
```

### G67 — P0416

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Mục 3.2.2, 4.2.2, 4.3.2 cập nhật
```

### G68 — P0417

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
21/11
```

### G69 — P0418

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Chọn ngưỡng trên Validation (3.3), đánh giá tại ngưỡng cố định (3.4)–(3.5)
```

### G70 — P0419

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Mục 3.7.6, 4.5.4, Bảng 4.16
```

### G71 — P0420

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
21–25/11
```

### G72 — P0421

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Xây dựng ứng dụng Flask theo Thuật toán 5.1, bảng nhãn từ Phụ lục A
```

### G73 — P0422

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Ứng dụng chạy được, ảnh chụp giao diện
```

### G74 — P0423

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
25–26/11
```

### G75 — P0424

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Kiểm thử TC01–TC10, đo thời gian (5.1), kiểm tra nhất quán (5.2)
```

### G76 — P0425

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Bảng 5.2–5.4
```

### G77 — P0426

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
26–28/11
```

### G78 — P0427

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Viết Chương 5, Kết luận; sửa Tóm tắt/Abstract, 1.7.2, thì động từ
```

### G79 — P0428

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Bản hoàn chỉnh
```

### G80 — P0429

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
29/11
```

### G81 — P0430

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Rà soát, cập nhật mục lục, gửi cô xem lần cuối
```

### G82 — P0431

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Bản nộp 30/11
```

### G83 — P0432

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Tùy chọn
```

### G84 — P0433

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Chạy lại M1 seed 62 cùng quy tắc dừng (nếu dư thời gian)
```

### G85 — P0434

**Vị trí** — Khối NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN, trước Chương 1.

**Loại** — Tiêu đề / nhãn ô / kế hoạch trong khối góp ý.

```text
Bảng 4.4 nhất quán
```

### G86 — P0464

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.3.1 Mục tiêu nghiên cứu.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: MT5 là mục tiêu gắn với tên đề tài nên phải hoàn thành trong khóa luận này, không để “thuộc giai đoạn triển khai”. Gợi ý viết lại:
```

### G87 — P0495

**Vị trí** — Chương 1 / 1.3.2 / ngay sau Bảng 1.1.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Bổ sung một dòng cho MT5: “Ứng dụng web | Kiểm thử chức năng, nhất quán web–notebook, thời gian phản hồi | Tỷ lệ ca kiểm thử đạt, Δ theo (5.2), T_resp theo (5.1) | Chương 5”.
```

### G88 — P0564

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.5.4 Khoảng trống nghiên cứu và đóng góp của đề tài.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Mục này cần nêu đóng góp khoa học cụ thể, có thể kiểm chứng bằng kết quả trong báo cáo, thay cho cách liệt kê việc đã làm. Cô viết lại như sau, các em giữ đúng các con số sau khi bổ sung kết quả mới:
```

### G89 — P0599

**Vị trí** — CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ / 1.7.2 Bố cục khóa luận.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Cập nhật bố cục theo cấu trúc mới:
```

### G90 — P0848

**Vị trí** — CHƯƠNG 2 CƠ SỞ LÝ THUYẾT / 2.7.2 Tỷ lệ năng lượng trong vùng hoa và giới hạn.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Toàn bộ báo cáo chưa tính chỉ số E trong (2.19) (xem mục 3.7.2, 4.5.1). Nếu không kịp tính trên 18 ảnh minh họa, các em rút mục 2.7.2 còn một đoạn ngắn giới thiệu ý tưởng và chuyển phần định lượng sang Hướng phát triển; giữ công thức (2.19) để không phải đánh số lại chương 2.
```

### G91 — P0880

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.2.2 Kiểm tra và tổ chức dữ liệu.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Cần thực hiện việc rà trùng theo nội dung vì đây là điều kiện để tin vào kết quả Test (đặc biệt là kết quả M1 rất cao). Cách làm đơn giản, chạy dưới 10 phút trên CPU:
```

### G92 — P1056

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.1 Thiết lập huấn luyện chung.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Kiểm tra lại phiên bản Python: Kaggle thường dùng Python 3.10–3.12; ghi đúng theo lệnh python --version trong notebook.
```

### G93 — P1087

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.3 Giai đoạn Fine-tuning.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Mục 3.5 mô tả đúng quy trình nhưng rải rác ở nhiều đoạn. Cô đề nghị chèn quy tắc chọn checkpoint thành công thức và gom quy trình thành Thuật toán 3.1 ngay sau Hình 3.2:
```

### G94 — P1119

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.5.4 Huấn luyện các mô hình khởi tạo ngẫu nhiên.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Câu này rất đúng. Vì vậy trong 4.2 và 4.6.1, các em không nên kết luận “pretrained tốt hơn học từ đầu” chỉ từ M1–M2; xem góp ý CM4.
```

### G95 — P1216

**Vị trí** — CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU / 3.7.5 Chỉ số đánh giá cảnh báo.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Đây là phần còn thiếu để cơ chế cảnh báo có thể đưa vào ứng dụng. Cô đề nghị thêm mục 3.7.6 như sau (chỉ dùng logits đã có, không huấn luyện lại):
```

### G96 — P1404

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.2.1 Kết quả đánh giá các mô hình trên tập kiểm thử.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Đoạn này cần thận trọng hơn: ở seed 42, M1 (97,80%) cao hơn M2 (96,46%), và M1 seed 62 dùng quy tắc dừng sớm khác (mục 4.1.2). Đề nghị: (1) thêm ghi chú dưới Bảng 4.4 về quy tắc dừng của M1 seed 62; (2) bổ sung cột Accuracy sau khi loại ảnh nghi trùng (công thức (3.1)); (3) chỉ kết luận M2 ổn định hơn M1, không kết luận M2 vượt trội M1 về Accuracy khi chưa có kiểm định.
```

### G97 — P1541

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.2.2 Đánh giá mức độ ổn định qua các seed.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Bổ sung kiểm định McNemar giữa M2 và M1 theo từng seed vào Bảng 4.7 (dự đoán đã lưu theo image_id nên chỉ mất vài phút). Kết quả này trả lời trực tiếp câu hỏi M2 có thật sự tốt hơn M1 hay không.
```

### G98 — P1625

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.3.2 Ảnh hưởng của phạm vi Fine-tuning.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Không ghi số liệu “đọc từ Hình 4.7”. Các em tính lại MCA TB và Top-5 TB từ log của từng seed (kèm độ lệch chuẩn như hai cột còn lại) và điền MCA, Top-5 cho FT0 thay cho dấu gạch ngang.
```

### G99 — P1648

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.4.1 Kết quả Precision, Recall và F1-score theo lớp.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Đổi tên Bảng 4.11 thành “Chỉ số macro của M2 trên tập kiểm thử qua ba seed” cho khớp nội dung.
```

### G100 — P1649

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.4.1 Kết quả Precision, Recall và F1-score theo lớp.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Nên bổ sung một câu về chênh lệch Validation–Test: FT3 đạt 98,21% trên Validation nhưng M2 đạt 95,97% trên Test; chênh lệch khoảng 2,2 điểm phần trăm phản ánh thiên lệch lạc quan khi chọn cấu hình và checkpoint trên cùng tập Validation, nên kết quả Test là kết quả báo cáo chính.
```

### G101 — P1849

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.5.2 Kết quả đánh giá ảnh ngoài danh mục.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Thêm mục 4.5.4 ngay trước mục “Hạn chế”, dùng kết quả của Thuật toán 3.2:
```

### G102 — P1904

**Vị trí** — CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ / 4.7 Tổng kết chương.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Cô đã đổi “4.6.6 Tổng kết chương” thành mục cấp 2 “4.7 Tổng kết chương”.
```

### G103 — P1908

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Chương 5 là chương bắt buộc vì gắn với tên đề tài và MT5. Cô viết sẵn dàn ý, các đoạn mở đầu và thuật toán; các em xây dựng ứng dụng theo đúng dàn ý rồi điền nội dung, ảnh chụp và số liệu thật vào các chỗ […]. Độ dài đề nghị 14–16 trang. Ứng dụng chỉ cần đơn giản, đúng và được kiểm thử, không cần đăng nhập hay cơ sở dữ liệu.
```

### G104 — P1911

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.1 Phân tích yêu cầu.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: (2 trang) Nêu tác nhân (người dùng), yêu cầu chức năng và phi chức năng; vẽ sơ đồ use case (Hình 5.1).
```

### G105 — P1914

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.2 Kiến trúc hệ thống.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: (3 trang) Hình 5.2: sơ đồ kiến trúc (Trình duyệt ↔ Flask /predict ↔ Mô-đun suy luận ↔ Tệp mô hình .keras + bảng nhãn CSV + tệp ngưỡng JSON). Hình 5.3: sơ đồ tuần tự một yêu cầu nhận diện. Bảng 5.1: đặc tả API.
```

### G106 — P1934

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.3 Mô-đun suy luận và cảnh báo.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: (3 trang) Trình bày Thuật toán 5.1 và giải thích từng bước; nhấn mạnh tiền xử lý trên web phải giống hệt pipeline Test (cắt giữa, miền [0, 255]).
```

### G107 — P1953

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.4 Giao diện ứng dụng.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: (2–3 trang) Ảnh chụp: Hình 5.4 trang chính; Hình 5.5 kết quả Top-5 của một ảnh đúng; Hình 5.6 ảnh bị cảnh báo ngoài danh mục; Hình 5.7 thông báo lỗi tệp. Mỗi hình có một đoạn mô tả ngắn.
```

### G108 — P1955

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: (3–4 trang) Gồm kiểm thử chức năng (Bảng 5.2), kiểm tra nhất quán (5.2) và thời gian phản hồi (5.1), Bảng 5.3.
```

### G109 — P2041

**Vị trí** — CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB / 5.5 Kiểm thử ứng dụng.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Ghi rõ cấu hình máy chạy ứng dụng (CPU, RAM, hệ điều hành, phiên bản TensorFlow, Flask) và so sánh T_inf với 43,654 ms/ảnh ở Bảng 4.8. Báo cáo Δ, số ảnh có Top-5 trùng nhau và số ca kiểm thử đạt.
```

### G110 — P2045

**Vị trí** — KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN / đầu phần.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Phần bắt buộc, 3–4 trang. Cô viết bản nháp theo mục tiêu MT1–MT5; các em thay các chỗ […] bằng kết quả thật và rút gọn nếu cần.
```

### G111 — P2055

**Vị trí** — TÀI LIỆU THAM KHẢO.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Cô đã sắp xếp lại danh mục và đánh số theo thứ tự trích dẫn lần đầu trong bài (kiểu IEEE), đồng thời sửa trực tiếp mọi trích dẫn trong các chương, danh mục hình và Phụ lục A. Đối chiếu số cũ → số mới: [1]→[6]; [2]→[14]; [3]→[11]; [4]→[19]; [5]→[44]; [6]→[12]; [7]→[21]; [8]→[27]; [9]→[22]; [10]→[25]; [11]→[33]; [12]→[26]; [13]→[10]; [14]→[31]; [15]→[38]; [16]→[40]; [17]→[41]; [18]→[23]; [19]→[9]; [20]→[8]; [21]→[13]; [22]→[20]; [23]→[45]; [24]→[42]; [25]→[43]; [26]→[18]; [27]→[32]; [28]→[36]; [29]→[34]; [30]→[35]; [31]→[37]; [32]→[39]; [33]→[30]; [34]→[1]; [35]→[7]; [36]→[2]; [37]→[3]; [38]→[4]; [39]→[5]; [40]→[28]; [41]→[15]; [42]→[16]; [43]→[29]; [44]→[24]; [45]→[46]; [46]→[47]; [47]→[48]; [48]→[17]; [49]→[50]; [50]→[51]; [51]→[52]; [52]→[53]; [53]→[54]; [54]→[55]; [55]→[56]; [56]→[57]; [57]→[58]; [58]→[59]; [59]→[60]; [60]→[61]; [61]→[62]; [62]→[63]; [63]→[64]; [64]→[65]; [65]→[66]; [66]→[67]; [67]→[68]; [68]→[69]; [69]→[70]; [70]→[71]; [71]→[72]; [72]→[73]; [73]→[74]; [74]→[75]; [75]→[76]; [76]→[77]; [77]→[78]; [78]→[79]; [79]→[80]; [80]→[81]; [81]→[82]; [82]→[83]; [83]→[84]; [84]→[85]; [85]→[86]; [86]→[87]; [87]→[49]. Các số không có trong danh sách này giữ nguyên.
```

### G112 — P2056

**Vị trí** — TÀI LIỆU THAM KHẢO.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Các em thống nhất định dạng IEEE cho mọi mục: tên tác giả viết tắt tên riêng, “Tên bài,” tên tạp chí/hội nghị in nghiêng, tập, số, trang, năm, DOI hoặc URL đầy đủ. Ví dụ với mục [9]:
```

### G113 — P2058

**Vị trí** — TÀI LIỆU THAM KHẢO.

**Loại** — Nhận xét hoặc yêu cầu hiệu chỉnh.

```text
Cô góp ý: Các mục [17] và [49]–[93] chủ yếu là trang web dùng để đối chiếu tên hoa trong Phụ lục A và chỉ ghi tên miền (ví dụ “ppd.gov.vn”, “tensorflow.org”). Cần ghi URL đầy đủ của trang cụ thể và ngày truy cập.
```
