from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from PIL import Image
import io,json,re,hashlib
import numpy as np
import pandas as pd
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def tx(p):return ''.join(p.xpath('.//w:t/text()',namespaces=N))
z=ZipFile(R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx');x=E.fromstring(z.read('word/document.xml'))
table=next(t for t in x.xpath('.//w:tbl',namespaces=N) if 'FT0' in tx(t) and '98,21' in tx(t))
rows=[[tx(c) for c in r.findall('{'+N['w']+'}tc')] for r in table.findall('{'+N['w']+'}tr')]
a=pd.read_csv(O/'g16_ft0_source_extract.csv').rename(columns={'variant':'configuration'});b=pd.read_csv(O/'g16_ft1_ft3_source_extract.csv');allvalues=pd.concat([a,b],ignore_index=True)
checks=[]
for row in rows[1:]:
 vals=allvalues[allvalues.configuration==row[0]]
 for index,col in [(2,'val_accuracy'),(3,'val_macro_f1'),(4,'val_mca'),(5,'val_top5')]:
  computed=np.asarray(vals[col])*100;mean=float(computed.mean());sd=float(computed.std(ddof=1))
  displayed=[float(s.replace(',','.')) for s in row[index].split(' ± ')]
  assert abs(mean-displayed[0])<0.0051 and abs(sd-displayed[1])<0.0051,(row[0],col,mean,sd,displayed)
  checks.append({'configuration':row[0],'metric':col,'mean_percent':mean,'sample_sd_pp':sd,'word_display':row[index],'matches_rounding':True})
allvalues[['configuration','seed','val_accuracy','val_macro_f1','val_mca','val_top5']].to_csv(O/'g16_all_12_seed_values.csv',index=False)
(O/'g16_table_4_10_verification.json').write_text(json.dumps({'cells_checked':16,'all_match':True,'checks':checks,'input_precision_note':'FT0 uses six-decimal notebook outputs; verification of displayed rounding, not fresh checkpoint inference.'},ensure_ascii=False,indent=2),encoding='utf-8')
old=ZipFile(R/'41_BaoCaoKLTN_XuLy_G01_G10.docx');images=[]
for i in range(19,26):
 name=f'word/media/image{i}.png';im=Image.open(io.BytesIO(z.read(name))).convert('RGB');source=Image.open(io.BytesIO(old.read(name))).convert('RGB')
 # Image content comparison is descriptive; no regenerated heatmaps.
 errors=[]
 for resampling in [Image.Resampling.LANCZOS,Image.Resampling.BICUBIC,Image.Resampling.BILINEAR]:
  diff=np.abs(np.asarray(source.resize(im.size,resampling),dtype=np.float32)-np.asarray(im,dtype=np.float32));errors.append({'resampler':resampling.name,'mean_abs_pixel_error':float(diff.mean())})
 images.append({'media':name,'size_48':im.size,'size_41':source.size,'resize_comparison':errors,'visual_review':'All seven extracted images viewed in full; sample IDs, labels, heatmaps and overlays readable. Keep original media; no necessity to regenerate or replace identified.','action':'preserved'})
(O/'figure_review.json').write_text(json.dumps(images,ensure_ascii=False,indent=2),encoding='utf-8')
print('Table 4.10: 16/16 cells match saved per-seed outputs. Seven images recorded for final Word layout review.')
