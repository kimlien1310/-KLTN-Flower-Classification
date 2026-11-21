# Kết quả rà soát hình thức P2 cho G01–G50

Ngày 21/11/2026. Trạng thái **chờ nhóm nghiệm thu**. Bản nền [Word 50](50_BaoCaoKLTN_HoanThien_G24.docx), bản kế thừa [Word 51](51_BaoCaoKLTN_RaSoat_P2.docx). G24 còn mở một phần và G04 vẫn mở.

## 1. Phạm vi và hiện vật cuối

Tiếp nhận kết quả P1 và G24 đã có bằng chứng. Bản 51 được tạo trực tiếp từ bản 50 và giữ các sửa bố cục vòng cuối. Lượt tiếp tục đã xác minh PDF và 168 PNG thực tế được tạo sau HANDOFF, dùng lại các hiện vật này để hoàn tất kiểm tra.

PDF cuối là `outputs/g24_p2_review/51_review_final.pdf`, SHA-256 `6f20e2c27d42a098f947da2cce7b3d8963c41f11ea4f9b7488d7a94f05c297fd`. Bản sao `51_Final_Check.docx` dùng xuất PDF qua Microsoft Word khớp SHA-256 của Word 51 bàn giao. PDF 169 trang và ảnh trong `render51/` thuộc vòng trước. Bằng chứng cuối dùng `51_verification.json`, `51_pdf_text.json` và `render51final/`.

## 2. Các sửa đổi trước và sau

| Vị trí | Trước | Sau và bằng chứng |
| --- | --- | --- |
| 93 mục tham khảo | Căn đều làm giãn chữ ở URL | Căn trái, giữ các dòng mỗi mục cùng trang, thụt treo 567 twip, giữ font và giãn dòng nền. Trang vật lý 136–148 của PDF cuối. |
| 7 media image19–25 | Ảnh đã giảm độ phân giải | Khôi phục đúng byte ảnh sẵn có từ Word 41, rộng 14,8 cm và giữ tỷ lệ gốc. Hình 4.11–4.13 nằm trang vật lý 103–107. |
| Bảng 4.7 | Cột Seed/đối chứng 794 twip | Tăng lên 1134 twip, cột p giảm 340 twip, tổng chiều rộng giữ nguyên. Trang vật lý 93, trang in 69. |
| Bảng 4.12 | STT 600, Recall 820, tên 4230 twip | STT 740, Recall 1050, tên 3860 twip. Trang vật lý 99, trang in 75. |
| Trước khối góp ý | Ngắt trang thủ công trong đoạn rỗng sau Section Break tạo trang trắng vật lý 25 | Bỏ riêng ngắt trang thủ công, giữ đoạn rỗng và Section Break. Khối góp ý bắt đầu tại trang vật lý 25, trang in 1. |
| Tham khảo [77] | Cả mục bị nghiêng do kế thừa run đầu | Chỉ tên tạp chí nghiêng. Trang vật lý 146, trang in 122. |

Chi tiết tại [vòng 1](outputs/g24_p2_review/changes_51.json) và [vòng 2](outputs/g24_p2_review/changes_51_round2.json). Các lựa chọn bố cục dựa trên định dạng nền và lỗi quan sát được. Chưa có mẫu khoa mới để áp dụng thay đổi hàng loạt.

## 3. Nhật ký xem từng trang PDF cuối

Đã mở riêng từng PNG nguyên trang ở độ phân giải dựng 100 dpi, từ `page-001.png` đến `page-168.png` trong `render51final/`. Các nhóm trang đã xem riêng gồm 1–12, 13–36, 37–60, 61–84, 85–108, 109–132, 133–156 và 157–168. Mỗi trang được hiển thị thành ảnh riêng. Ảnh tổng quan chỉ hỗ trợ định vị.

| Trang vật lý đã xem | Kết quả quan sát |
| --- | --- |
| 1–10 | Bìa, lời đầu và trang ký hiển thị đủ. Trang 2 trắng theo bản nền, tiếp tục để nhóm xác nhận mẫu bìa. |
| 11–24 | Mục lục, danh mục hình/bảng và viết tắt hiển thị đủ số, các bảng tiếp trang có tiêu đề. |
| 25–27 | Khối nhận xét và bảng kế hoạch còn đủ nội dung/màu, trang trắng thừa trước khối đã được bỏ. |
| 28–59 | Chương 1–2, bảng, sơ đồ và công thức hiển thị đủ, còn một số khoảng trắng theo bố cục nền. |
| 60–83 | Chương 3, công thức và Thuật toán 3.1/3.2 không thấy cắt ký hiệu hoặc chồng nội dung. |
| 84–102 | Bảng và biểu đồ kết quả hiển thị đủ. Bảng 4.7 và 4.12 đã hết ngắt giữa từ ở các tiêu đề được sửa. |
| 103–107 | Hình 4.11–4.13 đủ ảnh, nhãn và chú thích. Nhãn nhỏ khi xem/in nguyên trang, cần nhóm xác nhận khả năng đọc bản in. |
| 108–134 | Phần OOD, Chương 5, Thuật toán 5.1 và Kết luận hiển thị đủ. |
| 135–148 | Giữ góp ý màu ở đầu tài liệu tham khảo. Các mục căn trái và URL xuống dòng, mục [77] đã sửa nghiêng. |
| 149–168 | Phụ lục A đủ 102 dòng, tiêu đề lặp ở các trang tiếp. Tên tiếng Anh dài như osteospermum còn ngắt giữa từ ở trang 161, chữ vẫn đủ. Trang 168 chỉ chứa dòng cuối và khoảng trắng lớn. |

Không phát hiện mất chữ, mất ảnh hoặc chồng lấn rõ trong các trang đã xem. Nhật ký máy đọc gắn từng trang với mã băm ảnh tại [visual_review_final.json](outputs/g24_p2_review/visual_review_final.json). Trạng thái kiểm tra của Codex chờ nhóm nghiệm thu.

## 4. Bảng, hình, công thức và thuật toán

Giữ 47 bảng, đủ 102 dòng dữ liệu Phụ lục A cùng hàng tiêu đề. Giữ nguyên văn số liệu và nội dung các bảng so với bản 50. Bảng dài trong thân bài và Phụ lục có tiêu đề lặp ở các trang đã xem.

Giữ 34 OMML nguyên XML và mã trường số công thức. Thuật toán 3.1 tại trang vật lý 73, 3.2 tại 81 và 5.1 tại 123 hiển thị đầy đủ. Đối chiếu văn bản toàn bộ 3194 đoạn khớp bản 50 sau khi trung hòa kết quả số PAGEREF.

Có 42 phần tử `w:drawing` trong XML thực tế, bao gồm các hình/sơ đồ. Con số 40 drawing trong HANDOFF cần đọc theo kiểm kê thực tế này. Bảy media thay đổi khớp ảnh gốc Word 41. Hình được phục hồi từ hiện vật sẵn có, không phát sinh tính gradient hoặc kết quả nghiên cứu mới.

## 5. Mục lục, trường Word và phân trang

Word đã Ctrl+A/F9 và cập nhật toàn bộ ba danh mục trên bản sao vòng cuối. `merge_word_caches.py` ghép 211 kết quả số PAGEREF đã kiểm đích. Giữ mã trường động, bookmark và OMML gốc. [Hồ sơ cập nhật trường](outputs/g24_p2_review/51_field_updates.json).

Con số 211 phản ánh lần ghép từ bản chuẩn bị vòng cuối. Khi so trực tiếp hai tệp bàn giao 50 và 51, có 202 kết quả PAGEREF khác nhau, theo kiểm tra cuối. Hai phép đếm dùng hai bản nền đối chiếu khác nhau.

Kiểm chứng cuối đạt 51 REF, 214 PAGEREF, 0 đích thiếu, 0 trường khóa, 0 kết quả rỗng. Tất cả 214 PAGEREF khớp số trang đích trong PDF cuối 168 trang. Không phát hiện thông báo lỗi tham chiếu. Các bookmark đầu/cuối và hyperlink nội bộ có đích hợp lệ. [Kết quả cuối](outputs/g24_p2_review/51_verification.json).

| Phần | Trang in cuối | Trang vật lý bắt đầu |
| --- | --- | --- |
| Danh mục hình / bảng / viết tắt | xv / xviii / xx | 18 / 21 / 23 |
| Chương 1 | 4–19, 16 trang | 28 |
| Chương 2 | 20–35, 16 trang | 44 |
| Chương 3 | 36–59, 24 trang | 60 |
| Chương 4 | 60–93, 34 trang | 84 |
| Chương 5 | 94–107, 14 trang | 118 |
| Kết luận | 108–110 | 132 |
| Tài liệu tham khảo | 111–124 | 135 |
| Phụ lục A | 125–144 | 149 |

Bản 50 có 169 trang vật lý. Bản 51 cuối giảm một trang trắng, số trang in thân bài dịch một trang, Phụ lục A từ 126 thành 125. Các ngân sách Chương 1–5 thuộc G34/G38/G42/G46/G50 vẫn trong khoảng đề xuất đã ghi. Các mốc của bản 50 trong báo cáo G24 tiếp tục có ý nghĩa cho riêng bản 50.

## 6. Trạng thái yêu cầu và nguồn còn mở

G01–G50 kế thừa trạng thái chuyên môn P1. G14 và G16 đã có kiểm chứng, P2 tiếp nhận bằng chứng đó. G20 và phần hình thức G25 đã được đối chiếu thêm qua các danh mục và trang cuối. G04 vẫn mở đến khi nhóm xử lý và nghiệm thu toàn bộ góp ý.

G24 còn mở theo [báo cáo chi tiết G24](KET_QUA_HOAN_THIEN_G24.md). [50] mới xác định hồ sơ MBG qua nguồn chính được lập chỉ mục, truy cập trực tiếp còn lỗi. [69] có nội dung bản lưu nhưng chưa xác nhận xuất xứ bản phát hành cơ quan. [70], [72], [76], [80], [81] giữ mức metadata. Các nguồn kế thừa P1 gồm [51], [52], [60], [82], [83], [85], [86], [88]–[93] giữ đúng giới hạn đã ghi. Các hồ sơ dùng chung [51]/[57]/[71]/[79] cần kiểm riêng từng taxon còn thiếu chứng cứ. 49 dòng chưa xác minh tên Việt tiếp tục được ghi rõ. P2 không nâng mức xác minh nguồn.

## 7. Màu góp ý và các việc tùy chọn

Giữ nguyên văn 89 đoạn có đỏ FF0000 và 23 đoạn có xanh 0070C0 so bản 50. Số đoạn xóa hoặc chuyển màu trong đợt này bằng 0. Khối nhận xét GVHD tiếp tục hiện trong bản làm việc.

M1 seed 62, Grad-CAM định lượng, k-fold/nhiều bộ chia, hiệu chỉnh nhiệt độ và triển khai di động tiếp tục tạm hoãn theo phạm vi nhóm giao.

## 8. Script và bằng chứng bảo toàn

Các script dựng và sửa đã chạy ở các vòng trước gồm `build_51.py`, `fix_p2_layout.py`, `merge_word_caches.py`. `verify_stage.py 51` đã chạy thành công trên PDF cuối và `render_stage.py 51` dựng đủ 168 PNG. Lượt hoàn tất dùng lại PDF/PNG này, kiểm thêm bằng `final_handoff_check.py` và lập nhật ký xem từng trang.

Kiểm kê 9308 tệp trước cập nhật tài liệu hướng dẫn đạt 0 đổi, 0 thiếu. Lần kiểm cuối đối chiếu lại cùng danh sách, cho phép đúng ba tài liệu nhóm vừa yêu cầu cập nhật gồm README, PROJECT_STRUCTURE và kế hoạch. Chi tiết checksum và mọi thay đổi thực tế nằm trong [final_handoff_verification.json](outputs/g24_p2_review/final_handoff_verification.json). Các phiên bản Word 45–50 và hồ sơ cũ thuộc kiểm kê được giữ nguyên. Phạm vi bảo toàn chỉ áp dụng cho đường dẫn trong danh sách.

Chỉ `word/document.xml` và bảy media image19–25 khác giữa gói Word 50/51. Các phần styles, header/footer, quan hệ hyperlink và phần khác của gói khớp byte. Section Break giữ nguyên XML. Văn bản, bookmark và hyperlink được đối chiếu đầy đủ. Kiểm tra đích liên kết cục bộ trong hai báo cáo và ba tài liệu hướng dẫn có kết quả trong JSON kiểm cuối.

## 9. Phần dành cho G51–G113

Nhóm tiếp tục đối chiếu từng góp ý gốc ở đợt được giao sau. Các mã G51–G113 giữ trạng thái từ bản nền. Các sửa bố cục dùng cho toàn tệp trong P2 không đóng yêu cầu chuyên môn của các mã này. G04 và các đề xuất tùy chọn được giữ để nhóm xử lý theo thứ tự đã giao.

## 10. Giới hạn và bàn giao

Chờ nhóm nghiệm thu hai Word và hai báo cáo. Nhãn nhỏ Hình 4.11–4.13, ngắt từ dài Phụ lục A, trang trắng vật lý 2 và các khoảng trắng nền được ghi nhận để nhóm xác nhận. Chưa nghiệm thu bản in hoặc máy thứ hai, chưa xác nhận revision dữ liệu huấn luyện lịch sử. Quy tắc viết báo cáo hiện kết thúc giữa câu ở mục bảng dài, nên đợt này áp dụng phần đọc được cùng định dạng nền và yêu cầu gốc.

Word 50 có SHA-256 `43393a7857a6ff0de20ce97264eb8b82215977712bb6275d80abcf15f50ee019`. Word 51 có SHA-256 `6a6721ad3a2061d09c6804a991ec7f1902bc8117b8380f475f61756fbf96eeed`.

Bộ bàn giao gồm Word 50, [báo cáo G24](KET_QUA_HOAN_THIEN_G24.md), Word 51 và báo cáo P2 này. Dừng tại G24/P2 để nhóm nghiệm thu.
