from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
import sys,json,re
O=Path(__file__).resolve().parent;R=O.parents[1]
sys.path.insert(0,str(R/'outputs/p1_review'))
from merge_field_caches import fields,q,N
version=sys.argv[1];assert version in ['50','51']
name={'50':'50_BaoCaoKLTN_HoanThien_G24.docx','51':'51_BaoCaoKLTN_RaSoat_P2.docx'}[version]
z=ZipFile(O/(version+'_Prepared.docx'));x=E.fromstring(z.read('word/document.xml'));y=E.fromstring(ZipFile(O/(sys.argv[2] if len(sys.argv)>2 else version+'_Check.docx')).read('word/document.xml'))
def refs(tree):return [f for f in fields(tree) if re.match(r'\s*(?:REF|PAGEREF)\s',f['code'])]
def key(f):return re.sub(r'\s+',' ',f['code'].strip())
def target(tree,f):
 name=re.match(r'\s*(?:REF|PAGEREF)\s+([^\s\\]+)',f['code'])[1]
 nodes=tree.xpath('.//w:bookmarkStart[@w:name=$name]',namespaces=N,name=name);assert len(nodes)==1
 p=nodes[0]
 while p is not None and p.tag!=q('p'):p=p.getparent()
 return re.sub(r'\s+',' ',''.join(p.xpath('.//w:t/text()',namespaces=N))).strip()
a,b=refs(x),refs(y);assert len(a)==len(b)==265
changes=[]
for f,g in zip(a,b):
 assert f['code'].strip().split()[0]==g['code'].strip().split()[0]
 if key(f)!=key(g):assert f['code'].strip().startswith('PAGEREF _Toc') and target(x,f)==target(y,g)
 v=g['text'];assert v and not re.search('Error!|Lỗi!',v,re.I)
 if f['text']!=v:
  assert f['code'].strip().startswith('PAGEREF ') and re.fullmatch(r'\d+|[ivxlcdm]+',v)
  changes.append({'code':key(f),'before':f['text'],'after':v});f['nodes'][0].text=v
  for n in f['nodes'][1:]:n.text=''
 f['begin'].attrib.pop(q('dirty'),None)
with ZipFile(R/name,'w',ZIP_DEFLATED) as out:
 for info in z.infolist():out.writestr(info,E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/document.xml' else z.read(info.filename))
(O/(version+'_Final_Check.docx')).write_bytes((R/name).read_bytes())
(O/(version+'_field_updates.json')).write_text(json.dumps({'version':version,'source':'Microsoft Word Ctrl+A/F9 full update on checking copy','REF_preserved':51,'PAGEREF':214,'changed_caches':changes,'method':'Copy only numeric PAGEREF results with target text validation; retain original fields, bookmarks, OMML and formatting'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Version',version,':',len(changes),'PAGEREF caches updated; 51REF preserved')
