# Rà soát G01–G50 trước khi tiếp tục

Ngày rà soát: **20/11/2026**. Bản đang phát triển: **45_BaoCaoKLTN_G01_G50_GiuGopY.docx**. Đây là báo cáo kiểm chứng và kế hoạch đề xuất, không phải nhật ký sửa Word.

**Kết quả chính:** 14 mã đáp ứng yêu cầu trong phạm vi có bằng chứng; 5 mã hoàn thành một phần; G04 tiếp tục mở; 5 mã về ngân sách trang chưa đủ bằng chứng phân trang; 25 mã là tiêu đề, mốc lịch sử hoặc ô bảng nhắc lại, không yêu cầu sửa riêng. Vì vậy, không thể nói “đã hoàn thành 50/50”.

**Chưa sửa hoặc lưu lại bất kỳ bản Word nào; không chạy huấn luyện, suy luận, kiểm thử HTTP, hiệu chỉnh ngưỡng, tính lại thống kê thực nghiệm hoặc cập nhật kết quả. Không sửa hai Markdown trạng thái cũ. Chỉ tạo tài liệu Markdown này. Không tiếp tục G51.**

## Phạm vi, cách kiểm tra và nguồn

Đã đọc yêu cầu G01–G50 trong tài liệu phân tích và đối chiếu lại chữ đỏ của bản GVHD. Đã đọc toàn bộ file thống kê, so sánh văn bản, bảng, công thức, màu và ảnh nhúng của bản 41 với bản 45; kiểm tra các đoạn thay đổi cùng ngữ cảnh. Đã đọc mã liên quan và các hồ sơ số liệu đã lưu. Các thao tác phân tích cấu trúc DOCX/ZIP và đọc tệp không thực thi notebook hay các script thực nghiệm.

Chữ đỏ/xanh được kiểm tra từ các run trong OOXML: **FF0000** và **0070C0**. Hai màu khác **176589/17556B** dùng ở các phần khác của tài liệu không tự động được tính là góp ý xanh. Không tìm thấy tracked insertion/deletion hoặc comment anchor trong thân ba bản 40/41/45; góp ý chủ yếu nằm trong nội dung màu.

Các mốc **P** trong tài liệu này chỉ là bộ định vị kỹ thuật của **bản đang nêu**, bao gồm đoạn trong bảng. Kết luận luôn kèm tên chương/mục/bảng hoặc trích đoạn; không đối chiếu bằng P đơn độc, không dùng một số “0”, “15”, “32” ở bảng khác để nhận diện ô góp ý.

**Giới hạn kiểm tra hình thức:** chưa mở hoặc dựng lại phân trang của bản 45 trong lượt này. Không tạo PDF/PNG vì phạm vi chỉ cho tạo Markdown. Cache mục lục cho biết những gì tệp đang lưu, không đủ để xác nhận vị trí hiển thị, độ nét khi in, ngắt trang hay mọi tham chiếu sau cập nhật trường. Số trang của bản 42 không được chuyển sang bản 45.

### Danh mục nguồn để truy vết

Mọi đường dẫn tương đối bên dưới tính từ thư mục dự án chính **D:\KHÓA LUẬN TỐT NGHIỆP**. Junction C không phải một bản sao khác.

| Mã nguồn | Tệp/hiện vật đã đọc | Vai trò |
| --- | --- | --- |
| E01 | [Bản GVHD 40](<C:/Users/dinhl/Downloads/40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx>); [phân tích góp ý](docs/PHAN_TICH_GOP_Y_GVHD_20_11_2026.md) | Bản 40 có góp ý nằm trực tiếp trong Downloads, không tìm thấy cùng tên trong repository. Đã kiểm tra SHA-256 khớp tài liệu phân tích. Bản 40 có hậu tố 18-11-2026 trong dự án là tệp khác, không dùng thay nguồn góp ý. |
| E02 | [Bản 45](45_BaoCaoKLTN_G01_G50_GiuGopY.docx) | Bản phát triển hiện hành được rà, giữ nguyên. |
| E03 | [Thống kê của thành viên](Thong_ke_chinh_sua_G01_G50.docx) | Phần mở rộng thực tế là .docx; có đủ 50 dòng G, nhưng không có cột trạng thái chuẩn “Hoàn thành”. Cột “theo thống kê” bên dưới tóm tắt lời tệp này, không gán thêm trạng thái mà thành viên chưa ghi. |
| E04 | [Bản 41](41_BaoCaoKLTN_XuLy_G01_G10.docx); [kết quả G01–G10](docs/KET_QUA_G01_G10.md); [kế hoạch](docs/IMPLEMENTATION_PLAN.md) | Căn cứ kế thừa. Hai MD còn ghi tiến độ đợt trước, không được tự xem là trạng thái bản 45 và không chỉnh trong lượt này. |
| E05 | [Rà soát G07/G10 đã lưu](outputs/g07_g10_review/evidence_review.json); [nhật ký bản 42](outputs/g07_g10_review/document_revision.json) | Hồ sơ cũ đã đối chiếu TC01–02, 15 số Bảng 5.3 và overhead của handler. Không chạy lại công cụ rà này. |
| E06 | [calibrate_demo.py](tools/calibrate_demo.py), [calibrate_remaining.py](tools/calibrate_remaining.py), [thresholds.json](artifacts/thresholds.json), [ba seed](outputs/g01_g10/warning_rules_all_seeds.csv), [tổng hợp](outputs/g01_g10/warning_rules_mean_std.csv) | Hiệu chỉnh ID Validation; ngưỡng, chiều Energy và kết quả ba luật đã lưu. |
| E07 | [audit_existing_results.py](tools/audit_existing_results.py), [existing_audit.json](outputs/g01_g10/existing_audit.json), [ứng viên dHash](outputs/g01_g10/dhash_candidates_delta5.csv), [quyết định trực quan](outputs/g01_g10/dhash_visual_review.csv), [độ nhạy](outputs/g01_g10/dhash_sensitivity.csv), [McNemar](outputs/g01_g10/mcnemar_m2_m1.csv) | Hồ sơ sáu cặp, ba ảnh loại và kiểm định; chỉ đọc, không chạy script vì script sẽ ghi lại kết quả cũ. |
| E08 | [VER4.ipynb](VER4.ipynb); [gói TN1](TN1_ALL_RESULTS_FINAL_20261108_122604.zip) | M1 weights=None, callback, thống kê M0–M3. Thành viên ZIP: TN1_RETRAIN_A1/TEST_RESULTS/TN1_TEST_12SEEDS_FULL.csv và TN1_TEST_MEAN_STD.csv; các dự đoán theo model/seed được mã E07 tham chiếu. |
| E09 | [VER4.ipynb](VER4.ipynb), ô chỉ số 82/91/100; [gói TN3](Oxford102_TN3_FINAL_20261105_201311.zip) | Đầu ra trước Fine-tuning của checkpoint FE từng seed; TN3/TN3_final_9results.csv và TN3/TN3_final_summary.csv. Chỉ số ô tính từ 0. |
| E10 | [Nguồn gốc nhãn](artifacts/provenance.json), [bảng nhãn](artifacts/labels.json), [nguồn dữ liệu](data/source_provenance.json), [manifest](data/manifest.csv); TLTK [85]/[86] trong bản 45 | Kiểm tra nguồn/giới hạn; xác minh trực tuyến riêng [86] và thử URL [85], không tuyên bố đã kiểm tra mọi website. |
| E12 | [mã Flask](web/app.py), [mô-đun suy luận](web/inference.py), [test HTTP](tests/check_demo.py), [test bổ sung](tests/check_additional.py), [web_tests.json](outputs/g01_g10/web_tests.json), [additional_tests.json](outputs/g01_g10/additional_tests.json), [model_verification.json](outputs/g01_g10/model_verification.json), [browser_checks.json](outputs/g01_g10/browser_checks.json), [http_timings.json](outputs/g01_g10/http_timings.json) | Hồ sơ chức năng, nhất quán, checkpoint, trình duyệt và thời gian đã có; không chạy lại. |
| E11 | word/document.xml, word/styles.xml, word/_rels/document.xml.rels và word/media/* bên trong các DOCX | Bằng chứng cấu trúc, màu, cache danh mục, Heading 2, công thức OMML và kích thước ảnh; không phải tệp tạo mới. |

Mã băm nhận diện các tài liệu đầu vào:

| Tệp | SHA-256 |
| --- | --- |
| 40 có góp ý | 1466d476ca3edccca9caecc18a2b6494f07b13c032a8c909d1d53b3073628e62 |
| 41 | 1428058853cfece9a12c50c9cc58d68bbb507e9cafc809a7ccc0dd421065d847 |
| 45 | 4a5fe28d772c03a0c1e3725e5daf41683d2805bfb13b0d6fcb9c4677e1bb893f |
| Thống kê | 21f65203e0697e7d9fd3890b05d5bd3fb6f8dfd5f41682880a7dfd49895c70eb |

## Bảng kiểm tra đủ G01–G50

“Đã hoàn thành, có bằng chứng” là kết luận cho yêu cầu cụ thể của mã và hồ sơ hiện có, không có nghĩa đã tái chạy mô hình hoặc toàn bộ khóa luận đã nghiệm thu. G07/G08/G10 được tách phạm vi tổng quát khỏi các việc chuyên môn nhắc lại phía sau. Các ô ngân sách được đọc cùng hàng gốc, không đếm nhãn bảng là thành tích nghiên cứu.

| Mã G | Vị trí | Yêu cầu GVHD | Trạng thái theo thống kê | Nội dung thực tế trong bản 45 | Tình trạng chữ đỏ/xanh | Bằng chứng | Kết luận kiểm chứng | Vấn đề còn lại | Hướng khắc phục | Cần chạy code? |
|---|---|---|---|---|---|---|---|---|---|---|
| G01 | Tóm tắt | Cô góp ý: Câu cuối cần sửa khi ứng dụng đã xong (không để “giai đoạn tiếp theo”). Gợi ý câu thay thế: | Đối chiếu hồ sơ; nêu đo CPU cục bộ. | Câu cuối đã nêu Flask, 10/10 ca, trung vị HTTP 64,26 ms; số M2 giữ nguyên. | G01 đã bỏ; nội dung thay thế đen. | E04; E08; 45 P61. E12. | Đã hoàn thành, có bằng chứng | Chỉ đúng phạm vi localhost, không phải nghiệm thu máy khác. | Giữ số và điều kiện đo; không cần sửa kết quả. | Không. |
| G02 | Abstract | Cô góp ý: Sửa câu cuối của Abstract tương ứng với Tóm tắt. | Đồng bộ mô hình, kiểm thử và thời gian với tiếng Việt. | Mean Accuracy 95.97%; 10 ca; median local HTTP 64.26 ms tương ứng P61. | G02 đã bỏ; Abstract đen. | E04; E08; 45 P64. E12. | Đã hoàn thành, có bằng chứng | Không có sai lệch số chính giữa hai bản tóm tắt được phát hiện. | Giữ nội dung và phạm vi CPU sau warm-up. | Không. |
| G03 | Khối nhận xét GVHD | NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN (bản báo cáo ngày 18/11/2026) | Giữ tiêu đề đỏ. | Tiêu đề bản báo cáo 18/11/2026 còn nguyên tại P381. | Đỏ nguyên văn, đúng trước Chương 1. | E01; E02. | Không yêu cầu sửa riêng | Đây là nhãn của khối, không phải một nhiệm vụ nghiên cứu. | Giữ đến bước G04. | Không. |
| G04 | Chỉ dẫn đọc màu / bản nộp | Cách đọc: Phần chữ đỏ là góp ý để các em tự hiệu chỉnh; phần chữ xanh dương là đoạn cô viết lại hoặc đề xuất chèn trực tiếp. Sau khi sửa xong, các em xóa toàn bộ phần đỏ (kể cả khối nhận xét này), đổi chữ xanh về màu đen và cập nhật lại Mục lục, Danh mục hình, Danh mục bảng (chọn toàn bộ, nhấn F9). | Giữ chỉ dẫn vì còn góp ý mở. | Chỉ dẫn còn ở P382; bản 45 vẫn có 70 đoạn đỏ, 23 đoạn xanh. | Đỏ còn; chưa làm sạch toàn bộ, phù hợp giai đoạn này. | E01; E02; E03. | Chưa hoàn thành | Cố ý để mở; không được xem cập nhật mục lục hiện tại là đã đóng G04. | Chỉ làm sạch cuối sau nghiệm thu các góp ý. | Không chạy thực nghiệm; cần Word ở đợt chốt. |
| G05 | 1. Đánh giá chung | 1. Đánh giá chung | Giữ tiêu đề. | Còn P383, nguyên văn. | Đỏ đúng ngữ cảnh. | E01; E02. | Không yêu cầu sửa riêng | Không có tác vụ sửa độc lập. | Giữ làm nhãn theo dõi. | Không. |
| G06 | Nhận xét tích cực / bản cũ | Báo cáo được viết cẩn thận, giọng văn khoa học, thận trọng khi diễn giải. Thiết kế thực nghiệm tốt so với mặt bằng khóa luận: bốn mô hình (M0–M3) × ba seed trên cùng bộ chia cố định, có khoảng tin cậy bootstrap, kiểm định McNemar, thí nghiệm ablation (tăng cường dữ liệu, phạm vi fine-tuning), phân tích theo lớp, Grad-CAM và đánh giá OOD bằng MSP/Energy. Bản hiện tại dài 123 trang, phần chính (Chương 1–4) khoảng 83 trang. | Giữ lời nhận xét về thiết kế thực nghiệm. | Còn nguyên P384, gồm mốc 123 trang và khoảng 83 trang của bản GVHD đọc. | Đỏ nguyên văn. | E01; E02. | Không yêu cầu sửa riêng | Các mốc này là lời GVHD về bản cũ, không phải số trang mới. | Không sửa lời trích dẫn thành số trang bản 45. | Không. |
| G07 | Nhận xét tổng quát; MT5, §1.6.3, §3.8, Đ1–Đ4 | Tuy nhiên, tên đề tài là “Ứng dụng nhận diện loài hoa qua ảnh bằng CNN” nhưng ứng dụng web chưa được xây dựng: Tóm tắt, MT5, mục 1.6.3, 3.8 đều ghi “giai đoạn tiếp theo/dự kiến”. Báo cáo cũng chưa có Chương 5 về ứng dụng và chưa có phần Kết luận. Đây là hai việc bắt buộc phải xong trước 30/11/2026. Ngoài ra, đề tài thuộc ngành KHMT nên cần nêu rõ đóng góp khoa học và trình bày thuật toán chính bằng mã giả; cô đã viết sẵn Đ1–Đ4 (mục 1.5.4), Thuật toán 3.1, 3.2, 5.1 và các công thức (3.1)–(3.5), (5.1)–(5.2). | Đã đối chiếu ứng dụng, thuật toán và kết luận; giữ tổng quát. | Có năm chương, MT5, hàng MT5 Bảng 1.1, Đ1–Đ4 và Kết luận; các đoạn web đã cập nhật. | G07 còn đỏ; các phần viết lại chủ yếu đen; Thuật toán 3.1 còn xanh một phần. | E02; E04–E09; §1.3.1, §1.5.4, Chương 5. E12. | Hoàn thành một phần | Phần tổng quát còn phụ thuộc độ chính xác trình bày G10 và kiểm chứng bổ sung G14; không thể đóng mọi góp ý phía sau. | Giữ phần đã có; xử lý các điểm P0/P1 trong báo cáo này rồi cập nhật trạng thái. | Chỉ một số đối chiếu số liệu bổ sung; xem mục 6. |
| G08 | Khả thi / phạm vi | Về tính khả thi: khối lượng còn lại vừa sức trong 11 ngày nếu các em không huấn luyện thêm mô hình mới. Các việc cô đề nghị chỉ dùng checkpoint và logits đã lưu (rà trùng ảnh, ngưỡng cảnh báo cố định, McNemar M2–M1) cộng với một ứng dụng Flask đơn giản. Những ý tưởng nâng cao (Grad-CAM định lượng trên toàn tập, k-fold, hiệu chỉnh nhiệt độ, triển khai di động) chỉ đưa vào Hướng phát triển. | Dùng checkpoint, logits, dự đoán đã lưu. | Nguồn triển khai và phân tích dùng lại hiện vật; hướng phát triển giữ định lượng mặt nạ, nhiều bộ chia và hiệu chuẩn. | G08 còn đỏ theo chủ đích giữ nhận xét chung. | E02; E05–E09; Kết luận mục 3–4. E12. | Đã hoàn thành, có bằng chứng | Kết luận trong phạm vi cách triển khai nhìn thấy; không chứng nhận toàn bộ lịch sử thao tác trên máy khác. | Không thêm huấn luyện mới; giữ giới hạn hiện tại. | Không cần huấn luyện. |
| G09 | 2. Góp ý chuyên môn | 2. Góp ý chuyên môn | Giữ tiêu đề. | Còn P387. | Đỏ nguyên văn. | E01; E02. | Không yêu cầu sửa riêng | Chỉ là tiêu đề. | Giữ làm nhãn theo dõi. | Không. |
| G10 | CM1 / Chương 5 | – CM1 – Ứng dụng web (bắt buộc). Xây dựng ứng dụng Flask theo Thuật toán 5.1 và viết Chương 5 theo dàn ý cô đã chèn sau Chương 4 (14–16 trang): yêu cầu, kiến trúc, API, mô-đun suy luận, giao diện, kiểm thử (Bảng 5.2), thời gian phản hồi (5.1) và kiểm tra nhất quán web–notebook (5.2). | Đối chiếu Flask, 10 ca, Top-5 và HTTP; giữ để nghiệm thu. | Có API, bảy hình, Thuật toán 5.1, Bảng 5.2–5.3; số đo khớp hồ sơ cũ. (5.1) vẫn là đẳng thức. | G10 còn đỏ; Chương 5 đen. | E04; E05; E02 §5.3–5.5, P2077–2080. E12. | Hoàn thành một phần | (5.1) bỏ chi phí điều phối; chưa nêu đầy đủ eager/compiled cho 102 điểm; ô thực tế TC01–02 chưa ghi không cảnh báo; độ dài mới chỉ có cache mục lục. | Sửa diễn giải theo E05, làm rõ hai ca cùng nguồn ảnh; kiểm tra bố cục hiện hành khi được phép. | Không cần suy luận/đo mới cho các sửa này. |
| G11 | CM2 / §1.5.4; Thuật toán 3.1, 3.2, 5.1 | – CM2 – Đóng góp khoa học và thuật toán. Mục 1.5.4 hiện chỉ liệt kê việc đã làm. Cô viết lại thành bốn đóng góp Đ1–Đ4 có thể kiểm chứng. Ba thuật toán chính: 3.1 (huấn luyện hai giai đoạn và chọn checkpoint theo (3.2)), 3.2 (hiệu chỉnh ngưỡng và luật cảnh báo kết hợp MSP + Energy), 5.1 (xử lý yêu cầu nhận diện trên web). Không cần thêm thuật toán khác. | Viết Đ1–Đ2; đối chiếu bốn đóng góp; sửa mã giả. | Đ1–Đ4 gắn bảng/kết quả; callback lưu checkpoint được tách khỏi EarlyStopping; tra nhãn web theo chỉ số, không còn tra ngược bằng mã Oxford. | G11 tổng quát đã bỏ; G88/G93 cục bộ còn; Thuật toán 3.1 xanh/đen xen kẽ. | E02 §1.5.4, §3.5.3, §3.7.6, §5.3; E06–E08. E12. | Đã hoàn thành, có bằng chứng | Nội dung và ba thuật toán đã có đối chiếu mã; G10 về công thức đo là đầu việc riêng. Màu còn giữ chưa đồng nghĩa thuật toán sai. | Giữ sửa callback/tra nhãn; thống nhất màu khi chốt từng góp ý; không thêm thuật toán. | Không cần huấn luyện hoặc chạy mô hình. |
| G12 | CM3 / §3.7.6, §4.5.4, Bảng 4.16 | – CM3 – Cơ chế cảnh báo chưa được kiểm chứng tại ngưỡng cố định. AUROC/FPR95 chỉ đo khả năng tách, chưa phải hiệu năng của ứng dụng. Kết quả hiện có cho thấy MSP tốt trên Far-OOD còn Energy tốt trên Near-OOD, đây chính là cơ sở cho một luật kết hợp hai ngưỡng. Ngưỡng phải chọn chỉ trên tập Validation ID theo (3.3) (không dùng ảnh OOD, không dùng Test) rồi báo cáo trên Test + OOD theo (3.4)–(3.5), mục 4.5.4 mới. Việc này chỉ cần logits, làm trong khoảng nửa ngày. | Phân biệt FPR95; ngưỡng từ 819 ID Validation/seed; ba luật. | Ngưỡng 5%/2,5%, nội suy tuyến tính; đánh giá 819 ID Test và 300 ảnh mỗi nhóm OOD; bảng và chín ngưỡng truy được CSV. | G12 đã bỏ; công thức 3.3–3.5 đen; góp ý cục bộ G95/G101 còn đỏ. | E06; E02 P1221–1245, P1883–1910. | Đã hoàn thành, có bằng chứng | Energy cao thiên về ID; không dùng Test/OOD chọn ngưỡng. Không khẳng định luật kết hợp tốt nhất. | Giữ các giá trị; không hiệu chỉnh ngưỡng để làm đẹp số. | Không cần chạy lại để chứng minh phần đã có. |
| G13 | CM4 / M1; §3.4.2, Bảng 4.4/4.7 | – CM4 – Kết quả M1 cần được kiểm tra. EfficientNet-B0 học từ đầu (M1) đạt 97,80% ở seed 42, cao hơn M2 pretrained cùng seed (96,46%); trong khi M1 seed 62 chỉ đạt 89,99% và lại dùng quy tắc dừng sớm khác hai seed còn lại. Học từ đầu trên khoảng 6.500 ảnh mà vượt mô hình pretrained là bất thường, các em cần: (i) xác nhận M1 thực sự dùng weights=None; (ii) rà ảnh trùng/gần trùng giữa Train và Test (CM5); (iii) bổ sung McNemar M2–M1 theo từng seed; (iv) nếu kịp, chạy lại M1 seed 62 với cùng quy tắc dừng (khoảng 1–2 giờ GPU), nếu không kịp thì ghi chú rõ dưới Bảng 4.4. Phần thảo luận không nên kết luận M2 “vượt trội” M1, chỉ nên nói M2 ổn định hơn. | Xác nhận weights=None; McNemar theo ảnh; ghi dừng seed 62. | VER4 có weights=None cho ba seed; ghi khác biệt dừng ngay dưới Bảng 4.4; Bảng 4.7 thêm M2–M1. | G13 đã bỏ; G94/G96/G97 cục bộ còn. | E07; E08; E02 P1030, P1416, Bảng 4.7. | Đã hoàn thành, có bằng chứng | Không chạy lại M1 seed 62 là nhánh được GVHD cho phép nếu ghi chú; không phải việc bắt buộc còn thiếu. | Giữ thảo luận theo từng seed và giới hạn quy trình; không kết luận M2 luôn hơn M1. | Không cần huấn luyện lại. |
| G14 | CM5 / §3.2.2, Bảng 4.4 | – CM5 – Rò rỉ do ảnh gần trùng. Oxford 102 Flowers có nhiều ảnh chụp liên tiếp cùng một cây; chia ngẫu nhiên 80/10/10 dễ đưa các ảnh gần trùng vào cả Train và Test, làm Accuracy lạc quan. Dùng dHash 64 bit và khoảng cách Hamming (3.1) để rà, báo cáo số cặp nghi trùng và Accuracy trên Test sau khi loại các ảnh đó (không cần huấn luyện lại). | Đối chiếu sáu cặp; loại ba ảnh; kiểm đếm 816 ảnh/102 lớp; tính Accuracy. | Có sáu cặp, ba mã loại 1676/4737/5191, cột Accuracy 816 ảnh; thêm danh sách số ảnh từng class_id tại P874–892. | G14 tổng quát đã bỏ; G91 cục bộ còn đỏ. | E07; E02 P871–892, Bảng 4.4; data/manifest.csv. | Hoàn thành một phần | Hồ sơ dHash và Accuracy theo seed đã có. Danh sách kiểm đếm 102 lớp mới chưa có hiện vật đếm riêng; lượt này chưa chạy đối chiếu để xác nhận toàn bộ danh sách. | Giữ kết quả dHash/Accuracy có nguồn; xác minh hoặc bỏ phần kiểm đếm chưa truy vết được trước khi đóng toàn bộ G14. | Có nếu xác minh danh sách mới; chỉ đọc manifest, không suy luận. |
| G15 | CM6 / §4.4 và thảo luận | – CM6 – Chênh lệch Validation–Test. FT3 đạt 98,21% trên Validation nhưng M2 chỉ đạt 95,97% trên Test. Các em cần nêu rõ đây là thiên lệch lạc quan do chọn cấu hình và checkpoint trên cùng tập Validation, nên chỉ số Test mới là kết quả báo cáo chính. | Nêu chênh 2,24 điểm phần trăm; Test là kết quả chính. | P1680 ghi đúng 98,21% Validation và 95,97% Test, lưu ý chọn cấu hình/checkpoint và thành phần hai tập. | G15 đã bỏ; G100 cục bộ còn đỏ. | E02 §4.4.1; E08; E09. | Đã hoàn thành, có bằng chứng | Không đánh đồng chênh lệch này với chứng minh quá khớp hay hiệu ứng nhân quả. | Giữ cách diễn giải thận trọng. | Không. |
| G16 | CM7 / §4.3.2, Bảng 4.10 | – CM7 – Bảng 4.10 ghi các cột “TB” “đọc từ Hình 4.7”. Số liệu trong bảng phải tính từ log, không đọc từ biểu đồ; bổ sung MCA và Top-5 của FT0. | Bổ sung FT0; tính bốn chỉ số mean ± SD; FT1–3 từ chín lượt. | Không còn cột đọc hình. FT0 có MCA 95,27 ± 0,13 và Top-5 99,19 ± 0,19; có đầu ra FE ba seed trong VER4; FT1–3 khớp summary TN3. | G16 đã bỏ; G98 cục bộ còn đỏ. | E09; E02 P1623–1656. | Đã hoàn thành, có bằng chứng | Đã truy nguồn bảng đến đầu ra số, không đến đồ thị. Chưa tái suy luận checkpoint; việc đó không cần thiết chỉ để chứng minh có nguồn log. | Ghi rõ ô notebook 82/91/100 và đường dẫn CSV khi bàn giao; có thể lưu bảng trích nguồn ở đợt được duyệt. | Không bắt buộc; đối chiếu tự động là kiểm tra bổ sung. |
| G17 | CM8 / §2.7.2 và Hướng phát triển | – CM8 – Mục 2.7.2 và công thức (2.19) định nghĩa tỷ lệ năng lượng trong vùng hoa nhưng cả báo cáo không tính. Hoặc tính trên 18 ảnh minh họa (mặt nạ có sẵn trong bộ dữ liệu), hoặc rút 2.7.2 còn một đoạn ngắn và chuyển sang Hướng phát triển. Cô khuyên chọn cách thứ hai nếu thiếu thời gian. | Rút còn một đoạn; giữ (2.19); 18 ảnh định tính. | §2.7.2 còn một đoạn và OMML (2.19); Kết luận dành phép đo mặt nạ cho hướng phát triển; §3.7.2 nói chưa tính. | G17 đã bỏ; G90 cục bộ còn đỏ. | E02 P835–838, P1197–1199, P2124. | Đã hoàn thành, có bằng chứng | Không có yêu cầu phải chạy định lượng 18 mặt nạ nếu chọn phương án rút gọn. | Giữ lý thuyết và giới hạn; không phát sinh thí nghiệm mặt nạ. | Không. |
| G18 | CM9 / Kết luận và Hướng phát triển | – CM9 – Kết luận và hướng phát triển chưa có. Cô đã viết bản nháp sau Chương 5, các em điền số liệu thật vào các chỗ […]. | Đối chiếu MT1–MT5; nêu thiết bị thứ hai còn mở. | Có bốn mục Kết quả, Đóng góp, Hạn chế, Hướng phát triển; không còn […] trong phần này; số chính có nguồn. | G18 đã bỏ; phần Kết luận đen. | E02 P2111–2128; E04, E06–E09. E12. | Đã hoàn thành, có bằng chứng | Chưa thử máy khác được ghi đúng là chưa làm; không lấy câu này để đóng kiểm chứng chuyên môn còn mở. | Giữ kết luận có giới hạn; cập nhật sau khi có kiểm chứng mới. | Không cần chạy mô hình chỉ để viết phần hiện có. |
| G19 | 3. Góp ý hình thức | 3. Góp ý hình thức | Giữ tiêu đề và chỉ dẫn còn mở. | Còn P389. | Đỏ nguyên văn. | E01; E02. | Không yêu cầu sửa riêng | Tiêu đề không phải một lỗi hình thức độc lập. | Giữ đến G04. | Không. |
| G20 | HT1 / §1.7.2 và ba danh mục | – HT1. Bố cục mới gồm 5 chương và phần Kết luận (cô đã viết lại mục 1.7.2). Sau khi sửa phải cập nhật Mục lục, Danh mục hình, Danh mục bảng. | Đối chiếu năm chương; đã cập nhật mục lục sau khôi phục màu. | Cache mục lục có Chương 5/Kết luận/§3.7.6/§4.7; danh mục có hình 5.1–5.7 và bảng 4.16/5.1–5.3. | G20 tổng quát đã bỏ; G89 cục bộ còn đỏ. | E02 P80–298, §1.7.2. | Hoàn thành một phần | Có bằng chứng cache đã đổi; chưa kiểm tra hiển thị sau phân trang của chính bản 45. Không chứng nhận số trang chỉ từ cache. | Kiểm tra Word ở chế độ không lưu, sau đó cập nhật bản tiếp theo khi duyệt; G04 vẫn mở. | Không chạy thực nghiệm; cần kiểm tra Word. |
| G21 | HT2 / §4.7 Tổng kết chương | – HT2. Mục “4.6.6 Tổng kết chương” phải là mục cấp 2 “4.7 Tổng kết chương” (cô đã sửa trực tiếp). | Kiểm tra Heading 2, khớp mục lục; giữ xanh. | Tiêu đề P1936 dùng style 'heading 2'; cache có §4.7. | G21 đã bỏ; G102 còn đỏ; tiêu đề xanh đúng như thống kê. | E02 §4.7 và mục lục; word/styles.xml. | Đã hoàn thành, có bằng chứng | Không còn tiêu đề 4.6.6 trong thân bài được đối chiếu. | Giữ cấp mục; màu chốt cùng quy trình G04. | Không. |
| G22 | HT3 / các đoạn trạng thái web | – HT3. Khi ứng dụng đã xong, đổi toàn bộ các câu “sẽ…”, “dự kiến…”, “thuộc giai đoạn triển khai” (Tóm tắt, Abstract, MT5, 1.6.3, 1.7.1, 3.2.2, 3.8, 4.6.6) sang thì đã hoàn thành và dẫn tới Chương 5. | Đồng bộ web đã có, phân biệt hướng phát triển. | Tóm tắt, MT5, §1.6.3, §1.7.1, §3.2.2, §3.8, §4.7 đã mô tả Flask có kiểm thử; Hình 1.2 cũng đổi. | G22 đã bỏ; các đoạn sửa đen. | E02 các mục nêu; E04. | Đã hoàn thành, có bằng chứng | Các chữ 'sẽ' còn trong phương án mặt nạ/hướng phát triển không phải lỗi thì web. | Không chuyển mọi câu tương lai thành đã làm. | Không. |
| G23 | HT4 / Bảng 4.11 và danh mục | – HT4. Tên Bảng 4.11 không khớp nội dung: bảng chứa chỉ số macro, không phải kết quả theo từng lớp. Đổi thành “Chỉ số macro của M2 trên tập kiểm thử qua ba seed”. | Tên bảng và danh mục đều chỉ số macro qua ba seed. | P289 và P1665 cùng tên yêu cầu. | G23 đã bỏ; G99 cục bộ còn đỏ. | E02 Bảng 4.11, danh mục bảng. | Đã hoàn thành, có bằng chứng | Ba chỉ số trong bảng đúng loại macro; KTC t-Student khác bootstrap Bảng 4.6. | Giữ tên mới; không gọi là bảng 102 lớp. | Không. |
| G24 | HT5 / tham khảo và Phụ lục A | – HT5. Tài liệu tham khảo: cô đã đánh số lại theo thứ tự trích dẫn lần đầu (kiểu IEEE) và sửa trực tiếp mọi trích dẫn trong bài, kể cả Phụ lục A; bảng đối chiếu số cũ → số mới ở đầu mục Tài liệu tham khảo. Các em thống nhất một định dạng (IEEE) cho tất cả mục và bổ sung URL đầy đủ cho các mục chỉ ghi tên miền ([17] và [49]–[93]). | Đối chiếu 93 số, IEEE, sửa nguồn [86]; chỉ tra trực tuyến [86]. | Có 93 mục và đủ dẫn [1]–[93] khi mở rộng [2]–[5]; URL cụ thể đã bổ sung. [85] vẫn có '...' trong tên tệp. | G24 tổng quát đã bỏ; G111–G113 vẫn đỏ; ví dụ IEEE xanh. | E02 danh mục, đặc biệt [85]/[86]; E10. | Hoàn thành một phần | [86] được xác minh đúng Nymphaea = chi Súng ở Bảng 4. [85] không mở được lần này; chưa kiểm chứng toàn bộ URL/nội dung nguồn mới. | Giữ [86]; sửa URL [85] từ nguồn thật; chưa coi G24 đóng, giữ vết yêu cầu còn thiếu. | Không cần thực nghiệm; cần tra nguồn. |
| G25 | HT6 / đoạn trống, §3.5.1, viết tắt | – HT6. Xóa các đoạn trống thừa (sau MT5, sau 1.3.2, sau Bảng 1.1, cuối 1.4.2, trước 2.4, sau Bảng 2.1…). Kiểm tra lại phiên bản “Python 3.13.16” ở mục 3.5.1. Danh mục viết tắt cần có đủ MSP, OOD, ID, FPR95, MCA, TPR, FPR, API. | Đối chiếu Python với VER4; đủ tám thuật ngữ; các điểm trống. | Có API/FPR/FPR95/ID/MCA/MSP/OOD/TPR. §3.5.1 dẫn sys.version đã lưu 3.13.16; các điểm nêu không còn chuỗi đoạn trống thừa rõ trong cấu trúc đã đọc. | G25 đã bỏ; góp ý phiên bản G92 còn đỏ. | E02 danh mục và P1064; VER4 cell 0/2; E11. | Đã hoàn thành, có bằng chứng | Xác nhận đầu ra notebook ghi 3.13.16, không khẳng định đã chạy lại Kaggle để kiểm tra môi trường. | Giữ nguồn lịch sử; kiểm tra khoảng trắng hiển thị ở lần rà Word cuối. | Không cần chạy notebook. |
| G26 | Tiêu đề ngân sách trang | 4. Dự kiến số trang sau khi chỉnh sửa | Giữ tiêu đề cho các hàng còn mở. | Còn P390. | Đỏ nguyên văn. | E01; E02. | Không yêu cầu sửa riêng | Đây là tiêu đề bảng kế hoạch. | Giữ đến khi xử lý G04. | Không. |
| G27 | Chú thích Bảng GV.1 | Bảng GV.1. Ngân sách trang đề xuất | Giữ tên bảng trước Chương 1. | Còn P391; bảng thực tế đã bị rút bốn hàng đầu. | Đỏ còn. | E01; E02 Bảng GV.1. | Không yêu cầu sửa riêng | Chú thích đúng nhưng bảng không còn đầy đủ nguồn. | Khôi phục bốn hàng bị mất ở đợt được duyệt; không sửa ngay. | Không. |
| G28 | GV.1 / tiêu đề cột Phần | Phần | Giữ nhãn cột. | Còn P392, đúng cột 1. | Đỏ còn. | E02 Bảng GV.1. | Không yêu cầu sửa riêng | Nhãn cấu trúc. | Giữ cùng bảng đầy đủ. | Không. |
| G29 | GV.1 / cột Hiện tại | Hiện tại | Giữ mốc bản giảng viên đọc. | Còn P393; các số mốc Chương 1–4 bị mất cùng hàng. | Đỏ còn ở tiêu đề. | E01; E02 Bảng GV.1. | Không yêu cầu sửa riêng | Không phải kết quả số trang hiện hành. | Giữ và khôi phục mốc lịch sử theo nguồn. | Không. |
| G30 | GV.1 / cột Đề xuất | Đề xuất | Phân biệt đề nghị và số trang đã dựng. | Còn P394. | Đỏ còn. | E01; E02 Bảng GV.1. | Không yêu cầu sửa riêng | Không tự đổi đề xuất thành kết quả đã đạt. | Giữ nhãn và mốc gốc. | Không. |
| G31 | GV.1 / cột nội dung thêm/bớt | Nội dung chính cần thêm/bớt | Giữ vì G51 trở đi còn liên quan. | Còn P395. | Đỏ còn. | E02 Bảng GV.1. | Không yêu cầu sửa riêng | Không xử lý G51 trong lượt này. | Giữ cấu trúc bảng. | Không. |
| G32 | GV.1 / hàng Chương 1, cột Phần | Chương 1 | Nói đã đối chiếu hàng với §1.3/1.5/1.7. | Hàng Chương 1 không còn trong bảng; nội dung chương vẫn có. | Ô đỏ bị mất, không phải chỉ đổi màu. | E01 GV.1; E02 GV.1; thống kê hàng G32. | Không yêu cầu sửa riêng | Sai lệch cấu trúc thống kê S01; không phải mất cả Chương 1. | Khôi phục nguyên hàng trong lần sửa được duyệt. | Không. |
| G33 | GV.1 / Chương 1, mốc 15 trang | 15 | Đối chiếu mốc ban đầu 15. | Ô mốc bị xóa cùng hàng Chương 1; số 15 ở bảng khác không thay thế được. | Đỏ mất trong đúng ngữ cảnh. | E01 GV.1; E02 GV.1. | Không yêu cầu sửa riêng | Mốc lịch sử, không dùng chấm hoàn thành nghiên cứu. | Khôi phục mốc 15 trong hàng gốc. | Không. |
| G34 | GV.1 / Chương 1, đề nghị 15–16 | 15–16 | Báo 16 trang, trang 4–19. | Cache có Chương 1 trang 4, Chương 2 trang 20; khoảng 16 trang khớp phép đọc cache; ô đề xuất trong GV.1 đã mất. | Ô đỏ 15–16 bị xóa. | E02 mục lục và GV.1; E11. | Chưa đủ bằng chứng | Chưa dựng/đọc phân trang bản 45 để chứng nhận độ dài; không dùng số trang bản 42 thay thế. | Khôi phục ô gốc; kiểm tra trang thực trong Word. | Không thực nghiệm; cần Word. |
| G35 | GV.1 / nội dung Chương 1 | Đ1–Đ4, MT5 hoàn chỉnh, bố cục 5 chương | MT5/Bảng 1.1, Đ1–Đ4, năm chương. | Các nội dung có trong thân bài, nhưng ô chứa yêu cầu không còn trong GV.1. | Ô đỏ bị xóa. | E02 §1.3/1.5.4/1.7.2; E01 GV.1. | Không yêu cầu sửa riêng | Yêu cầu nhắc lại G07/G11/G22; không cộng thêm một mã hoàn thành. | Khôi phục ô để giữ lời GVHD và liên kết trạng thái các G liên quan. | Không. |
| G36 | GV.1 / hàng Chương 2 | Chương 2 | Đối chiếu Grad-CAM định tính. | Hàng Chương 2 không còn; §2.7.2 và giới hạn vẫn có. | Ô đỏ bị xóa. | E01; E02 GV.1; §2.7.2. | Không yêu cầu sửa riêng | Sai lệch S01 ở hàng thứ hai. | Khôi phục hàng gốc. | Không. |
| G37 | GV.1 / Chương 2, mốc 17 | 17 | Đối chiếu mốc giảng viên đọc. | Ô 17 bị xóa cùng hàng; số 17 ở bảng khác không phải ô này. | Đỏ mất đúng ngữ cảnh. | E01; E02 GV.1. | Không yêu cầu sửa riêng | Mốc lịch sử. | Khôi phục ô 17. | Không. |
| G38 | GV.1 / Chương 2, đề nghị 16–17 | 16–17 | Báo 16 trang, trang 20–35. | Cache Chương 2 trang 20, Chương 3 trang 36; ô 16–17 gốc không còn. | Ô đỏ bị xóa. | E02 mục lục; E11. | Chưa đủ bằng chứng | Số 16 chỉ được hỗ trợ bởi cache; chưa kiểm tra phân trang mới. | Khôi phục ô và kiểm tra Word. | Không thực nghiệm; cần Word. |
| G39 | GV.1 / rút §2.7.2 | Rút gọn 2.7.2 nếu không tính (2.19) | Giữ OMML (2.19), chuyển định lượng sang phát triển. | Thân bài đã làm theo G17; ô lời nhắc bị mất. | Ô đỏ bị xóa. | E02 §2.7.2, Kết luận; E01 GV.1. | Không yêu cầu sửa riêng | Nội dung lặp G17, không phải thí nghiệm mới. | Khôi phục lời nhắc trong bảng nguồn; không tính thêm mặt nạ. | Không. |
| G40 | GV.1 / hàng Chương 3 | Chương 3 | Đối chiếu dHash, checkpoint, ngưỡng. | Hàng Chương 3 không còn trong GV.1; thân Chương 3 vẫn có. | Ô đỏ bị xóa. | E01; E02 GV.1, Chương 3. | Không yêu cầu sửa riêng | Sai lệch S01 ở hàng thứ ba. | Khôi phục hàng đầy đủ. | Không. |
| G41 | GV.1 / Chương 3, mốc 19 | 19 | Đối chiếu mốc cũ 19. | Ô bị xóa; 19 trong bảng lớp hoa không phải mốc GVHD. | Đỏ mất đúng ngữ cảnh. | E01; E02 GV.1. | Không yêu cầu sửa riêng | Mốc lịch sử. | Khôi phục 19 ở đúng hàng. | Không. |
| G42 | GV.1 / Chương 3, đề nghị 23–25 | 23–25 | Báo 24 trang, trang 36–59. | Cache Chương 3 trang 36, Chương 4 trang 60; ô 23–25 gốc đã mất. | Ô đỏ bị xóa. | E02 mục lục; E11. | Chưa đủ bằng chứng | Chưa xác nhận trang thực, trang trắng hoặc phần góp ý trong ngân sách. | Khôi phục ô gốc; xác nhận số trang trong Word. | Không thực nghiệm; cần Word. |
| G43 | GV.1 / công thức và thuật toán Chương 3 | (3.1)–(3.5), Thuật toán 3.1–3.2, mục 3.7.6 | Kiểm tra (3.1)–(3.5), 3.1/3.2, §3.7.6. | Các thành phần tồn tại; Thuật toán 3.2 đã có bước tính điểm Test sau cố định ngưỡng; ô lời nhắc bị mất. | Ô đỏ bị xóa; một phần công thức/3.1 còn xanh. | E02 §3.5.3, §3.7.6; E06/E08; E01 GV.1. | Không yêu cầu sửa riêng | Đầu việc nhắc lại G11/G12, không đóng các G chuyên môn sau G50. | Khôi phục ô, giữ sửa thuật toán đúng. | Không. |
| G44 | GV.1 / hàng Chương 4 | Chương 4 | Đối chiếu TN1, FT0–3, OOD. | Hàng Chương 4 bị xóa khỏi GV.1, nội dung Chương 4 vẫn có. | Ô đỏ bị xóa. | E01; E02 GV.1. | Không yêu cầu sửa riêng | Sai lệch S01 ở hàng thứ tư. | Khôi phục nguyên hàng. | Không. |
| G45 | GV.1 / Chương 4, mốc 32 | 32 | Đối chiếu mốc cũ 32. | Ô mốc bị xóa; số 32 ở cấu hình/bảng hoa không thay thế được. | Đỏ mất đúng ngữ cảnh. | E01; E02 GV.1. | Không yêu cầu sửa riêng | Mốc lịch sử. | Khôi phục số 32 đúng hàng. | Không. |
| G46 | GV.1 / Chương 4, đề nghị 33–35 | 33–35 | Báo 34 trang, trang 60–93. | Cache Chương 4 trang 60, Chương 5 trang 94; ô 33–35 gốc đã mất. | Ô đỏ bị xóa. | E02 mục lục; E11. | Chưa đủ bằng chứng | Chưa xác nhận độ dài hiển thị bản 45; không lấy cache làm nghiệm thu bố cục. | Khôi phục ô; kiểm tra Word. | Không thực nghiệm; cần Word. |
| G47 | GV.1 / kết quả cần thêm Chương 4 | McNemar M2–M1, Bảng 4.10 tính lại, mục 4.5.4 | Bảng 4.7 cho M1/M3; 4.10/4.16 đối chiếu. | Thân bài có các bảng và kết luận từng seed/nhóm OOD; ô tổng hợp yêu cầu bị mất. | Ô đỏ bị xóa. | E02 Bảng 4.7/4.10/4.16; E06–E09; E01 GV.1. | Không yêu cầu sửa riêng | Nhắc lại G12/G13/G16; không cộng thành nhiệm vụ mới. | Khôi phục ô; giữ các bảng có bằng chứng. | Không cần chạy lại phần đã có. |
| G48 | GV.1 / Chương 5 (mới) | Chương 5 (mới) | Đối chiếu chương mới với web và số liệu. | Nhãn còn P396; Chương 5 thực tế tồn tại. | Chuyển đen, nội dung không mất. | E02 GV.1 và Chương 5. E12. | Không yêu cầu sửa riêng | Nhãn hàng, không chứng minh toàn bộ G10 đã đóng. | Giữ nhãn; thống nhất cách đánh dấu ô bảng với G10. | Không. |
| G49 | GV.1 / mốc Chương 5 = 0 | 0 | Giữ 0 của bản GVHD đã đọc. | Ô đúng hàng còn P397, màu đen; 0 màu đỏ ở hàng Kết luận là G53, không phải G49. | Đổi đen trong đúng hàng; không mất nội dung. | E01; E02 GV.1. | Không yêu cầu sửa riêng | Phải đối chiếu ngữ cảnh, tránh nhận nhầm cùng chuỗi '0'. | Giữ mốc lịch sử, không đổi thành số trang hiện hành. | Không. |
| G50 | GV.1 / Chương 5, đề nghị 14–16 | 14–16 | Báo 14 trang, trang 94–107; giữ G51 đỏ. | Ô 14–16 còn P398 màu đen; G51 đỏ P399; cache Chương 5 trang 94, Kết luận trang 108. | Đen ở G50, đỏ ở G51; chưa đủ căn cứ chốt ngân sách mới. | E02 GV.1/mục lục; E11. | Chưa đủ bằng chứng | 14 trang phù hợp cache nhưng chưa được xác nhận bằng phân trang chính bản 45. | Kiểm tra Word; không tự xử lý G51 vì G50 cùng hàng. | Không thực nghiệm; cần Word. |

## 1. Tổng hợp trạng thái

| Kết luận | Số mã | Mã |
| --- | ---: | --- |
| Đã hoàn thành, có bằng chứng | **14** | G01, G02, G08, G11, G12, G13, G15, G16, G17, G18, G21, G22, G23, G25 |
| Hoàn thành một phần | **5** | G07, G10, G14, G20, G24 |
| Chưa hoàn thành | **1** | G04 — chủ động để mở đến bản nộp cuối |
| Chưa đủ bằng chứng | **5** | G34, G38, G42, G46, G50 — xác nhận độ dài thực sau phân trang |
| Không yêu cầu sửa riêng | **25** | G03, G05, G06, G09, G19, G26–G33, G35–G37, G39–G41, G43–G45, G47–G49 |
| **Tổng** | **50** | Không bỏ mã; không suy rộng trạng thái sang G51–G113 |

Có **11 mã chưa thể đóng**, gồm 5 phần việc đang thiếu, G04 để mở và 5 mã ngân sách chưa nghiệm thu trực quan. Trong 25 mã không yêu cầu sửa riêng vẫn có ô nguồn bị mất cần khôi phục; phân loại “không sửa riêng” không có nghĩa chấp nhận xóa ô góp ý.

Một số kết quả ở bản 45 là **mới trong báo cáo**, nhưng không phải thí nghiệm mới:

- Cột Accuracy trên 816 ảnh ở Bảng 4.4 có dữ liệu từng seed đã nằm trong dhash_sensitivity.csv.
- Các hàng McNemar M2–M1 ở Bảng 4.7 có trong mcnemar_m2_m1.csv từ đợt cũ.
- FT0 có đầu ra số đã lưu ở các ô trước Fine-tuning của VER4; FT1–FT3 có bảng tổng hợp gốc.
- Các ngưỡng và kết quả Bảng 4.16 đã có trong warning_rules_all_seeds.csv và warning_rules_mean_std.csv.
- Danh sách số ảnh theo 102 class_id tại §3.2.2 là phần diễn giải mới. Chưa tìm thấy tệp kiểm đếm đi kèm hoặc mã tạo riêng trong tools/ để đối chiếu độc lập danh sách này.

Không phát hiện một file kết quả mới có định danh rõ được thống kê dẫn riêng cho lần làm trên máy khác. Vì thống kê không có mã băm, phiên bản script hoặc nhật ký chạy mới, không thể suy ra thành viên đã thực sự chạy lại từng phép tính. Điều này không làm mất giá trị của hồ sơ cũ vốn đã đủ cho nhiều nội dung.

## 2. Sai lệch của file thống kê

### S01 — Sai lệch chắc chắn: thiếu bốn hàng trong bảng ngân sách

Thống kê có 16 dòng G32–G47 và mô tả việc đối chiếu các hàng Chương 1–4. Tuy nhiên, **Bảng GV.1 trong bản 45 chỉ còn hàng tiêu đề, Chương 5, Kết luận và Tổng phần chính**. Bốn hàng Chương 1–4 của nguồn 40/41 đã bị xóa khỏi cấu trúc bảng.

Đây là **một nhóm sai lệch cấu trúc**, ảnh hưởng **4 hàng / 16 mã**. Không đếm thành 16 yêu cầu nghiên cứu chưa làm. Không được hiểu thành bốn chương nội dung đã bị xóa.

| Hàng bị mất | Mã bị ảnh hưởng | Nội dung cần bảo toàn từ nguồn |
| --- | --- | --- |
| Chương 1 | G32–G35 | Chương 1; mốc 15; đề xuất 15–16; Đ1–Đ4, MT5 hoàn chỉnh, bố cục 5 chương |
| Chương 2 | G36–G39 | Chương 2; mốc 17; đề xuất 16–17; rút 2.7.2 nếu không tính (2.19) |
| Chương 3 | G40–G43 | Chương 3; mốc 19; đề xuất 23–25; (3.1)–(3.5), Thuật toán 3.1–3.2, mục 3.7.6 |
| Chương 4 | G44–G47 | Chương 4; mốc 32; đề xuất 33–35; McNemar M2–M1, Bảng 4.10 tính lại, mục 4.5.4 |

### S02–S05 — Bốn nhóm chưa đủ căn cứ để coi đã chốt

Những điểm sau là **giới hạn/sự thiếu bao phủ của thống kê**, không phải bằng chứng người lập thống kê đã bịa số:

| Mã rà soát | Tuyên bố trong thống kê | Kết quả kiểm chứng |
| --- | --- | --- |
| S02 | G07/G10 đã đối chiếu ứng dụng, thuật toán, nhất quán và HTTP | Mã và kết quả thật có; nhưng thống kê chưa nêu vấn đề (5.1), phạm vi kiểm tra 102 điểm và cách ghi TC01–02 còn thiếu trong Word. Không nên chuyển lời “đã đối chiếu” thành “mọi chi tiết đã đúng”. |
| S03 | G14 đã kiểm đếm 816 ảnh của 102 lớp | Có manifest và ba mã ảnh loại để kiểm tra; có danh sách kết quả trong Word, nhưng chưa có hiện vật kiểm đếm riêng và chưa chạy đối chiếu danh sách mới. **Chưa xác minh độc lập phần này.** |
| S04 | G24 chuẩn hóa và đối chiếu tham khảo | Đối chiếu số dẫn đủ 93 sau khi mở rộng khoảng [2]–[5]. Nguồn [86] được xác nhận; URL [85] vẫn rút gọn và lần kiểm tra này không mở được. Thống kê đã nói chỉ kiểm tra trực tuyến [86], nên không quy kết đã tuyên bố kiểm tra toàn bộ website. |
| S05 | G34/G38/G42/G46/G50 đã có số trang thực tế từ mục lục | Các khoảng 4–19, 20–35, 36–59, 60–93, 94–107 khớp cache. Chưa có bản dựng/kiểm tra trực quan của chính bản 45 trong lượt này để chứng nhận ngắt trang và độ dài. |

**Kết luận về thống kê:** có **1 nhóm sai lệch chắc chắn (S01)** và **4 nhóm cần bổ sung/kiểm chứng (S02–S05)**. Có đủ 50 dòng, không thiếu mã G01–G50; tuy nhiên không có các cột bằng chứng, lệnh chạy và trạng thái nghiệm thu rõ ràng. Không nên dùng tiêu đề “đến G50” để suy ra 50 mã đã hoàn tất.

Các đường dẫn thực nghiệm được thống kê nêu trực tiếp còn ít: VER4.ipynb và TN3_final_9results.csv. Các nguồn cụ thể khác được tìm bổ sung trong E05–E12, không giả định rằng chúng đều là đầu ra mới của thành viên.

## 3. Sai lệch chữ đỏ/xanh

### 3.1. Số đếm xác nhận được

| Phiên bản | Đoạn có đỏ FF0000 | Đoạn có xanh 0070C0 | Số công thức OMML | Lượt ảnh nhúng |
| --- | ---: | ---: | ---: | ---: |
| 40 có góp ý | 113 | 227 | 34 | 33 |
| 41 | 103 | 40 | 34 | 40 |
| 45 | **70** | **23** | **34** | **40** |

Hai con số 70/23 trong thống kê **khớp cấu trúc DOCX**. Đây là số đoạn có màu, không phải số yêu cầu chưa hoàn thành, không phải số ảnh Grad-CAM và không dùng thay bảng trạng thái.

70 đoạn đỏ còn lại đều tìm được nguyên văn ở nguồn 40 sau chuẩn hóa khoảng trắng. Chưa phát hiện đoạn đỏ còn giữ bị tự đổi lời hoặc chèn nhận xét mới rồi gán cho GVHD. Các đoạn dài được đối chiếu bằng nội dung và khu vực; những ô chỉ chứa số được đối chiếu đúng hàng.

### 3.2. Những phần đỏ bị mất hoặc chuyển màu

Trong phạm vi G01–G50, có **15 mã vẫn chứa đỏ**: G03–G10, G19, G26–G31. 35 mã còn lại gồm các kiểu khác nhau:

| Nhóm | Điều thực tế | Đánh giá |
| --- | --- | --- |
| G01–G02 | Hai lời nhắc đã được bỏ, câu cuối hai tóm tắt được thay | Có bằng chứng hỗ trợ việc bỏ. |
| G11–G18 | Tám nhận xét tổng quát CM2–CM9 bị bỏ | Nhiều nội dung đã được làm; riêng G14 còn phần kiểm đếm mới chưa xác minh. G11–G18 không nên được coi đồng loạt đóng chỉ từ việc mất đỏ. |
| G20–G25 | Sáu nhận xét tổng quát HT1–HT6 bị bỏ | G21/G22/G23/G25 có bằng chứng; G20 và G24 còn phần mở. Cần giữ vết của phần chưa xong, không nhất thiết phục hồi mọi dòng đã xong. |
| G32–G47 | **16 ô thuộc bốn hàng ngân sách bị xóa cả nội dung** | Khôi phục cấu trúc nguồn khi được duyệt; đây không phải chỉ chuyển đỏ sang đen. Đặc biệt các mốc độ dài chưa được kiểm chứng. |
| G48–G50 | Ba ô Chương 5 / 0 / 14–16 còn nguyên nhưng chuyển đen | Không mất chữ. Không lấy màu đen làm bằng chứng đã nghiệm thu độ dài Chương 5. G51 ngay cạnh vẫn đỏ. |

Ngoài phạm vi bảng 50 mã, tám nhận xét G103–G110 không còn ở bản 45 và đã không còn ở bản 41. Đây là thông tin về kế thừa màu của Chương 5/Kết luận, **không phải quyết định đóng tám mã này hoặc tiếp tục xử lý chúng trong lượt rà**.

Trường hợp dễ nhận nhầm: **G49 = “0” của hàng Chương 5 đã đen tại P397; “0” đỏ tại P401 thuộc hàng Kết luận**. Tìm chuỗi “0” đơn thuần sẽ cho kết luận sai về việc khôi phục G49.

### 3.3. Góp ý đã có nội dung đáp ứng nhưng vẫn đỏ

G07/G08/G10 được thống kê chủ động giữ làm nhận xét tổng quát/nghiệm thu; không gọi việc giữ này là khôi phục nhầm.

Một số lời nhắc cục bộ vẫn đỏ dù thân bài đã có thay đổi đáp ứng tương ứng: MT5, hàng MT5 Bảng 1.1, phần rút gọn Grad-CAM, xác nhận phiên bản Python, McNemar M2–M1, các cột FT0, tên Bảng 4.11, câu chênh Validation–Test và tiêu đề §4.7. Các vị trí định danh trong nguồn lần lượt liên quan G86/G87/G90/G92/G97/G98/G99/G100/G102.

Không tự chấm hoàn thành G51–G113 từ danh sách này. Danh sách chỉ chỉ ra **màu chưa đồng bộ với nội dung**, để tránh dùng “còn đỏ” làm tiêu chí duy nhất. Chưa có nhật ký trước/sau khôi phục của thành viên, nên **không thể xác định đoạn nào được khôi phục nhầm do thao tác và đoạn nào được cố ý giữ**.

### 3.4. Xanh chuyển đen hoặc viết lại

Đối chiếu nguyên văn 227 đoạn xanh nguồn 40:

- 22 đoạn vẫn khớp nguyên văn và còn xanh trong bản 45.
- 91 đoạn khớp nguyên văn nhưng đã đen từ bản 41; không quy việc đổi màu này cho lần chỉnh bản 45.
- 3 đoạn khớp nguyên văn vừa chuyển đen ở bản 45: các công thức **(3.3), (3.4), (3.5)**. Mã hiệu chỉnh và các CSV E06 hỗ trợ nội dung, chưa thấy bằng chứng việc đổi màu này là quá sớm.
- 111 đoạn không còn khớp nguyên văn do viết lại, điền kết quả, thay ký hiệu toán hoặc xóa. **Không được diễn giải 111 thành 111 đoạn bị mất ý**. Các thay đổi quan trọng đã được đọc trong ngữ cảnh: Đ1–Đ4, thuật toán, Chương 5, Kết luận và phần ngưỡng.

Bản 45 có 23 đoạn xanh thực tế vì một số đoạn toán đã đổi ký tự nên không còn khớp nguyên văn nguồn. Thuật toán 3.1 đang xanh/đen xen kẽ: các dòng callback sửa đã đen, nhiều dòng còn xanh. Đây là tình trạng trình bày chưa chốt, không tự chứng minh callback sai.

Chưa phát hiện nội dung xanh bị bỏ dẫn đến mất cả Thuật toán 3.1/3.2/5.1 hoặc mất các công thức chính: 34 OMML vẫn có. Nhưng phép đếm OMML không xác nhận mọi ký hiệu được hiển thị đẹp; cần kiểm tra Word ở bước bố cục.

**Kết luận màu:** việc khôi phục **chưa thể coi là đầy đủ và đúng tuyệt đối**. Có lỗi chắc chắn là mất bốn hàng ngân sách; có phần yêu cầu tổng quát đã bỏ khi vẫn còn điểm mở; đồng thời có lời nhắc đã có đáp ứng nhưng vẫn đỏ. Không sửa màu ngay trong lượt này.

## 4. Khác biệt bản 41 và bản 45 cần bảo toàn hoặc xem xét khôi phục

### 4.1. Những phần kế thừa và cải thiện hợp lý

- Tóm tắt và Abstract giữ số M2, 10/10 ca và trung vị HTTP 64,26 ms.
- Chương 5, bảy hình web, mô hình/nhãn/ngưỡng và kết quả chức năng không bị mất. Bản 45 không khẳng định đã nghiệm thu trên máy khác.
- Cả hai bản có **47 bảng**, **40 lượt ảnh nhúng** và **34 công thức OMML**. Những số đếm này chỉ kiểm tra sự hiện diện, không thay việc đọc nội dung.
- Bản 45 thêm hàng MT5, bỏ các đoạn web dự kiến, sửa Đ1–Đ4 theo bằng chứng thay vì giữ lời mẫu chưa điền.
- Cột 816 ảnh, McNemar M2–M1, MCA/Top-5 của FT0 và tên Bảng 4.11 là những bổ sung có ích; không quay lại bản 41 chỉ vì bản 41 có nhiều chữ đỏ hơn.
- Sửa Thuật toán 3.1 tách checkpoint khỏi bộ đếm dừng sớm là phù hợp lớp ValidationMCA và training_callbacks trong VER4.
- Thuật toán 5.1 không còn lỗi dùng mã Oxford để làm chỉ số bảng nhãn. Cần giữ cách tra bản ghi theo chỉ số mô hình.
- Danh mục trong bản 45 có thêm Chương 5, Kết luận, mục 3.7.6 và các bảng/hình mới.

### 4.2. Những nội dung thật sự bị mất hoặc giảm khả năng truy vết

| Vị trí | Bản 41 → bản 45 | Hướng xử lý sau phê duyệt |
| --- | --- | --- |
| Bảng GV.1 | Bốn hàng Chương 1–4 bị xóa | Khôi phục hàng nguồn, giữ mốc lịch sử và yêu cầu đúng lời GVHD. |
| Sau công thức (5.2) | Bản 41 có câu rõ “Chưa trả toàn bộ 102 xác suất qua endpoint công khai”; bản 45 bỏ câu này | Bổ sung lại phân biệt HTTP Top-5 và kiểm tra mô-đun đủ 102 điểm. Không cần quay lại cách trình bày cũ nếu dùng được bằng chứng compiled bổ sung. |
| Kết luận/Hướng phát triển | Bản 45 rút các câu yêu cầu hoàn tất góp ý còn mở và hướng dẫn xử lý bảng chưa có bằng chứng | Không bắt buộc chép nguyên văn lại, nhưng trạng thái chưa hoàn tất và giới hạn bằng chứng phải được giữ trong hồ sơ; không dùng bản 45 như bản đã nộp. |
| Kết luận MT1 | Câu giới hạn “không đồng nghĩa toàn bộ dữ liệu đã sạch ảnh gần trùng theo mọi tiêu chí” được rút | Giới hạn tương tự vẫn có trong phần Hạn chế của bản 45. Nên đặt gần kết quả dHash để người đọc không suy rộng. |

### 4.3. Bảy ảnh Chương 4 đã giảm kích thước raster

So sánh các ảnh nhúng theo relationships và mã băm cho thấy **31/38 tệp ảnh** giữ nguyên byte; **7/38 tệp ảnh** đổi byte và giảm kích thước. Hai bản đều có 38 tệp ảnh thực; mục thư mục word/media/ trong ZIP không được tính là tệp ảnh.

| Ảnh nhúng | Vị trí | Kích thước pixel bản 41 | Kích thước pixel bản 45 |
| --- | --- | --- | --- |
| image19.png | Hình 4.11 | 1385 × 1273 | 1080 × 992 |
| image20.png | Hình 4.12 (a) | 1423 × 1063 | 1176 × 878 |
| image21.png | Thành phần Hình 4.12 (b) | 1530 × 1088 | 1176 × 836 |
| image22.png | Thành phần Hình 4.12 (b) | 1490 × 1033 | 1176 × 815 |
| image23.png | Hình 4.13 (a) | 1422 × 1063 | 1126 × 842 |
| image24.png | Thành phần Hình 4.13 (b) | 1528 × 1087 | 1176 × 836 |
| image25.png | Thành phần Hình 4.13 (b) | 1491 × 1034 | 1176 × 816 |

Đây là bằng chứng giảm độ phân giải, **chưa phải bằng chứng hình bị gán nhãn sai hoặc heatmap bị đổi kết quả**. Chưa xác minh trực quan chất lượng chữ và ảnh chồng của bảy ảnh trong bản 45. Các hình 5.1–5.7 và các ảnh OOD 4.14–4.19 giữ nguyên byte so với bản 41.

Cần so với hình nguồn có độ phân giải cao, không huấn luyện hay tính lại Grad-CAM chỉ để phục hồi ảnh nét hơn. Nếu hình vẫn đọc tốt và nội dung không đổi thì không bắt buộc thay; nếu chữ mờ thì lấy lại ảnh nguồn, không phóng to ảnh đã thu nhỏ.

### 4.4. Những sửa ở bản 42 chưa có đầy đủ trong bản 45

Hai MD bắt buộc đọc có ghi đợt 42; vì vậy kiểm tra thêm bằng E05 cho thấy:

- Công thức (5.1) của 42 đã chuyển xấp xỉ; 45 vẫn dùng bằng.
- Bảng 5.2 của 42 ghi rõ TC01–02 không cảnh báo và cùng nguồn ảnh; 45 chưa ghi rõ trong cột thực tế.
- 42 phân biệt eager cục bộ với Predictor.infer dùng tf.function; 45 chỉ giữ con số 102 điểm của chế độ eager.
- Những sửa đúng về web đã có ở 45 như Hình 1.2, MT5 và tra nhãn không cần làm lại.

Đây là khoảng kế thừa so với hồ sơ mới hơn, **không mô tả nhầm là hồi quy từ 41**.

## 5. Các vấn đề chuyên môn và bằng chứng

### 5.1. Cơ chế chọn checkpoint và khởi tạo M1

Trong VER4, ô 29 định nghĩa ValidationMCA lưu checkpoint khi MCA cải thiện vượt 10^-10, hoặc hòa MCA trong dung sai và loss giảm. EarlyStopping riêng theo val_mca, min_delta=0,001, patience=10. Bản 45 đã tách hai cơ chế thay vì reset bộ đếm dừng ở mọi lần loss giảm.

Các ô 135, 144 và 153 có cấu hình M1 weights=None cho seed 42/52/62. Seed 62 dùng lớp dừng riêng BestMCA62 có điều kiện MCA/loss và dung sai riêng; ghi chú dưới Bảng 4.4 phản ánh khác biệt này. Không có cơ sở yêu cầu huấn luyện lại như điều kiện bắt buộc khi GVHD đã cho phép ghi rõ khác biệt nếu không chạy lại.

Số trainable FT3 **3.795.726** có trong đầu ra ô 82/91/100; tổng **4.180.233** là số mô hình được báo cáo. Những con số này không phải tự tạo mới trong bản 45.

### 5.2. FT0 và Bảng 4.10

Đầu ra đã lưu trước Fine-tuning, sau khi nạp checkpoint FE A1:

| Seed | Ô VER4 (từ 0) | Accuracy | MCA | Macro-F1 | Top-5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 42 | 82 | 0,957265 | 0,954056 | 0,953485 | 0,990232 |
| 52 | 91 | 0,954823 | 0,951559 | 0,952949 | 0,991453 |
| 62 | 100 | 0,952381 | 0,952415 | 0,954039 | 0,993895 |

Các dòng trên là **giá trị đọc từ đầu ra đã lưu**, không phải kết quả suy luận mới. Bảng 4.10 trình bày FT0 lần lượt **95,48 ± 0,24; 95,35 ± 0,05; 95,27 ± 0,13; 99,19 ± 0,19%**, và nêu SD mẫu qua ba seed. Bảng tổng hợp TN3 đã có mean/std cho FT1–FT3 và hỗ trợ các ô tương ứng của bản 45.

Đã có đủ nguồn số để xác định không còn cách lấy MCA/Top-5 từ hình hoặc tự điền dấu gạch ngang. Lượt này chưa chạy script tái tính mean/std hoặc tái suy luận FE; không ghi là đã thực hiện các bước đó. Có thể thêm kiểm tra tự động từ log nếu nhóm muốn hồ sơ máy đọc được, nhưng không cần bắt đầu bằng suy luận lại checkpoint.

### 5.3. dHash, Accuracy sau loại và McNemar

Hồ sơ E07 có đúng sáu cặp: hai Train–Test, ba Train–Validation, một Validation–Test; sáu quyết định quan sát đã lưu. Ba ảnh Test liên quan là **1676, 4737, 5191**. Không thay bộ chia chính, không chọn lại mô hình, không huấn luyện lại.

Bảng 4.4 mới nêu rõ cột sau loại dùng **816 ảnh**, những cột chính vẫn dùng **819 ảnh**. CSV độ nhạy lưu đủ M0–M3 × ba seed. Phần kiểm đếm class_id được thêm vào §3.2.2 chưa có bảng nguồn riêng và chưa được đối chiếu độc lập trong lượt này; đó là phần còn mở của G14, không phủ nhận hồ sơ dHash cũ.

Giá trị McNemar M2–M1 trong Bảng 4.7 và CSV:

| Seed | Chỉ M2 đúng | Chỉ M1 đúng | p hai phía đã lưu |
| --- | ---: | ---: | ---: |
| 42 | 17 | 28 | 0,1351564508 |
| 52 | 16 | 34 | 0,0153466778 |
| 62 | 68 | 19 | 1,235163189 × 10^-7 |

Không tính lại p trong lượt rà. Những số này cho phép diễn giải theo từng seed; không cho phép kết luận M2 luôn tốt hơn M1, không chứng minh riêng tác động ImageNet, không gộp ba seed thành các ảnh độc lập. Bản 45 đã nêu chưa hiệu chỉnh nhiều phép so sánh.

### 5.4. MSP/Energy và ngưỡng cố định

Mã E06 chọn ngưỡng riêng theo seed từ **ID Validation**. Luật đơn dùng phân vị 5%, kết hợp dùng phân vị 2,5% cho mỗi điểm; phép so sánh cảnh báo là nhỏ hơn ngưỡng. Điểm triển khai **S_E = logsumexp(logits)** ở T=1, cao hơn thiên về ID, ngược dấu với E_OOD âm của lý thuyết.

Chín giá trị ngưỡng được thêm trong §4.5.4 khớp số đã lưu trước khi làm tròn trong warning_rules_all_seeds.csv. Bản 45 giữ cùng bảng tổng hợp:

| Luật | Chấp nhận ID (%) | Chấp nhận nhầm Near-OOD (%) | Chấp nhận nhầm Far-OOD (%) | Accuracy ID được chấp nhận (%) |
| --- | ---: | ---: | ---: | ---: |
| MSP | 93,49 ± 0,49 | 42,44 ± 1,07 | 4,00 ± 1,76 | 98,83 ± 0,47 |
| Energy | 93,89 ± 0,32 | 32,11 ± 2,22 | 59,00 ± 10,79 | 97,49 ± 0,65 |
| Kết hợp | 95,16 ± 0,70 | 39,33 ± 4,41 | 11,33 ± 4,81 | 97,69 ± 0,55 |

Đây là mean ± SD mẫu, không phải KTC; mỗi seed dùng 819 ID Test và 300 ảnh ở mỗi nhóm OOD. Không coi FPR95 là ngưỡng web. Không đổi luật, ngưỡng hay checkpoint để bảng khớp.

### 5.5. Web và Chương 5: phần đúng, phần cần sửa

**TC01–TC02 thực sự không cảnh báo theo hồ sơ đã lưu.** web_tests.json ghi status=200, passed=true, warning=false ở cả hai; tests/check_demo.py đưa không cảnh báo vào tiêu chí đạt. TC01 dùng image_08125.jpg; TC02 là PNG chuyển từ cùng ảnh giải mã, không phải một ảnh ID độc lập thứ hai.

Trong Bảng 5.2 bản 45, cột mong đợi ghi không cảnh báo nhưng cột thực tế chỉ ghi “HTTP 200; Top-5 hợp lệ”. Không kết luận test sai vì thiếu chữ trong bảng; nên điền đủ actual warning=false và nguồn ảnh để người đọc tự kiểm tra.

Ba phạm vi nhất quán cần phân biệt:

| Phép kiểm tra đã lưu | Kết quả | Nguồn |
| --- | --- | --- |
| Top-5 qua HTTP so notebook, 30 ảnh | Thứ tự 30/30; max delta 0,000002861 | web_tests.json / consistency |
| Đủ 102 điểm ở mô hình eager cục bộ | max delta 0,000002563 | web_tests.json / all_102_softmax_max_delta; tests/check_demo.py |
| Đủ 102 điểm qua Predictor.infer cục bộ, cùng tf.function của server | 30 ảnh, Top-5 30/30; max delta 0,000002861 | additional_tests.json; tests/check_additional.py |

API /predict công khai **chỉ trả Top-5**, không trả véc-tơ đủ 102 điểm. Trong bản 45, câu sau (5.2) không sai khi nói mô hình cục bộ đạt 0,000002563, nhưng thiếu phân biệt eager/compiled và thiếu định nghĩa p_web là điểm ở mô-đun khi lấy max trên toàn bộ 102 lớp. Có thể sửa bằng hồ sơ sẵn có, không cần chạy lại server.

**Bảng 5.3:** 15 giá trị trong bản 45 giữ nguyên so với hồ sơ đã đối chiếu E05, chỉ đổi dấu thập phân từ chấm sang phẩy. Trung bình/median/p95 HTTP lần lượt **67,080 / 64,264 / 90,035 ms**; median handler **57,856 ms** là đại lượng khác. Không dùng số CPU Kaggle ở Bảng 4.8 để khẳng định web tối ưu nhanh hơn.

**Công thức (5.1) còn cần sửa.** web/app.py đo server_total từ trước khi đọc multipart đến sau dựng result; web/inference.py đo riêng decode/preprocess/inference/postprocess. Giữa các mốc vẫn có thao tác Python. E05 đã ghi overhead trung bình khoảng **0,025249 ms** từ phép đối chiếu cũ. Vì vậy (5.1) phải dùng xấp xỉ hoặc thêm phần chi phí điều phối được định nghĩa; không thay những số đã đo. Đây là lỗi diễn giải có bằng chứng mã và hồ sơ, không phải đề nghị đo lại.

Tên tiếng Việt còn thiếu ở 49 lớp và tên khoa học ở 7 lớp theo hồ sơ hiện vật; giao diện có fallback và ghi thiếu. Không xem đủ 102 chỉ số là đã xác minh đủ tên khoa học/taxon cho mọi ảnh. Không mở thêm Grad-CAM trên web.

### 5.6. Tham khảo và giới hạn dữ liệu/hình

Đã kiểm tra số dẫn trên nội dung chính và phụ lục, bỏ khối góp ý và danh mục khỏi phần đếm. Khi mở rộng **[2]–[5]**, toàn bộ số **[1]–[93]** có nơi dùng; không có số vượt 93 trong phần kiểm tra. Nếu chỉ tìm biểu thức [n] đơn, sẽ nhận nhầm [3]/[4] là thiếu. Thứ tự xuất hiện đầu tiên phù hợp dãy đã đánh số trong phần này.

Nguồn [86] mới là bài “Đa dạng hệ thực vật đất ngập nước tự nhiên vùng Đồng Tháp Mười”, không còn mô tả sai là thư viện Đà Lạt. Bảng 4 của bài ghi Nymphaea tương ứng chi Súng, phù hợp mức đối chiếu chi của Phụ lục A; **không dùng nguồn này để khẳng định taxon cụ thể của từng ảnh Oxford**. [Bài gốc trên tạp chí HCMCOUJS](https://journalofscience.ou.edu.vn/index.php/tech-vi/article/download/2369/1874) hỗ trợ nhận định này.

Nguồn [85] trong Word vẫn có chuỗi literal **Nong-Van-Duy_Thanh-phan-loai...-chi-Do-quyen.pdf**. Công cụ truy cập không mở được URL này; chưa xác minh trang nguồn, không tự bịa một URL thay thế và không kết luận mọi URL khác đều hoạt động.

Các sửa [87]/[89]/[93] và những URL còn lại đã thấy trong Word, nhưng chưa được kiểm chứng trực tuyến đầy đủ về nội dung. Có URL trong danh mục không tự chứng minh nó hỗ trợ chính xác tên hoa ở phụ lục.

data/source_provenance.json ghi revision tải hiện tại và **historical_revision_confirmed=false**. Rà dHash trên dữ liệu tái dựng không chứng nhận tất cả ảnh gốc của phiên huấn luyện lịch sử. Bản 45 vẫn giữ giới hạn này trong Hạn chế; cần bảo toàn.

Bootstrap Bảng 4.6 chưa có kiểm chứng tái lập độc lập trong lượt này. Không gọi mọi thí nghiệm ban đầu đã được xác minh chỉ vì G01–G50 có nhiều nội dung sửa; cũng không tự thay các cận bootstrap khi chưa được duyệt chạy mã và chưa xác định cấu hình gốc.

## 6. Các bước cần chạy code hoặc dùng Word — chỉ đề xuất, chưa thực hiện

Không có lý do hiện tại để huấn luyện lại M0–M3, tính lại Grad-CAM hoặc chạy lại toàn bộ TC01–TC10 nhằm sửa câu chữ. Các sửa về công thức thời gian, TC01–02, phạm vi 102 điểm và bảng ngân sách có thể làm từ bằng chứng đã có, sau khi nhóm duyệt sửa Word.

Các câu lệnh sau là **thiết kế đề xuất cho một script đọc-only chưa tồn tại**, không phải lệnh đã có và đã chạy trong repository. Chỉ tạo script sau khi được nhóm đồng ý mở phạm vi. Không dùng script cũ audit_existing_results.py hoặc check_demo.py để rà không ghi đè, vì chúng có lệnh ghi vào outputs/g01_g10/.

| Bước | Lệnh đề xuất từ thư mục D | Mục đích/đầu vào | Đầu ra dự kiến | Huấn luyện/suy luận? | Ảnh hưởng dữ liệu cũ |
| --- | --- | --- | --- | --- | --- |
| C1 — cần cho phần kiểm đếm mới của G14 | .\.venv\Scripts\python.exe -B tools/audit_g01_g50_readonly.py --check dhash-counts --stdout | Đọc manifest, danh sách cặp và ba mã loại; đối chiếu từng nhóm class_id được in tại §3.2.2. | Báo số ảnh 819/816, độ phủ 102 lớp, từng lớp khác nhau nếu có; in ra màn hình. | Không. | Chỉ đọc; không xóa ảnh hoặc đổi Test chính; không ghi file cũ. |
| C2 — tùy chọn tăng khả năng tái lập | .\.venv\Scripts\python.exe -B tools/audit_g01_g50_readonly.py --check numeric-tables --stdout | Trích số FT0 ở ô 82/91/100; đọc summary TN3 và CSV độ nhạy; tái tổng hợp mean/SD mẫu đúng quy tắc làm tròn Bảng 4.4/4.10. | So khớp ô bảng, nguồn/seed và báo sai lệch; không suy ngược từ hình. | Không; không nạp TensorFlow/checkpoint. | Chỉ đọc; không ghi đè CSV/JSON. |
| D1 — cần xác minh bố cục, không phải thực nghiệm | Không có lệnh thực nghiệm. Mở Word ở chế độ kiểm tra, không lưu thay đổi vào 40/41/45. | Đối chiếu mục lục với trang thực; xem các trang mở chương, Bảng 4.4/4.7/4.10/5.2/5.3, công thức và bảy ảnh thu nhỏ. | Số trang/độ nét có bằng chứng trực quan. Nếu muốn xuất PDF/PNG phải xin phép tạo hiện vật ngoài Markdown ở lượt sau. | Không. | Không lưu Word gốc; không cập nhật trường rồi ghi vào 45 khi chưa được duyệt. |
| D2 — cần cho G24 | Tra trực tiếp nguồn gốc [85], rồi các URL mới chưa kiểm chứng. | Đúng trang nguồn, đối chiếu nhan đề/tác giả/nội dung tên hoa; không chỉ kiểm tra có phản hồi HTTP. | URL đầy đủ và bằng chứng nguồn; ghi rõ nguồn chưa truy cập được. | Không. | Chưa sửa danh mục Word. |

C1 cần xác nhận theo quy định xin phép chạy mã xác minh kết quả. C2 không bắt buộc nếu nhóm chấp nhận mức truy vết từ đầu ra đã lưu; không mở rộng sang bootstrap hoặc các yêu cầu sau G50 khi chưa giao. Các lệnh đều **chưa chạy và chưa được kiểm chứng cú pháp/thực thi vì script chưa được tạo**.

Nghiệm thu máy khác vẫn do nhóm bố trí; việc thành viên sửa Word trên máy khác không phải bằng chứng đã chạy và nghiệm thu Flask trên máy đó.

## 7. Kế hoạch khắc phục đề xuất — chờ phê duyệt

### P0 — bảo toàn góp ý và sửa mô tả có bằng chứng trước khi xử lý tiếp

1. Chốt bản 45 là nền, ghi mã băm. Chỉ tạo bản Word phiên bản tiếp theo khi nhóm duyệt; không thay nền bằng 41 hoặc ghi đè 45.
2. Khôi phục nguyên bốn hàng Chương 1–4 của GV.1, bao gồm mốc lịch sử và ngân sách. Không coi mốc số là dữ liệu thực nghiệm mới.
3. Ghi G07/G10/G14/G20/G24 chưa đóng đủ; giữ/khôi phục dấu vết phần chưa hoàn tất. Không phục hồi hàng loạt mọi góp ý đã xong chỉ vì số đoạn đỏ giảm.
4. Sửa (5.1) thành quan hệ xấp xỉ hoặc định nghĩa thêm overhead; làm rõ (5.2), eager/compiled/HTTP; ghi actual warning=false của TC01–02 và nguồn ảnh chung. **Không đổi số đo hay ngưỡng.**

**Đầu vào:** bản 45, nguồn 40/41, E05/E12.  
**Đầu ra sau duyệt:** bản Word mới với nhật ký thay đổi, giữ các sửa tốt của thành viên.  
**Tiêu chí:** không mất lời GVHD còn cần theo dõi; công thức/phạm vi test khớp mã và JSON; không thay kết quả để làm đẹp báo cáo.

### P1 — đóng những điểm chưa được kiểm chứng

1. Khi được phép, chạy C1; nếu danh sách kiểm đếm không khớp thì chỉnh từ manifest, không chỉnh dữ liệu để khớp danh sách.
2. Kiểm tra trực quan chính bản mới bằng Word; xác nhận độ dài từng chương theo cùng định nghĩa. Xem rõ chữ/nhãn và ảnh chồng ở bảy ảnh đã giảm độ phân giải; chỉ lấy lại ảnh nguồn nếu cần.
3. Xác minh URL [85] và kiểm tra nội dung những nguồn mới còn mở. Giữ [86] đã đúng ở mức chi Súng.
4. Lưu bảng trích nguồn FT0 và kết quả C2 nếu nhóm muốn kiểm tra tự động; không tái suy luận chỉ vì trước đây hồ sơ MD từng ghi FT0 chưa xác minh.
5. Sau khi có kết quả, cập nhật thống kê từng G bằng bằng chứng cụ thể. Chỉ chỉnh các MD trạng thái cũ nếu nhóm cho phép ở lượt tiếp, vì lượt này cấm ghi đè chúng.

**Đầu vào:** manifest, notebook/log/CSV đã lưu, ảnh nguồn, bản Word mới và nguồn tham khảo.  
**Đầu ra sau duyệt:** hồ sơ xác minh, các điểm mở có quyết định rõ; không phát sinh huấn luyện.  
**Tiêu chí:** từng số hoặc kết luận đóng có nguồn truy vết; số trang gắn với đúng phiên bản được dựng; chỗ chưa đủ dữ liệu vẫn ghi chưa xác minh.

### P2 — chốt hình thức ở cuối, không đóng G04 sớm

1. Sau khi nhóm xử lý hết các góp ý được giao, thống nhất màu theo trạng thái, xóa phần góp ý khỏi bản nộp và chuyển phần xanh đã kiểm chứng về đen.
2. Cập nhật mục lục, danh mục hình/bảng và các trường tham chiếu; kiểm tra lại sau phân trang, lặp tiêu đề bảng và chân trang/phụ lục.
3. Bổ sung hồ sơ nghiệm thu máy khác khi thành viên chạy demo thật; phân biệt với việc sửa báo cáo trên máy đó.

**Đầu ra sau duyệt:** bản chuẩn bị nộp và hồ sơ kiểm tra; G04 chỉ đóng khi mọi điều kiện thật sự đạt. Không dùng việc đến G50 để tự đóng G51–G113.

### Quyết định cần nhóm phê duyệt

- Cho phép sửa P0 trên một bản Word mới từ 45.
- Cho phép tạo và chạy script chỉ đọc C1; cân nhắc C2.
- Cho phép kiểm tra Word và, nếu cần, tạo PDF/PNG để xác minh bố cục/ảnh.
- Chốt cách giữ các góp ý đã có nội dung đáp ứng nhưng còn đỏ trong bản làm việc.

**Dừng tại đây sau báo cáo rà soát. Chưa thực hiện kế hoạch, chưa sửa màu hoặc nội dung Word, chưa tiếp tục G51.**

## Kiểm tra bảo toàn và giới hạn bàn giao

Đối chiếu SHA-256 trước/sau cho 37 tệp đầu vào và hồ sơ liên quan được chọn, gồm Word 40/41/45, thống kê, các Markdown trong docs/, mã Python và JSON kết quả: không thay đổi. Không tạo script, ảnh, PDF hoặc bản Word mới trong lượt này. Tài liệu này là tệp duy nhất được tạo. Những phép đọc cấu trúc không thay thế chạy lại thực nghiệm hoặc nghiệm thu toàn bộ trang hiển thị.

