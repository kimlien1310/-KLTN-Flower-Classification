from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader
import sys,json,re,hashlib,unicodedata
O=Path(__file__).resolve().parent;R=O.parents[1];sys.path.insert(0,str(R/'outputs/p1_review'))
from merge_field_caches import fields,q,N
N=N|{'m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
v=sys.argv[1];assert v in ['50','51']
names={'49':'49_BaoCaoKLTN_KhacPhuc_P1.docx','50':'50_BaoCaoKLTN_HoanThien_G24.docx','51':'51_BaoCaoKLTN_RaSoat_P2.docx'}
a,b=[ZipFile(R/names[k]) for k in [str(int(v)-1),v]];x,y=[E.fromstring(z.read('word/document.xml')) for z in [a,b]]
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
def norm(t):return re.sub(r'[^\w]','',unicodedata.normalize('NFKC',t)).lower()
def colored(tree,c):return [tx(p) for p in tree.xpath('.//w:body//w:p',namespaces=N) if p.xpath('.//w:color[@w:val=$c]',namespaces=N,c=c)]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
result={'version':v,'base_sha256':digest(R/names[str(int(v)-1)]),'output_sha256':digest(R/names[v]),'formulas':len(y.xpath('.//m:oMath',namespaces=N)),'tables':len(y.xpath('.//w:tbl',namespaces=N)),'media_changed':[n for n in a.namelist() if n.startswith('word/media/') and a.read(n)!=b.read(n)]}
assert result['formulas']==34 and result['tables']==47
assert [E.tostring(e) for e in x.xpath('.//m:oMath',namespaces=N)]==[E.tostring(e) for e in y.xpath('.//m:oMath',namespaces=N)]
assert x.xpath('.//w:instrText/text()',namespaces=N)==y.xpath('.//w:instrText/text()',namespaces=N)
assert x.xpath('.//w:fldSimple/@w:instr',namespaces=N)==y.xpath('.//w:fldSimple/@w:instr',namespaces=N)
assert x.xpath('.//w:bookmarkStart/@w:name',namespaces=N)==y.xpath('.//w:bookmarkStart/@w:name',namespaces=N)
assert [E.tostring(e) for e in x.xpath('.//w:sectPr',namespaces=N)]==[E.tostring(e) for e in y.xpath('.//w:sectPr',namespaces=N)]
for color,count in [('FF0000',89),('0070C0',23)]:assert colored(x,color)==colored(y,color) and len(colored(y,color))==count
result['red_paragraphs']=89;result['blue_paragraphs']=23;result['colors_exactly_preserved']=True
ta,tb=[t.xpath('.//w:tbl',namespaces=N) for t in [x,y]]
for i,(t,u) in enumerate(zip(ta,tb)):
 if v=='50' and i==46:
  for ra,rb in zip(t.findall('w:tr',N),u.findall('w:tr',N)):
   for j,(ca,cb) in enumerate(zip(ra.findall('w:tc',N),rb.findall('w:tc',N))):
    if j!=3:assert tx(ca)==tx(cb),(i,j)
 else:assert tx(t)==tx(u),i
bookmarks={e.get(q('name')):e for e in y.xpath('.//w:bookmarkStart',namespaces=N)}
starts=y.xpath('.//w:bookmarkStart/@w:id',namespaces=N);ends=y.xpath('.//w:bookmarkEnd/@w:id',namespaces=N)
assert len(starts)==len(set(starts))==len(bookmarks) and sorted(starts)==sorted(ends)
refs=[f for f in fields(y) if re.match(r'\s*(REF|PAGEREF)\s',f['code'])];assert len(refs)==265
assert sum(bool(re.match(r'\s*REF\s',f['code'])) for f in refs)==51
assert all(f['text'] and not f['begin'].get(q('fldLock')) for f in refs)
assert all(re.match(r'\s*(?:REF|PAGEREF)\s+([^\s\\]+)',f['code'])[1] in bookmarks for f in refs)
assert all(e.get(q('anchor')) in bookmarks for e in y.xpath('.//w:hyperlink[@w:anchor]',namespaces=N))
assert [(f['code'],f['text']) for f in fields(x) if re.match(r'\s*REF\s',f['code'])]==[(f['code'],f['text']) for f in refs if re.match(r'\s*REF\s',f['code'])]
pdf_path=O/('51_review_final.pdf' if v=='51' else '50_review.pdf')
pdf=PdfReader(pdf_path);pg=[p.extract_text()or'' for p in pdf.pages];np=list(map(norm,pg))
errors=[i+1 for i,t in enumerate(pg) if re.search(r'Lỗi!|Error!|Không tìm thấy nguồn tham chiếu|Reference source not found',t,re.I)];assert not errors
checks=[]
for f in refs:
 kind,target=re.match(r'\s*(REF|PAGEREF)\s+([^\s\\]+)',f['code']).groups()
 if kind=='REF':assert f['text']=='.'.join(target.split('_')[1:]);continue
 p=bookmarks[target]
 while p is not None and p.tag!=q('p'):p=p.getparent()
 label=tx(p);key=norm(label)
 if target.startswith('Truoc_'):
  hits=[i+1 for i in range(min(25,len(pg))) if key in np[i] and re.search(r'(?m)^'+re.escape(label)+r'\s*$',pg[i])]
  hits=[h for h in hits if re.search(r'(?m)^[ivxlcdm]+\s*$',pg[h-1])]
  assert len(hits)==1,(target,hits)
  roman=re.findall(r'(?m)^([ivxlcdm]+)\s*$',pg[hits[0]-1]);assert f['text'] in roman,(label,f['text'],roman)
 else:
  hits=[i+1 for i,t in enumerate(np) if i>=24 and key[:100] in t]
  if len(hits)>1:hits=[i for i in hits if key in np[i-1]]
  if label=='TÀI LIỆU THAM KHẢO':hits=[i for i in hits if re.search(r'\nTÀI LIỆU THAM KHẢO\s*\n',pg[i-1][:220])]
  assert len(hits)==1,(target,label,hits)
  mat=re.search(r'Đinh Thị Kim Liên\s*[–−-]\s*Nguyễn Thị Kiều Anh\s+(\d+)',pg[hits[0]-1]);assert mat and mat[1]==f['text'],(label,f['text'],hits)
 checks.append({'target':target,'label':label,'value':f['text'],'physical_page':hits[0]})
result.update({'REF':51,'PAGEREF':214,'missing_targets':0,'locked_fields':0,'empty_results':0,'physical_pages':len(pg),'pdf_errors':errors,'pagechecks':checks,'all_pagerefs_verified':len(checks)==214})
result['first_three_pagerefs']=[c for c in checks if c['target'].startswith('Truoc_')]
result['appendix_refs']=[c for c in checks if c['label'].startswith('PHỤ LỤC A') or c['label'].startswith('Bảng A.1')]
(O/(v+'_verification.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
(O/(v+'_pdf_text.json')).write_text(json.dumps(pg,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:val for k,val in result.items() if k!='pagechecks'},ensure_ascii=False,indent=2))
