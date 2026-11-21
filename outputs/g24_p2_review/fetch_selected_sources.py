from pathlib import Path
import urllib.request,ssl,certifi,json,hashlib
from lxml import html
from pypdf import PdfReader
from concurrent.futures import ThreadPoolExecutor
O=Path(__file__).resolve().parent;D=O/'sources';D.mkdir(exist_ok=True)
urls={50:'https://www.missouribotanicalgarden.org/PlantFinder/PlantFinderDetails.aspx?cv=5&isprofile=0&lo=1&taxonid=283036',63:'https://collections.rhs.org.uk/view/92492/cirsium-vulgare?limit=12&offset=39&q=must%2Cmetadata.Genus.en.keyword%2Cterm%2CCirsium',77:'https://tapchi.vaas.vn/sites/tapchi.vaas.vn/files/tapchi/2021-10/tc2_3.pdf'}
def fetch(item):
 n,u=item;res={'reference':n,'url':u}
 try:
  with urllib.request.urlopen(u,context=ssl.create_default_context(cafile=certifi.where()),timeout=25) as r:b=r.read(25*1024*1024);res['http_status']=r.status
  suffix='.pdf' if b'%PDF' in b[:16] else '.html';p=D/f'reference_{n}{suffix}'
  assert not p.exists();p.write_bytes(b);res['sha256']=hashlib.sha256(b).hexdigest()
  if suffix=='.pdf':texts=[p.extract_text()or'' for p in PdfReader(p).pages];res['pages']=len(texts)
  else:texts=[' '.join(html.fromstring(b).itertext())]
  (D/f'reference_{n}_text.json').write_text(json.dumps(texts,ensure_ascii=False),encoding='utf-8');res['status']='downloaded';res['text_preview']=texts[0][:300]
 except Exception as e:res['status']='failed';res['error']=str(e)
 return res
with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(fetch,urls.items()))
(D/'selected_download_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(results,ensure_ascii=False,indent=2))
