from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
import json,re
O=Path(__file__).resolve().parent;R=O.parents[1]
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
data=json.loads((O/'document_changes.json').read_text(encoding='utf-8'))
corrections=[]
for r in data['reference_changes']:
 old=re.search('\u201c(.*?)\u201d',r['before']);new=re.search('\u201c(.*?)\u201d',r['after'])
 if old and new and old[1].rstrip(',')!=new[1].rstrip(','):
  correct=old[1].rstrip(',')+(',' if new[1].endswith(',') else '')
  corrections.append((r['number'],new[1],correct));r['after']=r['after'].replace(new[1],correct)
assert [c[0] for c in corrections]==[62,82]
for D in [R/'49_BaoCaoKLTN_KhacPhuc_P1.docx',O/'49_Prepared.docx']:
 z=ZipFile(D);parts={n:z.read(n) for n in z.namelist()};z.close();x=E.fromstring(parts['word/document.xml'])
 for num,old,new in corrections:
  ns=[t for t in x.xpath('.//w:t',namespaces=N) if old in (t.text or '')];assert len(ns)==1,(num,len(ns));ns[0].text=ns[0].text.replace(old,new)
 parts['word/document.xml']=E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
 with ZipFile(D,'w',ZIP_DEFLATED) as out:
  for n,b in parts.items():out.writestr(n,b)
(O/'49_Final_Check2.docx').write_bytes((R/'49_BaoCaoKLTN_KhacPhuc_P1.docx').read_bytes())
data['internal_qa_title_corrections']=[{'number':n,'before':a,'after':b} for n,a,b in corrections]
(O/'document_changes.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print('Restored original titles [62], [82]; no metadata or research data change')
