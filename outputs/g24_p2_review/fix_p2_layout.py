from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json
O=Path(__file__).resolve().parent;R=O.parents[1];S=R/'51_BaoCaoKLTN_RaSoat_P2.docx'
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()',namespaces=N))
if not (O/'51_round1.docx').exists():
 (O/'51_round1.docx').write_bytes(S.read_bytes());(O/'51_review_round1.pdf').write_bytes((O/'51_review.pdf').read_bytes())
z=ZipFile(O/'51_round1.docx');x=E.fromstring(z.read('word/document.xml'));changes=[]
for t in x.xpath('.//w:tbl',namespaces=N):
 head=tx(t.find(q('tr')))
 widths=None
 if head.startswith('Seed · đối chứngChỉ M2 đúng'):widths=[1134,1474,1474,2835,1871];label='Bảng 4.7'
 if head.startswith('STTLớp hoaSố ảnh Test'):widths=[740,3860,878,1180,1050,1080];label='Bảng 4.12'
 if widths:
  grid=t.findall('w:tblGrid/w:gridCol',N);before=[int(c.get(q('w')))for c in grid];assert sum(before)==sum(widths)
  for c,width in zip(grid,widths):c.set(q('w'),str(width))
  for row in t.findall(q('tr')):
   cells=row.findall(q('tc'));assert len(cells)==len(widths)
   for cell,width in zip(cells,widths):cell.find('w:tcPr/w:tcW',N).set(q('w'),str(width))
  changes.append({'type':'table_width','table':label,'before_twip':before,'after_twip':widths,'action':'Tăng rộng cột đang ngắt giữa chữ; giữ tổng chiều rộng, số cột, toàn bộ dữ liệu và font.'})
ps=x.xpath('.//w:body/w:p',namespaces=N);idx=next(i for i,p in enumerate(ps)if tx(p).startswith('NHẬN XÉT VÀ GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN (bản'))
p=ps[idx-1];assert not tx(p) and p.xpath('.//w:br[@w:type="page"]',namespaces=N) and not p.xpath('.//w:sectPr|.//w:bookmarkStart|.//w:fldChar',namespaces=N)
for br in p.xpath('.//w:br[@w:type="page"]',namespaces=N):br.getparent().remove(br)
changes.append({'type':'blank_page','physical_page_before':25,'action':'Bỏ ngắt trang thủ công trong đoạn rỗng ngay sau Section Break, trước khối góp ý. Giữ đoạn rỗng/Section Break và toàn bộ nhận xét.'})
# The earlier replacement inherited italic from the old first run. Limit it to the journal title.
p=next(p for p in x.xpath('.//w:p',namespaces=N)if tx(p).startswith('[77] '));before=tx(p)
for r in list(p.xpath('.//w:r',namespaces=N)):
 rp=r.find(q('rPr'))
 if rp is not None:
  for e in list(rp):
   if e.tag in [q('i'),q('iCs')]:rp.remove(e)
 title='Tạp chí Khoa học và Công nghệ Nông nghiệp Việt Nam'
 if title in tx(r):
  assert len(r.findall(q('t')))==1
  a,b=tx(r).split(title);parent=r.getparent();pos=parent.index(r)
  for offset,(text,italic)in enumerate([(a,False),(title,True),(b,False)]):
   nr=deepcopy(r);nr.find(q('t')).text=text;nr.find(q('t')).set('{http://www.w3.org/XML/1998/namespace}space','preserve')
   if italic:
    pr=nr.find(q('rPr'))
    if pr is None:pr=E.SubElement(nr,q('rPr'))
    E.SubElement(pr,q('i'))
   parent.insert(pos+offset,nr)
  parent.remove(r)
assert tx(p)==before
changes.append({'type':'reference_77_typography','action':'Bỏ nghiêng toàn bộ mục77 do kế thừa run đầu; chỉ nghiêng tên tạp chí; giữ chính xác văn bản và hyperlink.'})
with ZipFile(S,'w',ZIP_DEFLATED)as out:
 for info in z.infolist():out.writestr(info,E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)if info.filename=='word/document.xml'else z.read(info.filename))
(O/'51_Prepared.docx').write_bytes(S.read_bytes());(O/'51_CheckRound2.docx').write_bytes(S.read_bytes())
(O/'changes_51_round2.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2),encoding='utf-8')
print('Corrected two table widths, one redundant page break, and reference77 italics. No text/data/color changes.')
