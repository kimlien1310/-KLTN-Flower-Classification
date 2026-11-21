# GITHUB FINAL AUDIT

## Kết luận READY WITH LIMITATIONS

Đã xử lý lỗi metadata theo yêu cầu giữ nguyên nội dung .gitignore, tools/check_browser.mjs và tools/update_g07_g10_docs.py. Các kiểm tra bắt buộc bị ảnh hưởng gồm bytes, hash, tổng dung lượng, tính đầy đủ của manifest và Git ignore đều PASS. Mức sẵn sàng này áp dụng cho danh mục Git kèm phương án cung cấp dữ liệu riêng đã mô tả trong README. Các giới hạn về dữ liệu riêng, ZIP GitHub thực và máy khác còn được giữ.

## Thay đổi được thực hiện

| Tệp nội dung được giữ nguyên | bytes cũ trong hai manifest | bytes đúng | Kết quả |
| --- | --- | --- | --- |
| .gitignore | 126 | 387 | PASS |
| tools/check_browser.mjs | 3094 | 2924 | PASS |
| tools/update_g07_g10_docs.py | 9025 | 9084 | PASS |

Đã sửa metadata trong UPLOAD_MANIFEST.csv và COPY_MANIFEST.json. Đã tính lại EXPORT_TOTALS.json, cập nhật GITHUB_EXPORT_REPORT.md và báo cáo này. GITHUB_FINAL_AUDIT.md được bổ sung vào danh mục upload để khép kín danh sách tệp xuất bản. Bản trước của năm tệp nằm tại migration_validation/final_audit/metadata_repair/*.before.

source_sha256 của mọi dòng nguồn được giữ nguyên và đã kiểm với nguồn thực tế. bytes ghi kích thước bản xuất, export_sha256 ghi hash nội dung bản xuất hiện hành. Tổng selected_source_bytes và git_source_bytes lấy từ tệp nguồn thực tế. Tổng selected_export_bytes và git_selected_export_bytes lấy từ bản sao tương ứng. Tổng git_bytes tính toàn bộ danh mục Git, gồm tài liệu tạo thêm. separate_bytes tính danh mục cung cấp riêng. publication_bytes bằng git_bytes cộng separate_bytes, bao quát mọi tệp ngoài migration_validation/. audit_local_bytes đo vùng audit, export_bytes bằng publication_bytes cộng audit_local_bytes. Tổng số tệp được phân chia tương tự.

UPLOAD_MANIFEST.csv tự ghi bytes thực tế của chính nó, nhưng để trống export_sha256 cho dòng tự tham chiếu. Hash toàn bộ một manifest chứa chính hash đó không có cách tính trực tiếp ổn định. Hash SHA-256 của UPLOAD_MANIFEST.csv hiện hành được lưu ngoài nó trong metadata_repair/hash_changes.csv và AUDIT_EVIDENCE_SHA256.csv. Các dòng khác, bao gồm COPY_MANIFEST.json và EXPORT_TOTALS.json, có export_sha256 đầy đủ. Các giá trị tự phụ thuộc về kích thước được tính đến khi ổn định rồi kiểm lại từ đĩa.

## Kiểm tra bắt buộc bị ảnh hưởng

| Hạng mục | Kết quả | Phương pháp và bằng chứng |
| --- | --- | --- |
| Giữ nội dung ba tệp chỉ định | PASS | So SHA-256 và bytes trước/sau, so với export_sha256 đã có trước sửa. metadata_repair/before.json và results.json |
| Manifest bytes | PASS | stat().st_size cho mọi dòng UPLOAD, COPY và SEPARATE, kể cả dòng tự mô tả UPLOAD |
| File hash | PASS | SHA-256 toàn bộ tệp bản sao và danh mục Git/cung cấp riêng, cập nhật hash của tài liệu metadata được sửa. Giữ mọi source_sha256 |
| Tổng dung lượng | PASS | Tính từ tệp thực tế, đối chiếu từng tổng nguồn, bản sao, Git, dữ liệu riêng, vùng audit và toàn thư mục. EXPORT_TOTALS.json và results.json |
| Không thiếu hoặc ngoài manifest | PASS | So tập đường dẫn thực tế ngoài migration_validation với hợp UPLOAD và SEPARATE, kiểm trùng destination, đường dẫn an toàn, chồng lấn hai danh mục và ánh xạ COPY |
| Git ignore | PASS | git check-ignore --no-index -z --stdin trong repository thử đã có. Không tệp Git nào bị bỏ qua, mọi tệp riêng và vùng audit được bỏ qua |
| Bảo toàn nguồn | PASS | SHA-256 mọi tệp nguồn trong COPY khớp source_sha256. Snapshot kích thước/mtime toàn nguồn được đối chiếu lại |
| Nội dung chạy chương trình | PASS | Hash mã ứng dụng, model, dữ liệu và các tệp ngoài metadata khớp trước sửa. Các sửa đổi chỉ thuộc metadata/tài liệu, không làm thay đổi nội dung thực thi đã kiểm |

Bộ kiểm được thực hiện bằng Python hashlib, csv/json, pathlib.stat, os.walk và Git với stdin phân cách NUL. Script chính là migration_validation/final_audit/metadata_repair.py. Kết quả hiện hành ở metadata_repair/results.json, chi tiết hash cũ/mới ở metadata_repair/hash_changes.csv. Những technical_results.json và tổng trong bằng chứng trước được giữ làm hồ sơ lịch sử, kết quả metadata hiện hành trong thư mục metadata_repair thay thế các phát hiện sai bytes trước đây.

## Kiểm thử chức năng đã có và giới hạn

Đợt audit trước đã cài requirements.txt trong venv mới, pip check đạt, dựng ZIP cục bộ theo manifest cũ và đối chiếu CRC/hash sau giải nén. Flask từ ZIP đã trả HTTP 200 cho /health, trang chủ, CSS, JavaScript và dự đoán ảnh tải lên. Với fixture bổ sung, tests/check_demo.py đạt 10/10 ca và Top-5 khớp 30/30 ảnh. Sai lệch Top-5 tối đa 2.86102294921875e-06, sai lệch eager đủ 102 điểm 2.562999725341797e-06. Giao diện Chrome đã hiển thị preview, pink primrose và năm gợi ý. Bằng chứng ở zip_runtime.json, clean_http/web_tests.json và browser_observation.json.

Đợt sửa metadata này không chạy lại suy luận hoặc đo thời gian vì toàn bộ nội dung thực thi và fixture đã được hash xác nhận giữ nguyên. Gói prospective-github.zip ở vùng audit là gói lịch sử trước sửa manifest, không đại diện metadata mới. Các sửa đổi hiện hành đã được kiểm trực tiếp từng tệp và danh mục, chưa dựng lại ZIP hoặc tải ZIP từ GitHub. CRC của 60 gói nghiên cứu, sáu notebook JSON và quét bí mật theo mẫu là kết quả trước sửa, được kế thừa vì các tệp đó giữ nguyên hash.

- NOT TESTED cho archive GitHub thực, commit/push, máy khác và hệ điều hành khác. Venv mới của lượt trước vẫn nằm trên cùng máy, dùng Python hệ thống và cache pip có sẵn.
- Thiếu fixture trong ZIP Git là giới hạn đã xác minh, data/oxford và data/ood được cung cấp riêng. Chỉ ZIP chưa đủ để chạy toàn bộ tests/check_demo.py hoặc tái lập mọi nghiên cứu. Nhóm còn cần chốt kênh cấp 8.794 tệp riêng và quyền chia sẻ dữ liệu/tài liệu.
- NOT TESTED cho huấn luyện, thực nghiệm mới, script chỉnh Word lịch sử, mobile và các nhánh lỗi/OOD trên giao diện. Các nhánh HTTP đã được kiểm ở lượt trước.
- Quét bí mật theo mẫu từng đạt, chưa chứng minh mọi mật khẩu tùy ý, nội dung ảnh/nhị phân hoặc thông tin cá nhân đều sạch. Word giữ thông tin tác giả theo nguồn.
- Truy cập đọc remote từng đạt, thuộc tính Private và quyền ghi chưa xác minh. Liên kết học thuật bên ngoài và bố cục Word chưa nghiệm thu trong audit kỹ thuật. favicon.ico 404 là lỗi phụ được ghi ở lượt trước.

## Phạm vi và điểm dừng

Nội dung ba tệp chỉ định, mã ứng dụng, model, dữ liệu nghiên cứu và Project gốc được giữ nguyên. source_sha256 giữ nguyên. Không huấn luyện, commit hoặc push. Sau kết quả này dừng để nhóm duyệt giới hạn và quyết định xuất bản. READY chỉ được dùng sau khi tất cả điều kiện bắt buộc cho phạm vi bàn giao đã đạt và hết giới hạn nghiêm trọng. Báo cáo hiện dùng READY WITH LIMITATIONS để phản ánh đúng khả năng chạy demo và phần dữ liệu cần cung cấp riêng.
