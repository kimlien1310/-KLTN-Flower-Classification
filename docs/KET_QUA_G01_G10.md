# Kết quả xử lý G01–G10

## Rà soát tiếp G07 và G10 trên dự án ổ D

Phạm vi đợt này: hoàn thiện nội dung G07 và G10 từ bản `41_`, **không chuyển sang G11**, giữ G04 mở. Nhóm đã đồng ý chạy riêng `tools/review_g07_g10_evidence.py` để đối chiếu hồ sơ cũ. Không chạy lại Flask, kiểm thử HTTP, suy luận hoặc huấn luyện M0–M3; không phát sinh phép đo thời gian mới.

Bản hiện hành cho phần sửa của đợt này là [42_BaoCaoKLTN_HoanThien_G07_G10.docx](../42_BaoCaoKLTN_HoanThien_G07_G10.docx). Bản gốc và `41_` được giữ nguyên, có kiểm tra SHA-256. Mã nguồn web, mô hình, ngưỡng, dữ liệu và các JSON thực nghiệm cũ không thay đổi.

| Yêu cầu | Kết quả và bằng chứng | Trạng thái |
| --- | --- | --- |
| G07 — ứng dụng gắn với đề tài | Có Flask, mô-đun suy luận, hiện vật và hồ sơ TC01–TC10; không chỉ có HTML. | Đã có bằng chứng cục bộ |
| G07 — Tóm tắt, MT5, §1.6.3, §3.8 và bố cục | Tóm tắt/Abstract của bản 41 đã có kết quả. Bản 42 sửa các đoạn còn nói web dự kiến, cập nhật bố cục năm chương và thêm dòng MT5 ở Bảng 1.1. | Đã hoàn thiện nội dung |
| G07 — Chương 5 và Kết luận | Bản dựng Word 42 có Chương 5 ở trang vật lý 113–126 (14 trang), Kết luận 127–129 (3 trang). Đây không phải xác nhận mục lục đã cập nhật. | Đã có; G04 vẫn mở |
| G07 — trình bày đóng góp và mã giả | Có Đ1–Đ4, Thuật toán 3.1/3.2/5.1 và công thức 3.1–3.5, 5.1–5.2 ở dạng OMML. Sửa mô tả web của Đ4 theo bằng chứng và tên dự phòng; mã giả web 5.1 được đồng bộ với mã. | Đã kiểm tra sự hiện diện; kiểm chứng chuyên môn G11 chưa thực hiện |
| G10 — yêu cầu, kiến trúc, API, suy luận, giao diện | Đối chiếu mã web, Bảng 5.1, Thuật toán 5.1 và bảy hình; dùng M2 A1 + FT3 seed 42. | Đã đối chiếu hồ sơ hiện có |
| G10 — TC01–TC02 | web_tests.json ghi HTTP 200, passed=true, warning=false cho cả hai; mã test đưa không cảnh báo vào tiêu chí đạt. Bảng 5.2 bản 42 ghi rõ. TC01 là image_08125.jpg; TC02 là PNG chuyển từ TC01, không phải ảnh độc lập. | Khớp bằng chứng; không cần chạy lại |
| G10 — TC03–TC10 | TC03 so với ảnh xoay thủ công; TC04 alpha; TC05 ảnh xám suy luận được nhưng có cảnh báo; TC06–TC07 dùng ví dụ đã chọn để thử nhánh; TC08–TC10 có lỗi đúng hồ sơ. | 10/10 theo lần chạy đã lưu, không phải lần chạy mới sau chuyển ổ |
| G10 — nhất quán web–notebook | HTTP: Top-5 đúng thứ tự 30/30, sai lệch tối đa 0,000002861. Predictor.infer dùng tf.function: đủ 102 điểm trên 30 ảnh, sai lệch tối đa 0,000002861. Eager cục bộ riêng trước đó: 0,000002563. | Phân biệt ba phạm vi; không khẳng định đã nhận đủ 102 điểm qua HTTP |
| G10 — Bảng 5.3 | Từ 100 dòng http_timings.json, cả 15 giá trị bảng và thống kê web_tests.json đều khớp. Giữ nguyên số liệu; công thức 5.1 dùng xấp xỉ vì handler có chi phí điều phối ngoài các mốc thành phần. | Đã đối chiếu từ số đo thô đã lưu |
| G10 — điều kiện đo | CPU cục bộ, N=100 sau 10 lượt khởi động; tách handler, HTTP và ví dụ trình duyệt. Không kết luận nhanh hơn Bảng 4.8 vì khác điều kiện. | Đã nêu đúng phạm vi |
| Nghiệm thu máy khác | Chưa thực hiện; nhóm sẽ nhờ thành viên khác chạy sau. | Để mở theo xác nhận của nhóm |

Hồ sơ: [evidence_review.json](../outputs/g07_g10_review/evidence_review.json). Các kiểm tra số liệu đều đạt; đây là **rà soát kết quả cũ**, không phải thực nghiệm mới. [Nhật ký sửa Word](../outputs/g07_g10_review/document_revision.json) ghi mã băm nguồn và từng thay đổi.

**Kiểm tra bàn giao:** Đã mở bản 42 trong Word, xuất [PDF kiểm tra](../outputs/g07_g10_review/42_layout_checked.pdf) và xem các trang sửa của G07, Chương 5 cùng Kết luận. Đã sửa mã giả 5.1 tra nhãn bằng `L[c]`, đồng bộ bước đọc ảnh/khóa JSON với mã và cập nhật Hình 1.2 theo web đã triển khai. Chương 5 vẫn ở trang vật lý 113–126, Kết luận 127–129. Không cập nhật toàn bộ trường mục lục/danh mục; G04 vẫn mở. Các giới hạn và kết quả cũ được giữ nguyên.

Giới hạn còn giữ: tên hoa chưa xác minh, revision dữ liệu huấn luyện lịch sử, đánh giá đại diện trên ảnh thực tế và nghiệm thu máy khác. Không tự điền tên hoặc xóa giới hạn để đánh dấu hoàn thành. G04 là bước làm sạch bản nộp/cập nhật danh mục cuối, vẫn để mở.

Phần bên dưới giữ hồ sơ của đợt trước để truy vết. Trạng thái G07/G10 được cập nhật theo bảng trên.

Cập nhật ngày 20/11/2026. Phạm vi được nhóm giao: xử lý G01–G10, chủ động chạy mã và dùng hiện vật sẵn có. Mã G theo [tài liệu góp ý](PHAN_TICH_GOP_Y_GVHD_20_11_2026.md), gồm cả tiêu đề và nhận xét chung; không phải mười yêu cầu chuyên môn độc lập.

## Bản làm việc

- [Báo cáo đã bổ sung](../41_BaoCaoKLTN_XuLy_G01_G10.docx) được tạo từ bản GVHD góp ý, không ghi đè bản gốc.
- [Bản văn Chương 5 và Kết luận đợt trước](NOI_DUNG_CHUONG_5_VA_KET_LUAN.md) phản ánh bản 41; chưa cập nhật các sửa trong bản 42. Dùng bản Word 42 cho nội dung hiện hành của G07/G10.
- Bản này **chưa phải bản nộp**. Các góp ý ngoài phạm vi còn được giữ lại; chưa xóa toàn bộ chữ đỏ hoặc chuyển toàn bộ chữ xanh về đen. Những nội dung đã xử lý ở chương mới, ngưỡng và rà trùng đã chuyển đen.
- Bản gốc GVHD SHA-256: `1466d476ca3edccca9caecc18a2b6494f07b13c032a8c909d1d53b3073628e62`.

## Trạng thái từng mã

| Mã | Kết quả xử lý | Trạng thái |
| --- | --- | --- |
| G01 | Cập nhật câu cuối Tóm tắt sau khi có demo, 10/10 ca kiểm thử và trung vị HTTP localhost 64,26 ms. | Đã sửa nội dung |
| G02 | Abstract đồng bộ với Tóm tắt, cùng điều kiện đo cục bộ. | Đã sửa nội dung |
| G03 | Tiêu đề khối nhận xét của GVHD, không phải một lỗi cần triển khai. | Đã phân loại |
| G04 | Chỉ làm sạch phần đã xử lý; giữ góp ý chưa làm để không mất dấu. Chưa cập nhật toàn bộ mục lục/danh mục bằng F9. | Còn mở đến khi xử lý các góp ý còn lại |
| G05 | Tiêu đề “Đánh giá chung”. | Không có sửa riêng |
| G06 | Nhận xét tích cực về thiết kế thực nghiệm; không lấy lời nhận xét thay cho bằng chứng kiểm chứng. | Không có sửa riêng |
| G07 | Bản 42 đồng bộ trạng thái web, MT5, §1.6.3, §3.8, bố cục năm chương và dòng MT5 ở Bảng 1.1; có các thành phần G07 yêu cầu. | Đã hoàn thiện phần triển khai/trình bày; không đánh đồng với kiểm chứng chuyên môn G11 |
| G08 | Tận dụng checkpoint/logits, không huấn luyện lại. Đã rà dHash, McNemar M2–M1, ngưỡng cố định ba seed. Giữ nghiên cứu nâng cao trong hướng phát triển. | Đã thực hiện các tác vụ bổ sung được nêu |
| G09 | Tiêu đề “Góp ý chuyên môn”. | Không có sửa riêng |
| G10 | Đối chiếu mã và hồ sơ cục bộ; TC01/TC02 không cảnh báo; 15/15 số Bảng 5.3 khớp; tách Top-5 HTTP và 102 điểm ở mô-đun. | Đã hoàn thiện nội dung và đối chiếu hồ sơ cục bộ; nghiệm thu máy khác để mở, danh mục cuối thuộc G04 |

G07/G08 là nhận xét tổng quát, có phần giao với các G sau. Không coi việc có web là bằng chứng toàn bộ góp ý, toàn bộ thuật toán huấn luyện hoặc toàn bộ báo cáo đã hoàn tất.

## Mã nguồn và hiện vật

Mã phục vụ nằm trong [web](../web/app.py); cách cài và chạy ở [README](../README.md). Dùng Flask, HTML/CSS/JavaScript và TensorFlow/Keras đã chọn. Không thêm đăng nhập, cơ sở dữ liệu, Grad-CAM trên giao diện hoặc công nghệ triển khai mới.

Mô hình là M2 A1 + FT3 seed 42, khôi phục từ `TN3/TN3_FT3_seed42/selected_best.weights.h5`, không thay kiến trúc hoặc huấn luyện lại. SHA-256 checkpoint: `22174d4f8b7599f0c14ff475b843d120fc75dc127db509879f0ea026a2444235`. Bản `.keras` và ngưỡng liên kết bằng mã băm, nằm trong `artifacts/`.

Nhãn xuất từ danh sách ClassLabel trong đầu ra đã lưu của notebook đối chiếu, tra tên theo `tên_chuẩn.xlsx`. Có đủ 102 chỉ số và 102 mã Oxford, không dùng công thức `oxford_id=class_id+1`. Ví dụ chỉ số 28 → Oxford 32 theo nguồn đã lưu. Bảng hiện tại thiếu tên tiếng Việt đã đối chiếu ở 49 lớp và thiếu tên khoa học ở 7 lớp; không tự điền các tên này. Vì vậy chưa thể coi toàn bộ yêu cầu tên tiếng Việt/tên khoa học đã hoàn tất.

Dữ liệu tải hiện tại từ Hugging Face `nkirschi/oxford-flowers`, revision `a37b1891609c0376fa81eced756e7863e1bd873b`. Xem `data/source_provenance.json`; revision lịch sử của lần huấn luyện chưa xác minh. Đã đối chiếu toàn bộ 8.189 nhãn với manifest; ảnh tái dựng và bộ chia lưu tại `data/`. Không thay bộ chia chính.

## Kiểm chứng mô hình và web

| Phép kiểm tra | Kết quả thực tế | Nguồn |
| --- | --- | --- |
| Checkpoint khôi phục so logits TN4 trên toàn Test | Top-1 và tập Top-5 khớp 819/819; sai lệch Softmax tối đa 0,000014782 | [model_verification.json](../outputs/g01_g10/model_verification.json) |
| Top-5 qua HTTP so notebook, đúng thứ tự | 30/30; sai lệch điểm tối đa 0,000002861 | [web_tests.json](../outputs/g01_g10/web_tests.json) |
| Toàn bộ 102 điểm qua mô hình cục bộ so notebook | Sai lệch tối đa 0,000002563 | Cùng hồ sơ; phép kiểm tra này không trả toàn bộ 102 điểm qua HTTP |
| TC01–TC10 | 10/10 đạt: JPG, PNG, EXIF, alpha, ảnh xám, Near-OOD, Far-OOD, tệp hỏng, tệp quá cỡ, thiếu tệp | [tests/check_demo.py](../tests/check_demo.py) |
| Trình duyệt | Có Top-5, cảnh báo và lỗi; không lỗi JavaScript trong luồng thử; không tràn ngang ở 390 pixel | [browser_checks.json](../outputs/g01_g10/browser_checks.json) |

Kiểm tra bổ sung: WEBP trả 200 và đủ Top-5; đuôi không hỗ trợ và tệp trống trả 400; `/health` báo đủ 102 lớp. Đối chiếu toàn bộ 102 điểm qua `Predictor.infer` cục bộ, dùng đúng `tf.function` của server, có sai lệch tối đa 0,000002861 và Top-5 đúng thứ tự trên 30/30 ảnh. Xem [additional_tests.json](../outputs/g01_g10/additional_tests.json). Đây là phép kiểm tra mô-đun phục vụ, không phải toàn bộ véc-tơ trả qua HTTP. Biên dịch cú pháp Python và kiểm tra dependency bằng pip bên ngoài qua `--python` đều đạt.

Hai ca OOD chức năng dùng ảnh mẫu được chọn để thử nhánh cảnh báo. Không dùng tỷ lệ 2/2 để tuyên bố hiệu năng OOD. Chưa có đánh giá đại diện trên ảnh hoa chụp thực tế Việt Nam hoặc nghiệm thu toàn bộ trình duyệt/điện thoại.

## Thời gian phản hồi

Máy: Intel Core i5-1135G7 @ 2,40 GHz, 4 nhân/8 luồng, khoảng 15,8 GiB RAM, Windows 11 build 26200, Python 3.12.8, TensorFlow 2.21.0, Keras 3.13.2, Flask 3.1.2. Số luồng TensorFlow ở chế độ mặc định (0 = tự động). Chạy CPU, mô hình nạp một lần, hàm suy luận dùng `tf.function`.

Đo một ảnh JPG cố định, 100 yêu cầu tuần tự sau 10 lượt khởi động, khách Python và Flask cùng máy. Không tạo tải đồng thời. [Số đo thô](../outputs/g01_g10/http_timings.json).

| Đại lượng (ms) | Trung bình | Trung vị | Phân vị 95% |
| --- | ---: | ---: | ---: |
| Suy luận mô hình | 38,368 | 36,406 | 45,472 |
| Xử lý handler máy chủ | 59,989 | 57,856 | 75,206 |
| HTTP loopback từ máy khách | 67,080 | 64,264 | 90,035 |

Không đồng nhất thời gian handler, HTTP và trình duyệt. Phần “receive” chỉ đo đọc tệp multipart trong handler. Lần nạp checkpoint đầu không nằm trong phép đo. Không so trực tiếp với Bảng 4.8 như một phép thử cùng môi trường.

## Cảnh báo tại ngưỡng cố định

Đã suy luận ID Validation 819 ảnh cho mỗi seed 42/52/62. Luật đơn dùng phân vị 5%, luật kết hợp dùng phân vị 2,5% cho từng điểm với nội suy tuyến tính. Chỉ dùng ID Validation để chọn ngưỡng. Test/OOD dùng để đánh giá; không điều chỉnh ngưỡng theo kết quả Test/OOD.

Điểm Energy dùng triển khai là `logsumexp(logits)`, T=1, **điểm cao hơn thiên về ID**, ngược dấu với năng lượng âm trong lý thuyết. Cảnh báo khi ít nhất một điểm nhỏ hơn ngưỡng. Ngưỡng triển khai không phải ngưỡng FPR95 trên tập đánh giá.

| Luật | ID được chấp nhận (%) | Near-OOD chấp nhận nhầm (%) | Far-OOD chấp nhận nhầm (%) | Accuracy trên ID được chấp nhận (%) |
| --- | ---: | ---: | ---: | ---: |
| MSP | 93,49 ± 0,49 | 42,44 ± 1,07 | 4,00 ± 1,76 | 98,83 ± 0,47 |
| Energy | 93,89 ± 0,32 | 32,11 ± 2,22 | 59,00 ± 10,79 | 97,49 ± 0,65 |
| Kết hợp | 95,16 ± 0,70 | 39,33 ± 4,41 | 11,33 ± 4,81 | 97,69 ± 0,55 |

Trung bình ± độ lệch chuẩn mẫu qua ba seed, không phải khoảng tin cậy. Mỗi seed đánh giá 819 ID Test, 300 Near-OOD và 300 Far-OOD. [Số liệu từng seed](../outputs/g01_g10/warning_rules_all_seeds.csv), [bảng tổng hợp](../outputs/g01_g10/warning_rules_mean_std.csv). Đã điền Bảng 4.16 và phương pháp liên quan vào bản Word làm việc.

Demo dùng luật kết hợp theo thiết kế trong góp ý, với seed 42: MSP 0,654928148 và Energy 2,038614273. Luật kết hợp không tốt nhất trên mọi tiêu chí; cảnh báo còn bỏ sót ảnh ngoài danh mục đáng kể.

## Rà gần trùng và McNemar

Rà dHash 64 bit, xám 9×8, LANCZOS, Hamming ≤5. Phát hiện 2 cặp Train–Test, 3 cặp Train–Validation và 1 cặp Validation–Test. Đã xem sáu cặp và ghi [quyết định trực quan](../outputs/g01_g10/dhash_visual_review.csv). Đó là ảnh gần trùng về nội dung, không khẳng định trùng byte.

Phân tích độ nhạy loại riêng ba ảnh Test liên quan, còn 816 ảnh; không thay Test chính, không chọn lại mô hình. Accuracy M2 các seed 42/52/62 từ 96,459/95,482/95,971% thành 96,446/95,466/95,956%. [Kết quả đủ M0–M3](../outputs/g01_g10/dhash_sensitivity.csv). Không suy rộng rằng dHash đã tìm hết mọi ảnh gần trùng hoặc xác nhận toàn bộ nguồn huấn luyện lịch sử.

McNemar hai phía chính xác M2–M1 theo seed: p=0,135156 (42), p=0,015347 (52), p≈1,235×10⁻⁷ (62). Seed 52 nghiêng về M1, seed 62 nghiêng về M2; chưa hiệu chỉnh đa kiểm định. [Bảng số liệu](../outputs/g01_g10/mcnemar_m2_m1.csv). Không gộp ba seed thành các ảnh độc lập và không kết luận M2 luôn tốt hơn M1.

## Kiểm tra báo cáo và phần còn mở

Đã mở bản sao bằng Word và xuất PDF nội bộ để kiểm tra. Bản dựng mới có 159 trang vật lý (kể cả trang đầu và góp ý); Chương 5 nằm ở trang vật lý 113–126, dài 14 trang; Kết luận ở 127–129, dài 3 trang. Số trang này là của bản dựng nội bộ, không dùng để khẳng định mục lục đã cập nhật.

Đã xem từng trang Chương 5 và Kết luận, sửa trang cuối gần trống, thống nhất MiB, làm rõ ảnh EXIF thử nghiệm và chuyển công thức của phần đã hoàn tất về đen. Đây là nghiệm thu phần mới; chưa nghiệm thu lại toàn bộ 159 trang của báo cáo chứa các góp ý đang mở. Công cụ LibreOffice không có trong runtime nên dùng Word để dựng bản kiểm tra; không cài thêm phần mềm văn phòng.

Các phần còn mở: cập nhật toàn bộ trường/danh mục khi chốt G04; nghiệm thu trên máy khác; xác minh tên còn thiếu và revision huấn luyện lịch sử; xử lý các G chuyên môn sau G10, đặc biệt FT0, số liệu đọc từ biểu đồ, đối chiếu thuật toán huấn luyện/callback và tham khảo. Không huấn luyện lại M1 seed 62 trong đợt này.

Kế hoạch chi tiết tiếp tục quản lý tại [IMPLEMENTATION_PLAN](IMPLEMENTATION_PLAN.md); tệp này ghi kết quả và trạng thái, không tạo kế hoạch cạnh tranh.
