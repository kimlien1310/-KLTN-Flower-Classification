# Báo cáo tạo bản chia sẻ

Nguồn đọc là D:/KHÓA LUẬN TỐT NGHIỆP. Đích D:/KLTN_GITHUB được tạo mới khi chưa tồn tại. Workspace ổ C chỉ cung cấp môi trường Python cho kiểm thử.

Đã chọn 10043 tệp nguồn, tổng dung lượng nguồn 4,189,718,755 byte. Phần nguồn dự kiến vào Git gồm 1249 tệp, 1,592,135,876 byte. Các số này mô tả nguồn. Tổng dung lượng tệp đã sao chép sau điều chỉnh đường dẫn là 4,189,718,905 byte. Phần cung cấp riêng gồm 8794 tệp, 2,597,582,879 byte. UPLOAD_MANIFEST.csv bao gồm tài liệu xuất bản và GITHUB_FINAL_AUDIT.md. Tổng hiện hành của Git, bản chia sẻ và vùng audit được tính từ tệp thực tế trong EXPORT_TOTALS.json. Vùng migration_validation/ được Git bỏ qua.

```text
KLTN_GITHUB/
├── web/                 Flask, templates, static
├── artifacts/           model, weights, labels, thresholds
├── data/                manifest, logits, ảnh cung cấp riêng
├── docs/                kế hoạch và góp ý
├── outputs/             thực nghiệm và rà soát lịch sử
├── ket_qua_doi_chieu_m2/ hình đối chiếu lịch sử
├── tests/               kiểm thử HTTP
├── tools/               chuẩn bị, hiệu chỉnh, công cụ hồ sơ
├── migration_validation/ kết quả test mới, Git bỏ qua
├── *.ipynb, *.zip, *.docx, tên_chuẩn.xlsx
├── README.md, README_RESEARCH_ORIGINAL.md
├── UPLOAD_MANIFEST.csv, EXCLUDE_MANIFEST.csv
├── SEPARATE_DELIVERY_MANIFEST.csv
├── MIGRATION_TEST_REPORT.md, UPDATE_GUIDE.md
└── .gitignore và hồ sơ kiểm tra JSON
```

Giữ cấu trúc nội bộ để bảo toàn phụ thuộc notebook, ZIP, tài liệu và script. README nguồn chuyển thành README_RESEARCH_ORIGINAL.md. README chia sẻ viết mới. Sửa tools/update_g07_g10_docs.py để ROOT theo vị trí script, tools/check_browser.mjs dùng Playwright và Chromium của môi trường người nhận. .gitignore thay bằng danh sách dành cho bản chia sẻ. Checkpoint demo vẫn trong danh mục Git.

Model demo, nhãn, ngưỡng, notebook, toàn bộ Word, hồ sơ G01–G50, G24, P1, P2 và ZIP thực nghiệm giữ theo manifest. ZIP lớn và ảnh Oxford/OOD ở bản xuất cục bộ, tách khỏi Git để cung cấp riêng. Parquet bị loại vì prepare_demo.py dùng làm cache tải nguồn và đã có ảnh tái dựng. Môi trường ảo, bytecode, log và tệp tạm loại theo vai trò và vị trí. Chưa rõ nhóm ô notebook chính thức, nguồn Word góp ý bên ngoài hoặc yêu cầu runtime lịch sử thì ghi cần xác minh trong README và báo cáo test.

Ảnh chụp ban đầu có 192 nhóm cùng SHA-256, xem DUPLICATE_REPORT.json. Đã bỏ TN1_Buoc1_M2_Reference_20261106_103231.zip vì trùng byte với bản 103218 được giữ. Các Word/ảnh/PDF trùng còn lại giữ đường dẫn làm bằng chứng từng vòng rà soát, dữ liệu Oxford giữ đầy đủ ID để khớp manifest. Mỗi đường dẫn nguồn chỉ sao chép một lần. DUPLICATE_REPORT ghi trước khi loại ZIP, EXCLUDE_MANIFEST ghi đường dẫn đã loại.

ARCHIVE_INVENTORY.json ghi cấu trúc thành viên ZIP. SHA-256 bảo toàn byte ZIP và Word, chưa kiểm CRC giải nén mọi thành viên hoặc nghiệm thu bố cục Word. BROKEN_LINKS.json liệt kê liên kết thiếu nếu có. VALIDATION_RESULT.json ghi đối chiếu nguồn/đích. Quét bí mật theo mẫu chưa phát hiện token, xem phạm vi trong SECRET_SCAN_REPORT.json.

Đối chiếu hash tệp được chọn cùng snapshot toàn nguồn xác nhận Project gốc giữ nguyên tại thời điểm kiểm tra cuối. Chưa thiết lập Git, commit hoặc push. Nhóm duyệt manifest, giới hạn và cách cấp dữ liệu riêng trước khi cho phép thao tác Git. Repository dự kiến https://github.com/kimlien1310/-KLTN-Flower-Classification. Trạng thái remote và quyền Private chưa kiểm trong tác vụ này.

## Kiểm lại metadata sau phê duyệt

Đã cập nhật bytes của ba tệp trong COPY_MANIFEST.json và UPLOAD_MANIFEST.csv theo bản xuất hiện tại. Nội dung ba tệp giữ nguyên, source_sha256 giữ theo ảnh chụp nguồn. export_sha256 được đối chiếu nội dung đích. Các hash tài liệu metadata được làm mới sau sửa. Xem GITHUB_FINAL_AUDIT.md và migration_validation/final_audit/metadata_repair/results.json. Các mô tả kiểm thử ban đầu ở trên thuộc hồ sơ xuất bản trước audit.
