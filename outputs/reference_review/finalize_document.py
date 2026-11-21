from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json,hashlib
R=Path(__file__).resolve().parents[2]; O=Path(__file__).resolve().parent
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
base=ZipFile(R/'47_BaoCaoKLTN_Sua_ThamChieu.docx'); z=ZipFile(O/'47_KiemTra_Truong.docx')
a=E.fromstring(base.read('word/document.xml')); b=E.fromstring(z.read('word/document.xml'))
# Word rewrites math glyphs when saving. Preserve original editable OMML exactly.
ma=a.xpath('.//m:oMath',namespaces=N);mb=b.xpath('.//m:oMath',namespaces=N)
assert len(ma)==len(mb)==34
for old,new in zip(ma,mb):new.getparent().replace(new,deepcopy(old))
# Correct the orphan SEQ of caption 4.7, not its experimental contents.
captions=[p for p in b.xpath('.//w:body//w:p',namespaces=N) if tx(p).startswith('Bảng 4.7.')]
caption=next(p for p in captions if p.xpath('.//w:instrText[contains(text(),"SEQ BangChuong4")]',namespaces=N))
r=caption.find(q('r'));t=r.find(q('t'));assert t.text.startswith('Bảng 4.7.')
before,after=t.text.split('7',1);t.text=before;t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
tail=deepcopy(r);tail.find(q('t')).text=after
rs=caption.findall(q('r'));assert len(rs)==6
for c in rs[1:]:caption.remove(c)
at=caption.index(r)+1
for c in rs[1:]:caption.insert(at,c);at+=1
caption.insert(at,tail)
assert tx(caption).startswith('Bảng 4.7. Kiểm định') and not tx(caption).endswith('thử7')
# Refresh the corresponding cached TOC label; its PAGEREF stays live.
for p in captions:
 if p is caption:continue
 ts=p.xpath('.//w:t',namespaces=N)
 for t in ts:
  if t.text and t.text.endswith('819 ảnh kiểm thử7'):t.text=t.text[:-1]

def body(x):
 ps=x.xpath('.//w:body//w:p',namespaces=N);i=next(i for i,p in enumerate(ps) if tx(p).startswith('NHẬN XÉT VÀ GÓP Ý'));return ps[i:]
pa,pb=body(a),body(b)
assert [tx(p) for p in pa]==[tx(p) for p in pb]
for color in ['FF0000','0070C0']:
 def colored(ps):return [tx(p) for p in ps if p.xpath('.//w:color[@w:val="'+color+'"]',namespaces=N)]
 assert colored(pa)==colored(pb)
for ta,tb in zip(a.xpath('.//w:tbl',namespaces=N),b.xpath('.//w:tbl',namespaces=N)):assert tx(ta)==tx(tb)
for name in base.namelist():
 if name.startswith('word/media/') and not name.endswith('/'):assert base.read(name)==z.read(name)
out=O/'47_KiemTra_Cuoi.docx';assert not out.exists()
with ZipFile(out,'w',ZIP_DEFLATED) as dest:
 for info in z.infolist():dest.writestr(info,E.tostring(b,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/document.xml' else z.read(info.filename))
print('Created final checking copy; body text, red/blue paragraphs, 47 table contents, 34 original OMML and media verified preserved.')
