from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from collections import defaultdict
import json,re
O=Path(__file__).resolve().parent;R=O.parents[1]
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def fields(x):
 st=[];out=[]
 for e in x.iter():
  if e.tag==q('fldChar'):
   typ=e.get(q('fldCharType'))
   if typ=='begin':st.append({'begin':e,'code':'','text':'','nodes':[],'sep':False})
   elif typ=='separate':st[-1]['sep']=True
   elif typ=='end':out.append(st.pop())
  elif st and e.tag==q('instrText') and not st[-1]['sep']:st[-1]['code']+=e.text or ''
  elif st and e.tag==q('t') and st[-1]['sep']:st[-1]['text']+=e.text or '';st[-1]['nodes'].append(e)
 assert not st
 return out
if __name__=='__main__':
 z=ZipFile(O/'49_Prepared.docx');x=E.fromstring(z.read('word/document.xml'))
 y=E.fromstring(ZipFile(O/'49_KiemTra_Word.docx').read('word/document.xml'))
 def key(f):return re.sub(r'\s+',' ',f['code'].strip())
 def ref(fs):return [f for f in fs if re.match(r'\s*(?:REF|PAGEREF)\s',f['code'])]
 fs=ref(fields(x));ws=ref(fields(y));assert len(fs)==len(ws)==265
 def target_text(tree,f):
  name=re.match(r'\s*(?:REF|PAGEREF)\s+([^\s\\]+)',f['code'])[1]
  nodes=tree.xpath('.//w:bookmarkStart[@w:name=$name]',namespaces=N,name=name);assert len(nodes)==1,name
  p=nodes[0]
  while p is not None and p.tag!=q('p'):p=p.getparent()
  return re.sub(r'\s+',' ',''.join(p.xpath('.//w:t/text()',namespaces=N))).strip()
 changed=[]
 for f,g in zip(fs,ws):
  # Word regenerates _Toc names. Match each ordered field to its actual
  # bookmarked heading/caption before importing only the numeric result.
  assert f['code'].strip().split()[0]==g['code'].strip().split()[0]
  if key(f)!=key(g):
   assert f['code'].strip().startswith('PAGEREF _Toc')
   assert target_text(x,f)==target_text(y,g),(key(f),target_text(x,f),target_text(y,g))
  v=g['text'];assert v and not re.search('Error!|Lỗi!',v,re.I)
  if f['text']!=v:
   assert re.match(r'\s*PAGEREF\s',f['code']),f
   assert re.fullmatch(r'\d+|[ivxlcdm]+',v),v
   changed.append({'code':key(f),'before':f['text'],'after':v})
   assert f['nodes']
   f['nodes'][0].text=v
   for n in f['nodes'][1:]:n.text=''
  f['begin'].attrib.pop(q('dirty'),None)
 D=R/'49_BaoCaoKLTN_KhacPhuc_P1.docx'
 with ZipFile(D,'w',ZIP_DEFLATED) as out:
  for info in z.infolist():out.writestr(info,E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/document.xml' else z.read(info.filename))
 (O/'49_Final_Check.docx').write_bytes(D.read_bytes())
 (O/'field_cache_updates.json').write_text(json.dumps({'source':'Microsoft Word Ctrl+A F9, all three TOCs updated, saved checking copy','reference_fields':265,'changed_caches':changed,'preserved_live_REF':51,'method':'Only numeric PAGEREF cached text copied; no Word-rewritten math/tables/body imported'},ensure_ascii=False,indent=2),encoding='utf-8')
 print('Merged',len(changed),'numeric PAGEREF caches, preserving prepared XML')
