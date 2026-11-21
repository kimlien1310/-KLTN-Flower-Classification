from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json
O=Path(__file__).resolve().parent;R=O.parents[1]
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def tx(p):return ''.join(p.xpath('.//w:t/text()',namespaces=N))
source=E.fromstring(ZipFile('C:/Users/dinhl/Downloads/40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_GopY_GVHD.docx').read('word/document.xml'))
red=[p for p in source.xpath('.//w:body//w:p',namespaces=N) if p.xpath('.//w:color[@w:val="FF0000"]',namespaces=N)]
p=red[23];assert tx(p).startswith('– HT5.')
for path in [R/'49_BaoCaoKLTN_KhacPhuc_P1.docx',O/'49_KiemTra_Word.docx',O/'49_Prepared.docx']:
 z=ZipFile(path);parts={n:z.read(n) for n in z.namelist()};x=E.fromstring(parts['word/document.xml'])
 if any(tx(k)==tx(p) for k in x.xpath('.//w:p',namespaces=N)):
  print(path.name,': exact G24 already retained; no change');continue
 anchor=next(k for k in x.xpath('.//w:p',namespaces=N) if tx(k)=='4. Dự kiến số trang sau khi chỉnh sửa')
 anchor.addprevious(deepcopy(p));parts['word/document.xml']=E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
 z.close()
 with ZipFile(path,'w',ZIP_DEFLATED) as out:
  for name,data in parts.items():out.writestr(name,data)
print('G24 presence checked; no restoration needed when already retained')
