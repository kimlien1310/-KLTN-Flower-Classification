"""Public source availability/title inventory, not scientific validation."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from lxml import html
import urllib.request,urllib.error,ssl,certifi,hashlib,json,time
O=Path(__file__).resolve().parent;D=O/'url_audit';D.mkdir(exist_ok=True)
rows=json.loads((O/'class_source_links.json').read_text(encoding='utf-8'))
refs=json.loads((O/'references_49.json').read_text(encoding='utf-8'))
urls={l['url'] for r in rows for l in r['links']}
urls.update(u.rstrip(';.,') for n,r in refs.items() if n=='17' or 49<=int(n)<=93 for u in r['urls'])
previous=O/'url_access_audit.json'
cached={r['url']:r for r in json.loads(previous.read_text(encoding='utf-8'))['urls']} if previous.exists() else {}
def check(u):
 if u in cached:return cached[u]
 key=hashlib.sha256(u.encode()).hexdigest()[:20];out={'url':u,'key':key,'semantic_status':'not_determined_by_HTTP'}
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,context=ssl.create_default_context(cafile=certifi.where()),timeout=12) as resp:
   b=resp.read(18*1024*1024);out.update({'http_status':resp.status,'final_url':resp.url,'content_type':resp.headers.get('Content-Type',''),'bytes':len(b)})
  out['sha256']=hashlib.sha256(b).hexdigest()
  if b'%PDF' in b[:16]:out['kind']='PDF'
  else:
   try:
    tree=html.fromstring(b);out['title']=' '.join(tree.xpath('//title/text()'));out['h1']=[' '.join(e.itertext()) for e in tree.xpath('//h1')]
    for e in tree.xpath('//script|//style|//noscript'):e.drop_tree()
    text=' '.join(tree.itertext());(D/(key+'.txt')).write_text(text,encoding='utf-8');out['text_file']=key+'.txt'
   except Exception as e:out['parse_error']=str(e)
  out['status']='retrieved'
 except Exception as e:out.update({'status':'failed','error':str(e)})
 return out
results=[];start=time.time()
with ThreadPoolExecutor(max_workers=8) as pool:
 futures=[pool.submit(check,u) for u in sorted(urls)]
 for f in as_completed(futures):
  results.append(f.result())
  if len(results)%30==0:print('URLs checked',len(results),'/',len(urls),flush=True)
results.sort(key=lambda x:x['url'])
(O/'url_access_audit_corrected.json').write_text(json.dumps({'urls':results,'seconds':time.time()-start,'parser_correction':'Trim semicolon separators from visible bibliography URLs; never count parsing artifacts as dead document hyperlinks. Cached valid URL responses reused.','limitation':'HTTP status, page title and extracted text inventory only; it does not establish that a source supports a taxon or Vietnamese name.'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Completed',len(results),'URLs; retrieved',sum(r['status']=='retrieved' for r in results),flush=True)
