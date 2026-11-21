from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader
import re,json,hashlib,unicodedata
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
def norm(t):return re.sub(r'[^\w]','',unicodedata.normalize('NFKC',t)).lower()
x=E.fromstring(ZipFile(O/'47_KiemTra_Cuoi.docx').read('word/document.xml'))
pdf=PdfReader(O/'47_verified.pdf');pages=[p.extract_text()or'' for p in pdf.pages];np=[norm(t) for t in pages]
names={b.get(q('name')):b for b in x.xpath('.//w:bookmarkStart',namespaces=N)}
stack=[];fs=[]
for e in x.iter():
 if e.tag==q('fldChar'):
  typ=e.get(q('fldCharType'))
  if typ=='begin':stack.append({'code':'','text':'','sep':False,'locked':bool(e.get(q('fldLock')))})
  elif typ=='separate' and stack:stack[-1]['sep']=True
  elif typ=='end' and stack:fs.append(stack.pop())
 elif stack and e.tag==q('instrText') and not stack[-1]['sep']:stack[-1]['code']+=e.text or ''
 elif stack and e.tag==q('t') and stack[-1]['sep']:stack[-1]['text']+=e.text or ''
refs=[];pagechecks=[]
for f in fs:
 m=re.match(r'\s*(REF|PAGEREF)\s+([^\s\\]+)',f['code'])
 if not m:continue
 kind,name=m.groups();f.update(kind=kind,target=name,exists=name in names);refs.append(f)
 if kind!='PAGEREF' or name not in names:continue
 b=names[name];p=b
 while p is not None and p.tag!=q('p'):p=p.getparent()
 label=tx(p) if p is not None else ''
 key=norm(label)[:100]
 hits=[i+1 for i,t in enumerate(np) if i>=24 and key and key in t]
 if len(hits)>1:
  full=norm(label);hits=[i for i in hits if full in np[i-1]]
 footer=[]
 for i in hits:
  mat=re.search(r'Đinh Thị Kim Liên\s*[–−-]\s*Nguyễn Thị Kiều Anh\s+(\d+)',pages[i-1]);footer.append(mat[1] if mat else None)
 pagechecks.append({'target':name,'label':label,'cached_page':f['text'],'physical_pages':hits,'printed_pages':footer,'verified':len(hits)==1 and footer==[f['text']]})
custom=[f for f in refs if not f['target'].startswith('_Toc')]
assert len(custom)==73 and sum(f['locked'] for f in custom)==22
assert not [f for f in refs if not f['exists']]
assert not [f for f in custom if not f['locked'] and f['text']!='.'.join(f['target'].split('_')[1:])]
errors=[i+1 for i,t in enumerate(pages) if re.search(r'Lỗi!|Error!|Không tìm thấy nguồn tham chiếu|Reference source not found',t,re.I)]
assert not errors
assert any('Hình 4.12 (b).' in t for t in pages)
assert any('Hình 4.13 (b).' in t for t in pages)
assert not any('ảnh kiểm thử7' in t for t in pages)
inv=json.loads((O/'reference_inventory.json').read_text(encoding='utf-8'))
locations=[]
for row in inv['inventory']:
 key=norm(row['context'])[:100];hits=[i+1 for i,t in enumerate(np) if i>=24 and key in t]
 locations.append({'id':row['id'],'physical_pages':hits})
result={'physical_pages':len(pages),'missing_bookmark_occurrences':sum(not f['exists'] for f in refs),'ref_pageref_total':len(refs),'custom_ref_total':len(custom),'verified_live_custom':51,'pending_locked_custom':22,'pdf_error_pages':errors,'pagecheck_verified':sum(v['verified'] for v in pagechecks),'pagecheck_total':len(pagechecks),'pagechecks':pagechecks,'locations':locations}
(O/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['pagechecks','locations']},ensure_ascii=False))
print('Unverified PAGEREF',json.dumps([v for v in pagechecks if not v['verified']],ensure_ascii=False)[:9000])
for i,t in enumerate(pages,1):
 if i<25 or any(s in t for s in ['Phép đo thời gian suy luận chạy','Bảng 4.7. Kiểm định','Hình 4.12 (b).','Hình 4.13 (b).','3 ảnh/lớp:','ngưỡng MSP đơn lần lượt']):
  print('PAGE',i,t[:55].replace('\n',' / '))
