from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,hashlib,re
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
inv=json.loads((O/'reference_inventory.json').read_text(encoding='utf-8'));v=json.loads((O/'verification.json').read_text(encoding='utf-8'))
for row in inv['inventory']:
 if row['target']=='Bang_4_1':row['cache46']='';row['action']='Di chuyển REF rỗng vào số 4.1 đã có trong câu dẫn Bảng 4.1.'
(O/'reference_inventory.json').write_text(json.dumps(inv,ensure_ascii=False,indent=2),encoding='utf-8')
source=R/'46_BaoCaoKLTN_KeThua_G07_G10_KhacPhuc_P0.docx'
assert hashlib.sha256(source.read_bytes()).hexdigest()==inv['source_sha256']
dest=R/'47_BaoCaoKLTN_Sua_ThamChieu.docx'
dest.write_bytes((O/'47_KiemTra_Cuoi.docx').read_bytes())
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
za,zb=ZipFile(source),ZipFile(dest)
a,b=[E.fromstring(z.read('word/document.xml')) for z in [za,zb]]
def body(x):
 ps=x.xpath('.//w:body//w:p',namespaces=N);i=next(i for i,p in enumerate(ps) if tx(p).startswith('NHẬN XÉT VÀ GÓP Ý'));return ps[i:]
assert [tx(p) for p in body(a)]==[tx(p) for p in body(b)]
def canonical(e):return (e.tag,tuple(sorted(e.attrib.items())),e.text,tuple(canonical(c) for c in e))
assert [canonical(e) for e in a.xpath('.//m:oMath',namespaces=N)]==[canonical(e) for e in b.xpath('.//m:oMath',namespaces=N)]
for tag in ['w:tbl','a:blip']:assert len(a.xpath('.//'+tag,namespaces=N))==len(b.xpath('.//'+tag,namespaces=N))
for color in ['FF0000','0070C0']:
 def cp(x):return [tx(p) for p in body(x) if p.xpath('.//w:color[@w:val="'+color+'"]',namespaces=N)]
 assert cp(a)==cp(b)
for name in za.namelist():
 if name.startswith('word/media/') and not name.endswith('/'):assert za.read(name)==zb.read(name)
loc={r['id']:r['physical_pages'] for r in v['locations']}
def esc(t):return t.replace('|','\\|').replace('\n',' ')
def page(row):return ', '.join(map(str,loc[row['id']])) or 'Xem đoạn định vị'
def mdrow(vals):return '| '+' | '.join(esc(str(t)) for t in vals)+' |'
lines=['# Kết quả sửa bookmark và trường tham chiếu bản 47','',
'Ngày rà soát: 21/11/2026. Bản nền: [bản 46](46_BaoCaoKLTN_KeThua_G07_G10_KhacPhuc_P0.docx). Bản bàn giao: [bản 47](47_BaoCaoKLTN_Sua_ThamChieu.docx). Bản 46 không bị ghi đè.','',
'## 1. Kết quả và giới hạn','',
'Đã kiểm kê lại đúng **73 trường REF tới 32 tên bookmark thiếu** trên bản 46. Trong nhóm lỗi này không có PAGEREF; PAGEREF của mục lục/danh mục được kiểm tra riêng. Đã phục hồi 32 bookmark tại số chú thích của đúng bảng/hình, giữ nguyên SEQ tự động và mã REF. **51 lượt tham chiếu đủ căn cứ đã được kiểm tra hoạt động sau cập nhật bằng Microsoft Word.**','',
'**Còn 22 trường REF rỗng chưa được nghiệm thu về ý nghĩa dẫn chiếu.** Chúng cùng ghi `REF Bang_4_4 \\h`, không có kết quả hiển thị và nằm cuối đoạn không có câu dẫn tương ứng. Đã giữ nguyên mã trường, giữ kết quả rỗng và đặt `fldLock` riêng cho 22 trường này. Việc tạm khóa ngăn F9 tự chèn `4.4` vào cuối các đoạn số liệu; không phải chuyển trường thành chữ tĩnh hoặc xác nhận đích dẫn chiếu đã đúng. Không mở khóa hàng loạt khi chưa quyết định vị trí/cách dẫn. Xem §4.','',
'Sau sửa, **0 trường còn trỏ tới tên bookmark không tồn tại**; bản dựng Word không có thông báo “Lỗi! Không tìm thấy nguồn tham chiếu.” hoặc “Error! Reference source not found.”. Con số 0 này mô tả tính toàn vẹn bookmark, **không đồng nghĩa cả 73 lượt đã hoàn tất về ngữ nghĩa**.','',
'Ba số trang tĩnh ở đầu mục lục vẫn sai sau phân trang; đã ghi cụ thể ở §6 và chưa sửa chúng trong lượt này. G04 vẫn mở; chưa thực hiện P1/P2/G51 trở đi.','',
'| Hạng mục | Trước sửa | Sau sửa |','| --- | ---: | ---: |',
'| Lượt REF thiếu bookmark | 73 | 0 |','| Tên bookmark đích thiếu | 32 | 0 |','| Lượt được kiểm chứng hoạt động và đúng số đích | — | 51 |','| Trường rỗng cần nhóm quyết định, tạm khóa | 22 | 22 |','| PAGEREF đã đối chiếu với trang đối tượng đích | — | 211/211 |','',
'## 2. Cách xác định và sửa đích','',
'Đối chiếu từng câu dẫn, kết quả cache, tên trường và chú thích thật trong thân bài. Chỉ chọn chú thích đúng kiểu Table Caption/Figure Caption và đúng trường SEQ theo chương; không dùng dòng cùng tên trong danh mục làm đích. Bookmark bao quanh phần số chương và SEQ, ví dụ `4.` + SEQ `12` → `4.12`, để REF không bị rút thành `12` và không lấy cả câu chú thích. Mỗi bookmark mới có ID riêng và điểm kết thúc tương ứng.','',
'Một trường hợp sửa vị trí có căn cứ: tại đoạn mở đầu §3.5.1, câu đã ghi “Bảng 4.1 trình bày cấu hình thực nghiệm” bằng chữ tĩnh nhưng trường REF rỗng nằm cuối đoạn. Đã đưa chính trường đó vào vị trí số `4.1`, giữ nguyên câu chữ. Nhóm 51 gồm 50 trường vốn có kết quả hiển thị và trường Bảng 4.1 vừa đặt lại đúng vị trí.','',
'### 2.1. Danh sách 32 đối tượng đích','',
'P46 là thứ tự đoạn `w:p` trong thân tài liệu 46, tính cả đoạn trong bảng; đây là mốc kỹ thuật cố định để truy vết, không phải số trang.','',
'| Bookmark | P46 của chú thích | Chú thích đối tượng thực tế |','| --- | ---: | --- |']
for t in inv['targets']:lines.append(mdrow([t['name'],t['p'],t['caption']]))
lines+=['','## 3. Kiểm kê đầy đủ 73 lượt trường','',
'Mã R001–R073 theo thứ tự xuất hiện trong bản 46. “Hoạt động” là REF được Word tính lại đúng số đối tượng; “Chờ xem xét” là trường rỗng còn khóa. Cột trang là **trang vật lý PDF bản 47**, gồm cả bìa và phần đầu, khác số in ở chân trang. Ngữ cảnh đầy đủ của mọi dòng nằm trong [hồ sơ JSON](outputs/reference_review/reference_inventory.json).','',
'| Mã | P46 | Mục | Trường đích | Cache bản 46 | Trang vật lý 47 | Trạng thái |','| --- | ---: | --- | --- | --- | --- | --- |']
for row in inv['inventory']:lines.append(mdrow([row['id'],row['p46'],row['section'],row['target'],row['cache46'] or '(rỗng)',page(row),'Chờ xem xét; khóa tạm' if row['status']=='pending_empty_locked' else 'Hoạt động; đúng số đích']))
lines+=['','## 4. Danh sách cần nhóm xem xét','',
'**Không tự gán thêm Bảng 4.4 cho 22 đoạn dưới đây.** Tên đích trong mã trường tồn tại trở lại, nhưng chưa chứng minh đây là một dẫn chiếu mà người viết thực sự muốn hiển thị. Đề nghị nhóm chọn: xóa trường rỗng nếu là dấu vết sao chép; hoặc bổ sung câu dẫn và chuyển trường vào vị trí thích hợp sau khi xác nhận đích. Nội dung nghiên cứu của các đoạn hiện được giữ nguyên.','',
'| Mã | Vị trí P46 / mục | Nguyên văn đoạn có trường rỗng ở cuối |','| --- | --- | --- |']
for row in inv['inventory']:
 if row['status']=='pending_empty_locked':lines.append(mdrow([row['id'],str(row['p46'])+' / '+row['section'],row['context']]))
lines+=['','Nhóm này gồm 19 trường trong danh sách phân bố lớp ở §3.2.2, hai trường trong các đoạn chú giải kết quả §4.2.1 và một trường trong đoạn ngưỡng cảnh báo §4.5.4. Không có số liệu nào bị xóa hay thay đổi.','',
'## 5. Kiểm tra bằng Microsoft Word','',
'1. Tạo bản sao kiểm tra riêng từ 47 tại `outputs/reference_review/47_KiemTra_Truong.docx`, mở bằng Microsoft Word.','2. Chọn toàn bộ và F9; cập nhật toàn bộ ba trường TOC: mục lục, danh mục hình, danh mục bảng. Sau phân trang, cập nhật số trang lần nữa và lưu bản sao.','3. Đối chiếu 51 REF hoạt động: đúng các số đích, gồm Hình 4.12(b) và 4.13(b). 22 trường rỗng vẫn khóa, không xuất hiện số thừa.','4. Đối chiếu 211 PAGEREF với tiêu đề/chú thích đích và số chân trang trên PDF. 210 trường khớp tự động theo văn bản và số trang; trường Tài liệu tham khảo được kiểm tra riêng tại trang vật lý 136 / số in 112 vì cụm từ này cũng xuất hiện trong góp ý. Kết quả: 211/211 khớp.','5. Rà chuỗi báo lỗi trên toàn bộ 168 trang PDF: 0 trang có thông báo lỗi tham chiếu.','',
'Khi cập nhật, phát hiện trường SEQ của chú thích **Bảng 4.7** nằm sau toàn câu, trong khi số `4.7` đã được gõ sẵn. F9 làm hiện thêm `7` sau chữ “kiểm thử”. Đã đưa SEQ vào đúng vị trí số 7 trong `Bảng 4.7`, giữ SEQ hoạt động, giữ nguyên tên và nội dung bảng; đồng bộ cache dòng danh mục tương ứng. Đã mở lại bản kiểm tra cuối và xuất PDF để xác nhận không còn số 7 thừa.','',
'Word chuẩn hóa một số ký tự toán học khi lưu bản kiểm tra. Để bảo toàn công thức, bản cuối lấy lại nguyên cấu trúc 34 OMML từ bản trước cập nhật; không thay đổi công thức nghiên cứu. Sau bước này đã mở lại trong Word và dựng PDF kiểm tra cuối; không lưu thay đổi chuẩn hóa toán học từ Word vào bản bàn giao.','',
'Hồ sơ kiểm tra: [verification.json](outputs/reference_review/verification.json); PDF và PNG nội bộ tại `outputs/reference_review/`. Đã xem ảnh 21 trang vật lý: **11–22, 63–64, 83, 94, 106, 108, 113, 136, 149**, gồm toàn bộ mục lục/danh mục, danh sách lớp, §3.8, chú thích 4.7, hai chú thích Grad-CAM phần b, đoạn ngưỡng và trang đầu Phụ lục A. Đây là kiểm tra bố cục trong phạm vi sửa tham chiếu, **không phải nghiệm thu mọi trang của bản nộp cuối**.','',
'## 6. Mục lục và danh mục còn gì sai','',
'### 6.1. Ba số trang tĩnh chưa được cập nhật','',
'Ba dòng đầu mục lục dùng HYPERLINK với số trang gõ sẵn, không phải PAGEREF. F9 không thể tự tính lại các số đó. Đã xác minh đích thật; chưa thay cấu trúc ba dòng này trong lượt sửa nhóm trường lỗi.','',
'| Dòng ở trang vật lý 11 | Đang ghi | Số in thực tế trong PDF 47 | Trang vật lý đích |','| --- | --- | --- | ---: |','| Danh mục hình ảnh | xii | xv | 18 |','| Danh mục bảng biểu | xiv | xviii | 21 |','| Danh mục các thuật ngữ viết tắt | xv | xx | 23 |','',
'Đây là **ba sai lệch số trang còn mở, không phải ba bookmark bị thiếu**. Hướng xử lý tiếp: chuyển phần số trang của từng dòng thành PAGEREF đến đúng bookmark đã có, rồi cập nhật/kiểm tra lại trước bản nộp.','',
'### 6.2. Những điểm đã kiểm tra và giới hạn','',
'- Mục lục có Chương 5, Kết luận và Phụ lục A. Phụ lục A và Bảng A.1 cùng dẫn số in **125**, trang vật lý **149**; không còn thiếu số trang tại các mục này.','- Danh mục hình có 35 mục chú thích chính, không nhân đôi các phần (b) của Hình 4.12/4.13. Danh mục bảng có 36 mục bảng nghiên cứu/phụ lục; bảng góp ý GV.1/GV.2 không được tự đưa thêm vào danh mục.','- Các mục dài vẫn có xuống dòng theo định dạng kế thừa. Chưa chỉnh thụt lề hay giãn dòng hàng loạt; G04 và nghiệm thu bố cục cuối tiếp tục mở.','',
'## 7. Ảnh hưởng đến phân trang và bảo toàn','',
'Bản dựng P0 của 46 có 171 trang vật lý; bản dựng kiểm tra cuối 47 có **168 trang vật lý**, giảm 3 trang. Hai bản dựng khác trạng thái cập nhật trường/danh mục, nên không quy toàn bộ chênh lệch cho việc thêm bookmark và không dùng 168 làm số trang nộp cuối. Bản 47 đã cập nhật ba TOC và bỏ các chuỗi lỗi tham chiếu khi hiển thị. Số in phần chính bắt đầu từ 1 ở trang vật lý 25; Chương 1 bắt đầu số in 5 tại trang vật lý 29; Phụ lục A bắt đầu số in 125 tại trang vật lý 149.','',
'Các kiểm tra bảo toàn đã đạt:','',
'- Toàn bộ chuỗi văn bản thân báo cáo từ khối góp ý đến hết Phụ lục A khớp bản 46, kể cả các số liệu. Chỉ vị trí field/nguồn số tham chiếu được sửa; nội dung hiển thị nghiên cứu không bị viết lại.','- Nội dung 47 bảng giữ nguyên; hình nhúng giữ nguyên byte, 40 lượt ảnh nhúng không đổi. Không thay dữ liệu thực nghiệm.','- 34 công thức OMML giữ nguyên cây cấu trúc, ký tự và thuộc tính so với bản nền.','- 89 đoạn có chữ đỏ FF0000 và 23 đoạn có chữ xanh 0070C0 giữ nguyên nội dung và nhóm màu. Không thực hiện làm sạch G04 cuối cùng.','- Bản 46 giữ nguyên mã băm. Các phần field/cache, TOC, bookmark và thông tin gói do Word lưu có thay đổi ở bản mới; không khẳng định mọi ZIP part của bản 47 giống bản 46.','- Chỉ chạy mã xử lý/kiểm tra tài liệu, xuất PDF/PNG; không chạy suy luận, HTTP, thực nghiệm, huấn luyện, không thay checkpoint hoặc dữ liệu.','',
'### Mã băm SHA-256','',f'- Bản 46: `{hashlib.sha256(source.read_bytes()).hexdigest()}`.',f'- Bản 47: `{hashlib.sha256(dest.read_bytes()).hexdigest()}`.','',
'## 8. Trạng thái bàn giao','',
'**Đã hoàn thành phần sửa có đủ căn cứ và kiểm tra Word.** Chưa đóng toàn bộ hạng mục tham chiếu vì còn 22 trường rỗng cần nhóm quyết định và ba số trang tĩnh còn sai. Không xóa các góp ý đỏ/xanh hoặc đánh dấu G04 hoàn thành. Dừng tại đây để nhóm kiểm tra bản 47; chưa chuyển sang P1, P2 hoặc G51 trở đi.','']
# Verify actual caption counts rather than assuming document history.
captions=[]
for p in b.xpath('.//w:body//w:p',namespaces=N):
 if p.xpath('.//w:instrText[contains(text(),"PAGEREF")]',namespaces=N):continue
 t=tx(p)
 if re.match(r'^(Hình|Bảng) (?:[1-5]|A)\.\d+\.',t):captions.append(t)
counts={'figures':sum(t.startswith('Hình ') for t in captions),'tables':sum(t.startswith('Bảng ') for t in captions)}
print('Caption counts',counts)
assert counts=={'figures':35,'tables':36},counts
(R/'KET_QUA_SUA_THAM_CHIEU.md').write_text('\n'.join(lines),encoding='utf-8')
print('Delivered',dest.name,'and KET_QUA_SUA_THAM_CHIEU.md')

