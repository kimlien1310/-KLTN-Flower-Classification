"""Audit saved G07/G10 evidence only. Never imports TensorFlow or calls the web."""
from pathlib import Path
import hashlib
import json
import math
import statistics
from datetime import datetime, timezone
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'outputs/g01_g10'
DEST = ROOT / 'outputs/g07_g10_review'
NS = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main', 'm':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
inputs = [ROOT/'41_BaoCaoKLTN_XuLy_G01_G10.docx', SOURCE/'web_tests.json', SOURCE/'http_timings.json', SOURCE/'additional_tests.json', SOURCE/'model_verification.json', ROOT/'artifacts/thresholds.json', ROOT/'artifacts/m2_seed42.keras', ROOT/'tests/check_demo.py', ROOT/'tests/check_additional.py', ROOT/'web/app.py', ROOT/'web/inference.py']
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
before = {str(p.relative_to(ROOT)):sha(p) for p in inputs}
load = lambda name: json.loads((SOURCE/name).read_text(encoding='utf8'))
tests, timings, additional = load('web_tests.json'), load('http_timings.json'), load('additional_tests.json')
with zipfile.ZipFile(inputs[0]) as z: tree=ET.fromstring(z.read('word/document.xml'))
def txt(e): return ''.join(t.text or '' for t in e.findall('.//w:t', NS))
paragraphs = [txt(p) for p in tree.findall('.//w:p', NS)]
tables = [[[txt(c) for c in row.findall('w:tc',NS)] for row in t.findall('w:tr',NS)] for t in tree.findall('.//w:tbl',NS)]
functional = next(t for t in tables if len(t)>1 and t[1][0]=='TC01')
performance = next(t for t in tables if len(t)>1 and t[1][0]=='T_up + T_dec')

def percentile(values,q):
    a=sorted(values); x=(len(a)-1)*q; i=int(x); j=min(i+1,len(a)-1)
    return a[i]+(a[j]-a[i])*(x-i)
def stats(a): return {'mean':statistics.mean(a),'median':statistics.median(a),'p95':percentile(a,.95)}
calculated={k:stats([float(row[k]) for row in timings]) for k in timings[0]}
recorded_matches={k:{s:math.isclose(v,tests['benchmark']['ms'][k][s],rel_tol=1e-12,abs_tol=1e-9) for s,v in values.items()} for k,values in calculated.items()}
keys=[None,'preprocess','inference','postprocess','server_total']
row_audit=[]
for record,key in zip(performance[1:],keys):
    values=stats([r['receive']+r['decode'] for r in timings]) if key is None else calculated[key]
    expected=[f'{values[s]:.3f}' for s in ['mean','median','p95']]
    row_audit.append({'component':record[0],'recorded':record[1:],'recomputed_3_decimals':expected,'match':record[1:]==expected})
functional_audit=[]
for case in tests['cases']:
    row=next(r for r in functional if r[0]==case['id'])
    functional_audit.append({'case':case['id'],'saved_http_status':case['status'],'saved_passed':case['passed'],'saved_warning':case['warning'],'report_expected':row[2],'report_actual':row[3],'warning_false_explicitly_verified':case['warning'] is False if case['id'] in ['TC01','TC02'] else None})
parts=['receive','decode','preprocess','inference','postprocess']
overhead=[r['server_total']-sum(r[k] for k in parts) for r in timings]
consistency=tests['consistency']
full=additional['compiled_serving_predictor_full_102']
required_equations=['(3.1)','(3.2)','(3.3)','(3.4)','(3.5)','(5.1)','(5.2)']
equations={label:any(txt(p).strip()==label and p.find('.//m:oMath',NS) is not None for p in tree.findall('.//w:p',NS)) for label in required_equations}
requirements={
 'chapter5_present':any(t.startswith('CHƯƠNG 5 ') for t in paragraphs),
 'conclusion_present':'KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN' in paragraphs,
 'contributions_present':{f'Đ{i}':any(t.startswith(f'Đ{i}.') for t in paragraphs) for i in range(1,5)},
 'algorithms_present':{label:any(t.startswith('Thuật toán '+label+'.') for t in paragraphs) for label in ['3.1','3.2','5.1']},
 'equations_present_as_omml':equations,
 'stale_application_descriptions':[t for t in paragraphs if any(s in t for s in ['Phần ứng dụng dự kiến','quá trình kiểm thử dự kiến','Gói triển khai dự kiến','Sau khi có mô-đun suy luận web','Sau khi tích hợp web','Thiết kế chi tiết, giao diện và kiểm thử ứng dụng sẽ được trình bày'])],
}
errors=[]
if len(timings)!=100: errors.append('Unexpected benchmark count')
if not all(v for item in recorded_matches.values() for v in item.values()):errors.append('Stored benchmark summary differs from raw data')
if not all(r['match'] for r in row_audit):errors.append('Table 5.3 differs from raw timings')
if not all(r['warning_false_explicitly_verified'] for r in functional_audit[:2]):errors.append('TC01 or TC02 warning was not false')
if not (len(consistency['details'])==30 and len({r['image'] for r in consistency['details']})==30 and all(r['top5_match'] for r in consistency['details']) and consistency['top5_matches']==30):errors.append('Incomplete HTTP Top-5 consistency evidence')
if not (consistency['max_top5_score_delta']<1e-4 and full['max_softmax_delta']<1e-4 and full['top5_order_matches']==30):errors.append('Consistency threshold not satisfied')
thresholds=json.loads((ROOT/'artifacts/thresholds.json').read_text(encoding='utf8'))
if sha(ROOT/'artifacts/m2_seed42.keras')!=thresholds['model_sha256']:errors.append('Model/threshold SHA mismatch')
after={str(p.relative_to(ROOT)):sha(p) for p in inputs}
assert before==after,'Source evidence changed during audit'
result={'reviewed_at_utc':datetime.now(timezone.utc).isoformat(),'operation':'offline review of existing evidence; no training, inference, HTTP, or new timing measurement','scope':['G07','G10'],'source_sha256':before,'source_files_unchanged':before==after,'functional_cases':functional_audit,'consistency':{'http_top5_images':30,'http_top5_matches':consistency['top5_matches'],'http_top5_max_delta':consistency['max_top5_score_delta'],'local_eager_all102_max_delta':consistency['all_102_softmax_max_delta'],'local_compiled_all102':full,'note':'HTTP returns Top-5 only; full 102-vector evidence is local serving-module evidence.'},'benchmark':{'raw_records':len(timings),'warmup_recorded':tests['benchmark']['warmup'],'stored_summary_matches_raw':recorded_matches,'table_5_3':row_audit,'unallocated_handler_overhead_ms':stats(overhead),'note':'Handler server_total contains small Python/bookkeeping intervals outside the five timed parts; equation must include overhead or be described as approximate.'},'g07_requirements':requirements,'errors':errors,'all_existing_numeric_checks_passed':not errors}
DEST.mkdir(parents=True,exist_ok=True)
target=DEST/'evidence_review.json'
if target.exists():raise FileExistsError('Review output already exists; preserve it and select a new output name')
target.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'output':str(target),'errors':errors,'tc01_warning':functional_audit[0]['saved_warning'],'tc02_warning':functional_audit[1]['saved_warning'],'table_5_3':row_audit,'overhead_ms':stats(overhead),'g07':requirements},ensure_ascii=False,indent=2))
if errors:raise SystemExit(1)