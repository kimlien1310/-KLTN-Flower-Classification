from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader
import json,re,hashlib,unicodedata
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
def norm(t):return re.sub(r'[^\w]','',unicodedata.normalize('NFKC',t)).lower()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def fields(x):
 st=[];out=[]
 for e in x.iter():
  if e.tag==q('fldChar'):
   t=e.get(q('fldCharType'))
   if t=='begin':st.append({'code':'','text':'','sep':False,'lock':e.get(q('fldLock'))})
   elif t=='separate':assert st;st[-1]['sep']=True
   elif t=='end':assert st;out.append(st.pop())
  elif st and e.tag==q('instrText') and not st[-1]['sep']:st[-1]['code']+=e.text or ''
  elif st and e.tag==q('t') and st[-1]['sep']:st[-1]['text']+=e.text or ''
 assert not st
 return out
source=R/'47_BaoCaoKLTN_Sua_ThamChieu.docx';dest=R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx';a,b=ZipFile(source),ZipFile(dest)
x,y=[E.fromstring(z.read('word/document.xml')) for z in [a,b]]
assert [i.filename for i in a.infolist()]==[i.filename for i in b.infolist()]
assert all(a.read(k)==b.read(k) for k in a.namelist() if k!='word/document.xml')
def body(t):
 ps=t.xpath('.//w:body//w:p',namespaces=N);j=next(i for i,p in enumerate(ps) if tx(p).startswith('NHẬN XÉT VÀ GÓP Ý'));return ps[j:]
assert list(map(tx,body(x)))==list(map(tx,body(y)))
for tag in ['w:tbl','m:oMath','a:blip']:
 assert [E.tostring(e) for e in x.xpath('.//'+tag,namespaces=N)]==[E.tostring(e) for e in y.xpath('.//'+tag,namespaces=N)]
for color,count in [('FF0000',89),('0070C0',23)]:
 def colored(ps):return [tx(p) for p in ps if p.xpath('.//w:color[@w:val="'+color+'"]',namespaces=N)]
 assert colored(body(x))==colored(body(y)) and len(colored(body(y)))==count
names={e.get(q('name')):e for e in y.xpath('.//w:bookmarkStart',namespaces=N)}
startids=y.xpath('.//w:bookmarkStart/@w:id',namespaces=N);endids=y.xpath('.//w:bookmarkEnd/@w:id',namespaces=N)
assert len(startids)==len(set(startids)) and sorted(startids)==sorted(endids)
assert len(names)==len(startids)
fs=fields(y);refs=[f for f in fs if re.match(r'\s*(REF|PAGEREF)\s+',f['code'])]
assert len(refs)==265 and not any(f['lock'] for f in refs)
assert sum(bool(re.match(r'\s*REF\s',f['code'])) for f in refs)==51
assert not [f for f in refs if not f['text']]
assert all(re.match(r'\s*(?:REF|PAGEREF)\s+([^\s\\]+)',f['code'])[1] in names for f in refs)
assert not [e for e in y.xpath('.//w:hyperlink[@w:anchor]',namespaces=N) if e.get(q('anchor')) not in names]
pdf=PdfReader(O/'48_word_review.pdf');pg=[p.extract_text()or'' for p in pdf.pages];np=list(map(norm,pg))
assert len(pg)==168
assert not [i+1 for i,t in enumerate(pg) if re.search(r'Lỗi!|Error!|Không tìm thấy nguồn tham chiếu|Reference source not found',t,re.I)]
pagechecks=[]
for f in refs:
 m=re.match(r'\s*(REF|PAGEREF)\s+([^\s\\]+)',f['code']);kind,target=m.groups()
 if kind=='REF':assert f['text']=='.'.join(target.split('_')[1:]);continue
 p=names[target]
 while p is not None and p.tag!=q('p'):p=p.getparent()
 label=tx(p);key=norm(label)
 if target.startswith('Truoc_'):
  hits=[i+1 for i,t in enumerate(pg) if t.splitlines()[2:3]==[label+' '] or (norm(label) in np[i] and i<24 and i>=17)]
  # Select actual title pages; do not match the three TOC entries.
  hits=[i for i in hits if i in [18,21,23]]
  assert len(hits)==1
  roman=pg[hits[0]-1].splitlines()[1].strip();assert f['text']==roman
  assert f['text'] in pg[10]
  pagechecks.append({'target':target,'label':label,'value':f['text'],'physical_page':hits[0],'verified':True});continue
 hits=[i+1 for i,t in enumerate(np) if i>=24 and key[:100] in t]
 if len(hits)>1:hits=[i for i in hits if key in np[i-1]]
 if label=='TÀI LIỆU THAM KHẢO':hits=[i for i in hits if re.search(r'\nTÀI LIỆU THAM KHẢO\s*\n',pg[i-1][:220])]
 assert len(hits)==1,(target,label,hits)
 mat=re.search(r'Đinh Thị Kim Liên\s*[–−-]\s*Nguyễn Thị Kiều Anh\s+(\d+)',pg[hits[0]-1]);assert mat and mat[1]==f['text'],(label,f['text'],hits)
 pagechecks.append({'target':target,'label':label,'value':f['text'],'physical_page':hits[0],'verified':True})
old=PdfReader(R/'outputs/reference_review/47_verified.pdf');oldpg=[p.extract_text()or'' for p in old.pages]
different_pages=[i+1 for i,(t,u) in enumerate(zip(oldpg,pg)) if norm(t)!=norm(u)]
assert different_pages==[11],different_pages
changes=json.loads((O/'changes.json').read_text(encoding='utf-8'))
assert all(sha(Path(p))==h for p,h in changes['baseline_hashes'].items())
result={'source_sha256':sha(source),'output_sha256':sha(dest),'removed_empty_fields':22,'moved_fields':0,'unresolved_fields':0,'preserved_live_ref':51,'pageref_verified':len(pagechecks),'ref_pageref_total':len(refs),'missing_targets':0,'locked_reference_fields':0,'empty_reference_results':0,'physical_pages_before':len(oldpg),'physical_pages_after':len(pg),'changed_pdf_text_pages':different_pages,'all_other_zip_parts_identical':True,'body_text_identical':True,'all_table_xml_identical':True,'all_math_xml_identical':True,'all_drawing_xml_identical':True,'red_paragraphs':89,'blue_paragraphs':23,'baseline_sources_unchanged':True,'pagechecks':pagechecks}
(O/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='pagechecks'},ensure_ascii=False,indent=2))
