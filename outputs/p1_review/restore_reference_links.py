"""Preserve live bibliography links and bookmark ranges after text normalization."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import re,json
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
D=R/'49_BaoCaoKLTN_KhacPhuc_P1.docx';z=ZipFile(D)
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main';REL='http://schemas.openxmlformats.org/package/2006/relationships';RN='http://schemas.openxmlformats.org/officeDocument/2006/relationships';N={'w':W}
def q(t):return '{'+W+'}'+t
x=E.fromstring(z.read('word/document.xml'));rels=E.fromstring(z.read('word/_rels/document.xml.rels'))
targets={e.get('Target'):e.get('Id') for e in rels if e.get('Type','').endswith('/hyperlink')}
used=set(e.get('Id') for e in rels);nextid=max(int(s[3:]) for s in used if re.match('rId[0-9]+$',s))+1
count=0
for p in x.xpath('.//w:body//w:p',namespaces=N):
 text=''.join(p.xpath('.//w:t/text()',namespaces=N))
 if not re.match(r'^\[\d+\]',text):continue
 # Keep the original bibliography bookmark spanning its entire reference.
 for end in p.findall(q('bookmarkEnd')):p.remove(end);p.append(end)
 for r in list(p.findall(q('r'))):
  t=r.find(q('t'))
  if t is None or not t.text:continue
  matches=list(re.finditer(r'https?://\S+',t.text))
  if not matches:continue
  fragments=[];offset=0
  def clone(value):
   a=deepcopy(r);a.find(q('t')).text=value;return a
  for mat in matches:
   url=mat[0].rstrip('.;');end=mat.start()+len(url)
   if mat.start()>offset:fragments.append(clone(t.text[offset:mat.start()]))
   if url not in targets:
    rid='rId'+str(nextid);nextid+=1;targets[url]=rid
    e=E.SubElement(rels,'{'+REL+'}Relationship');e.set('Id',rid);e.set('Type',RN+'/hyperlink');e.set('Target',url);e.set('TargetMode','External')
   h=E.Element(q('hyperlink'));h.set('{'+RN+'}id',targets[url]);h.set(q('history'),'1')
   rr=clone(url);props=rr.find(q('rPr'))
   if props is None:props=E.Element(q('rPr'));rr.insert(0,props)
   co=props.find(q('color'))
   if co is None:co=E.SubElement(props,q('color'))
   co.set(q('val'),'176589');h.append(rr);fragments.append(h);count+=1;offset=end
  if offset<len(t.text):fragments.append(clone(t.text[offset:]))
  at=p.index(r);p.remove(r)
  for j,a in enumerate(fragments):p.insert(at+j,a)
 assert ''.join(p.xpath('.//w:t/text()',namespaces=N))==text
assert count==106,count
tmp=O/'49_Prepared.docx';assert not tmp.exists()
with ZipFile(tmp,'w',ZIP_DEFLATED) as out:
 for info in z.infolist():
  data=E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/document.xml' else E.tostring(rels,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/_rels/document.xml.rels' else z.read(info.filename)
  out.writestr(info,data)
D.write_bytes(tmp.read_bytes());(O/'49_KiemTra_Word.docx').write_bytes(tmp.read_bytes())
print('106 active bibliography URL links retained; citation bookmarks span complete reference entries.')
