from pathlib import Path
import json,re
O=Path(__file__).resolve().parent
data=json.loads((O/'document_changes.json').read_text(encoding='utf-8'))
pattern='\u201c(.*?)\u201d'
bad=[]
for r in data['reference_changes']:
 a=re.findall(pattern,r['before']);b=re.findall(pattern,r['after'])
 if [t.rstrip(',') for t in a]!=[t.rstrip(',') for t in b]:bad.append({'number':r['number'],'before':a,'after':b})
print(json.dumps(bad,ensure_ascii=False,indent=2))
