from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
import json,re
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
D=R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def fields(x):
 st=[];out=[]
 for e in x.iter():
  if e.tag==q('fldChar'):
   typ=e.get(q('fldCharType'))
   if typ=='begin':st.append({'begin':e,'code':'','text':'','nodes':[],'sep':False})
   elif typ=='separate' and st:st[-1]['sep']=True
   elif typ=='end' and st:out.append(st.pop())
  elif st and e.tag==q('instrText') and not st[-1]['sep']:st[-1]['code']+=e.text or ''
  elif st and e.tag==q('t') and st[-1]['sep']:st[-1]['text']+=e.text or '';st[-1]['nodes'].append(e)
 assert not st
 return out
z=ZipFile(D);x=E.fromstring(z.read('word/document.xml'));w=E.fromstring(ZipFile(O/'48_KiemTra_Word.docx').read('word/document.xml'))
xf,wf=fields(x),fields(w);changes=json.loads((O/'changes.json').read_text(encoding='utf-8'))
for f in changes['new_pagerefs']:
 pat=r'^\s*PAGEREF\s+'+f['target']+r'\b'
 a=[t for t in xf if re.match(pat,t['code'])];b=[t for t in wf if re.match(pat,t['code'])]
 assert len(a)==len(b)==1
 assert re.fullmatch('[ivxlcdm]+',b[0]['text']),b[0]['text']
 assert len(a[0]['nodes'])==1
 a[0]['nodes'][0].text=b[0]['text'];a[0]['begin'].attrib.pop(q('dirty'),None)
 f['result']=b[0]['text'];f['source']='Microsoft Word F9 on checking copy'
# All 51 live custom REF codes and values survive the Word update.
def refs(fs):return [(re.sub(r'\s+',' ',f['code'].strip()),f['text']) for f in fs if re.match(r'\s*REF\s',f['code'])]
assert len(refs(xf))==51 and refs(xf)==refs(wf)
with ZipFile(O/'48_Minimal_Final.docx','w',ZIP_DEFLATED) as out:
 for info in z.infolist():out.writestr(info,E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/document.xml' else z.read(info.filename))
D.write_bytes((O/'48_Minimal_Final.docx').read_bytes())
(O/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2),encoding='utf-8')
print('Copied only 3 Word-computed PAGEREF display values into minimal final document; no Word-normalized formulas copied.')
print([(f['target'],f['result']) for f in changes['new_pagerefs']])
