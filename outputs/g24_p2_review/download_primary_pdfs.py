from pathlib import Path
import urllib.request,json,hashlib,ssl,certifi
from pypdf import PdfReader
O=Path(__file__).resolve().parent;D=O/'sources';D.mkdir(exist_ok=True)
urls={65:'https://jst.tnu.edu.vn/jst/article/download/10272/pdf',78:'https://www.floricode.com/Portals/0/Downloads/VBN%20codes/E-Barcodes.pdf?ver=sohFrDHHGjoGRs8Dt8DzzQ%3D%3D'}
out=[]
for n,u in urls.items():
 path=D/f'reference_{n}.pdf'
 try:
  assert not path.exists()
  context=ssl.create_default_context(cafile=certifi.where())
  with urllib.request.urlopen(u,timeout=30,context=context) as r:b=r.read(35*1024*1024)
  assert b'%PDF' in b[:16],(n,b[:50])
  path.write_bytes(b);pdf=PdfReader(path);texts=[p.extract_text()or'' for p in pdf.pages]
  (D/f'reference_{n}_text.json').write_text(json.dumps(texts,ensure_ascii=False),encoding='utf-8')
  out.append({'reference':n,'url':u,'sha256':hashlib.sha256(b).hexdigest(),'pages':len(texts),'status':'downloaded'})
 except Exception as e:out.append({'reference':n,'url':u,'status':'failed','error':str(e)})
 print(out[-1],flush=True)
(D/'download_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
