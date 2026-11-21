"""Revise only G07/G10 prose using existing, approved evidence. No inference."""
from pathlib import Path
from copy import deepcopy
import hashlib
import json
from docx import Document
from docx.text.paragraph import Paragraph
from docx.shared import RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'41_BaoCaoKLTN_XuLy_G01_G10.docx'
TARGET=ROOT/'42_BaoCaoKLTN_HoanThien_G07_G10.docx'
OUT=ROOT/'outputs/g07_g10_review'
audit=json.loads((OUT/'evidence_review.json').read_text(encoding='utf8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_hash=sha(SOURCE)
assert source_hash==audit['source_sha256'][SOURCE.name]
assert audit['all_existing_numeric_checks_passed']
doc=Document(SOURCE)
paragraphs=list(doc.element.iter(qn('w:p')))
changes=[]
def text(e):return ''.join(e.xpath('.//w:t/text()'))
def replace(e,value):
    old=text(e)
    p=Paragraph(e,doc._body)
    props=deepcopy(p.runs[0]._r.rPr) if p.runs and p.runs[0]._r.rPr is not None else None
    p.clear();r=p.add_run(value)
    if props is not None:r._r.insert(0,props)
    r.font.color.rgb=RGBColor(0,0,0)
    changes.append({'old':old,'new':value})
def exact(old,value):
    hits=[e for e in paragraphs if text(e)==old]
    if len(hits)!=1:raise ValueError((old,len(hits)))
    replace(hits[0],value)
def prefix(start,value):
    hits=[e for e in paragraphs if text(e).startswith(start)]
    if len(hits)!=1:raise ValueError((start,len(hits)))
    replace(hits[0],value)
def remove_prefix(start):
    hits=[e for e in paragraphs if text(e).startswith(start)]
    if len(hits)!=1:raise ValueError((start,len(hits)))
    e=hits[0];changes.append({'removed_resolved_duplicate':text(e)});e.getparent().remove(e)

prefix('Ứng dụng dự kiến: tích hợp mô hình,', 'Ứng dụng Flask: tích hợp mô hình, ngưỡng cố định và kiểm thử cục bộ')

# G07: synchronize the application status, without auditing training algorithm 3.1 (G11).
prefix('MT5. Thiết kế ứng dụng web', 'MT5. Xây dựng ứng dụng web Flask cho phép tải ảnh và trả về Top-5 lớp hoa với tên hiển thị ưu tiên tiếng Việt đã đối chiếu, sau đó đến tên khoa học và nhãn tiếng Anh; tích hợp cảnh báo tại ngưỡng cố định; kiểm thử chức năng, tính nhất quán suy luận và thời gian phản hồi. Kết quả triển khai và kiểm thử cục bộ được trình bày ở Chương 5.')
remove_prefix('Gợi ý viết lại: MT5.')
prefix('Đề tài đóng góp một quy trình so sánh', 'Đề tài đóng góp một quy trình so sánh bốn mô hình trên cùng tập kiểm thử, kết quả khảo sát tăng cường dữ liệu và phạm vi tinh chỉnh, cùng phân tích theo lớp và các trường hợp dự đoán sai. Mô hình M2 A1 + FT3 seed 42 đã được tích hợp vào bản demo Flask với bảng tên hiển thị, Top-5 và cảnh báo tại ngưỡng cố định; bằng chứng kiểm thử được trình bày trong Chương 5.')
prefix('Đ4. Ứng dụng web nhận diện hoa có kiểm chứng.', 'Đ4. Ứng dụng web nhận diện hoa có kiểm chứng. Mô hình M2 được tích hợp vào Flask với bảng ánh xạ đủ 102 chỉ số lớp sang mã Oxford và tên hiển thị theo Phụ lục A. Tên hiển thị ưu tiên tiếng Việt đã đối chiếu, sau đó đến tên khoa học và nhãn tiếng Anh; thông tin chưa xác minh được ghi rõ. Ứng dụng có kiểm thử chức năng, đối chiếu Top-5 qua HTTP với notebook và đối chiếu toàn bộ 102 điểm tại mô-đun suy luận, đồng thời đo thời gian phản hồi cục bộ (Chương 5).')
prefix('Đối với ứng dụng web, quá trình kiểm thử dự kiến', 'Ứng dụng web đã được kiểm thử cục bộ với ảnh JPG, PNG, ảnh có EXIF xoay, kênh alpha và ảnh xám; đồng thời kiểm tra thiếu tệp, tệp quá cỡ và nội dung không giải mã được. Bảng 5.2 ghi kết quả mười ca kiểm thử; TC01 và TC02 đều trả Top-5 và không cảnh báo trên hai tệp mẫu đã chọn. Kết quả này không đồng nghĩa mọi ảnh thuộc danh mục đều không bị cảnh báo.')
prefix('Nghiên cứu đánh giá xác suất Softmax lớn nhất (MSP)', 'Nghiên cứu đánh giá xác suất Softmax lớn nhất (MSP) và điểm năng lượng để khảo sát khả năng phân biệt ảnh trong và ngoài danh mục. Bản demo dùng luật kết hợp với ngưỡng được cố định từ ID Validation của M2 seed 42; ảnh ngoài danh mục chỉ dùng đánh giá sau khi hiệu chỉnh. Kết quả cảnh báo tại ngưỡng cố định được trình bày ở mục 4.5.4 và cách tích hợp trong mục 5.3.')
prefix('Thực nghiệm đã đo thời gian suy luận của mô hình trên CPU.', 'Thời gian suy luận mô hình trên CPU trong Chương 4 được phân biệt với phép đo web ở Chương 5. Bản demo đã có 100 số đo HTTP localhost sau 10 yêu cầu khởi động, tách thời gian handler máy chủ và các bước xử lý. Ngưỡng cảnh báo chỉ được hiệu chỉnh trên ID Validation; nghiệm thu trên máy của thành viên khác chưa thực hiện.')
prefix('Về mặt thực tiễn, đề tài hướng đến xây dựng ứng dụng web', 'Về mặt thực tiễn, nhóm đã xây dựng bản demo Flask hỗ trợ nhận diện ảnh theo 102 lớp hoa, cung cấp Top-5 và tên tham khảo theo bảng đối chiếu. Kiểm thử chức năng, tính nhất quán và thời gian phản hồi cục bộ được trình bày ở Chương 5. Phạm vi này chưa bao gồm nghiệm thu trên máy khác hoặc đánh giá đại diện trên ảnh chụp thực tế.')
prefix('Bản báo cáo hiện tại gồm bốn chương.', 'Ngoài các trang đầu, khóa luận gồm năm chương và phần kết luận. Chương 1 trình bày bối cảnh, bài toán, mục tiêu, nghiên cứu liên quan và đóng góp của nhóm. Chương 2 trình bày cơ sở lý thuyết. Chương 3 mô tả dữ liệu và phương pháp. Chương 4 trình bày thực nghiệm và phân tích kết quả. Chương 5 trình bày yêu cầu, kiến trúc, API, giao diện, suy luận và kiểm thử ứng dụng Flask. Phần Kết luận tổng hợp kết quả theo MT1–MT5, các đóng góp, hạn chế và hướng phát triển.')
remove_prefix('Gợi ý viết lại: Ngoài phần mở đầu, khóa luận gồm năm chương')
prefix('Nghiên cứu chọn M2 với cấu hình A1 + FT3 để phát triển ứng dụng.', 'Bản demo sử dụng M2 A1 + FT3 seed 42, khôi phục từ checkpoint đã lưu và xuất thành artifacts/m2_seed42.keras. Gói suy luận gồm mô hình, labels.json, thresholds.json và mã tiền xử lý; tệp ngưỡng lưu mã băm SHA-256 của mô hình để kiểm tra tương thích khi khởi động. Việc đóng gói không huấn luyện lại M0–M3.')
prefix('Sau khi có mô-đun suy luận web, đề tài sẽ đối chiếu', 'Mô hình khôi phục đã được đối chiếu với logits TN4 trên 819 ảnh Test. Kiểm thử web tiếp tục đối chiếu thứ tự và điểm Top-5 qua HTTP trên 30 ảnh; toàn bộ 102 xác suất được kiểm tra riêng bằng hàm suy luận của web trong môi trường cục bộ. Đây là đối chiếu các điểm Softmax và thứ tự nhãn, không phải xác nhận đã so sánh trực tiếp mọi tensor trung gian hoặc toàn bộ logits qua API.')
prefix('Kết quả hiệu năng hiện có là thời gian suy luận mô hình trên CPU.', 'Hồ sơ hiệu năng có phép đo CPU của mô hình trong Chương 4 và phép đo bản demo cục bộ trong Chương 5. Với web, nhóm lưu 100 thời gian HTTP sau 10 yêu cầu khởi động, thời gian handler và các thành phần xử lý. Máy chủ nạp mô hình một lần; thời gian nạp lần đầu nằm ngoài phép đo. Trình duyệt chỉ có số đo minh họa, chưa có thống kê 100 lượt trình duyệt.')
# A goal-to-evidence row belongs to the application completion under G07.
goal_table=next(t for t in doc.tables if t.rows[0].cells[0].text=='RQ')
if not any(row.cells[0].text=='MT5' for row in goal_table.rows):
    new=deepcopy(goal_table.rows[-1]._tr)
    goal_table._tbl.append(new)
    for cell,value in zip(goal_table.rows[-1].cells,['MT5','Kiểm thử chức năng và đối chiếu suy luận web–notebook; đo thời gian phản hồi cục bộ.','Số ca đạt; Top-5 trùng thứ tự; sai lệch Softmax; trung bình, trung vị và phân vị 95% thời gian.','Chương 5']):
        replace(cell.paragraphs[0]._p,value)

# G10: report the actual evidence precisely; no newly generated model results.
functional=next(t for t in doc.tables if len(t.rows)>1 and t.rows[1].cells[0].text=='TC01')
for row in functional.rows[1:]:
    case=row.cells[0].text
    if case in ['TC01','TC02']:
        replace(row.cells[3].paragraphs[0]._p,'HTTP 200; Top-5 hợp lệ; không cảnh báo (warning=false)')
        replace(row.cells[1].paragraphs[0]._p,'Ảnh JPG image_08125.jpg thuộc tập Test' if case=='TC01' else 'PNG chuyển từ ảnh TC01, giữ cùng điểm ảnh đã giải mã')
        replace(row.cells[2].paragraphs[0]._p,'Top-5, không cảnh báo trên tệp mẫu này')
prefix('Bảng 5.2 tổng hợp các ca kiểm thử được chạy', 'Bảng 5.2 tổng hợp các ca kiểm thử đã chạy bằng tests/check_demo.py qua HTTP localhost. TC01 dùng image_08125.jpg; TC02 là PNG chuyển từ ảnh TC01, không phải một ảnh độc lập. Hồ sơ web_tests.json ghi warning=false cho cả hai và mã kiểm thử đưa điều kiện không cảnh báo vào tiêu chí đạt. Ảnh EXIF được so với cùng điểm ảnh xoay thủ công. Các ca OOD dùng ảnh cụ thể để kiểm tra nhánh cảnh báo; mười ca chức năng không thay thế đánh giá OOD trên toàn tập.')
prefix('Tính nhất quán được kiểm tra trên 30 ảnh Test,', 'Tính nhất quán được kiểm tra trên 30 ảnh Test, gồm 18 ảnh trong nhóm minh họa và 12 ảnh bổ sung. Top-5 qua HTTP khớp đúng thứ tự 30/30 ảnh với logits TN4; sai lệch điểm Top-5 lớn nhất là 0,000002861. Kiểm tra bổ sung bằng Predictor.infer, dùng đúng tf.function của bản web, đối chiếu toàn bộ 102 điểm và cho sai lệch tối đa 0,000002861. Kiểm tra mô hình cục bộ ở chế độ eager trước đó cho sai lệch 0,000002563. Ba kết quả có phạm vi khác nhau; API công khai chỉ trả Top-5.')
prefix('Thời gian phía máy chủ được phân rã theo công thức (5.1).', 'Công thức (5.1) mô tả gần đúng thời gian handler máy chủ bằng tổng các thành phần được ghi. T_up là thời gian đọc multipart trong handler, không phải toàn bộ thời gian truyền qua mạng. T_dec gồm xác minh và giải mã bằng Pillow; giải mã JPEG bằng TensorFlow được tính trong T_pre. T_inf đo gọi mô hình đến khi nhận logits; T_post gồm Softmax, tra nhãn và dựng kết quả. T_resp được đo riêng trong handler, có thêm chi phí điều phối Python nhỏ giữa các mốc đo, chưa gồm truyền JSON hoặc cập nhật giao diện. Do đó không dùng tổng các thành phần như một đẳng thức tuyệt đối với server_total.')
prefix('Độ nhất quán được kiểm tra theo tiêu chí (5.2).', 'Công thức (5.2) áp dụng cho véc-tơ 102 điểm tại mô-đun suy luận: p_web được lấy từ Predictor.infer dùng tf.function, còn p_nb được tính từ logits TN4 trên cùng ảnh. Trên 30 ảnh, sai lệch tối đa là 0,000002861 < 10⁻⁴. Qua HTTP, kiểm tra độc lập xác nhận Top-5 trùng thứ tự 30/30 ảnh và sai lệch các điểm được trả tối đa 0,000002861. Không diễn giải phép kiểm tra mô-đun thành việc API đã trả và đối chiếu toàn bộ 102 điểm.')
prefix('2: try xác minh nội dung ảnh;', '2: try img ← giải mã F; kiểm tra định dạng và giới hạn điểm ảnh; xoay EXIF; chuyển RGB, ghép alpha trên nền trắng nếu cần')
prefix('9:k ← L.mã_Oxford[c];', '9: r ← L[c]; thêm (r.mã_Oxford, r.tên_hiển_thị, r.tên_khoa_học, p_c) vào Top-5')
prefix('11:return JSON {top1, top5, cảnh_báo', '11: return JSON {model_id, top1, top5, warning = w, message, scores, timings_ms}')
# Keep native, editable Word math. Approximation reflects the actual recorded timers.
for e in paragraphs:
    if text(e).strip()=='(5.1)':
        for node in e.xpath('.//m:t'):
            if node.text=='=':node.text='≈';break
        changes.append({'equation':'(5.1)','change':'= to approximation symbol; no measurement changed'})
    if text(e).strip()=='(5.2)':
        operators=e.xpath('.//m:limLow')
        if len(operators)>=2:
            spacer=OxmlElement('m:r');mt=OxmlElement('m:t');mt.text='\u2002';spacer.append(mt);operators[1].addprevious(spacer)

# Bold only the contribution label/title, preserving readable body typography.
for e in doc.element.iter(qn('w:p')):
    if text(e).startswith('Đ4. Ứng dụng web nhận diện hoa có kiểm chứng.'):
        p=Paragraph(e,doc._body); value=p.text; title='Đ4. Ứng dụng web nhận diện hoa có kiểm chứng.'
        props=deepcopy(p.runs[0]._r.rPr)
        p.clear()
        for content,bold in ((title,True),(value[len(title):],False)):
            r=p.add_run(content)
            if props is not None:r._r.insert(0,deepcopy(props))
            r.bold=bold
        changes.append({'format':'Đ4: bold title only; normal body'})

# Existing training contribution statements/algorithm 3.1 are deliberately preserved for G11.
for i in (1,2,3):
    old=next(text(e) for e in paragraphs if text(e).startswith(f'Đ{i}.'))
    assert any(text(e)==old for e in doc.element.iter(qn('w:p')))
assert sha(SOURCE)==source_hash
TARGET.parent.mkdir(parents=True,exist_ok=True)
doc.save(TARGET)
assert sha(SOURCE)==source_hash
saved=Document(TARGET)
new_paragraphs=[text(e) for e in saved.element.iter(qn('w:p'))]
assert len(saved.inline_shapes)==40
assert any(t.startswith('CHƯƠNG 5 ') for t in new_paragraphs)
# G04 remains open: keep all remaining supervisor feedback and don't refresh final TOCs.
manifest={'source':str(SOURCE),'source_sha256':source_hash,'source_unchanged':sha(SOURCE)==source_hash,'output':str(TARGET),'output_sha256':sha(TARGET),'scope':['G07','G10'],'G04':'open; no global cleanup or final TOC update','G11':'not started; training algorithm and contributions 1–3 preserved','experimental_results_changed':False,'changes':changes,'word_layout_verified':False}
(OUT/'document_revision.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'output':str(TARGET),'changed_items':len(changes),'source_unchanged':manifest['source_unchanged']},ensure_ascii=False))