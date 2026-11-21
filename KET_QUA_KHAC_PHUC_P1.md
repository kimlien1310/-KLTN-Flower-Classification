# Kết quả khắc phục P1 cho G01 đến G50

Ngày thực hiện: **21/11/2026**. Bản nền duy nhất: [48_BaoCaoKLTN_HoanThien_ThamChieu.docx](48_BaoCaoKLTN_HoanThien_ThamChieu.docx). Bản mới: [49_BaoCaoKLTN_KhacPhuc_P1.docx](49_BaoCaoKLTN_KhacPhuc_P1.docx).

**Đã hoàn thành phần kiểm chứng G14, bổ sung hồ sơ số của G16, chuẩn hóa danh mục và sửa nguồn [85]. G24 còn giới hạn xác minh nguồn; G04 vẫn mở. Không kết luận toàn bộ G01–G50 hoặc bản nộp cuối đã hoàn thành.** P0/P0.1 được tiếp nhận theo hiện vật có bằng chứng, không thực hiện lại. Không huấn luyện, suy luận, chạy server hoặc tạo phép đo tốc độ mới; các phép tính P1 đọc kết quả đã lưu.

## 1. Trạng thái từng mã G01 đến G50

Cột trước P1 phản ánh bản 48 và nhật ký P0/P0.1, không chép tình trạng cũ của bản 45. Các dòng tiêu đề, ô ngân sách và lời nhận xét lịch sử không được tính như những yêu cầu nghiên cứu độc lập. “Đạt” về web chỉ có nghĩa trong điều kiện cục bộ đã nêu trong báo cáo.

| Mã | Vị trí | Trước P1 | Sau P1 | Bằng chứng |
| --- | --- | --- | --- | --- |
| G01 | Tóm tắt | Đã cập nhật Tóm tắt theo kết quả localhost | Đạt trong phạm vi kiểm thử cục bộ đã lưu | Tóm tắt; web_tests.json, http_timings.json |
| G02 | Abstract | Abstract đã đồng bộ Tóm tắt | Đạt trong phạm vi như G01 | Abstract; bản 48/49 |
| G03 | Khối nhận xét GVHD | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G04 | Chỉ dẫn đọc màu / bản nộp | Đã thực hiện một phần; còn 89 đoạn đỏ và 23 đoạn xanh | Vẫn mở; xử lý riêng G14/G13, không làm sạch cuối | document_changes.json; verification_49.json, mục colors |
| G05 | 1. Đánh giá chung | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G06 | Nhận xét tích cực / bản cũ | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G07 | Nhận xét tổng quát; MT5, §1.6.3, §3.8, Đ1–Đ4 | Đã kế thừa sửa G07/G10 từ 42 qua P0, có Chương 5 và Kết luận | Đạt nội dung bắt buộc trong phạm vi demo đã kiểm chứng; giữ lời nhắc tổng quát | §1.3, §1.5.4, §1.7.2, Chương 5, Kết luận; evidence_review.json |
| G08 | Khả thi / phạm vi | Dùng lại hiện vật, nâng cao để Hướng phát triển | Phần bắt buộc đạt; phần tùy chọn tạm hoãn | Kết luận/Hướng phát triển; không huấn luyện mới trong P1 |
| G09 | 2. Góp ý chuyên môn | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G10 | CM1 / Chương 5 | Công thức/TC01–02/102 điểm đã sửa tại P0; còn kiểm tra phân trang hiện hành | Đạt trong phạm vi demo, Chương 5 có 14 trang; chưa nghiệm thu máy khác | §5.3–5.5, Bảng 5.2–5.3; PDF bản 49; evidence_review.json |
| G11 | CM2 / §1.5.4; Thuật toán 3.1, 3.2, 5.1 | Đ1–Đ4 và ba thuật toán đã có đối chiếu | Kế thừa; không bổ sung thuật toán mới | §1.5.4; Thuật toán 3.1/3.2/5.1; web/inference.py và VER4.ipynb |
| G12 | CM3 / §3.7.6, §4.5.4, Bảng 4.16 | Ngưỡng Validation và ba luật đã kiểm chứng | Kế thừa kết quả; không chọn lại ngưỡng bằng Test/OOD | §3.7.6, §4.5.4; warning_rules_all_seeds.csv, thresholds.json |
| G13 | CM4 / M1; §3.4.2, Bảng 4.4/4.7 | Phần bắt buộc có bằng chứng; nhận xét tổng quát đã bị bỏ | Bắt buộc đạt; khôi phục nguyên văn đỏ để giữ đề xuất tùy chọn chạy lại seed 62 | §3.4.2, chú thích Bảng 4.4, Bảng 4.7; VER4.ipynb; mcnemar_m2_m1.csv |
| G14 | CM5 / §3.2.2, Bảng 4.4 | Còn thiếu kiểm kê riêng để xác minh đủ 102 lớp/816 ảnh | Đạt; xác minh đủ 102 lớp, 6 cặp dHash, 12 lượt Accuracy; làm rõ Test gốc 819 | §3.2.2, Bảng 4.4; g14_verification.json và CSV G14 mới |
| G15 | CM6 / §4.4 và thảo luận | Đã giải thích chọn cấu hình trên Validation và Test là kết quả chính | Kế thừa; không diễn giải chênh 2,24 điểm như chứng minh nhân quả | §4.4.1; Validation 98,21%, Test 95,97% |
| G16 | CM7 / §4.3.2, Bảng 4.10 | Bảng 4.10 có nguồn số FT0 và FT1–3; chưa có bảng đối chiếu P1 riêng | Đạt; 16/16 ô khớp phép tổng hợp 12 lượt theo seed; giữ nguyên số | g16_all_12_seed_values.csv, g16_table_4_10_verification.json |
| G17 | CM8 / §2.7.2 và Hướng phát triển | Đã chọn phương án rút §2.7.2 và đưa phép đo mặt nạ sang phát triển | Đạt theo phương án GVHD cho phép; không yêu cầu chạy mặt nạ | §2.7.2, §3.7.2, Hướng phát triển; 34 OMML bảo toàn |
| G18 | CM9 / Kết luận và Hướng phát triển | Có Kết luận, Đóng góp, Hạn chế, Hướng phát triển và số thật | Kế thừa; không tuyên bố đã thử máy khác | Kết luận của bản 48/49 và hồ sơ G01–G10 |
| G19 | 3. Góp ý hình thức | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G20 | HT1 / §1.7.2 và ba danh mục | P0.1 đã sửa và kiểm tra ba danh mục trên bản 48 | Đạt ở bản làm việc 49 sau F9/kiểm tra PDF; G04 vẫn mở | 214 PAGEREF đối chiếu trang thực; verification_49.json |
| G21 | HT2 / §4.7 Tổng kết chương | 4.7 là mục cấp 2, đã khớp mục lục | Kế thừa, giữ chữ xanh hiện có | §4.7 và mục lục; styles.xml không đổi |
| G22 | HT3 / các đoạn trạng thái web | Các đoạn trạng thái web đã được đồng bộ | Kế thừa; tương lai trong Hướng phát triển vẫn đúng ngữ cảnh | Tóm tắt, MT5, §1.6.3, §1.7.1, §3.8, §4.7 |
| G23 | HT4 / Bảng 4.11 và danh mục | Tên Bảng 4.11 đã phản ánh chỉ số macro ba seed | Kế thừa, khớp danh mục bảng sau cập nhật | Bảng 4.11 và danh mục bảng |
| G24 | HT5 / tham khảo và Phụ lục A | Đã phục hồi HT5 ở P0; cần rà IEEE và URL [85] | Một phần: đã chuẩn hóa 93 mục, sửa [85], kiểm tra trích dẫn; [50] chưa đọc lại được và chưa kiểm chứng độc lập mọi nguồn | Danh mục tham khảo; reference_source_checks.json, reference_batch1_checks.json, g24_citation_inventory.json |
| G25 | HT6 / đoạn trống, §3.5.1, viết tắt | Phiên bản và tám viết tắt có nguồn; khoảng trắng đã chỉnh một phần | Kế thừa nội dung; kiểm tra hình thức toàn bộ khi P2, không xác nhận lại môi trường Kaggle | §3.5.1, Danh mục viết tắt; đầu ra lịch sử VER4.ipynb |
| G26 | Tiêu đề ngân sách trang | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G27 | Chú thích Bảng GV.1 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G28 | GV.1 / tiêu đề cột Phần | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G29 | GV.1 / cột Hiện tại | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G30 | GV.1 / cột Đề xuất | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G31 | GV.1 / cột nội dung thêm/bớt | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G32 | GV.1 / hàng Chương 1, cột Phần | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G33 | GV.1 / Chương 1, mốc 15 trang | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G34 | GV.1 / Chương 1, đề nghị 15–16 | P0 khôi phục ô 15–16; P0.1 có phân trang 48 | Đã kiểm tra bản 49: Chương 1 trang 5–20, 16 trang, trong đề xuất | PDF Word bản 49; verification_49.json |
| G35 | GV.1 / nội dung Chương 1 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G36 | GV.1 / hàng Chương 2 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G37 | GV.1 / Chương 2, mốc 17 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G38 | GV.1 / Chương 2, đề nghị 16–17 | P0 khôi phục ô 16–17; P0.1 có phân trang 48 | Đã kiểm tra bản 49: Chương 2 trang 21–36, 16 trang, trong đề xuất | PDF Word bản 49; verification_49.json |
| G39 | GV.1 / rút §2.7.2 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G40 | GV.1 / hàng Chương 3 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G41 | GV.1 / Chương 3, mốc 19 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G42 | GV.1 / Chương 3, đề nghị 23–25 | P0 khôi phục ô 23–25; P0.1 có phân trang 48 | Đã kiểm tra bản 49: Chương 3 trang 37–60, 24 trang, trong đề xuất | PDF Word bản 49; verification_49.json |
| G43 | GV.1 / công thức và thuật toán Chương 3 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G44 | GV.1 / hàng Chương 4 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G45 | GV.1 / Chương 4, mốc 32 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G46 | GV.1 / Chương 4, đề nghị 33–35 | P0 khôi phục ô 33–35; P0.1 có phân trang 48 | Đã kiểm tra bản 49: Chương 4 trang 61–94, 34 trang, trong đề xuất | PDF Word bản 49; verification_49.json |
| G47 | GV.1 / kết quả cần thêm Chương 4 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G48 | GV.1 / Chương 5 (mới) | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G49 | GV.1 / mốc Chương 5 = 0 | Đã giữ/khôi phục từ P0; không phải yêu cầu chuyên môn độc lập | Giữ nguyên; không cộng như một thí nghiệm hoặc nhiệm vụ nghiên cứu mới | Bản 48/49, Bảng GV.1 hoặc tiêu đề tương ứng; nhật ký P0 |
| G50 | GV.1 / Chương 5, đề nghị 14–16 | Ô 14–16 còn nguyên; cần xác nhận bản mới sau F9 | Đã kiểm tra bản 49: Chương 5 trang 95–108, 14 trang, trong đề xuất; chưa xử lý G51 | PDF Word bản 49; verification_49.json |

Các tên hiện vật ngắn trong bảng nằm ở `outputs/p1_review/` nếu bắt đầu bằng `g14_`, `g16_`, `g24_`, `reference_`, `document_changes` hoặc `verification_49`; kết quả cũ nằm ở `outputs/g01_g10/`. `evidence_review.json` nằm ở `outputs/g07_g10_review/`. Dẫn chiếu này chỉ định vị bằng chứng, không phải lệnh chạy lại.

## 2. Nội dung hoàn thành và bằng chứng

### 2.1. Tiếp nhận P0 và P0.1

Bản 48 đọc được và khớp SHA-256 của hồ sơ đã bàn giao: `342ce8ab45175de7a19e6ff0f11878893159ed36037b5a997d59874d7ac4548a`. Hiện vật xác nhận 22 trường rỗng đã xử lý, còn 51 REF và 214 PAGEREF hợp lệ, không khóa tạm hoặc thiếu đích, bản kiểm tra 168 trang. [p01_acceptance.json](outputs/p1_review/p01_acceptance.json) ghi việc công nhận kết quả cũ; không sửa bản 48.

### 2.2. G14 và bộ Test bổ sung

Đối chiếu `data/manifest.csv` với `flower_experiment/manifest_seed42.csv` và `flower_experiment/split_seed42.npz` trong `Oxford102_TN2_3SEEDS_FINAL_20261105_171638.zip`: 8.189 ảnh, Train 6.551, Validation 819, Test gốc 819; mã ảnh và lớp khớp. Đếm riêng đủ 102 `class_id` 0–101, khớp toàn bộ danh sách trong §3.2.2. Không phát hiện dòng đếm sai cần thay số.

Hồ sơ dHash đã lưu có sáu cặp được đánh dấu xác nhận trực quan; đã tính lại khoảng cách Hamming từ mã băm lưu và đối chiếu split/lớp của từng ảnh. Ba ảnh Test 1676, 4737, 5191 chỉ bị bỏ qua trong phép đánh giá bổ sung, còn 816 ảnh và đủ 102 lớp. Không xóa ảnh hoặc sửa tập Test gốc. Đây là xác minh hồ sơ rà đã lưu, không phải tuyên bố toàn bộ dữ liệu hoàn toàn sạch mọi dạng trùng.

Tính lại Accuracy từ dự đoán lưu của M0–M3 qua ba seed, khớp kết quả cũ ở cả 12 lượt. Mean ± SD trên 816 ảnh lần lượt xấp xỉ M0 69,69 ± 1,63%; M1 95,14 ± 4,49%; M2 95,96 ± 0,49%; M3 93,63 ± 0,68%. Các số này chỉ ghi trong hồ sơ đối chiếu; Bảng 4.4 giữ nguyên vì đã khớp.

Bằng chứng: [g14_verification.json](outputs/p1_review/g14_verification.json), [g14_class_counts.csv](outputs/p1_review/g14_class_counts.csv), [g14_accuracy_recheck.csv](outputs/p1_review/g14_accuracy_recheck.csv), [g14_accuracy_mean_sd.csv](outputs/p1_review/g14_accuracy_mean_sd.csv).

### 2.3. G16 và Bảng 4.10

FT0 lấy trực tiếp các đầu ra số trước tinh chỉnh trong `VER4.ipynb`, ô 82/91/100 tính từ 0, tương ứng seed 42/52/62. FT1–FT3 lấy chín dòng `TN3/TN3_final_9results.csv` trong `Oxford102_TN3_FINAL_20261105_201311.zip`. Tính trung bình và SD mẫu (`ddof=1`) qua ba seed, đổi sang phần trăm rồi đối chiếu cách làm tròn: **16/16 ô khớp**. Đặc biệt FT0 MCA 95,27 ± 0,13%, Top-5 99,19 ± 0,19% có nguồn log; không đọc số từ biểu đồ.

Bằng chứng: [g16_sources.json](outputs/p1_review/g16_sources.json), [g16_all_12_seed_values.csv](outputs/p1_review/g16_all_12_seed_values.csv), [g16_table_4_10_verification.json](outputs/p1_review/g16_table_4_10_verification.json). FT0 chỉ có độ chính xác số đã in trong notebook; không mô tả việc này như tái suy luận độc lập checkpoint.

### 2.4. G24 và nguồn tham khảo

Đã chuẩn hóa trình bày cả 93 mục theo cùng quy ước IEEE: tên tác giả, `vol.`, `no.`, `pp.`, mục trực tuyến và ngày truy cập khi có; giữ nguyên tiêu đề gốc. Kiểm tra hai chiều thân bài và Phụ lục A, mở rộng khoảng dẫn [2]–[5]: đủ [1]–[93], không số thiếu/không định nghĩa hoặc tài liệu không dùng, thứ tự xuất hiện lần đầu là 1–93. Không đánh số lại khi thứ tự đã đúng.

Nguồn [85] đã thay bằng [PDF của Tạp chí Khoa học Lâm nghiệp](https://vjfs.vafs.gov.vn/js/article/download/115/105), xác nhận bài của Nông Văn Duy và cộng sự, số 2, trang 3334–3342, năm 2014. **Đính chính nhận định cũ:** tên tệp trên mục lục VAFS thực sự có dấu `...`; riêng dấu này không đủ chứng minh URL bị rút gọn. Lý do dùng URL mới là đã tìm được bản bài báo từ tạp chí và đọc được nội dung.

Các hiệu chỉnh thông tin có nguồn trực tiếp: [83] thêm năm 2017 theo bìa bản tóm tắt khóa luận; [85] thêm trang và thay URL; [89] thêm trang 44–57; [90] ghi đủ bốn tác giả. [16] giữ năm 2026: trang bài ghi công bố 19/01/2026 dù nhãn số tạp chí là 2025, không tự đổi năm theo nhãn số. Các điều chỉnh cách viết tên tác giả khác chỉ chuẩn hóa từ thông tin đã có, không coi là xác minh tác giả mới.

Đã mở hoặc đọc nội dung lập chỉ mục từ chính nguồn của 20 mục ở phạm vi nêu trong [reference_source_checks.json](outputs/p1_review/reference_source_checks.json); [50] trong hồ sơ đó chưa xác minh. Bảy kiểm tra tiếp theo ghi ở [reference_batch1_checks.json](outputs/p1_review/reference_batch1_checks.json): [54], [55], [57], [58], [59], [61] đọc được ở mức tiêu đề/hồ sơ ghi rõ; [56] ban đầu bị HTTP403 nhưng đã đọc được hồ sơ cụ thể qua nội dung lập chỉ mục của chính BotanyVN. Không suy rộng một hồ sơ thực vật đọc được thành đã xác minh toàn bộ 102 tên hoa.

Giới hạn: [50] gặp HTTP502 và tìm URL chính xác trên miền gốc không có kết quả. [56] đã xác minh Calendula officinalis L. và các tên Hoa xu xi/Xu xi/tâm tư cúc/cúc kim tiền qua hồ sơ chính được lập chỉ mục, sau khi truy cập trực tiếp bị HTTP403. Giữ nguyên thông tin hiện có và góp ý HT5, không tạo DOI/URL thay thế phỏng đoán. Những mục ngoài danh sách nguồn kiểm tra chỉ được rà cấu trúc/trích dẫn trong P1, chưa được chứng nhận đã đọc lại toàn văn trực tuyến.

### 2.5. Những phần có bằng chứng được kế thừa

G07/G10/G20 được đánh giá theo các chỉnh sửa đã nhập ở P0 và kết quả tham chiếu của P0.1. Bản 49 giữ công thức (5.1) dạng xấp xỉ và phạm vi mốc đo; (5.2) phân biệt mô-đun `tf.function`, eager và HTTP Top-5. TC01/TC02 ghi rõ `warning=false`, là JPG và PNG chuyển từ cùng ảnh nguồn, không phải hai mẫu ID độc lập. Sai lệch tối đa 102 điểm mô-đun là 0,000002861 trên 30 ảnh; eager là 0,000002563; không nhầm với kiểm tra khác trên 819 ảnh. Bảng 5.3 giữ nguyên 15 số đã được đối chiếu với hồ sơ thời gian cũ. Không chạy lại đo và không nghiệm thu trên máy khác trong P1.

G11–G13/G15/G17–G18: giữ đóng góp Đ1–Đ4, ba thuật toán, ngưỡng chọn từ Validation, McNemar theo từng seed, ghi chú quy tắc dừng M1 seed 62, giới hạn Validation–Test và Grad-CAM định tính. Không lấy số liệu có sẵn làm bằng chứng đã chạy lại toàn bộ lịch sử thực nghiệm. Các kết luận trong báo cáo vẫn giữ điều kiện và giới hạn đã nêu.

## 3. Đoạn văn và số liệu thay đổi

| Vị trí | Trước | Sau và lý do |
| --- | --- | --- |
| §3.2.2, trước danh sách số ảnh từng lớp | Sau khi loại ba ảnh Test, số ảnh còn lại được thống kê theo class_id (chỉ số đầu ra 0–101, ánh xạ tại Phụ lục A). Mỗi dòng dưới đây liệt kê các lớp có cùng số ảnh. | Trong phép đánh giá bổ sung, nhóm bỏ qua ba mã ảnh Test 1676, 4737 và 5191 đã xác định qua rà dHash; bộ Test gốc gồm 819 ảnh vẫn được giữ nguyên. Đối chiếu manifest và bộ chia đã lưu xác nhận tập đánh giá bổ sung có 816 ảnh, còn đủ 102 class_id. Phân bố dưới đây được thống kê theo class_id (chỉ số đầu ra 0–101, ánh xạ tại Phụ lục A); mỗi dòng liệt kê các lớp có cùng số ảnh. Đã kiểm chứng bằng manifest, split và dự đoán lưu. |
| Danh mục [1]–[93] | Trình bày tên tác giả, tập/số/trang và URL chưa đồng nhất | Chuẩn hóa IEEE; thông tin bổ sung ở [83]/[85]/[89]/[90] có nguồn trực tiếp như §2.4. Toàn bộ trước/sau 93 mục lưu trong document_changes.json. |
| Mục lục Phụ lục A và danh mục Bảng A.1 | Số trang 125 của bản 48 | PAGEREF sau phân trang bản 49 cho kết quả 126; không gõ số cố định. |

**Không thay số liệu thực nghiệm, bảng hoặc hình.** G14 chỉ làm rõ cách mô tả phép đánh giá; G16 xác minh và giữ số. Trong kiểm tra nội bộ đã bắt và sửa hai thay thế chữ không phù hợp trong tiêu đề [62]/[82] do chuẩn hóa quy ước; bản bàn giao đã kiểm tra lại đủ 93 tiêu đề so bản 48, không còn sai lệch nội dung tiêu đề. Đây là sửa lỗi của bản dựng P1, không phải thay tên nguồn nghiên cứu.

## 4. Script và hiện vật kiểm chứng

Các lệnh đã chạy bằng Python đi kèm Codex (`-X utf8 -B`), không cài phụ thuộc. Bảng dưới ghi tên script dưới `outputs/p1_review/`; chỉ đọc hiện vật cũ và ghi vào thư mục P1 hoặc hai tệp bàn giao. Không nên chạy lại builder lên đầu ra đã có; các script có điều kiện kiểm tra để tránh làm lại/ghi đè ngoài dự kiến.

| Script | Công việc đã chạy | Kết quả |
| --- | --- | --- |
| verify_evidence.py | Băm đầu vào; tiếp nhận P0.1; đối chiếu manifest/split/dHash/dự đoán, trích log và kiểm kê trích dẫn | input_hashes.json; p01_acceptance.json; các CSV/JSON G14/G16/G24 |
| verify_tables_and_figures.py | Tổng hợp Bảng 4.10 và trích bảy hình để kiểm tra | 16/16 ô khớp; figure_review.json |
| build_49.py; restore_reference_links.py | Tạo 49 từ 48, sửa nội dung G14/tham khảo, xử lý riêng đỏ G13/G14, giữ liên kết | document_changes.json; 106 URL tham khảo vẫn là hyperlink hoạt động trong OOXML |
| restore_g24.py | Kiểm tra G24 đã có nguyên văn; dừng nếu đã có | Lần kiểm tra đầu dừng ở assert vì G24 đã tồn tại, không sửa tệp; sau điều chỉnh kiểm tra thì xác nhận giữ nguyên, không khôi phục trùng |
| merge_field_caches.py | Nhập riêng hai kết quả PAGEREF từ bản sao đã F9 trong Word | field_cache_updates.json; 51 REF giữ giá trị, không nhập công thức bị Word chuẩn hóa |
| fix_reference_titles.py; verify_reference_titles.py | Sửa hai tiêu đề bị thay chữ trong bản dựng và đối chiếu lại 93 tiêu đề | Không còn tiêu đề lệch nội dung bản 48 |
| verify_preservation.py | Tính lại SHA-256 đối chiếu mốc đầu P1 | 8961 tệp không đổi; input_preservation.json |
| verify_49.py | So OOXML, trường/đích, màu, danh mục và trang PDF Word thực tế | verification_49.json; pdf_text.json |
| render_review.py | Dựng PNG từ PDF xuất bằng Word bằng Poppler có sẵn | rendered/page-*.png và các trang tổng quan phục vụ QA nội bộ |

Không chạy lại M0–M3, không tính lại gradient Grad-CAM, không nạp TensorFlow, không tạo logits hoặc độ trễ mới. Việc xem và giữ bảy hình không được mô tả như đã tái tính Grad-CAM.

## 5. Góp ý chữ đỏ

- **Xóa riêng G14/CM5:** hoàn thành yêu cầu dHash, đánh giá bổ sung và bổ sung bằng chứng kiểm đếm còn thiếu. Nguyên văn đoạn đã xóa được giữ trong document_changes.json.
- **Khôi phục nguyên văn G13/CM4** từ tệp GVHD gốc trong Downloads, sau CM1 trong khối chuyên môn. Phần bắt buộc có bằng chứng; câu “nếu kịp, chạy lại M1 seed 62…” phải còn dấu vết để xem xét sau. Khôi phục cả đoạn hỗn hợp nguyên gốc giúp không tự viết lại lời giảng viên; không có nghĩa các nhánh bắt buộc bị mở lại.
- **G24/HT5 đã có ở bản 48 và được giữ**, không phục hồi thêm một bản trùng. G07/G10/G20 vẫn là nhận xét tổng quát đang giữ theo dõi, không dùng sự hiện diện chữ đỏ để nói web hoặc tham chiếu chưa được sửa.
- Các hàng Chương 1–4 trong Bảng GV.1 đã khôi phục ở P0 được giữ nguyên. Không sửa số trang lịch sử trong lời GVHD thành số trang hiện tại.

Các mã G01–G50 vẫn có đỏ đúng ngữ cảnh: G03, G04, G05, G06, G07, G08, G09, G10, G13, G19, G20, G24, G26, G27, G28, G29, G30, G31, G32, G33, G34, G35, G36, G37, G38, G39, G40, G41, G42, G43, G44, G45, G46, G47. G48–G50 giữ trạng thái màu từ bản nền; riêng số 0 đen ở hàng Chương 5 là G49, không nhận nhầm số 0 đỏ ở hàng Kết luận/G53.

Đếm đoạn đỏ toàn tài liệu: 89 → 89 vì bỏ một và khôi phục một. Kết luận bảo toàn dựa trên đối chiếu nguyên văn từng đoạn và XML bảng, không chỉ dựa vào tổng số. Không xử lý các góp ý G51–G113.

## 6. Góp ý chữ xanh

Giữ nguyên **23 đoạn có màu 0070C0**, so nguyên văn từng đoạn trước/sau khớp; không chuyển đoạn xanh nào sang đen trong P1. Các công thức/thuật toán đã được kiểm chứng vẫn giữ màu đang có. Màu được quản lý độc lập với trạng thái đáp ứng chuyên môn; G04 chưa được đóng.

## 7. Công việc tùy chọn tạm hoãn

Tất cả dòng sau có trạng thái: **Tạm hoãn – Xem xét sau khi hoàn thành toàn bộ góp ý bắt buộc, nếu còn thời gian.** Không tính các dòng này là lỗi bắt buộc còn thiếu.

| Mã/vị trí | Nội dung giữ lại | Công việc chỉ xem xét về sau |
| --- | --- | --- |
| G13/CM4, Bảng 4.4 | Nếu kịp chạy lại M1 seed 62 cùng quy tắc dừng | Chỉ chạy thí nghiệm riêng nếu sau nghiệm thu bắt buộc còn thời gian; không thay thế kết quả lịch sử |
| G08, Hướng phát triển | Grad-CAM định lượng trên toàn tập | Chuẩn bị/đối chiếu mặt nạ và thiết kế phép đo; hiện tại 18 ví dụ chỉ định tính |
| G08, Hướng phát triển | K-fold hoặc nhiều bộ chia | Thiết kế thực nghiệm riêng; không tự đổi split hiện có |
| G08, Hướng phát triển | Hiệu chỉnh nhiệt độ | Cần tập/qui trình hiệu chuẩn phù hợp và kết quả riêng |
| G08, Hướng phát triển | Triển khai di động | Ngoài chức năng web demo đang bàn giao |

G17 đã chọn phương án rút lý thuyết và đưa phép đo mặt nạ sang Hướng phát triển theo lựa chọn GVHD cho phép. Không phát sinh yêu cầu bắt buộc phải tính mặt nạ 18 ảnh trong P1. Không mở mã G51 trở đi để phân loại thêm tùy chọn.

## 8. Yêu cầu bắt buộc còn thiếu bằng chứng

| Mục | Điều còn thiếu | Cách xử lý đã áp dụng | Việc còn cần |
| --- | --- | --- | --- |
| G24, nguồn [50] | Không đọc lại được hồ sơ MBG tại URL hiện có | Giữ thông tin hiện hữu, ghi HTTP502/tìm kiếm không có kết quả, không gán nguồn khác | Truy cập nguồn chính khi khả dụng hoặc cung cấp bản lưu đúng hồ sơ; xác minh taxon trước khi thay URL |
| G24, các nguồn ngoài phạm vi ghi trong hai JSON kiểm tra | Chưa mở lại độc lập mọi nội dung nguồn của danh mục và mọi taxon | Chỉ xác nhận định dạng, URL được ghi cụ thể và trích dẫn hai chiều; không khẳng định đã xác minh toàn bộ | Nếu nghiệm thu yêu cầu toàn bộ nguồn, kiểm tra từng hồ sơ theo Phụ lục A và lưu bằng chứng |

Giới hạn nghiên cứu được giữ: revision Hugging Face lịch sử chưa có bằng chứng trực tiếp; một số tên hoa vẫn chưa chốt; chưa nghiệm thu chạy web trên máy thứ hai. Các giới hạn này không được biến thành kết quả đã hoàn thành hoặc tự thêm nhãn mới. Không dùng P1 để tuyên bố các góp ý G51–G113 đã đóng.

## 9. Công việc chuyển sang P2

- Rà bố cục toàn bộ bản nộp, khoảng trắng, hàng bảng nhiều trang, tiêu đề/danh mục và ngắt dòng URL; không đổi hàng loạt định dạng trong P1.
- Nghiệm thu định dạng IEEE với mẫu khoa ở bản nộp, gồm thụt lề và cách trình bày tên sách; các tên/tác giả/số liệu không được đổi chỉ vì định dạng.
- Sau mọi thay đổi cuối, cập nhật lại TOC/REF/PAGEREF/SEQ trong Word và kiểm tra phân trang mới.
- G04 chỉ làm sạch màu/khối góp ý cuối sau khi toàn bộ G01–G113 được hoàn thiện và nghiệm thu. Không xem các lần F9 hiện tại là đã hoàn tất G04.

P2 chưa thực hiện. Công việc tùy chọn trong §7 chỉ xem xét sau các yêu cầu bắt buộc; không tự gộp vào P2 để chạy trước.

## 10. Bảo toàn dữ liệu và kiểm tra Word

### 10.1. Hiện vật gốc

Đã so SHA-256 trước/sau **8.961 tệp** trong phạm vi kiểm kê: các tệp gốc ở thư mục dự án, `data/`, `artifacts/`, `web/`, `tests/`, `tools/` (bỏ qua `__pycache__`) và `outputs/g01_g10/`. Kết quả: **0 tệp thiếu, 0 tệp đổi nội dung**. Chi tiết phạm vi là từng đường dẫn trong [input_hashes.json](outputs/p1_review/input_hashes.json), kết quả ở [input_preservation.json](outputs/p1_review/input_preservation.json). Không diễn giải phạm vi này thành đã băm mọi thư mục không được liệt kê.

Bản 45–48 không đổi. Tệp GVHD gốc dùng đọc góp ý nằm ngoài dự án; thao tác chỉ đọc. Không sửa checkpoint, split, ảnh, nhãn, manifest, notebook/log hoặc kết quả cũ. Các script mới và bản sao kiểm tra nằm riêng dưới `outputs/p1_review/`.

### 10.2. Cấu trúc tài liệu và tham chiếu

So bản 49 với 48: **47 phần tử bảng, 34 công thức OMML, 40 blip hình khớp nguyên XML**; mọi gói hình/media, styles, header/footer và các phần ZIP khác không đổi. Chỉ `word/document.xml` và quan hệ hyperlink trong `word/_rels/document.xml.rels` thay đổi theo nhiệm vụ. 668 phần tử hyperlink vẫn đủ, bao gồm 106 URL của danh mục tham khảo; bookmark của từng tài liệu được giữ ôm toàn bộ mục để dẫn chiếu hoạt động.

Đã mở bản sao trong Microsoft Word, Ctrl+A/F9, cập nhật toàn bộ ba danh mục và lưu bản sao. Word tạo lại tên _Toc và có thể chuẩn hóa ký hiệu toán; vì vậy chỉ lấy **kết quả số PAGEREF** về tài liệu chuẩn bị, kiểm tra đúng tiêu đề/chú thích đích theo từng trường, giữ nguyên tên bookmark, mã trường và OMML của bản nền. Không nhập toàn bộ XML do Word viết lại và không chuyển trường sang chữ tĩnh. Mở lại bản sao giống hệt bản cuối để xuất PDF kiểm tra.

Kết quả kiểm tra: **51 REF giữ nguyên mã và giá trị**, **214 PAGEREF khớp số trang thực tế sau phân trang**, không đích bookmark thiếu, không khóa tạm, không kết quả trường rỗng, không hyperlink nội bộ trỏ đích thiếu. Quét nội dung PDF đủ 169 trang không thấy thông báo lỗi bookmark/tham chiếu. Ba PAGEREF đầu mục lục vẫn là **xv/xviii/xx**; hai PAGEREF Phụ lục A/Bảng A.1 là **126**.

### 10.3. Phân trang và kiểm tra hình

Bản Word xuất kiểm tra có **169 trang vật lý**, tăng một so bản 48 vì danh mục tài liệu tham khảo đã chuẩn hóa dài thêm; Phụ lục A bắt đầu ở trang in 126. Mốc đầu các chương không đổi:

| Phần | Trang in | Số trang | Đề xuất GVHD |
| --- | --- | --- | --- |
| Chương 1 | 5–20 | 16 | 15–16 |
| Chương 2 | 21–36 | 16 | 16–17 |
| Chương 3 | 37–60 | 24 | 23–25 |
| Chương 4 | 61–94 | 34 | 33–35 |
| Chương 5 | 95–108 | 14 | 14–16 |

Các mốc được đọc từ bản Word xuất PDF hiện tại và đối chiếu trường, không chỉ đọc cache của bản cũ. Không thay các con số trong Bảng GV.1 vì đó là lời nhận xét/ngân sách gốc.

Đã trích và xem đầy đủ bảy hình tương ứng Hình 4.11–4.13 từ tài liệu: mã ảnh, nhãn, heatmap và ảnh chồng đọc được, giữ nguyên ảnh; không chạy lại gradient hoặc thay hình bằng bản dựng khác. Bằng chứng so kích thước với bản 41 ghi ở figure_review.json chỉ mô tả ảnh đã thay kích thước, không chứng minh tái tính gradient.

Đã dựng đủ 169 PNG của bản xuất cuối, xem chín trang tổng quan và mở riêng các trang vật lý 11, 27–28, 63–65, 104–108, 144, 147–150. Không thấy cắt chữ/chồng nội dung tại vùng thay đổi P1 đã xem. Các khoảng trắng không đều và giãn chữ ở URL căn đều còn được giữ để rà P2. Chi tiết ở [visual_review.json](outputs/p1_review/visual_review.json). Việc xem tổng quan không thay thế đọc từng trang không đổi ở độ phóng đại 100%; đây không phải nghiệm thu toàn bộ hình thức P2 hoặc mọi nội dung G51–G113.

## 11. Bàn giao và điều kiện tiếp tục

- Word: [49_BaoCaoKLTN_KhacPhuc_P1.docx](49_BaoCaoKLTN_KhacPhuc_P1.docx).
- Hồ sơ: [KET_QUA_KHAC_PHUC_P1.md](KET_QUA_KHAC_PHUC_P1.md) (tệp này).
- Hiện vật kiểm chứng mới: [outputs/p1_review/](outputs/p1_review/).

SHA-256 bản Word bàn giao: `bcd39371a220021cd2eccb18a5189592a6b62b2bdf05b7d49e80c7237b976a10`.

Dừng ở P1 để nhóm nghiệm thu. Chưa chuyển P2 hoặc G51–G113. Những phần còn mở phải được kiểm tra theo §7–§9; không tự đánh dấu đã hoàn thiện tất cả góp ý. Các phiên bản và nhật ký cũ được giữ nguyên để truy vết.
