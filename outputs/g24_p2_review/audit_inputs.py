from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from collections import Counter
import json,hashlib,re
O=Path(__file__).resolve().parent;R=O.parents[1]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
D=R/'49_BaoCaoKLTN_KhacPhuc_P1.docx';assert sha(D)==json.loads((R/'outputs/p1_review/verification_49.json').read_text(encoding='utf-8'))['output_sha256']
z=ZipFile(D);x=E.fromstring(z.read('word/document.xml'));styles=E.fromstring(z.read('word/styles.xml'));ps=x.xpath('.//w:body//w:p',namespaces=N)
refs={int(m[1]):{'text':tx(p),'urls':re.findall(r'https?://\S+',tx(p))} for p in ps if (m:=re.match(r'^\[(\d+)\] ',tx(p)))}
app=x.xpath('.//w:tbl',namespaces=N)[-1]
appdata=[[tx(c) for c in r.findall('w:tc',N)] for r in app.findall('w:tr',N)]
assert len(appdata)==103
(O/'references_49.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2),encoding='utf-8')
(O/'appendix_49.json').write_text(json.dumps(appdata,ensure_ascii=False,indent=2),encoding='utf-8')
summary={'source49_sha256':sha(D),'formula_count':len(x.xpath('.//m:oMath',namespaces=N)),'table_count':len(x.xpath('.//w:tbl',namespaces=N)),'sections':[E.tostring(e).decode() for e in x.xpath('.//w:sectPr',namespaces=N)],'styles':[{a:e.get(a) for a in e.attrib}|{'xml':E.tostring(e).decode()} for e in styles.xpath('.//w:style[@w:styleId="Normal" or @w:styleId="heading1" or @w:styleId="heading2" or @w:styleId="heading3"]',namespaces=N)],'tables':[],'headings':[],'empty_paragraphs':[],'images':[]}
for i,p in enumerate(ps):
 t=tx(p);style=p.xpath('./w:pPr/w:pStyle/@w:val',namespaces=N)
 if style and ('heading' in style[0].lower()):summary['headings'].append({'paragraph':i,'text':t,'style':style[0],'pPr':E.tostring(p.find('w:pPr',N)).decode()})
 if not t and not p.xpath('.//w:drawing|.//w:object|.//w:br|.//w:sectPr|.//w:fldChar',namespaces=N):summary['empty_paragraphs'].append({'paragraph':i,'before':tx(ps[max(0,i-1)]),'after':tx(ps[min(len(ps)-1,i+1)]),'xml':E.tostring(p).decode()})
 for d in p.xpath('.//w:drawing',namespaces=N):
  summary['images'].append({'paragraph':i,'after':tx(ps[min(len(ps)-1,i+1)]),'before':tx(ps[max(0,i-1)]),'extent':d.xpath('.//wp:extent/@cx|.//wp:extent/@cy',namespaces=N),'rel':d.xpath('.//a:blip/@r:embed',namespaces=N)})
for i,t in enumerate(x.xpath('.//w:tbl',namespaces=N)):
 rows=t.findall('w:tr',N)
 summary['tables'].append({'index':i,'first_cells':[tx(c) for c in rows[0].findall('w:tc',N)] if rows else [],'rows':len(rows),'repeat_header':bool(rows[0].xpath('./w:trPr/w:tblHeader',namespaces=N)) if rows else False,'fixed_rows':len(t.xpath('.//w:trHeight[@w:hRule="exact"]',namespaces=N))})
(O/'layout_audit_49.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
# Extend the verified P1 inventory with all old Markdown, docs and P1 evidence.
old=json.loads((R/'outputs/p1_review/input_hashes.json').read_text(encoding='utf-8'))
extra=[p for p in R.iterdir() if p.is_file()]+[p for folder in ['docs','outputs/p1_review','outputs/reference_completion','outputs/reference_review','outputs/g07_g10_review'] for p in (R/folder).rglob('*') if p.is_file()]
assert not (O/'input_hashes.json').exists()
for p in extra:old[str(p.relative_to(R))]=sha(p)
(O/'input_hashes.json').write_text(json.dumps(old,ensure_ascii=False,indent=2),encoding='utf-8')
print('49 accepted; extended inventory',len(old),'files; tables',len(summary['tables']),'formulas',summary['formula_count'])
print('Tables missing explicit repeat header:',[(t['index'],t['first_cells'][:2]) for t in summary['tables'] if not t['repeat_header']])
print('Empty paragraphs',len(summary['empty_paragraphs']))
