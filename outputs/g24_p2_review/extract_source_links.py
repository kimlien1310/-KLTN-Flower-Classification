from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from collections import Counter
import json,re
O=Path(__file__).resolve().parent;R=O.parents[1];N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
z=ZipFile(R/'49_BaoCaoKLTN_KhacPhuc_P1.docx');x=E.fromstring(z.read('word/document.xml'));rels=E.fromstring(z.read('word/_rels/document.xml.rels'));lookup={e.get('Id'):e.get('Target') for e in rels}
def tx(p):return ''.join(p.xpath('.//w:t/text()',namespaces=N))
rows=x.xpath('.//w:tbl',namespaces=N)[-1].findall('w:tr',N);out=[]
for row in rows[1:]:
 cells=row.findall('w:tc',N);item={'oxford_id':int(tx(cells[0])),'class_id':int(tx(cells[1])),'english':tx(cells[2]),'scientific':tx(cells[3]),'vietnamese':tx(cells[4]),'source_vietnamese':tx(cells[5]),'links':[]}
 for idx,c in enumerate(cells):
  for h in c.xpath('.//w:hyperlink[@r:id]',namespaces=N):item['links'].append({'column':idx,'label':tx(h),'url':lookup[h.get('{'+N['r']+'}id')]})
 out.append(item)
(O/'class_source_links.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('Unique Appendix source URLs',len({l['url'] for r in out for l in r['links']}))
print('Vietnamese source link records:',sum(l['column']==5 for r in out for l in r['links']))
for r in out:
 if r['vietnamese']!='Chưa xác minh':print(r['oxford_id'],r['vietnamese'],[(l['label'],l['url']) for l in r['links'] if l['column']==5])
