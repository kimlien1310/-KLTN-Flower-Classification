from pathlib import Path
import json,re,hashlib
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
c=json.loads((O/'changes.json').read_text(encoding='utf-8'));v=json.loads((O/'verification.json').read_text(encoding='utf-8'))
def row(items):return '| '+' | '.join(str(t).replace('|','\\|').replace('\n',' ') for t in items)+' |'
lines=['# Kết quả hoàn thiện trường tham chiếu bản 48','',
'Ngày thực hiện: **21/11/2026**. Bản nền: [47_BaoCaoKLTN_Sua_ThamChieu.docx](47_BaoCaoKLTN_Sua_ThamChieu.docx). Hồ sơ trước: [KET_QUA_SUA_THAM_CHIEU.md](KET_QUA_SUA_THAM_CHIEU.md). Bản mới: [48_BaoCaoKLTN_HoanThien_ThamChieu.docx](48_BaoCaoKLTN_HoanThien_ThamChieu.docx). Không ghi đè bản 47 hoặc các hồ sơ cũ.','',
'## 1. Kết quả trong phạm vi được giao','',
'Đã xử lý đủ **22/22 trường REF rỗng đang khóa tạm**: xóa riêng các cấu trúc trường thừa, không xóa văn bản, số liệu hoặc đoạn. Không trường nào cần đặt lại vị trí; không còn trường trong nhóm này cần người dùng quyết định. Đã thay ba số trang tĩnh ở đầu mục lục bằng **PAGEREF hoạt động**, có liên kết và định dạng La Mã viết thường.','',
'Sau cập nhật Microsoft Word trên bản sao: giữ đúng **51 REF** đã xác minh; kiểm tra **214 PAGEREF** (211 cũ + 3 mới) khớp trang đích; không còn đích bookmark thiếu, kết quả REF/PAGEREF rỗng hoặc khóa tạm. Không có thông báo lỗi tham chiếu trong toàn bộ PDF kiểm tra.','',
'| Hạng mục | Kết quả |','| --- | ---: |','| Trường rỗng đã xóa do thừa | 22 |','| Trường đã chuyển vị trí | 0 |','| Trường trong nhóm 22 còn chưa xác định | 0 |','| REF cũ bảo toàn và khớp sau F9 | 51/51 |','| PAGEREF mới | 3/3 |','| Tổng PAGEREF đã đối chiếu | 214/214 |','| Tổng REF/PAGEREF bản 48 | 265 |','| Trường REF/PAGEREF thiếu bookmark đích | 0 |','| Trường REF/PAGEREF còn rỗng hoặc khóa tạm | 0 |','',
'Đây là hoàn thành **đợt xử lý tham chiếu còn mở**. Không dùng kết quả này để kết luận toàn bộ báo cáo, G01–G113 hoặc G04 đã hoàn thành. Không xử lý P1/P2 hoặc G51 trở đi.','',
'## 2. Căn cứ xử lý 22 trường rỗng','',
'Đã đọc từng đoạn và ngữ cảnh xung quanh, đối chiếu chú thích Bảng 4.4 và Bảng 4.16. Cả 22 trường có cùng mã `REF Bang_4_4 \\h`, đều nằm sau phần văn bản đã hoàn chỉnh và có kết quả hiển thị rỗng. Mỗi trường là một khối bốn run riêng, gồm begin, instrText, separate và end; không chứa văn bản kết quả, công thức, ảnh hoặc bookmark.','',
'- **R013–R031 / §3.2.2:** danh sách phân bố số ảnh theo class_id. Bảng 4.4 là bảng chỉ số mô hình; các trường rỗng cuối từng dòng không nằm trong câu dẫn nào.','- **R049–R050 / §4.2.1:** chú giải ngay dưới Bảng 4.4 về cột Accuracy sau loại ảnh và quy tắc dừng M1. Các đoạn đã đầy đủ ý nghĩa khi giữ nguyên văn bản; không có nhãn dẫn chiếu chứa các trường rỗng.','- **R070 / §4.5.4:** đoạn ngưỡng thuộc phần đánh giá tại ngưỡng cố định; đoạn trước đã dẫn rõ Bảng 4.16. Trường rỗng Bang_4_4 ở cuối không phục vụ câu dẫn này.','',
'Kết luận là **thừa về chức năng trong ngữ cảnh hiện tại**; không khẳng định đã chứng minh lịch sử thao tác sao chép tạo ra chúng. Xóa trường theo đúng quyền người dùng đã cấp, không tự chèn số bảng khác hoặc viết thêm câu diễn giải. Bookmark Bang_4_4 tại chú thích thật vẫn được giữ.','',
'### 2.1. Bảng xử lý đủ 22 trường','',
'P47 là thứ tự đoạn `w:p` trong thân bản 47, tính cả đoạn trong bảng, không phải số trang. Mã R giữ theo hồ sơ đợt trước để đối chiếu.','',
'| Mã | P47 | Mục | Kết quả xử lý | Văn bản được giữ nguyên |','| --- | ---: | --- | --- | --- |']
for t in c['removed']:lines.append(row([t['id'],t['p47'],t['section'],'Xóa riêng trường rỗng thừa',t['text']]))
lines+=['','Bằng chứng cấu trúc và lý do từng trường: [changes.json](outputs/reference_completion/changes.json). Việc loại các trường rỗng **không phải xác minh thực nghiệm** danh sách số ảnh hoặc các giá trị trong đoạn; các đầu việc kiểm chứng chuyên môn trước đó vẫn có trạng thái riêng.','',
'## 3. Ba PAGEREF mới','',
'Giữ liên kết của tên danh mục, thay phần số trang gõ sẵn bằng trường trang có `\\h` và `\\* roman`. Trước khi gắn trường, đã kiểm tra từng bookmark đích nằm tại đúng tiêu đề danh mục thật, không phải dòng trong mục lục. Không gõ cố định số trang thay thế; ba cache được lấy từ kết quả F9 của Microsoft Word.','',
'| Dòng mục lục | Bookmark đích | Mã trường | Số tĩnh bản 47 | Kết quả Word bản 48 | Trang vật lý đích |','| --- | --- | --- | --- | --- | ---: |']
for f in c['new_pagerefs']:
 p=next(p for p in v['pagechecks'] if p['target']==f['target'])
 lines.append(row([f['label'],f['target'],'`'+f['field']+'`',f['old_static_page'],f['result'],p['physical_page']]))
lines+=['','Ba giá trị **xv / xviii / xx** khớp số in tại chân trang đích của bản dựng này. Nếu phân trang thay đổi về sau, cập nhật trường để Word tính lại, không giữ cố định các giá trị trên.','',
'## 4. Kiểm tra Microsoft Word và PDF','',
'Đã thông báo người dùng trước khi dùng Word. Thao tác trên `outputs/reference_completion/48_KiemTra_Word.docx`, không thao tác sửa hoặc lưu lên bản 47. Khi mở bản sao, cho Word cập nhật toàn bộ ba TOC; sau đó chọn toàn bộ và F9 để tính các REF/PAGEREF, đồng bộ số trang rồi lưu bản sao. Xuất `outputs/reference_completion/48_word_review.pdf` để kiểm tra.','',
'### 4.1. Trường và đối tượng đích','',
'- 51 REF cũ giữ đúng mã trường và giá trị sau cập nhật; không bị chuyển thành chữ tĩnh.','- 214 PAGEREF có bookmark tồn tại và khớp số trang đối tượng đích. Các mục phần chính đối chiếu với số Ả Rập chân trang; ba mục đầu đối chiếu với số La Mã tại tiêu đề thật.','- Không còn REF/PAGEREF rỗng hoặc bị khóa. Bookmark ID duy nhất và đủ cặp start/end; các liên kết nội bộ có đích tồn tại.','- PDF 168 trang không có “Lỗi!”, “Không tìm thấy nguồn tham chiếu.” hoặc “Error! Reference source not found.”.','- Không tái xuất hiện số 7 thừa ở chú thích Bảng 4.7; các tham chiếu Hình 4.12(b), 4.13(b) vẫn nằm trong nhóm 51 REF được kiểm tra.','',
'### 4.2. Bố cục và phân trang','',
'Đã xem ảnh các trang vật lý **11, 18, 21, 23, 63, 64, 88, 113**: mục lục có ba số mới, các tiêu đề danh mục đích và toàn bộ khu vực có 22 trường vừa loại. Không thấy số tham chiếu thừa chèn cuối đoạn hoặc lỗi bố cục phát sinh tại các vị trí đó.','',
'| Chỉ tiêu | Bản dựng 47 | Bản dựng 48 |','| --- | ---: | ---: |','| Tổng trang vật lý | 168 | 168 |','| Trang vật lý bắt đầu danh mục hình | 18 | 18 |','| Trang vật lý bắt đầu danh mục bảng | 21 | 21 |','| Trang vật lý bắt đầu danh mục viết tắt | 23 | 23 |','| Trang vật lý bắt đầu Phụ lục A | 149 | 149 |','',
'Văn bản PDF sau chuẩn hóa khoảng trắng/dấu câu chỉ khác ở **trang vật lý 11**, tương ứng ba số trang vừa sửa; 167 trang còn lại khớp văn bản chuẩn hóa và vẫn ở cùng số trang. Đây không phải phép chứng minh mọi pixel hoặc mọi trang đã được nghiệm thu hình thức. Không phát sinh thay đổi tổng số trang trong đợt này; không lấy 168 làm ngân sách bản nộp cuối.','',
'## 5. Bảo toàn bản nền','',
'Bản bàn giao được sửa tối thiểu trên gói DOCX của 47. Chỉ `word/document.xml` thay đổi; mọi ZIP part khác giữ nguyên byte. Từ bản sao Word đã lưu, chỉ lấy **ba giá trị hiển thị PAGEREF mới** để điền cache. Không chép các thay đổi chuẩn hóa ký tự toán học do Word tạo khi lưu sang bản bàn giao.','',
'Đã kiểm tra:','',
'- Toàn bộ văn bản thân báo cáo từ khối góp ý đến hết phụ lục khớp nguyên bản 47.','- XML của 47 bảng, 34 công thức OMML và 40 lượt ảnh nhúng giữ nguyên. Các tệp ảnh, styles, numbering, header/footer, thiết lập và relationships giữ nguyên byte.','- Giữ nguyên nội dung và nhóm màu của **89 đoạn đỏ FF0000**, **23 đoạn xanh 0070C0**. Không xóa góp ý hoặc làm sạch G04.','- Không chạy thực nghiệm, suy luận, kiểm thử HTTP, huấn luyện hoặc chỉnh checkpoint/dữ liệu. Chỉ chạy xử lý và kiểm tra tài liệu.','- Mã băm bản 46, bản 47 và hồ sơ sửa tham chiếu cũ khớp đầu lượt. Không ghi đè hiện vật cũ.','',
'### SHA-256','',f'- Bản nền 47: `{v["source_sha256"]}`.',f'- Bản bàn giao 48: `{v["output_sha256"]}`.','',
'Bằng chứng kiểm tra: [verification.json](outputs/reference_completion/verification.json). Script xử lý tài liệu và PDF/PNG kiểm tra được lưu riêng tại `outputs/reference_completion/`; không thay script hoặc kết quả của đợt trước.','',
'## 6. Những phần còn mở và điểm dừng','',
'**Trong phạm vi được giao lần này: không còn trường chưa xác định trong nhóm 22 và không còn sai lệch ở ba số trang đầu mục lục.** Hoàn thành việc xử lý hai nhóm tồn đọng trước P1.','',
'G04 vẫn mở; chưa nghiệm thu toàn bộ bố cục bản nộp, chưa xử lý P1/P2 hoặc G51 trở đi. Không suy ra các danh sách lớp, nguồn tham khảo, giới hạn dữ liệu hay những nội dung chuyên môn đang mở đã được xác minh từ việc sửa trường. Không có nghiệm thu mới trên máy khác.','',
'Đã dừng sau bàn giao bản 48 và hồ sơ này để người dùng kiểm tra.','']
dest=R/'KET_QUA_HOAN_THIEN_THAM_CHIEU.md';assert not dest.exists();dest.write_text('\n'.join(lines),encoding='utf-8')
for link in re.findall(r'\]\(([^)]+)\)',dest.read_text(encoding='utf-8')):assert (R/link).exists(),link
assert len(re.findall(r'^\| R\d{3} \|',dest.read_text(encoding='utf-8'),re.M))==22
print('Created complete report; 22 itemized decisions, 3 PAGEREF results, all relative links valid.')
