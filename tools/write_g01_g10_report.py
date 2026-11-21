"""Write a separate working report from GVHD's original; use bundled Python."""
from pathlib import Path
from copy import deepcopy
import csv
import hashlib
import json
import statistics
from docx import Document
from docx.text.paragraph import Paragraph
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'outputs/g01_g10'
SOURCE = Path('C:/Users/dinhl/Downloads/40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx')
TARGET = ROOT / '41_BaoCaoKLTN_XuLy_G01_G10.docx'
doc = Document(SOURCE)
original = list(doc.element.iter(qn('w:p')))
test = json.loads((OUT / 'web_tests.json').read_text(encoding='utf8'))
bench = test['benchmark']['ms']
median = bench['http_loopback_ms']['median']
delta = test['consistency']['max_top5_score_delta']
chapter_markdown = []


def original_p(number):
    return Paragraph(original[number-1], doc._body)


def settext(number, text):
    paragraph = original_p(number)
    paragraph.clear()
    run = paragraph.add_run(text)
    run.font.color.rgb = RGBColor(0, 0, 0)
    return paragraph


def remove(number):
    element = original[number-1]
    element.getparent().remove(element)


def add_before(number, text, bold=False):
    anchor = original_p(number)
    paragraph = anchor.insert_paragraph_before(text)
    paragraph.style = original_p(1909).style
    for run in paragraph.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.bold = bold
        run.font.color.rgb = RGBColor(0, 0, 0)
    paragraph.paragraph_format.keep_with_next = bold
    return paragraph


def picture_before(number, file, caption):
    paragraph = add_before(number, '')
    paragraph.alignment = 1
    paragraph.add_run().add_picture(str(OUT / file), width=Inches(5.65))
    paragraph.paragraph_format.keep_with_next = True
    p = add_before(number, caption)
    p.style = 'Figure Caption'
    p.alignment = 1
    for run in p.runs:
        run.font.size = Pt(12)
    return p


def table_before(number, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    for cell, text in zip(table.rows[0].cells, headers):
        cell.text = text
    repeat = OxmlElement('w:tblHeader')
    table.rows[0]._tr.get_or_add_trPr().append(repeat)
    for row in rows:
        for cell, text in zip(table.add_row().cells, row):
            cell.text = str(text)
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                    run.font.color.rgb = RGBColor(0, 0, 0)
    original[number-1].addprevious(table._tbl)
    return table


# Only G01/G02 wording is changed; original experimental mean values are retained.
p = original_p(61).text
p = p.replace('Mô hình được chọn để tích hợp vào ứng dụng web. Việc triển khai và kiểm thử ứng dụng được thực hiện ở giai đoạn tiếp theo.',
              f'Mô hình đã được tích hợp vào ứng dụng web Flask có cảnh báo dựa trên MSP và điểm năng lượng. Ứng dụng đạt 10/10 ca kiểm thử chức năng; thời gian phản hồi HTTP trung vị trên máy CPU cục bộ là {median:.2f} ms sau các lượt khởi động.')
settext(61, p)
for i in (62, 63, 67): remove(i)
p = original_p(66).text.replace('The selected model is intended for a web application, with implementation and end-to-end testing planned.',
    f'The selected model was integrated into a Flask web application with MSP and energy-based warnings. The application passed all 10 functional test cases and achieved a median local HTTP response time of {median:.2f} ms on a CPU after warm-up.')
settext(66, p)
settext(1906, 'Phân tích theo lớp, ma trận nhầm lẫn và Grad-CAM cho thấy cần thận trọng ở các lớp ít ảnh và các cặp dễ nhầm. MSP và Energy thể hiện sự đánh đổi khác nhau giữa Near-OOD và Far-OOD. Chương 5 trình bày bản demo sử dụng M2 seed 42, ngưỡng cảnh báo được hiệu chỉnh trên ID Validation và kết quả kiểm thử thực tế.')

# Completed chapter 5 replaces the supervisor's local instructions, not other feedback.
settext(881,'Để rà ảnh gần trùng, nhóm chuyển ảnh sang xám, thu nhỏ về 9 × 8 bằng LANCZOS và mã hóa dHash 64 bit. Bit bằng 1 khi điểm ảnh bên trái sáng hơn điểm ảnh bên phải. Khoảng cách Hamming được tính theo công thức (3.1).')
settext(883,'Nhóm chọn δ=5 và rà tất cả cặp ảnh khác tập. Kết quả có 2 cặp Train–Test, 3 cặp Train–Validation và 1 cặp Validation–Test. Kiểm tra trực quan xác nhận sáu cặp gần trùng về bông hoa và nền, có khác biệt cắt hoặc góc ảnh; không gọi cả sáu là tệp trùng byte. Phân tích độ nhạy bỏ ba ảnh Test liên quan, giữ lại 816 ảnh và giữ nguyên mô hình. Accuracy M2 ở seed 42/52/62 lần lượt từ 96,459/95,482/95,971% thành 96,446/95,466/95,956%. Hồ sơ lưu toàn bộ cặp, ảnh đối chiếu và Accuracy của M0–M3; kết quả chỉ có giá trị trong cấu hình rà đã nêu.')
settext(1218,'AUROC và FPR95 đánh giá khả năng tách trên tập đánh giá, chưa xác định luật cảnh báo thực tế. Mỗi seed được hiệu chỉnh ngưỡng chỉ trên 819 ảnh ID Validation bằng phân vị mức α theo công thức (3.3), dùng nội suy tuyến tính; không dùng Test hoặc OOD để chọn ngưỡng.')
settext(1220,'S_MSP là xác suất Softmax lớn nhất; S_E=logsumexp(logits) với T=1, ngược dấu năng lượng âm E_OOD trong lý thuyết. Điểm cao hơn thiên về ID. Luật đơn dùng α=0,05 để giữ xấp xỉ 95% ID Validation. Đây là ngưỡng triển khai được cố định từ Validation, không phải ngưỡng FPR95 ước lượng trên tập đánh giá. Luật kết hợp được định nghĩa theo công thức (3.4).')
settext(1851,'Ngưỡng được hiệu chỉnh riêng trên 819 ảnh ID Validation của mỗi seed. Bảng 4.16 báo cáo tỷ lệ chấp nhận ID Test (TPR ID, cũng là Cov trong thiết lập này), tỷ lệ chấp nhận nhầm Near-OOD và Far-OOD, cùng Accuracy trên phần ID được chấp nhận. Mỗi nhóm OOD có 300 ảnh. Giá trị là trung bình ± độ lệch chuẩn mẫu qua ba seed; không phải khoảng tin cậy.')
records=list(csv.DictReader((OUT/'warning_rules_all_seeds.csv').open(encoding='utf8')))
for k,rule in enumerate(('msp','energy','combined')):
    subset=[r for r in records if r['rule']==rule]
    for j,key in enumerate(('acceptance_id','acceptance_near','acceptance_far','acceptance_id','accepted_id_accuracy')):
        vals=[float(r[key])*100 for r in subset]
        settext(1860+k*6+j,f'{statistics.mean(vals):.2f} ± {statistics.stdev(vals):.2f}')
settext(1877,'Luật kết hợp có tỷ lệ giữ lại ID Test 95,16%, Accuracy trên phần được chấp nhận 97,69% (cao hơn Accuracy chung khoảng 1,72 điểm phần trăm). Tuy nhiên, MSP đơn có FPR Far-OOD thấp hơn và Energy đơn có FPR Near-OOD thấp hơn. Vì vậy không kết luận luật kết hợp tốt nhất trên mọi chỉ số. Bản demo dùng luật kết hợp theo thiết kế yêu cầu trước đánh giá, đồng thời trình bày mức bỏ sót OOD thực tế và không chỉnh ngưỡng theo các tập đánh giá.')
settext(1878,'4.5.5 Hạn chế trong phát hiện ảnh ngoài danh mục')
for number in (881,883,*range(1217,1238),*range(1850,1879)):
    for run in original_p(number).runs:run.font.color.rgb=RGBColor(0,0,0)
for i in (1908,1911,1914,1934,1953,1955,2041,2045): remove(i)
for number in range(1907,2054):
    p = original_p(number)
    if p._p.getparent() is not None:
        for run in p.runs:
            run.font.color.rgb = RGBColor(0,0,0)

settext(1912, 'Tác nhân của ứng dụng là người dùng cần tra cứu hoa qua một ảnh. Các chức năng gồm tải ảnh, xem ảnh đã chọn, nhận tên hiển thị và tên khoa học nếu đã xác minh, xem Top-5 kèm điểm dự đoán, nhận cảnh báo và xem thông báo lỗi. Mỗi yêu cầu chỉ phân loại toàn ảnh vào danh mục 102 lớp; ứng dụng không định vị từng bông hoa hoặc nhận diện đồng thời nhiều loài.')
add_before(1913, 'Ứng dụng phục vụ demo học thuật trên máy tính cá nhân. Các yêu cầu được triển khai gồm giới hạn 10 MiB mỗi tệp, định dạng JPG/JPEG, PNG và WEBP, xử lý ảnh xám, ảnh có kênh alpha và thẻ xoay EXIF. Giới hạn giải mã là 30 triệu điểm ảnh để tránh sử dụng bộ nhớ quá mức. Đây là giới hạn kỹ thuật của bản demo, không phải tiêu chí đánh giá mô hình.')
add_before(1913, 'Về phi chức năng, mô hình và bảng nhãn được nạp một lần, giao diện sử dụng được trên màn hình rộng và màn hình hẹp, thông báo lỗi không tiết lộ chi tiết hệ thống. Kết quả cần nhất quán với hiện vật thực nghiệm theo ngưỡng sai lệch nhỏ hơn 10⁻⁴. Chưa đặt trước một cam kết thời gian phản hồi; mục 5.5 trình bày số đo thực tế thay cho việc chọn ngưỡng sau khi đo.')
add_before(1913, 'Người dùng truy cập trang chính, chọn ảnh rồi nhấn nút nhận diện. Khi tệp hợp lệ, hệ thống hiển thị kết quả. Khi ảnh có điểm thấp hơn một trong hai ngưỡng cảnh báo, kết quả Top-5 vẫn xuất hiện kèm lưu ý; cảnh báo không khẳng định chắc chắn ảnh thuộc hay không thuộc danh mục. Hình 5.1 mô tả các thao tác này.')
picture_before(1913, 'use_cases.png', 'Hình 5.1. Các chức năng của người dùng trong bản demo')
add_before(1913,'Nhóm đối chiếu yêu cầu với các hành vi có thể quan sát: tải ảnh đúng định dạng phải sinh năm kết quả có điểm giảm dần; Top-1 phải là phần tử đầu của Top-5; tên phải tra từ cùng chỉ số lớp, không tự suy ra bằng mã Oxford trừ một. Ảnh không hợp lệ phải trả lỗi và không giữ kết quả cũ trên giao diện. Với tệp có EXIF, hướng ảnh hiển thị và hướng ảnh suy luận phải thống nhất. Các tiêu chí này được kiểm tra ở mục 5.5.')
add_before(1913,'Ứng dụng phân biệt rõ thông tin còn thiếu với thông tin sai. Bảng tên hiện hành là nguồn để hiển thị, không phải bằng chứng định danh thực vật cho mọi lớp. Khi chưa có tên khoa học hoặc tên tiếng Việt đã xác minh, hệ thống giữ tên nguồn hoặc tên hiển thị được đề xuất và thêm tình trạng chưa xác minh. Cách xử lý này giúp bản demo có thể vận hành mà không tạo thêm tên hoa thiếu căn cứ.')
add_before(1916, 'Mã nguồn được tổ chức tại web/app.py (định tuyến và kiểm tra yêu cầu), web/inference.py (giải mã, suy luận và cảnh báo), web/model.py (mô hình và tiền xử lý), web/templates/index.html và web/static (giao diện). Không có tài khoản, cơ sở dữ liệu hoặc dịch vụ ngoài trong luồng nhận diện. Ảnh được xử lý trong bộ nhớ và không được lưu bởi endpoint /predict.')
add_before(1916, 'Các hiện vật triển khai ở artifacts gồm m2_seed42.keras, labels.json và thresholds.json. Bảng Excel tên_chuẩn.xlsx là nguồn biên soạn tên, được chuyển sang JSON để sử dụng trong web; bản cài đặt không đọc CSV ở mỗi yêu cầu. Tệp ngưỡng lưu SHA-256 của mô hình. Khi mã băm không khớp, chương trình dừng khởi động thay vì dùng nhầm ngưỡng.')
picture_before(1916,'architecture.png','Hình 5.2. Kiến trúc ứng dụng Flask và các hiện vật suy luận')
picture_before(1916,'sequence.png','Hình 5.3. Trình tự xử lý một yêu cầu nhận diện')
settext(1928, 'JSON: model_id, top1, top5, warning, message, scores {msp, energy}, timings_ms; mỗi nhãn có class_id, oxford_id và các trường tên')
settext(1932, 'JSON: status=ready, model_id, classes=102')
add_before(1933, 'Bảng 5.1 mô tả ba endpoint thực tế. /predict nhận trường image theo multipart/form-data; mã 200 cho kết quả, 400 cho thiếu tệp, đuôi không hỗ trợ hoặc dung lượng vượt giới hạn, 422 cho tệp không giải mã được và 500 cho lỗi nội bộ. Lỗi nội bộ được ghi ở máy chủ, còn trình duyệt chỉ nhận thông báo tổng quát. /health giúp kiểm tra mô hình đã nạp, không phải phép đo độ chính xác.')
add_before(1933,'Để chạy lại demo, nhóm cài các phiên bản trong requirements.txt vào môi trường Python riêng. Khi đã có artifacts, lệnh python -m web.app nạp mô hình và mở máy chủ tại 127.0.0.1:5000. Mặc định chỉ cho phép truy cập từ chính máy chạy; không tự mở ra Internet. Biến FLOWER_ARTIFACTS có thể chỉ tới bộ hiện vật tương thích khác, còn FLOWER_PORT xác định cổng chạy. Bản được kiểm tra trong chương này sử dụng hiện vật M2 seed 42 và cổng 5000.')
add_before(1933,'Khi cần tái dựng hiện vật từ hồ sơ gốc, tools/prepare_demo.py trích trọng số, bảng nhãn và tải bộ ảnh, sau đó tools/calibrate_demo.py khôi phục mô hình, đối chiếu logits và hiệu chỉnh ngưỡng. Tác vụ này độc lập với luồng tải ảnh của người dùng và không chạy lại huấn luyện. Nhật ký nguồn ghi mã băm checkpoint, danh sách lớp và revision dữ liệu tải hiện tại. Revision lịch sử chính xác của lần huấn luyện chưa được xác nhận, dù 8.189 nhãn tải lại đều khớp manifest và phép đối chiếu logits Test đạt ngưỡng yêu cầu.')
add_before(1933,'Môi trường đã được cài và chạy ở máy đo. Bước tạo môi trường gặp lỗi ensurepip và được hoàn tất bằng pip từ bên ngoài với tùy chọn --python; vì vậy chưa thể tuyên bố hướng dẫn đã nghiệm thu trên máy sạch. README lưu trình tự lệnh và lưu ý này. Tiêu chí bàn giao tiếp theo là một thành viên khác chạy được demo từ hiện vật đã đóng gói, không phải chỉ mở được trang HTML.')
add_before(1936, 'Mô hình M2 được khôi phục từ checkpoint A1 + FT3 seed 42 đã lưu. Không huấn luyện lại hoặc thay đổi kiến trúc trong quá trình xây dựng web. Mô hình trả 102 logits; Softmax được tính ở hậu xử lý. Hàm suy luận được đóng gói bằng tf.function với đầu vào cố định (1, 224, 224, 3), gọi với training=False và khóa một lượt suy luận tại một thời điểm. Các lớp tăng cường dữ liệu và Dropout không hoạt động ở chế độ suy luận.')
add_before(1936, 'Pipeline thực hiện đổi cỡ cạnh ngắn về 256, làm tròn kích thước, nội suy song tuyến và cắt giữa 224 × 224. Tensor float32 giữ miền [0,255]; không chia thêm cho 255 trước EfficientNet-B0. JPEG thông thường sử dụng bộ giải mã TensorFlow giống notebook. Với EXIF, ảnh xám hoặc alpha, Pillow chuẩn hóa hướng và màu; alpha được ghép nền trắng. Định dạng được xác minh từ nội dung ảnh, không chỉ dựa trên đuôi tệp.')
settext(1939,'1: if F rỗng, đuôi không thuộc {jpg, jpeg, png, webp}, hoặc |F| > 10 MiB then return lỗi 400')
settext(1940,'2: try xác minh nội dung ảnh; kiểm tra giới hạn điểm ảnh; xoay EXIF; chuyển RGB, ghép alpha lên nền trắng nếu cần')
settext(1951,f'Tính nhất quán được kiểm tra trên 30 ảnh Test, gồm 18 ảnh trong nhóm minh họa và 12 ảnh bổ sung. Top-5 qua HTTP khớp đúng thứ tự 30/30 ảnh với logits notebook TN4; sai lệch lớn nhất trên các điểm Top-5 là {delta:.9f}. Đối chiếu riêng toàn bộ 102 xác suất bằng mô hình đã xuất trong môi trường cục bộ có sai lệch lớn nhất {test["consistency"]["all_102_softmax_max_delta"]:.9f}. API phục vụ chỉ trả Top-5, vì vậy phép đo toàn bộ 102 điểm là kiểm tra cục bộ bổ sung, không được gọi là toàn bộ véc-tơ trả qua HTTP.')
add_before(1952, 'Trước kiểm thử web, việc khôi phục checkpoint được đối chiếu trên toàn bộ 819 ảnh Test: Top-1 và tập năm nhãn cao nhất đều khớp 819/819, sai lệch Softmax lớn nhất 0,000014782. Kết quả này xác minh tính tương thích checkpoint và tiền xử lý trên dữ liệu đã đối chiếu, không chứng minh độ chính xác trên mọi ảnh người dùng tải lên.')
add_before(1952, 'Luật cảnh báo dùng S_MSP = max Softmax và S_E = logsumexp(logits) với nhiệt độ T=1. S_E là điểm xếp hạng ngược dấu với năng lượng âm E trong lý thuyết; điểm cao hơn thiên về ID. Cảnh báo xuất hiện khi S_MSP < τ_MSP hoặc S_E < τ_E. Ngưỡng không phải ngưỡng FPR95 trên tập đánh giá.')
add_before(1952, 'Mỗi seed được hiệu chỉnh riêng bằng 819 ảnh ID Validation. Với luật đơn, ngưỡng là phân vị 5%; luật kết hợp dùng phân vị 2,5% cho từng điểm (nội suy tuyến tính), nhằm giới hạn tổng tỷ lệ từ chối ID Validation theo bất đẳng thức hợp. Bản demo dùng seed 42 với τ_MSP=0,654928148 và τ_E=2,038614273. Tập Test và OOD chỉ được dùng đánh giá sau khi cố định ngưỡng. Luật kết hợp được triển khai theo thiết kế góp ý, không được chọn vì tối ưu điểm trên Test.')
add_before(1952, 'So sánh ba seed ở ngưỡng cố định cho thấy luật kết hợp giữ lại ID Test 95,16 ± 0,70%, nhưng vẫn chấp nhận nhầm Near-OOD 39,33 ± 4,41% và Far-OOD 11,33 ± 4,81%; độ chính xác trên ID được chấp nhận là 97,69 ± 0,55%. MSP đơn chấp nhận Far-OOD thấp hơn, còn Energy đơn chấp nhận Near-OOD thấp hơn. Luật kết hợp không vượt cả hai luật đơn trên mọi tiêu chí. Các giá trị là trung bình ± độ lệch chuẩn mẫu qua ba seed, không phải khoảng tin cậy.')
add_before(1954, 'Giao diện gồm vùng tải ảnh và vùng kết quả. Hình 5.4 là trang khi chưa chọn ảnh; hướng dẫn ghi rõ định dạng và dung lượng. Nút nhận diện bị vô hiệu trong lúc gửi yêu cầu để hạn chế thao tác lặp. Sau khi chọn tệp, người dùng có thể kiểm tra ảnh xem trước trước khi nhận diện.')
picture_before(1954,'web_home.png','Hình 5.4. Trang chính của ứng dụng')
add_before(1954, 'Hình 5.5 trình bày ảnh image_00003.jpg và Top-5 qua ứng dụng. Nhãn dự đoán là pink primrose. Với tên tiếng Việt hoặc tên khoa học chưa được xác minh trong bảng nguồn, giao diện ghi rõ tình trạng thay vì tự bổ sung một tên. Điểm Softmax được gọi là điểm dự đoán, chưa phải xác suất đã hiệu chuẩn về mức độ đúng ngoài thực tế.')
picture_before(1954,'web_result.png','Hình 5.5. Kết quả Top-5 trên một ảnh thuộc tập Test')
add_before(1954, 'Hình 5.6 minh họa một ảnh máy bay trong tập Far-OOD có cảnh báo. Bộ phân loại vẫn sinh nhãn trong 102 lớp, nhưng thông báo yêu cầu thận trọng với kết quả. Đây là một ca kiểm thử hoạt động của luật; không thể suy ra mọi ảnh không phải hoa đều được cảnh báo từ hình minh họa này.')
picture_before(1954,'web_warning.png','Hình 5.6. Cảnh báo trên một ảnh không phải hoa')
add_before(1954, 'Hình 5.7 minh họa tệp văn bản đổi đuôi JPG. Backend trả 422, giao diện hiển thị lỗi và xóa kết quả cũ để tránh người dùng hiểu nhầm. Giao diện được kiểm tra ở kích thước 1360 × 960 và chiều rộng 390 pixel, không xuất hiện tràn ngang trong các trạng thái được thử. Chưa kiểm tra toàn bộ trình duyệt và thiết bị di động thực.')
picture_before(1954,'web_error.png','Hình 5.7. Thông báo lỗi khi nội dung tệp không phải ảnh')
for index, case in enumerate(test['cases']):
    settext(1965+index*5, f'HTTP {case["status"]}; ' + ('Top-5 hợp lệ' if case['status']==200 else 'Thông báo lỗi JSON') + ('; có cảnh báo' if case.get('warning') else ''))
    settext(1966+index*5,'Đạt' if case['passed'] else 'Chưa đạt')
settext(1973,'Ảnh JPEG gắn thẻ EXIF xoay')
settext(2003,'Tệp lớn hơn 10 MiB')
add_before(2012, 'Bảng 5.2 tổng hợp các ca kiểm thử được chạy bằng tests/check_demo.py qua HTTP localhost. Ảnh EXIF được so sánh với ảnh có cùng điểm ảnh đã xoay thủ công; hai danh sách Top-5 trùng nhau. Hai ca OOD dùng các ảnh cụ thể được lưu tên trong hồ sơ kiểm thử. Mười ca này kiểm tra chức năng, không thay thế phép đánh giá độ nhạy của cảnh báo trên toàn bộ tập OOD.')
add_before(2012,'Mỗi lần chạy lưu mã HTTP, trạng thái đạt, tên ảnh mẫu và các thông tin đối chiếu trong web_tests.json. Dữ liệu thời gian của từng yêu cầu nằm trong http_timings.json để có thể tính lại trung bình, trung vị và phân vị 95%. Kiểm thử trình duyệt được thực hiện riêng bằng Chrome không cửa sổ: tải trang, chọn ảnh, nhận Top-5, kiểm tra cảnh báo và thử tệp hỏng. Nhật ký không ghi lỗi JavaScript trong các luồng đã thử. Phạm vi kiểm tra chưa bao gồm khả năng sử dụng với mọi công cụ hỗ trợ tiếp cận.')
add_before(2012,'Hai ảnh OOD trong ca chức năng được chọn để kiểm tra nhánh cảnh báo đã biết từ điểm và ngưỡng lưu sẵn. Do đó tỷ lệ 2/2 ca minh họa có cảnh báo không được báo cáo như tỷ lệ phát hiện OOD. Khả năng cảnh báo được đánh giá riêng trên 300 ảnh Near-OOD và 300 ảnh Far-OOD cho mỗi seed tại Bảng 4.16. Đối với dữ liệu người dùng chưa biết nhãn, điểm Softmax cao vẫn có thể đi kèm dự đoán sai.')
settext(2012, 'Thời gian phía máy chủ được phân rã theo công thức (5.1). T_up ở đây là thời gian đọc trường multipart và nội dung tệp sau khi Flask nhận yêu cầu, không phải toàn bộ thời gian truyền qua mạng. T_dec gồm xác minh và giải mã bằng Pillow; với JPEG chuẩn, bước giải mã TensorFlow nằm trong phần T_pre để tái sử dụng đúng pipeline Test. T_inf đo gọi mô hình đến khi có logits; T_post đo Softmax, tra nhãn và dựng cấu trúc kết quả. T_resp là thời gian xử lý trong handler, chưa bao gồm truyền JSON và cập nhật trình duyệt.')
settext(2014, f'Độ nhất quán được kiểm tra theo tiêu chí (5.2). Trên Top-5 do API trả, Δ = {delta:.9f} < 10⁻⁴ và 30/30 danh sách trùng thứ tự. Kiểm tra toàn bộ 102 điểm trong mô hình cục bộ cho Δ = {test["consistency"]["all_102_softmax_max_delta"]:.9f}. Chưa trả toàn bộ 102 xác suất qua endpoint công khai.')
raw=json.loads((OUT/'http_timings.json').read_text())
summed=[r['receive']+r['decode'] for r in raw]
def percentile(values,q):
    values=sorted(values); pos=(len(values)-1)*q; lo=int(pos); return values[lo]+(values[min(lo+1,len(values)-1)]-values[lo])*(pos-lo)
stats=[{'mean':statistics.mean(summed),'median':statistics.median(summed),'p95':percentile(summed,.95)},bench['preprocess'],bench['inference'],bench['postprocess'],bench['server_total']]
for k,row in enumerate(stats):
    for j,key in enumerate(('mean','median','p95')):settext(2022+4*k+j,f'{row[key]:.3f}')
add_before(2042, f'Ngoài thời gian xử lý máy chủ trong Bảng 5.3, thời gian HTTP đo từ máy khách Python trên loopback có trung bình {bench["http_loopback_ms"]["mean"]:.3f} ms, trung vị {median:.3f} ms và phân vị 95% {bench["http_loopback_ms"]["p95"]:.3f} ms. Phép đo dùng một ảnh JPG cố định, 100 yêu cầu tuần tự sau 10 yêu cầu khởi động; mô hình đã nạp và tf.function đã khởi tạo. Không cộng các trung vị hoặc các phân vị thành phần để tính trung vị tổng.')
add_before(2042, 'Máy đo dùng Intel Core i5-1135G7 @ 2,40 GHz, 4 nhân/8 luồng và khoảng 15,8 GiB RAM, Windows 11 build 26200, Python 3.12.8, TensorFlow 2.21.0, Keras 3.13.2, Flask 3.1.2. TensorFlow chạy CPU với số luồng inter-op và intra-op ở chế độ mặc định tự động (giá trị cấu hình 0). Khách HTTP và máy chủ cùng máy; không có tải đồng thời được tạo trong phép đo.')
add_before(2042, f'Thời gian suy luận trung bình hiện tại là {bench["inference"]["mean"]:.3f} ms/ảnh, so với 43,654 ms/ảnh đã ghi tại Bảng 4.8. Hai phép đo khác môi trường, chế độ thực thi và giao thức; không dùng chênh lệch này để kết luận web tối ưu nhanh hơn thực nghiệm trước. Số đo hiện tại không bao gồm thời gian nạp checkpoint và không phải cam kết hiệu năng trên máy khác.')
settext(2043,f'Chương 5 đã tích hợp M2 A1 + FT3 seed 42 vào ứng dụng Flask, đạt 10/10 ca chức năng. Top-5 qua API khớp trên 30/30 ảnh, với sai lệch điểm lớn nhất {delta:.9f}. Trung vị phản hồi HTTP cục bộ là {median:.2f} ms. Kết quả đủ cho bản demo một người dùng trong điều kiện đã kiểm tra; vẫn cần đánh giá trên ảnh chụp thực tế, thiết bị khác và tên hoa chưa xác minh.')
settext(2047, f'Về MT1, nhóm sử dụng bộ chia phân tầng 80/10/10 cố định cho 8.189 ảnh, với 6.551 ảnh Train, 819 ảnh Validation và 819 ảnh Test. Rà dHash 64 bit ở khoảng cách Hamming không quá 5 phát hiện 6 cặp giao tập và được kiểm tra trực quan. Ba ảnh Test thuộc các cặp này được loại riêng trong phân tích độ nhạy; không thay số liệu chính hoặc huấn luyện lại. Kết quả không đồng nghĩa toàn bộ dữ liệu đã sạch ảnh gần trùng theo mọi tiêu chí.')
add_before(2048, 'Về MT2, số liệu trung bình ba seed của M2 trong báo cáo là Accuracy 95,97 ± 0,49%, MCA 95,53 ± 0,40%, Macro-F1 95,56 ± 0,40% và Top-5 Accuracy 99,76 ± 0,24%. Các chỉ số đáp ứng mục tiêu đã đặt trên bộ chia nghiên cứu. M2 ổn định hơn M1 trong ba lần chạy quan sát; M1 cao hơn M2 ở seed 42 và 52, còn M2 cao hơn ở seed 62. Khác biệt quy trình và quy tắc dừng của M1 seed 62 hạn chế kết luận nguyên nhân.')
add_before(2048, 'Về MT3, các kết quả theo lớp và ma trận nhầm lẫn cho phép nhận diện những lớp khó và cặp nhầm lẫn; các thí nghiệm ablation mô tả hiệu quả quan sát được của tăng cường dữ liệu và fine-tuning. Chưa dùng phép đo trực quan để khẳng định quan hệ nhân quả hoặc hiệu quả trên bộ dữ liệu khác. Một số nội dung kiểm chứng ở các góp ý chuyên môn tiếp theo vẫn cần được xử lý trước bản nộp.')
add_before(2048, 'Về MT4, Grad-CAM được phân tích định tính trên 18 ảnh; đánh giá theo mặt nạ chưa thực hiện. Ba luật MSP, Energy và kết hợp được hiệu chỉnh trên ID Validation riêng từng seed. Luật kết hợp giữ lại ID Test trung bình 95,16% và có độ chính xác 97,69% trên phần ID được chấp nhận, nhưng vẫn chấp nhận nhầm 39,33% Near-OOD và 11,33% Far-OOD. Vì vậy cảnh báo chỉ hỗ trợ người dùng thận trọng, chưa phải bộ xác nhận ngoài danh mục đáng tin cậy cho mọi ảnh.')
add_before(2048, f'Về MT5, nhóm đã có bản demo Flask tải ảnh, kiểm tra tệp, hiển thị tên theo bảng ánh xạ, Top-5 và cảnh báo. Mười ca chức năng đạt; Top-5 khớp trên 30 ảnh đối chiếu và trung vị HTTP localhost {median:.2f} ms. Tên khoa học hoặc tiếng Việt chưa xác minh được hiển thị rõ là thiếu. Chưa nghiệm thu trên máy của thành viên khác hoặc tập ảnh thực tế tại Việt Nam.')
settext(2049, 'Đóng góp của nhóm gồm hồ sơ so sánh bốn mô hình trên bộ chia cố định và ba seed, phân tích ablation A1/FT3, hiệu chỉnh ba luật cảnh báo trên Validation và bản demo có kiểm thử nhất quán cùng thời gian phản hồi. Đây là đóng góp về tổ chức thực nghiệm và tích hợp ứng dụng, không phải kiến trúc CNN mới. Hồ sơ bổ sung có kiểm định McNemar theo seed và phân tích độ nhạy ảnh gần trùng, với kết quả được giữ cả khi không ủng hộ mô hình chính.')
add_before(2050, 'McNemar hai phía chính xác cho M2–M1 cho p=0,1352 (seed 42), p=0,01535 (seed 52) và p≈1,24×10⁻⁷ (seed 62), chưa hiệu chỉnh đa kiểm định. Ở seed 52, chênh lệch nghiêng về M1; ở seed 62, chênh lệch nghiêng về M2. Không được diễn giải ba giá trị này thành bằng chứng M2 luôn tốt hơn M1 hoặc gộp ảnh lặp qua ba seed như các quan sát độc lập.')
settext(2051, 'Nghiên cứu mới dùng một bộ chia và ba seed; các chỉ số theo lớp có thể dao động do ít ảnh Test. Rà ảnh gần trùng mới áp dụng một cấu hình dHash và kiểm tra các cặp được phát hiện, chưa kiểm định trên ảnh gốc lịch sử theo revision huấn luyện đã xác nhận. Tập OOD còn hữu hạn, cảnh báo bỏ sót đáng kể một số nhóm. Grad-CAM mới định tính. Bản web chạy máy chủ Flask cục bộ cho demo, chưa có đo tải nhiều người dùng, triển khai Internet hoặc kiểm chứng đại diện trên ảnh chụp thực tế. Chưa hoàn tất toàn bộ các góp ý còn lại nên các kết luận cần tiếp tục đối chiếu trong lần hiệu chỉnh sau.')
settext(2053, 'Ưu tiên tiếp theo là hoàn tất các góp ý chuyên môn còn mở, xác minh nguồn và tên lớp còn thiếu, nghiệm thu bản demo trên máy khác và đánh giá thêm ảnh chụp thực tế. Các hướng nghiên cứu dài hạn có thể gồm đánh giá trên nhiều bộ chia, định lượng Grad-CAM theo mặt nạ và hiệu chuẩn xác suất. Những hướng này chưa được thực hiện và không phải chức năng của bản demo hiện tại.')
add_before(2054,'Đối với hồ sơ thực nghiệm, việc phát triển tiếp cần bắt đầu từ khả năng tái lập. Danh sách lớp, bộ chia, trọng số, ngưỡng và phiên bản mã phải được bàn giao thành một bộ tương thích. Các bảng còn thiếu bằng chứng trực tiếp cần tính từ log hoặc checkpoint tương ứng; nếu không có hiện vật thì ghi giới hạn, không suy ngược số liệu từ hình. Bộ hiện vật hiện tại đã có kiểm tra nhãn và suy luận, nhưng việc truy vết revision dữ liệu lịch sử vẫn cần được hoàn tất.')
add_before(2054,'Đối với ứng dụng, bước xác nhận tiếp theo là chạy lại trên máy của thành viên khác và thu thập một tập ảnh chụp thực tế có nhãn được kiểm tra. Cần giữ riêng dữ liệu dùng hiệu chỉnh với dữ liệu đánh giá, mô tả điều kiện chụp và ghi nhận cả trường hợp không cảnh báo nhưng dự đoán sai. Tên khoa học và tên tiếng Việt nên được bổ sung từ nguồn định danh phù hợp trước khi xem ứng dụng như một công cụ tra cứu hoàn chỉnh. Kết quả này sẽ giúp xác định giới hạn sử dụng thay vì chỉ dựa vào ảnh minh họa thành công.')
add_before(2054,'Đối với cảnh báo, kết quả hiện tại cho thấy sự đánh đổi giữa giữ lại ảnh thuộc danh mục và hạn chế chấp nhận nhầm ảnh ngoài danh mục. Nếu điều chỉnh luật hoặc ngưỡng trong nghiên cứu tiếp theo, cần công bố trước dữ liệu hiệu chỉnh, tiêu chí lựa chọn và phép đánh giá độc lập. Không chọn ngưỡng mới dựa trên các ảnh đã dùng để báo cáo rồi gọi đó là cải thiện tổng quát. Hiệu chuẩn xác suất và đánh giá nhiều bộ chia chỉ được xem là hướng nghiên cứu, chưa phải kết quả của khóa luận này.')
add_before(2054,'Trong phạm vi nghiên cứu, sản phẩm đã nối được checkpoint thực nghiệm với một luồng nhận diện web có thể chạy và kiểm tra. Giá trị sử dụng của bản demo nằm ở việc hiển thị kết quả cùng các giới hạn đã biết: danh mục 102 lớp, tên chưa xác minh, cảnh báo còn bỏ sót và điều kiện đo cục bộ. Các kết quả bổ sung cho phép nhóm trình bày minh bạch hơn về khả năng và hạn chế của mô hình trước khi mở rộng phạm vi ứng dụng.')

# Request Word to refresh fields when opened; this does not itself compute page numbers.
for number in (1917,1957,2017):
    element=original[number-1]
    while element is not None and element.tag!=qn('w:tbl'):element=element.getparent()
    if element is not None:
        rows=element.findall(qn('w:tr'))
        for index,row in enumerate(rows):
            props=row.find(qn('w:trPr'))
            if props is None:props=OxmlElement('w:trPr');row.insert(0,props)
            props.append(OxmlElement('w:cantSplit'))
            if index==0:props.append(OxmlElement('w:tblHeader'))
settings=doc.settings.element
field=settings.find(qn('w:updateFields'))
if field is None:field=OxmlElement('w:updateFields');settings.append(field)
field.set(qn('w:val'),'true')
# The completed chapter's equations must not retain the supervisor's blue color.
for number in (2013,2015):
    for color in original[number-1].iter(qn('w:color')):color.set(qn('w:val'),'000000')
doc.save(TARGET)
# Structural evidence and editable text mirror for review.
saved=Document(TARGET)
in_chapter=False
for p in saved.paragraphs:
    if p.text.startswith('CHƯƠNG 5 '):in_chapter=True
    if in_chapter and p.text=='TÀI LIỆU THAM KHẢO':break
    if in_chapter and p.text:chapter_markdown.append(p.text)
(ROOT/'docs/NOI_DUNG_CHUONG_5_VA_KET_LUAN.md').write_text('# Nội dung Chương 5 và Kết luận\n\nBản văn để đối chiếu với bản Word làm việc; bảng và hình đầy đủ nằm trong Word và hồ sơ kết quả. Chưa thay thế bản nộp đã nghiệm thu phân trang.\n\n'+'\n\n'.join(chapter_markdown)+'\n',encoding='utf8')
audit={'source':str(SOURCE),'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'output':str(TARGET),'paragraphs':len(saved.paragraphs),'tables':len(saved.tables),'pictures':len(saved.inline_shapes),'word_fields_updated':False,'layout_verified':False}
(OUT/'report_edit_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
print(TARGET)
