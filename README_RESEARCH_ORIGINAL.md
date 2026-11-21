# Ứng dụng nhận diện loài hoa qua ảnh bằng CNN

Dự án khóa luận của nhóm hai sinh viên Khoa học máy tính năm 2026 xây dựng demo nhận diện 102 lớp hoa Oxford 102 Flowers cho học sinh, sinh viên và người muốn tra cứu hoa. Demo dùng EfficientNet-B0 pretrained ImageNet (M2), đã qua Transfer Learning và Fine-tuning, để trả tên hoa theo bảng đã đối chiếu, điểm dự đoán, Top-5 và cảnh báo khi ảnh có dấu hiệu ngoài danh mục hoặc dự đoán thiếu tin cậy. Tên tiếng Việt hoặc khoa học chưa xác minh được ghi rõ là thiếu.

Phạm vi là một dự đoán cấp ảnh cho mỗi lần tải ảnh. Video, định vị bông hoa, nhận diện nhiều loài đồng thời, ứng dụng và suy luận trực tiếp trên điện thoại, phân loại chính thức ngoài 102 lớp, hệ thống tải lớn và Grad-CAM trên giao diện đều ngoài phạm vi demo.

## Trạng thái và cách làm việc với mã hiện có

Đợt G01–G10 đã bổ sung mã Flask tại `web/`, môi trường riêng `.venv`, checkpoint đã xác minh và ngưỡng từ ID Validation tại `artifacts/`. Dùng các lệnh PowerShell sau trong thư mục dự án.

```powershell
python -m venv .venv
python -m pip --python .venv/Scripts/python.exe install -r requirements.txt
.\.venv\Scripts\python.exe -X utf8 tools/prepare_demo.py --download
.\.venv\Scripts\python.exe -X utf8 tools/calibrate_demo.py
.\.venv\Scripts\python.exe -X utf8 -m web.app
```

Mở [demo cục bộ](http://127.0.0.1:5000). Khi hiện vật đã có sẵn, chỉ cần lệnh cuối. Chạy kiểm thử bằng `.venv\Scripts\python.exe -X utf8 tests/check_demo.py` trong PowerShell khác khi server đang chạy. Kết quả và số đo thô lưu ở `outputs/g01_g10/`. Môi trường đã dùng là Python 3.12.8, TensorFlow 2.21.0, Keras 3.13.2. Lần tải dữ liệu đầu khoảng 350 MB, có đối chiếu 8.189 nhãn với manifest. Revision lịch sử của lần huấn luyện chưa được xác minh.

Các lệnh chuẩn bị, xuất mô hình, chạy server và kiểm thử đã được thực hiện ở môi trường này. Bước tạo venv bằng `python -m venv` gặp lỗi ensurepip trên máy hiện tại; môi trường đã được tạo và cài bằng pip bên ngoài qua `--python`. Chưa nghiệm thu toàn bộ quy trình trên một máy sạch. Không chạy lại bước chuẩn bị khi chỉ cần mở demo đã có hiện vật. Để tái lập ngưỡng ba seed và phân tích bổ sung, dùng `tools/calibrate_remaining.py` và `tools/audit_existing_results.py`; các tác vụ này không huấn luyện mô hình.

Kết quả đợt 20/11: 10/10 ca chức năng đạt; Top-5 HTTP khớp thứ tự 30/30 ảnh; trung vị phản hồi localhost 64,26 ms trên máy đo hiện tại. Xem [hồ sơ xử lý G01–G10](docs/KET_QUA_G01_G10.md) để đọc điều kiện đo và trạng thái từng góp ý. Đây là demo Flask cục bộ, chưa nghiệm thu tải đồng thời hoặc triển khai Internet.

Nhóm đã hoàn thành thực nghiệm ban đầu. Mã nằm trong các notebook Kaggle. [Bản trước góp ý](40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_18-11-2026.docx) được giữ nguyên. [Bản làm việc G01–G10](41_BaoCaoKLTN_XuLy_G01_G10.docx) được tạo từ bản GVHD góp ý trong Downloads và có Chương 5 cùng Kết luận dựa trên kết quả thật. Bản này còn các góp ý ngoài G01–G10 và chưa được coi là bản nộp. Python, TensorFlow/Keras, NumPy, Pandas, Scikit-learn và Matplotlib phục vụ thực nghiệm. Flask, HTML, CSS và JavaScript là công nghệ đã chọn cho web.

## Tài liệu

- [Cấu trúc dự án và nguồn hiện vật](PROJECT_STRUCTURE.md)
- [Quy tắc phát triển](DEVELOPMENT_RULES.md)
- [Quy tắc viết báo cáo khóa luận](QUY_TAC_VIET_BAO_CAO.md)
- [Chỉ dẫn cho Codex](AGENTS.md)
- [Kế hoạch triển khai và nghiệm thu](docs/IMPLEMENTATION_PLAN.md)


## Cập nhật G24/P2 ngày 21/11/2026

Bản làm việc mới nhất là [Word 51](51_BaoCaoKLTN_RaSoat_P2.docx), kế thừa [Word 50](50_BaoCaoKLTN_HoanThien_G24.docx). PDF cuối có 168 trang, đã xem từng trang và kiểm đủ 51 REF/214 PAGEREF. Trạng thái **chờ nhóm nghiệm thu**. G24 còn mở một phần, G04 vẫn mở. Xem [kết quả G24](KET_QUA_HOAN_THIEN_G24.md) và [kết quả P2](KET_QUA_RA_SOAT_P2.md) để đọc bằng chứng và giới hạn. Hiện vật kiểm tra nằm trong outputs/g24_p2_review/, gồm 51_review_final.pdf và ảnh trong render51final/. G51–G113 tiếp tục theo đợt được nhóm giao sau. Các thí nghiệm tùy chọn vẫn tạm hoãn.
