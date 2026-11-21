# Nhận diện 102 loài hoa qua ảnh bằng CNN

Bản chia sẻ khóa luận dùng EfficientNet-B0, học chuyển giao và tinh chỉnh. Flask nhận ảnh, trả Top-1, Top-5 và cảnh báo độ tin cậy. Demo dùng M2 A1 FT3 seed 42. Tên hoa còn thiếu xác minh được giữ theo bảng nguồn.

## Cấu trúc

- `web/` chứa Flask, suy luận, templates và static.
- `artifacts/` chứa model demo, trọng số, nhãn, provenance và ngưỡng.
- `data/` chứa manifest, logits và dữ liệu cung cấp riêng.
- `tools/` chứa chuẩn bị dữ liệu, hiệu chỉnh và công cụ hồ sơ lịch sử.
- `tests/` chứa kiểm thử HTTP.
- `docs/` chứa kế hoạch, góp ý và hồ sơ G01–G10.
- `outputs/` chứa bằng chứng G01–G50, G24, P1, P2 và các lần rà soát.
- Notebook `VER*`, `code_moi_test.ipynb`, `test-code-ten-hoa-chuannn.ipynb`, bảng Excel và ZIP TN1–TN4 giữ ở gốc để bảo toàn đường dẫn phụ thuộc.
- Word ở gốc giữ các phiên bản lịch sử. Bản hiện hành theo hồ sơ nguồn là `51_BaoCaoKLTN_RaSoat_P2.docx`, chờ nhóm nghiệm thu. G24 còn mở một phần, G04 vẫn mở. G51–G113 tiếp tục theo phân công.

Xem [cấu trúc nghiên cứu](PROJECT_STRUCTURE.md), [README nguồn](README_RESEARCH_ORIGINAL.md), [kế hoạch](docs/IMPLEMENTATION_PLAN.md), [báo cáo xuất](GITHUB_EXPORT_REPORT.md) và [kiểm thử](MIGRATION_TEST_REPORT.md).

## Cài đặt sau Download ZIP

Giải nén, mở PowerShell tại thư mục chứa README. Môi trường nguồn dùng Python 3.12.8, TensorFlow 2.21.0, Keras 3.13.2. Thư viện demo được ghim trong requirements.txt.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -X utf8 -m web.app
```

Mở http://127.0.0.1:5000 và tải ảnh JPG, PNG hoặc WEBP dưới 10 MiB. Model `artifacts/m2_seed42.keras`, `labels.json` và `thresholds.json` có trong danh mục Git, đủ để dùng web với ảnh của người nhận sau cài thư viện. `FLOWER_ARTIFACTS` chọn bộ hiện vật tương thích, `FLOWER_PORT` đổi cổng.

Môi trường nguồn từng gặp ensurepip khi tạo venv, rồi dùng pip bên ngoài với `python -m pip --python .venv/Scripts/python.exe install -r requirements.txt` khi đã có Python trong venv. Quy trình cài trên máy sạch còn cần thành viên nghiệm thu.

## Dữ liệu và thực nghiệm

[Danh mục Git](UPLOAD_MANIFEST.csv) ghi source, destination, kích thước và SHA-256. [Danh mục cung cấp riêng](SEPARATE_DELIVERY_MANIFEST.csv) liệt kê ảnh Oxford/OOD cùng ZIP từ 100 MiB trở lên. Các tệp này có trong bản xuất cục bộ. Người nhận lấy từ nhóm, chép đúng destination và kiểm SHA-256 với Get-FileHash. Nhóm cần cung cấp gói tải riêng trước khi kiểm thử đầy đủ, URL tải riêng chưa được xác nhận. Git LFS là phương án có thể lựa chọn sau khi nhóm quyết định cách cấp hiện vật lớn cho người tải ZIP.

`tools/prepare_demo.py --download` đọc ZIP TN2/TN3/TN4, Excel và notebook ở gốc, rồi tải Oxford từ Hugging Face. Lệnh ghi lại artifacts/data nên chỉ dùng khi cần dựng lại và đã nhận đủ ZIP. `tools/calibrate_demo.py`, `tools/calibrate_remaining.py` tạo kết quả hiệu chỉnh, `tools/audit_existing_results.py` phân tích hồ sơ. Các notebook dùng Kaggle với đường dẫn /kaggle, cần gắn dataset và checkpoint phù hợp, kiểm import và chọn các ô TN1/TN2/TN3/TN4. Nhóm cần xác nhận notebook và nhóm ô chính thức trước khi tái lập. requirements.txt phục vụ demo, chưa bao phủ toàn bộ phụ thuộc notebook và xử lý Word. Huấn luyện và tạo kết quả mới thực hiện khi nhóm giao việc.

```powershell
# Khi đã nhận đủ ảnh dữ liệu và server chạy cổng 5000
.\.venv\Scripts\python.exe -X utf8 tests/check_demo.py
```

Test ghi vào outputs/g01_g10, cần sao lưu bằng chứng cũ và lưu kết quả mới riêng trước khi chạy. Đợt kiểm thử xuất bản dùng bản test đổi riêng thư mục đầu ra.

Các script Word là công cụ lịch sử. write_g01_g10_report.py cần bản góp ý GVHD bên ngoài và runtime tài liệu. draw_web_diagrams.py cần font Windows. check_browser.mjs cần Playwright và Chromium chuẩn bị riêng. Hai script update_g07_g10_docs.py và check_browser.mjs đã đổi đường dẫn máy riêng trong bản xuất.

Đối chiếu mã với docs/KET_QUA_G01_G10.md, KET_QUA_*.md, RA_SOAT_G01_G50_TRUOC_TIEP_TUC.md và outputs. Ảnh SAI_ANH_XA là bằng chứng lỗi lịch sử theo PROJECT_STRUCTURE, cần xem trạng thái trước khi dùng trong báo cáo.

## Cập nhật và xuất bản

Xem [quy trình cập nhật](UPDATE_GUIDE.md). Bản chia sẻ là ảnh chụp thủ công. Repository Private yêu cầu cấp quyền cho người tải. Commit và push chờ nhóm kiểm tra, đồng ý.
