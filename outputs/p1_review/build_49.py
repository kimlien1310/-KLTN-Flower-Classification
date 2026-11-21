from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json,re,hashlib
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
S=R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx';D=R/'49_BaoCaoKLTN_KhacPhuc_P1.docx'
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
z=ZipFile(S);x=E.fromstring(z.read('word/document.xml'));before=deepcopy(x);ps=x.xpath('.//w:body//w:p',namespaces=N)
g14=json.loads((O/'g14_verification.json').read_text(encoding='utf-8'));assert not g14['class_count_mismatches']
g16=json.loads((O/'g16_table_4_10_verification.json').read_text(encoding='utf-8'));assert g16['all_match']
orig=E.fromstring(ZipFile('C:/Users/dinhl/Downloads/40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx').read('word/document.xml'))
redsrc=[p for p in orig.xpath('.//w:body//w:p',namespaces=N) if p.xpath('.//w:color[@w:val="FF0000"]',namespaces=N)]
changes=[]
def set_text(p,value):
 assert not p.xpath('.//m:oMath|.//w:fldChar|.//w:fldSimple|.//w:drawing',namespaces=N)
 fmt=p.find(q('r'));props=deepcopy(fmt.find(q('rPr'))) if fmt is not None and fmt.find(q('rPr')) is not None else None
 for c in list(p):
  if c.tag in [q('r'),q('hyperlink')]:p.remove(c)
 r=E.Element(q('r'))
 if props is not None:r.append(props)
 t=E.SubElement(r,q('t'));t.text=value;p.append(r)

p=next(p for p in ps if tx(p).startswith('Sau khi loại ba ảnh Test, số ảnh còn lại được thống kê'))
old=tx(p);new='Trong phép đánh giá bổ sung, nhóm bỏ qua ba mã ảnh Test 1676, 4737 và 5191 đã xác định qua rà dHash; bộ Test gốc gồm 819 ảnh vẫn được giữ nguyên. Đối chiếu manifest và bộ chia đã lưu xác nhận tập đánh giá bổ sung có 816 ảnh, còn đủ 102 class_id. Phân bố dưới đây được thống kê theo class_id (chỉ số đầu ra 0–101, ánh xạ tại Phụ lục A); mỗi dòng liệt kê các lớp có cùng số ảnh.'
set_text(p,new);changes.append({'type':'body_text','G':'G14','location':'§3.2.2, trước danh sách số ảnh từng lớp','before':old,'after':new,'evidence':'g14_verification.json; g14_class_counts.csv'})

# Remove only G14, now fully evidenced. Retain completed umbrella reminders
# G07/G10/G20 until final review; their completion is explicit in the status log.
g14comment=next(p for p in x.xpath('.//w:p',namespaces=N) if tx(p)==tx(redsrc[13]))
changes.append({'type':'red_removed','G':'G14','text':tx(g14comment),'reason':'All mandatory G14 components now documented, including 102 class counts.'});g14comment.getparent().remove(g14comment)

# G13 contains a deferred optional rerun. Restore its exact original paragraph,
# previously absent, to avoid silently deleting the optional work item.
assert not any(tx(p)==tx(redsrc[12]) for p in x.xpath('.//w:p',namespaces=N))
anchor=next(p for p in x.xpath('.//w:p',namespaces=N) if tx(p)==tx(redsrc[9]));restored=deepcopy(redsrc[12])
assert not restored.xpath('.//w:bookmarkStart|.//w:bookmarkEnd|.//w:drawing',namespaces=N)
anchor.getparent().insert(anchor.getparent().index(anchor)+1,restored)
changes.append({'type':'red_restored','G':'G13','text':tx(restored),'reason':'Keep exact mixed mandatory/optional comment; mandatory checks inherited, optional M1 seed62 rerun deferred.'})

# Reference metadata corrections use primary evidence read in this run.
checked=json.loads((O/'reference_source_checks.json').read_text(encoding='utf-8'));verified={r['reference'] for r in checked['sources'] if r['status'].startswith('verified')}
author_replacements={
 6:'X. Q. Trần and Đ. H. Vũ',7:'Đ. T. Nguyễn and T. T. Thái',55:'Đ. H. Nguyễn, T. H. Nguyễn, and P. A. Bùi',65:'T. T. M. Phạm',67:'V. H. Đỗ, V. H. Hoàng, and T. H. Đàm',74:'M. S. Võ, H. B. Phạm, and T. H. Lê',77:'T. H. N. Nguyễn, T. H. N. Bùi, T. H. Bùi, and V. Đ. Đặng',82:'T. H. Đinh and T. H. Nguyễn',83:'T. T. M. Phùng',85:'V. D. Nông et al.',86:'T. D. Nguyễn, Q. B. Nguyễn, V. N. Phạm, and V. S. Đặng',87:'Đ. T. Trần, V. V. Nguyễn, and Q. Đ. Bùi',89:'T. N. H. Trần',90:'T. C. Nguyễn, M. C. Nguyễn, N. T. N. Lê, and A. T. Nguyễn',93:'V. Đ. Nguyễn, X. Q. Vũ, and N. K. Ngô'}
refchanges=[]
for p in ps:
 original=tx(p);mat=re.match(r'^\[(\d+)\] (.*)',original)
 if not mat:continue
 number=int(mat[1]);text=mat[2]
 urls=re.findall(r'https?://\S+',text);urls=[u.rstrip('.') for u in urls]
 if number==85:urls=['https://vjfs.vafs.gov.vn/js/article/download/115/105']
 access=re.search(r'Truy cập (\d+/\d+/\d+)\.',text)
 date='21/11/2026' if number in verified else access[1] if access else None
 text=re.sub(r'https?://\S+','',text)
 text=re.sub(r'Truy cập \d+/\d+/\d+\.','',text)
 text=text.replace('Hồ sơ đối chiếu ở Phụ lục A:','').strip()
 text=re.sub(r'\s+',' ',text).strip()
 if number in author_replacements:
  start=text.index('“');text=author_replacements[number]+', '+text[start:]
 else:text=text.replace(' và cộng sự',' et al.').replace(' và ',' and ')
 if number==83:text=text.rstrip('. ')+', 2017.'
 if number==85:text=re.sub(r'Tạp chí Khoa học Lâm nghiệp, số 2, 2014\.', 'Tạp chí Khoa học Lâm nghiệp, số 2, tr. 3334–3342, 2014.',text)
 if number==89:text=text.replace('số 18, 2022','số 18, tr. 44–57, 2022')
 if number==90:
  # Primary publisher lists all four authors, preserving the original title.
  pass
 # Consistent IEEE descriptors; retain actual titles in their original language.
 text=text.replace('”,',',”').replace('tập ','vol. ').replace('số ','no. ').replace('tr. ','pp. ')
 # Restore the ordinary word "số" inside quoted document titles if transformed.
 if '“' in text and '”' in text:
  a,b=text.index('“'),text.index('”');text=text[:a]+text[a:b].replace('no. ','số ')+text[b:]
 text=text.rstrip('. ')+'.'
 # Preserve titles verbatim: IEEE author/volume formatting must not replace
 # Vietnamese words inside the quoted original title.
 original_title=re.search('\u201c(.*?)\u201d',original)
 new_title=re.search('\u201c(.*?)\u201d',text)
 if original_title and new_title:
  correct=original_title[1].rstrip(',')+(',' if new_title[1].endswith(',') else '')
  text=text[:new_title.start(1)]+correct+text[new_title.end(1):]
 if urls:text+=' [Online]. Available: '+'; '.join(urls)+'.'
 if date:text+=' [Accessed: '+date+'].'
 newtext=f'[{number}] '+text
 set_text(p,newtext)
 # Italicize the journal/proceedings name only, without changing text.
 # Multiple runs are safe here: no fields or bookmark ranges are removed.
 match=re.search(r'”\s+([^,]+), (?=(?:vol\.|no\.|pp\.))',newtext)
 if match:
  pos1,pos2=match.start(1),match.end(1);r=p.find(q('r'));r.find(q('t')).text=newtext[:pos1]
  middle=deepcopy(r);middle.find(q('t')).text=newtext[pos1:pos2];pr=middle.find(q('rPr'))
  if pr is None:pr=E.Element(q('rPr'));middle.insert(0,pr)
  E.SubElement(pr,q('i'));p.append(middle);tail=deepcopy(r);tail.find(q('t')).text=newtext[pos2:];p.append(tail)
 for t in p.xpath('.//w:t',namespaces=N):t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 refchanges.append({'number':number,'before':original,'after':tx(p),'online_reverified':number in verified,'metadata_correction':number in [83,85,89,90]})
assert len(refchanges)==93
# Research tables/math/images and all preexisting bookmark names are untouched.
for tag in ['w:tbl','m:oMath','a:blip']:
 assert [E.tostring(e) for e in x.xpath('.//'+tag,namespaces=N)]==[E.tostring(e) for e in before.xpath('.//'+tag,namespaces=N)]
assert x.xpath('.//w:bookmarkStart/@w:name',namespaces=N)==before.xpath('.//w:bookmarkStart/@w:name',namespaces=N)
assert x.xpath('.//w:instrText/text()',namespaces=N)==before.xpath('.//w:instrText/text()',namespaces=N)
assert x.xpath('.//w:fldSimple/@w:instr',namespaces=N)==before.xpath('.//w:fldSimple/@w:instr',namespaces=N)
assert not D.exists()
with ZipFile(D,'w',ZIP_DEFLATED) as out:
 for info in z.infolist():out.writestr(info,E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/document.xml' else z.read(info.filename))
(O/'49_KiemTra_Word.docx').write_bytes(D.read_bytes())
(O/'document_changes.json').write_text(json.dumps({'changes':changes,'reference_changes':refchanges,'scope':'P1 G01-G50 only','blue_action':'all 23 existing blue paragraphs retained unchanged','reference_50_status':'content not independently reverified; retained HT5 red comment','source_sha256':hashlib.sha256(S.read_bytes()).hexdigest()},ensure_ascii=False,indent=2),encoding='utf-8')
print('Created 49 from 48. G14 clarified; 93 references normalized, metadata for83/85/89/90 corrected from primary sources; optional G13 restored; all tables, math, media, bookmarks, REF/PAGEREF/SEQ codes preserved.')
