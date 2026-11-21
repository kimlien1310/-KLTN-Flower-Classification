from pathlib import Path
import json,hashlib,time
O=Path(__file__).resolve().parent;R=O.parents[1]
expected=json.loads((O/'input_hashes.json').read_text(encoding='utf-8'))
bad=[];start=time.time()
for i,(rel,digest) in enumerate(expected.items(),1):
 p=R/rel
 if not p.is_file():bad.append({'path':rel,'error':'missing'});continue
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(8*1024*1024),b''):h.update(chunk)
 if h.hexdigest()!=digest:bad.append({'path':rel,'error':'changed','after':h.hexdigest(),'before':digest})
 if i%2000==0:print(i,flush=True)
result={'files_checked':len(expected),'mismatches':bad,'all_unchanged':not bad,'seconds':round(time.time()-start,2)}
(O/'input_preservation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
