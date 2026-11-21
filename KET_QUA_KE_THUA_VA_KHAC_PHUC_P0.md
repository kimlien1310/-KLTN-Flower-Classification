# Kết quả kế thừa G07/G10 và khắc phục P0

Ngày thực hiện: **20/11/2026**.

**Bản nền là 45; bản 42 chỉ là nguồn tham khảo bổ sung.** Đã tạo [bản Word 46](46_BaoCaoKLTN_KeThua_G07_G10_KhacPhuc_P0.docx), không ghi đè 40, 41, 42 hoặc 45. Phạm vi: kế thừa chọn lọc G01–G10 và khắc phục P0 trong [báo cáo rà soát](RA_SOAT_G01_G50_TRUOC_TIEP_TUC.md). Chưa xử lý P1, P2 hoặc G51 trở đi.

**Không chạy mã thực nghiệm, huấn luyện, suy luận, kiểm thử HTTP, tính lại chỉ số hoặc hiệu chỉnh ngưỡng.** Chỉ dùng thao tác xử lý tài liệu, đọc hồ sơ cũ và kiểm tra hậu chỉnh sửa. Không có số liệu thực nghiệm mới.

## 1. Nguồn và nhận diện phiên bản

| Nguồn | Vai trò | SHA-256 đọc đầu lượt |
| --- | --- | --- |
| [45_BaoCaoKLTN_G01_G50_GiuGopY.docx](45_BaoCaoKLTN_G01_G50_GiuGopY.docx) | Bản nền, giữ các cải tiến đúng | 4a5fe28d772c03a0c1e3725e5daf41683d2805bfb13b0d6fcb9c4677e1bb893f |
| [42_BaoCaoKLTN_HoanThien_G07_G10.docx](42_BaoCaoKLTN_HoanThien_G07_G10.docx) | Bản 42 hiện hành, đã đọc lại trực tiếp trước khi kế thừa | ebee201d331ed135d76b2fe9902c5bf776ca6ce8a5e266605d193c3b53056ddd |
| [40 có góp ý GVHD](<C:/Users/dinhl/Downloads/40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx>) | Nguồn nguyên văn cho hàng bảng và góp ý đỏ khôi phục | 1466d476ca3edccca9caecc18a2b6494f07b13c032a8c909d1d53b3073628e62 |
| [41_BaoCaoKLTN_XuLy_G01_G10.docx](41_BaoCaoKLTN_XuLy_G01_G10.docx) | Đối chiếu lịch sử, không dùng thay nền 45 | Giữ nguyên |
| [PHAN_TICH_GOP_Y_GVHD_20_11_2026.md](docs/PHAN_TICH_GOP_Y_GVHD_20_11_2026.md) | Mã G và yêu cầu gốc | Giữ nguyên |
| [RA_SOAT_G01_G50_TRUOC_TIEP_TUC.md](RA_SOAT_G01_G50_TRUOC_TIEP_TUC.md) | Căn cứ phạm vi P0; không sửa kết luận của đợt rà trước trong lượt này | Giữ nguyên |

Mã băm bản 46 trước bàn giao: **db59bd25a60f96df8e5cce74ed473a90f28a1a36422594dc5afbc3a85cc95391**.

Các mốc P của đợt rà trước không được dùng như vị trí cố định sau khi thêm hàng/góp ý. Nhật ký này định vị theo tên mục, bảng, công thức và trích đoạn.

## 2. Đối chiếu G01–G10 giữa 42 và 45

| Mã | Điều thấy khi đối chiếu | Quyết định trong bản 46 |
| --- | --- | --- |
| G01 | Hai bản có cùng đoạn Tóm tắt, gồm số M2, 10/10 ca và HTTP trung vị 64,26 ms | Giữ bản 45, không chép lại; không khôi phục lời nhắc đã có đáp ứng |
| G02 | Abstract trùng nội dung và số chính với bản 42 | Giữ nguyên bản 45 |
| G03 | Tiêu đề nhận xét vẫn có để định danh khối GVHD | Giữ nguyên |
| G04 | Bản 45 đã làm một phần việc đổi màu và loại nhận xét đã có đáp ứng; chưa phải bản sạch cuối | Kế thừa trạng thái màu hiện có; không đưa toàn bộ màu về trạng thái 42, không chạy lại G04 từ đầu |
| G05 | Tiêu đề “Đánh giá chung”, không có nội dung sửa riêng | Giữ nguyên |
| G06 | Lời nhận xét chung và mốc trang của bản GVHD đọc là thông tin lịch sử | Giữ nguyên lời đỏ, không thay số lịch sử bằng số của bản mới |
| G07 | Bản 45 đã có MT5, Đ1–Đ4, hàng MT5 Bảng 1.1, bố cục năm chương và trạng thái web. Bản 42 nêu rõ hơn phạm vi TC01–02 và đối chiếu mô-đun 102 điểm | Giữ các cải tiến của 45; bổ sung giới hạn cần thiết tại §1.6.3 và §3.8; giữ nhận xét tổng quát đỏ |
| G08 | Hai bản cùng sử dụng hiện vật đã lưu; không có lý do chép lại phần phạm vi hoặc thêm nghiên cứu | Giữ cách trình bày hiện có của 45; không huấn luyện |
| G09 | Tiêu đề khối góp ý chuyên môn | Giữ nguyên |
| G10 | Bản 42 đã làm rõ (5.1), (5.2), TC01–02 và eager/compiled/HTTP. Bản 45 có mã giả gọn hơn với giới hạn điểm ảnh, sắp xếp ổn định và mã HTTP | Kế thừa phần bằng chứng thiếu từ 42, giữ cấu trúc và cải tiến của 45; không chép toàn bộ Chương 5 |

Việc G07/G10 còn đỏ không đồng nghĩa chưa xây web. Giữ nhận xét tổng quát để theo dõi nghiệm thu, không dùng màu làm thước đo duy nhất.

## 3. Những nội dung kế thừa chọn lọc và tích hợp

Có **20 thay đổi cục bộ**: 6 đoạn thuyết minh; 6 ô của TC01–TC02; 2 dòng mã giả; 2 chỉnh sửa công thức/trình bày toán; 1 nhóm khôi phục bốn hàng bảng; 3 góp ý tổng quát khôi phục.

| Vị trí | Thay đổi ở bản 46 | Nguồn và bằng chứng |
| --- | --- | --- |
| §1.6.3 — kiểm thử ứng dụng | Giữ đoạn 45, thêm TC01–TC02 không cảnh báo trên hai tệp JPG/PNG từ cùng ảnh nguồn; không suy rộng ra mọi ảnh ID | Ý và giới hạn trong 42; [web_tests.json](outputs/g01_g10/web_tests.json), [check_demo.py](tests/check_demo.py) |
| §3.8 — đối chiếu triển khai | Phân biệt Top-5 HTTP với véc-tơ 102 điểm tại mô-đun; không coi API đã trả đủ 102 điểm | 42, [additional_tests.json](outputs/g01_g10/additional_tests.json), [check_additional.py](tests/check_additional.py) |
| §5.3 — đoạn nhất quán sau Thuật toán 5.1 | Nêu ba phạm vi: HTTP Top-5, mô-đun tf.function và mô hình eager cục bộ | Đoạn đã có ở 42, kiểm lại các khóa số liệu đã lưu |
| Thuật toán 5.1 — dòng 8 | Viết rõ lấy bản ghi r ← L[c] theo class_id | Cách tra nhãn ở 42 và [web/inference.py](web/inference.py); giữ cách tổ chức mã giả của 45 |
| Thuật toán 5.1 — dòng 11 | Nêu đúng JSON: model_id, top1, top5, warning, message, scores, timings_ms; vẫn giữ HTTP 500 khi lỗi nội bộ | 42 và mã Flask; không bỏ cải tiến mã HTTP của 45 |
| Bảng 5.2 — TC01 | Ghi image_08125.jpg; mong đợi không cảnh báo trên tệp mẫu này; thực tế HTTP 200, Top-5 hợp lệ, warning=false | Ba ô tương ứng của 42; JSON và tiêu chí test đã lưu |
| Bảng 5.2 — TC02 | Ghi PNG chuyển từ TC01, cùng điểm ảnh đã giải mã; thực tế warning=false | Ba ô tương ứng của 42; JSON và cách tạo PNG trong test |
| Đoạn sau Bảng 5.2 | Giải thích hai tệp cùng nguồn, không phải hai ảnh độc lập; kiểm tra EXIF và giới hạn hai ca OOD | Kế thừa đoạn có bằng chứng của 42 |
| Trước và tại (5.1) | Dùng quan hệ xấp xỉ; giải thích chi phí điều phối Python ngoài các mốc thành phần và phạm vi handler | 42; [web/app.py](web/app.py), [web/inference.py](web/inference.py), [hồ sơ rà đã lưu](outputs/g07_g10_review/evidence_review.json) |
| Trước và tại (5.2) | Định nghĩa p_web lấy từ Predictor.infer dùng tf.function; HTTP chỉ so Top-5. Thêm khoảng giữa hai toán tử max; giữ dấu trừ và cấu trúc toán của 45 | 42 và additional_tests.json; công thức vẫn là OMML chỉnh sửa được |

### Các số được giữ đúng phạm vi

| Phép kiểm tra đã lưu | Số được trình bày trong 46 |
| --- | --- |
| Top-5 qua HTTP so notebook, 30 ảnh | Thứ tự 30/30; sai lệch tối đa 0,000002861 |
| Đủ 102 điểm tại Predictor.infer, cùng tf.function của server | Sai lệch tối đa 0,000002861 trên 30 ảnh; đây là phép kiểm tra cục bộ mô-đun |
| Đủ 102 điểm của mô hình eager cục bộ trước đó | Sai lệch tối đa 0,000002563 |
| TC01 và TC02 | Cả hai HTTP 200, passed=true, warning=false theo hồ sơ cũ |
| Bảng 5.3 | Giữ nguyên toàn bộ 15 giá trị của bản 45; không tạo phép đo mới |

Không dùng kết quả 102 điểm cục bộ để tuyên bố endpoint công khai đã trả đủ 102 xác suất. Không đổi con số eager thành con số compiled mà không đổi mô tả phép đo.

### Cải tiến của 45 được giữ

- MT5, hàng MT5 trong Bảng 1.1, Đ1–Đ4, bố cục và Hình 1.2 không bị thay bằng bản cũ.
- Giới hạn 30 triệu điểm ảnh, sắp xếp ổn định khi hòa điểm, HTTP 400/422/500 của mã giả 45 vẫn có.
- TC03–TC10 giữ nguyên cấu trúc và nội dung; không đánh dấu lại từ lần chạy mới.
- Cột Accuracy 816 ảnh, McNemar M2–M1, FT0, Bảng 4.10, Bảng 4.11 và Bảng 4.16 không đổi.
- Hình, dữ liệu OOD, ngưỡng, checkpoint, các giá trị và giới hạn đã có không đổi.
- Không thêm Grad-CAM vào web hoặc triển khai chức năng mới.

## 4. Khôi phục Bảng GV.1 và góp ý đỏ còn mở

### 4.1. Bốn hàng Chương 1–4

Khôi phục nguyên bốn hàng từ nguồn GVHD, gồm **16 ô G32–G47**, đặt trước hàng Chương 5:

| Phần | Hiện tại trong lời GVHD | Đề xuất trong lời GVHD | Nội dung nguyên gốc |
| --- | --- | --- | --- |
| Chương 1 | 15 | 15–16 | Đ1–Đ4, MT5 hoàn chỉnh, bố cục 5 chương |
| Chương 2 | 17 | 16–17 | Rút gọn 2.7.2 nếu không tính (2.19) |
| Chương 3 | 19 | 23–25 | (3.1)–(3.5), Thuật toán 3.1–3.2, mục 3.7.6 |
| Chương 4 | 32 | 33–35 | McNemar M2–M1, Bảng 4.10 tính lại, mục 4.5.4 |

Các số trên là **mốc lịch sử và ngân sách đề nghị của GVHD**, không phải kết quả đo lại số trang bản 46. Toàn bộ hàng được khôi phục màu đỏ đúng nguồn. Các ô Chương 5 đã đổi màu đúng ở bản 45 được giữ, không trả chúng về đỏ hàng loạt.

### 4.2. Ba nhận xét tổng quát khôi phục nguyên văn

| Mã | Vị trí khôi phục | Lý do chưa được đóng |
| --- | --- | --- |
| G14 / CM5 | Sau CM1, trước nhóm góp ý hình thức | Có dHash/Accuracy cũ; danh sách kiểm đếm lớp mới và phần đối chiếu bổ sung thuộc P1 chưa thực hiện |
| G20 / HT1 | Sau tiêu đề “3. Góp ý hình thức” | Danh mục và trường tham chiếu của bản cuối chưa được nghiệm thu; không làm sạch G04 sớm |
| G24 / HT5 | Sau HT1, đúng thứ tự tương đối nguồn gốc | Còn xác minh nguồn/URL và chuẩn hóa phần tham khảo trong phạm vi tiếp theo |

Không tự sửa lời nhận xét của GVHD để biến nó thành lời xác nhận đã hoàn thành. Trạng thái “đã làm phần nào/còn phần nào” được ghi trong tài liệu này.

G07, G08, G10, G04 và toàn bộ góp ý đỏ sẵn có của bản 45 được giữ. Không phục hồi mọi nhận xét đã có đủ bằng chứng chỉ để tăng số đoạn đỏ.

**Số đếm sau chỉnh sửa:**

| Loại | Bản 45 | Bản 46 | Giải thích |
| --- | ---: | ---: | --- |
| Đoạn có chữ đỏ FF0000 | 70 | 89 | Thêm 16 đoạn ô bảng và 3 nhận xét tổng quát; không xóa đoạn đỏ cũ |
| Đoạn có chữ xanh 0070C0 | 23 | 23 | Không chuyển màu hàng loạt hoặc làm lại G04 |
| Công thức OMML | 34 | 34 | Không chuyển công thức thành ảnh |
| Lượt ảnh nhúng | 40 | 40 | Giữ ảnh của bản nền |

Đây là số đoạn có màu, không phải số mã đã hoàn thành hoặc số yêu cầu còn thiếu.

### 4.3. G04 tiếp tục ở trạng thái thực hiện một phần

Đã kế thừa những thay đổi màu đúng trong 45. Chỉ phục hồi các góp ý cần theo dõi và hàng bị mất; không đảo ngược toàn bộ việc làm sạch đã có.

**G04 vẫn mở và chỉ được đóng sau khi hoàn thành toàn bộ G01–G113**, xử lý góp ý còn lại, chốt màu, cập nhật và kiểm tra các trường/danh mục của bản nộp. Chưa làm bước đó trong lượt P0.

## 5. Kiểm tra bảo toàn và hậu chỉnh sửa

### 5.1. Bảo toàn nội dung

Đã kiểm tra trực tiếp gói DOCX:

- Chỉ word/document.xml thay đổi; tất cả thành phần khác của gói Word 46 giữ nguyên byte so với 45, gồm media, styles, numbering, relationships, header/footer và cấu hình.
- Toàn bộ các bảng ngoài Bảng GV.1, Bảng 5.2 và bảng mã giả Thuật toán 5.1 giữ nguyên XML. Trong Bảng 5.2, TC03–TC10 giữ nguyên.
- Các khối thân bài không nằm trong danh sách thay đổi giữ nguyên. Có 47 bảng như bản nền.
- Bảng 5.3 giữ nguyên XML và số liệu; các bảng thực nghiệm Chương 4 không bị chỉnh.
- Không sửa notebook, mã web, test, checkpoint, logits, CSV/JSON thực nghiệm, dữ liệu hoặc ngưỡng.
- Không sửa README, hai MD trạng thái cũ, báo cáo rà soát hoặc file thống kê của thành viên.

### 5.2. Kiểm tra hiển thị riêng phần P0

Đã mở bản 46 bằng Microsoft Word và xuất PDF nội bộ để xem các trang P0 vừa thay đổi: trang vật lý **27–28, 42, 85, 127, 132–135**.

Đã xem các hàng ngân sách khôi phục, ba lời góp ý đỏ, các đoạn §1.6.3/§3.8, mã giả 5.1, TC01–TC02, phần giải thích và công thức (5.1)/(5.2), Bảng 5.3. Các phần vừa chèn có thể đọc được; Bảng 5.2 lặp hàng tiêu đề khi sang trang, các giá trị bảng không bị đổi.

Tệp kiểm tra nội bộ nằm tại outputs/p0_review/46_word_review.pdf. Bản dựng này có **171 trang vật lý**, gồm cả trang đầu và góp ý. Đây **không phải** xác nhận ngân sách số trang hoặc nghiệm thu 171 trang; không dùng số này để cập nhật các mốc GVHD. Chưa cập nhật trường mục lục/danh mục toàn bộ và chưa lưu thay đổi từ Word vào các bản nguồn.

### 5.3. Phát hiện thêm khi Word dựng trường tham chiếu — chưa sửa ngoài P0

Ở §3.8, Word hiển thị “Lỗi! Không tìm thấy nguồn tham chiếu.” tại một số dẫn Bảng 4.8. Kiểm tra lại cấu trúc nguồn xác nhận:

- **Bản 45 đã có 73 lượt trường REF/PAGEREF trỏ tới bookmark không tồn tại trong thân tài liệu**, thuộc 32 tên đích.
- Bản 46 có cùng các lượt/tên đích thiếu; P0 không tạo mới nhóm lỗi này.
- Ví dụ tên đích: Bang_4_8, Bang_4_4, Bang_4_10, Hinh_4_11, Hinh_4_12, Hinh_4_13. Cần phân biệt lỗi bookmark với lỗi số liệu thực nghiệm.
- Văn bản cache của trường trong file nguồn còn hiển thị số bình thường, nên việc đọc chữ/đếm màu trước đó chưa đủ để phát hiện mọi lỗi khi Word dựng lại trường.

Không xóa trường, thay toàn bộ tham chiếu bằng chữ tĩnh hoặc sửa bookmark toàn báo cáo trong lượt này, vì nhóm chưa giao P1/P2. Đã giữ G20/G04 mở và ghi nhận rõ hạn chế. **Không coi bản 46 là bản nộp cuối hay khẳng định toàn bộ đánh số/tham chiếu đã ổn.**

## 6. Trạng thái sau P0 và các phần vẫn mở

| Hạng mục | Trạng thái sau đợt này | Phần chưa làm |
| --- | --- | --- |
| Kế thừa G01–G10 | Đã đối chiếu; chỉ lấy phần 42 còn thiếu và có hồ sơ hỗ trợ | Không làm lại các phần 45 đã đúng |
| G07/G10 liên quan P0 | Đã sửa các điểm về thời gian, TC01–02, 102 điểm và mã giả | Nghiệm thu tổng thể, bố cục cuối và máy khác chưa được suy ra là hoàn thành |
| Bảng GV.1 | Đã khôi phục đủ bốn hàng Chương 1–4 theo nguồn | Số trang thực của phiên bản cuối thuộc đợt sau |
| G14 | Góp ý tổng quát đã được phục hồi, kết quả cũ giữ nguyên | Chưa chạy đối chiếu danh sách số ảnh theo 102 lớp |
| G20 | Góp ý tổng quát đã được phục hồi | Chưa sửa 73 trường thiếu bookmark hoặc cập nhật toàn bộ danh mục |
| G24 | Góp ý tổng quát đã được phục hồi | Chưa xử lý URL [85] hoặc kiểm chứng thêm nguồn tham khảo |
| G04 | Thực hiện một phần, kế thừa các đổi màu đúng | Chỉ đóng sau G01–G113 và nghiệm thu bản nộp |
| P1/P2 | Chưa thực hiện | Không chạy C1/C2; không rà/chỉnh toàn bộ bố cục, nguồn và ảnh |
| G51–G113 | Không tiếp tục xử lý trong lượt này | Không tự đánh dấu hoàn thành dựa trên phần việc liên quan |

Các giới hạn tên hoa chưa xác minh, revision dữ liệu huấn luyện lịch sử và nghiệm thu trên máy khác vẫn giữ nguyên. Việc dùng máy khác chỉnh Word không phải bằng chứng đã nghiệm thu Flask.

## 7. Bàn giao

Hai hiện vật cần kiểm tra:

1. [Bản Word 46](46_BaoCaoKLTN_KeThua_G07_G10_KhacPhuc_P0.docx).
2. Tài liệu kết quả kế thừa và khắc phục P0 này.

Đợt P0 kết thúc ở phạm vi được giao. Dừng để nhóm xem bản 46; không tự chuyển sang P1, P2 hoặc G51. Nếu nhóm giao bước xác minh cần chạy mã thực nghiệm, sẽ báo trước file/lệnh, mục đích, đầu ra và ảnh hưởng tới dữ liệu, chờ đồng ý rồi mới chạy.

