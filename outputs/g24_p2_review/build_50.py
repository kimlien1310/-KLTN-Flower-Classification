from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json,re,hashlib
O=Path(__file__).resolve().parent;R=O.parents[1]
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
S=R/'49_BaoCaoKLTN_KhacPhuc_P1.docx';D=R/'50_BaoCaoKLTN_HoanThien_G24.docx';assert not D.exists()
z=ZipFile(S);x=E.fromstring(z.read('word/document.xml'));rels=E.fromstring(z.read('word/_rels/document.xml.rels'));before=deepcopy(x)
rel_ns='http://schemas.openxmlformats.org/package/2006/relationships'
def rid(url):
 for e in rels:
  if e.get('Target')==url and e.get('TargetMode')=='External':return e.get('Id')
 i=max(int(e.get('Id')[3:]) for e in rels if re.fullmatch('rId[0-9]+',e.get('Id')))+1
 E.SubElement(rels,'{'+rel_ns+'}Relationship',Id=f'rId{i}',Type=N['r']+'/hyperlink',Target=url,TargetMode='External');return f'rId{i}'
changes=[]
def replace(p,text):
 assert not p.xpath('.//w:fldChar|.//w:fldSimple|.//m:oMath|.//w:drawing|.//w:commentRangeStart',namespaces=N)
 old=tx(p);pr=p.find('w:r/w:rPr',N);pr=deepcopy(pr) if pr is not None else None
 starts=[deepcopy(t) for t in p.xpath('.//w:bookmarkStart',namespaces=N)];ends=[deepcopy(t) for t in p.xpath('.//w:bookmarkEnd',namespaces=N)]
 for c in list(p):
  if c.tag!=q('pPr'):p.remove(c)
 for c in starts:p.append(c)
 def run(txt,link=False):
  r=E.Element(q('r'))
  if pr is not None:r.append(deepcopy(pr))
  if link:
   rp=r.find(q('rPr'))
   if rp is None:rp=E.SubElement(r,q('rPr'))
   E.SubElement(rp,q('rStyle'),{q('val'):'Siuktni'})
  t=E.SubElement(r,q('t'));t.text=txt;t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');return r
 pos=0
 for m in re.finditer(r'https?://\S+',text):
  url=m[0].rstrip(';.,');stop=m.start()+len(url)
  if m.start()>pos:p.append(run(text[pos:m.start()]))
  h=E.SubElement(p,q('hyperlink'),{'{'+N['r']+'}id':rid(url)});h.append(run(url,True));pos=stop
 if pos<len(text):p.append(run(text[pos:]))
 for c in ends:p.append(c)
 assert tx(p)==text
 changes.append({'type':'reference','before':old,'after':text})
ps=x.xpath('.//w:body//w:p',namespaces=N)
for p in ps:
 old=tx(p)
 if old.startswith('[50] '):replace(p,old.replace('“Plant Finder”','“Oenothera speciosa – Plant Finder”').replace('15/11/2026','21/11/2026'))
 elif old.startswith('[63] '):replace(p,'[63] Royal Horticultural Society, “Cirsium vulgare – spear thistle,” RHS Plant Profile. [Online]. Available: https://www.rhs.org.uk/plants/3847/cirsium-vulgare/details. [Accessed: 21/11/2026].')
 elif old.startswith('[77] '):replace(p,old.replace('no. 05(126), 2021','no. 05(126), pp. 7–13, 2021').replace('/tc1_3.pdf','/tc2_3.pdf').replace('15/11/2026','21/11/2026'))
 elif old.startswith('[84] '):replace(p,old.replace('University of California Botanical Garden at Berkeley,','S. Warsh,').replace('California”. [Online].','California,” UC Botanical Garden at Berkeley, May 30, 2025. [Online].').replace('15/11/2026','21/11/2026'))
assert len(changes)==4
url_changes={
 'https://collections.rhs.org.uk/view/92492/cirsium-vulgare?limit=12&offset=39&q=must%2Cmetadata.Genus.en.keyword%2Cterm%2CCirsium':'https://www.rhs.org.uk/plants/3847/cirsium-vulgare/details',
 'https://tapchi.vaas.vn/sites/tapchi.vaas.vn/files/tapchi/2021-10/tc1_3.pdf':'https://tapchi.vaas.vn/sites/tapchi.vaas.vn/files/tapchi/2021-10/tc2_3.pdf',
 'https://vafs.gov.vn/wp-content/uploads/sites/2/2014/07/Nong-Van-Duy_Thanh-phan-loai...-chi-Do-quyen.pdf':'https://vjfs.vafs.gov.vn/js/article/download/115/105'
}
lookup={e.get('Id'):e.get('Target') for e in rels}
app=x.xpath('.//w:tbl',namespaces=N)[-1]
for h in app.xpath('.//w:hyperlink[@r:id]',namespaces=N):
 old=lookup[h.get('{'+N['r']+'}id')]
 if old in url_changes:
  h.set('{'+N['r']+'}id',rid(url_changes[old]));label=tx(h)
  if label=='RHS Collections':
   ns=h.xpath('.//w:t',namespaces=N);assert len(ns)==1;ns[0].text='RHS Plants'
  changes.append({'type':'appendix_source_hyperlink','label_before':label,'label_after':tx(h),'before':old,'after':url_changes[old]})
assert len(changes)==7
for tag in ['m:oMath','w:instrText','w:fldSimple','w:bookmarkStart']:
 if tag=='w:bookmarkStart':assert before.xpath('.//w:bookmarkStart/@w:name',namespaces=N)==x.xpath('.//w:bookmarkStart/@w:name',namespaces=N)
 else:assert [E.tostring(e) for e in before.xpath('.//'+tag,namespaces=N)]==[E.tostring(e) for e in x.xpath('.//'+tag,namespaces=N)]
for color in ['FF0000','0070C0']:
 def colored(tree):return [tx(p) for p in tree.xpath('.//w:body//w:p',namespaces=N) if p.xpath('.//w:color[@w:val=$c]',namespaces=N,c=color)]
 assert colored(before)==colored(x)
with ZipFile(D,'w',ZIP_DEFLATED) as out:
 for info in z.infolist():
  data=E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/document.xml' else E.tostring(rels,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/_rels/document.xml.rels' else z.read(info.filename)
  out.writestr(info,data)
(O/'50_Prepared.docx').write_bytes(D.read_bytes());(O/'50_Check.docx').write_bytes(D.read_bytes())
(O/'changes_50.json').write_text(json.dumps({'base_sha256':hashlib.sha256(S.read_bytes()).hexdigest(),'changes':changes,'red_action':'All89 red paragraphs retained','blue_action':'All23 blue paragraphs retained','G24_status':'Source verification expanded; global closure pending unresolved evidence list'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Created50 from49:4bibliography entries,3Appendix source links. Research names/numbers and colors preserved.')
