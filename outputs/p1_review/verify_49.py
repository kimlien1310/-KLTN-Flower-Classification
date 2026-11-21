from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader
from collections import Counter
import json,re,hashlib,unicodedata
from merge_field_caches import fields
O=Path(__file__).resolve().parent;R=O.parents[1]
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
def norm(t):return re.sub(r'[^\w]','',unicodedata.normalize('NFKC',t)).lower()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
a=ZipFile(R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx');b=ZipFile(R/'49_BaoCaoKLTN_KhacPhuc_P1.docx')
x,y=[E.fromstring(z.read('word/document.xml')) for z in [a,b]]
result={'base_sha256':sha(R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx'),'output_sha256':sha(R/'49_BaoCaoKLTN_KhacPhuc_P1.docx')}
result['zip_parts_changed']=[n for n in a.namelist() if a.read(n)!=b.read(n)]
assert set(result['zip_parts_changed'])<={'word/document.xml','word/_rels/document.xml.rels'}
for tag,label in [('w:tbl','tables'),('m:oMath','OMML_formulas'),('a:blip','drawing_blips')]:
 aa=[E.tostring(e) for e in x.xpath('.//'+tag,namespaces=N)];bb=[E.tostring(e) for e in y.xpath('.//'+tag,namespaces=N)]
 assert aa==bb,label
 result[label]={'count':len(bb),'exact_xml_preserved':True}
for attr in ['.//w:instrText/text()','.//w:fldSimple/@w:instr','.//w:bookmarkStart/@w:name']:
 assert x.xpath(attr,namespaces=N)==y.xpath(attr,namespaces=N),attr
names={e.get(q('name')):e for e in y.xpath('.//w:bookmarkStart',namespaces=N)}
starts=y.xpath('.//w:bookmarkStart/@w:id',namespaces=N);ends=y.xpath('.//w:bookmarkEnd/@w:id',namespaces=N)
assert len(starts)==len(set(starts))==len(names) and sorted(starts)==sorted(ends)
refs=[f for f in fields(y) if re.match(r'\s*(REF|PAGEREF)\s',f['code'])]
assert len(refs)==265 and sum(bool(re.match(r'\s*REF\s',f['code'])) for f in refs)==51
assert all(f['text'] and not f['begin'].get(q('fldLock')) for f in refs)
assert all(re.match(r'\s*(?:REF|PAGEREF)\s+([^\s\\]+)',f['code'])[1] in names for f in refs)
assert all(e.get(q('anchor')) in names for e in y.xpath('.//w:hyperlink[@w:anchor]',namespaces=N))
assert [(f['code'],f['text']) for f in fields(x) if re.match(r'\s*REF\s',f['code'])]==[(f['code'],f['text']) for f in refs if re.match(r'\s*REF\s',f['code'])]
result['fields']={'REF':51,'PAGEREF':214,'missing_targets':0,'locked':0,'empty_results':0,'instructions_and_bookmarks_preserved':True}
changes=json.loads((O/'document_changes.json').read_text(encoding='utf-8'))
actual_refs={int(m[1]):tx(p) for p in y.xpath('.//w:body//w:p',namespaces=N) if (m:=re.match(r'^\[(\d+)\] ',tx(p)))}
assert len(actual_refs)==93
for r in changes['reference_changes']:
 assert actual_refs[r['number']]==r['after'],r['number']
 assert [t.rstrip(',') for t in re.findall('\u201c(.*?)\u201d',r['before'])]==[t.rstrip(',') for t in re.findall('\u201c(.*?)\u201d',r['after'])],r['number']
result['bibliography']={'entries':93,'original_titles_preserved':True,'matches_change_log':True}
def colored(z,color):return [tx(p) for p in z.xpath('.//w:body//w:p',namespaces=N) if p.xpath('.//w:color[@w:val=$c]',namespaces=N,c=color)]
oldred=Counter(colored(x,'FF0000'));newred=Counter(colored(y,'FF0000'))
removed=[c['text'] for c in changes['changes'] if c['type']=='red_removed'];restored=[c['text'] for c in changes['changes'] if c['type']=='red_restored']
assert oldred-newred==Counter(removed) and newred-oldred==Counter(restored)
assert colored(x,'0070C0')==colored(y,'0070C0')
original=E.fromstring(ZipFile('C:/Users/dinhl/Downloads/40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx').read('word/document.xml'))
originalred=colored(original,'FF0000');assert len(originalred)==113
remaining=[f'G{i:02}' for i,t in enumerate(originalred,1) if i<=50 and t in newred]
# The repeated string "0" also occurs in G53. Locate G49 in its actual
# Chapter 5 budget row rather than declaring it red by text membership.
row=next(r for r in y.xpath('.//w:tr',namespaces=N) if r.xpath('./w:tc//w:t[text()="Chương 5 (mới)"]',namespaces=N))
assert not row.xpath('./w:tc[2]//w:color[@w:val="FF0000"]',namespaces=N)
remaining.remove('G49')
result['colors']={'red_before':sum(oldred.values()),'red_after':sum(newred.values()),'removed_G':['G14'],'restored_G':['G13'],'blue_unchanged':len(colored(y,'0070C0')),'remaining_G01_G50':remaining,'G49_context_checked':'Chapter 5 historical 0 remains black; red 0 elsewhere is not G49'}
result['hyperlinks']={'before':len(x.xpath('.//w:hyperlink',namespaces=N)),'after':len(y.xpath('.//w:hyperlink',namespaces=N))};assert result['hyperlinks']['before']==result['hyperlinks']['after']
pdf=PdfReader(O/'49_word_review_final.pdf');pg=[p.extract_text()or'' for p in pdf.pages];np=list(map(norm,pg))
assert not [i+1 for i,t in enumerate(pg) if re.search(r'Lỗi!|Error!|Không tìm thấy nguồn tham chiếu|Reference source not found',t,re.I)]
result['physical_pages']=len(pg);checks=[];unresolved=[]
for f in refs:
 m=re.match(r'\s*(REF|PAGEREF)\s+([^\s\\]+)',f['code']);kind,target=m.groups()
 if kind=='REF':assert f['text']=='.'.join(target.split('_')[1:]);continue
 p=names[target]
 while p is not None and p.tag!=q('p'):p=p.getparent()
 label=tx(p);key=norm(label)
 if target.startswith('Truoc_'):
  hits=[i+1 for i in [17,20,22] if key in np[i]]
  assert len(hits)==1,(target,hits)
  roman=pg[hits[0]-1].splitlines()[1].strip();assert f['text']==roman
  checks.append({'target':target,'label':label,'value':f['text'],'physical_page':hits[0]});continue
 hits=[i+1 for i,t in enumerate(np) if i>=24 and key[:100] in t]
 if len(hits)>1:hits=[i for i in hits if key in np[i-1]]
 if label=='TÀI LIỆU THAM KHẢO':hits=[i for i in hits if re.search(r'\nTÀI LIỆU THAM KHẢO\s*\n',pg[i-1][:220])]
 if len(hits)!=1:unresolved.append({'target':target,'label':label,'hits':hits});continue
 mat=re.search(r'Đinh Thị Kim Liên\s*[–−-]\s*Nguyễn Thị Kiều Anh\s+(\d+)',pg[hits[0]-1]);assert mat and mat[1]==f['text'],(label,f['text'],hits)
 checks.append({'target':target,'label':label,'value':f['text'],'physical_page':hits[0]})
result['pagechecks']=checks;result['unresolved_pagechecks']=unresolved
chapters=[]
for i,t in enumerate(pg):
 if i<25:continue
 for name in ['CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ','CHƯƠNG 2 CƠ SỞ LÝ THUYẾT','CHƯƠNG 3 DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU','CHƯƠNG 4 THỰC NGHIỆM VÀ PHÂN TÍCH KẾT QUẢ','CHƯƠNG 5 XÂY DỰNG VÀ KIỂM THỬ ỨNG DỤNG WEB','KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN','TÀI LIỆU THAM KHẢO']:
  if norm(name) in norm(t[:430]):
   m=re.search(r'Đinh Thị Kim Liên\s*[–−-]\s*Nguyễn Thị Kiều Anh\s+(\d+)',t)
   if m:chapters.append({'name':name,'physical_page':i+1,'printed_page':int(m[1])})
result['chapter_starts']=chapters
(O/'verification_49.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
(O/'pdf_text.json').write_text(json.dumps(pg,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['pagechecks']},ensure_ascii=False,indent=2))
