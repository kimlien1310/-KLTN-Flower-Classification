from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from PIL import Image
import io,json,re,hashlib
O=Path(__file__).resolve().parent;R=O.parents[1]
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()',namespaces=N))
src=R/'50_BaoCaoKLTN_HoanThien_G24.docx';dst=R/'51_BaoCaoKLTN_RaSoat_P2.docx';assert not dst.exists()
z=ZipFile(src);x=E.fromstring(z.read('word/document.xml'));changes=[];media={}
for p in x.xpath('.//w:body//w:p',namespaces=N):
 if re.match(r'^\[\d+\] ',tx(p)):
  pr=p.find(q('pPr'))
  if pr is None:pr=E.SubElement(p,q('pPr'))
  jc=pr.find(q('jc'))
  if jc is None:jc=E.SubElement(pr,q('jc'))
  jc.set(q('val'),'left')
  keep=pr.find(q('keepLines'))
  if keep is None:keep=E.SubElement(pr,q('keepLines'))
  keep.set(q('val'),'1')
  changes.append({'type':'bibliography_layout','entry':tx(p).split(']')[0]+']','action':'Căn trái để URL không giãn chữ; giữ các dòng mỗi mục cùng trang; giữ thụt treo 567 twip và font/giãn dòng nền.'})
assert len(changes)==93
old=ZipFile(R/'41_BaoCaoKLTN_XuLy_G01_G10.docx')
rels={e.get('Id'):e.get('Target') for e in E.fromstring(z.read('word/_rels/document.xml.rels'))}
for i in range(19,26):
 name=f'word/media/image{i}.png';data=old.read(name);im=Image.open(io.BytesIO(data));cur=Image.open(io.BytesIO(z.read(name)))
 media[name]=data
 matches=[e for e in x.xpath('.//w:drawing',namespaces=N) if any(rels[b.get('{'+N['r']+'}embed')]=='media/'+Path(name).name for b in e.xpath('.//a:blip',namespaces=N))]
 assert len(matches)==1
 drawing=matches[0];extent=drawing.find('.//wp:extent',N);before=[int(extent.get('cx')),int(extent.get('cy'))]
 width=int(14.8*360000);height=round(width*im.height/im.width)
 extent.set('cx',str(width));extent.set('cy',str(height))
 for e in drawing.xpath('.//a:xfrm/a:ext',namespaces=N):e.set('cx',str(width));e.set('cy',str(height))
 changes.append({'type':'figure_layout','media':name,'source':'41_BaoCaoKLTN_XuLy_G01_G10.docx','old_pixels':cur.size,'source_pixels':im.size,'before_emu':before,'after_emu':[width,height],'action':'Khôi phục ảnh gốc đã có, không tính lại; rộng14.8cm, tỷ lệ theo ảnh gốc','source_sha256':hashlib.sha256(data).hexdigest()})
# Preserve all body paragraphs: blank paragraphs may be intentional separators or signature space.
with ZipFile(dst,'w',ZIP_DEFLATED) as out:
 for info in z.infolist():out.writestr(info,E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/document.xml' else media.get(info.filename,z.read(info.filename)))
(O/'51_Prepared.docx').write_bytes(dst.read_bytes());(O/'51_Check.docx').write_bytes(dst.read_bytes())
(O/'changes_51.json').write_text(json.dumps({'base_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'changes':changes,'body_text_changes':0,'section_changes':0,'colors_changed':0},ensure_ascii=False,indent=2),encoding='utf-8')
print('Created51 from final50:93 references layout;7 existing original images restored and enlarged; no body text, table data, formula or section changes.')
