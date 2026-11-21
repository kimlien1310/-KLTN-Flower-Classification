from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent;R=O.parents[1]
baseline=json.loads((O/'input_hashes.json').read_text(encoding='utf-8'));changed=[];missing=[]
for name,expected in baseline.items():
 p=R/name
 if not p.is_file():missing.append(name)
 elif hashlib.file_digest(p.open('rb'),'sha256').hexdigest()!=expected:changed.append(name)
result={'files_checked':len(baseline),'changed':changed,'missing':missing,'scope':'Exact paths in input_hashes.json; not a claim about unlisted files'}
(O/'input_preservation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False));assert not changed and not missing
