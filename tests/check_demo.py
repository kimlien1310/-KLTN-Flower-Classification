"""Run TC01–TC10, HTTP/archived-logit consistency and response benchmarks."""
import hashlib
from io import BytesIO
import json
import platform
from pathlib import Path
import sys
import time
import urllib.error
import urllib.request
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import numpy as np
from PIL import Image
import tensorflow as tf
from web.model import prepare_jpeg

BASE = 'http://127.0.0.1:5000'
OUT = ROOT / 'outputs' / 'g01_g10'


def request_image(contents=None, filename='flower.jpg'):
    boundary = 'flower' + uuid.uuid4().hex
    payload = b''
    if contents is not None:
        payload = (f'--{boundary}\r\nContent-Disposition: form-data; name="image"; filename="{filename}"\r\n'
                   'Content-Type: application/octet-stream\r\n\r\n').encode() + contents + b'\r\n'
    payload += f'--{boundary}--\r\n'.encode()
    req = urllib.request.Request(BASE + '/predict', payload, {'Content-Type': f'multipart/form-data; boundary={boundary}'})
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            status, result = response.status, json.load(response)
    except urllib.error.HTTPError as error:
        status, result = error.code, json.load(error)
    return status, result, (time.perf_counter() - start) * 1000


def encode(image, format='PNG', **kwargs):
    buffer = BytesIO()
    image.save(buffer, format=format, **kwargs)
    return buffer.getvalue()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cases = []
    archive = np.load(ROOT / 'data/tn4_seed42_logits.npz')
    reference = tf.nn.softmax(archive['logits_id']).numpy()
    labels = json.loads((ROOT / 'artifacts/labels.json').read_text(encoding='utf8'))
    thresholds = json.loads((ROOT / 'artifacts/thresholds.json').read_text(encoding='utf8'))['rules']['combined']
    accepted = (reference.max(1) >= thresholds['msp']) & (tf.reduce_logsumexp(archive['logits_id'], axis=1).numpy() >= thresholds['energy'])
    # A deterministic accepted and correctly predicted case, selected by existing reference scores.
    idx = int(np.flatnonzero(accepted & (reference.argmax(1) == archive['id_labels']))[0])
    source = ROOT / 'data/oxford' / Path(archive['id_paths'][idx]).name
    jpg = source.read_bytes()
    image = Image.open(BytesIO(jpg)).convert('RGB')

    def record(case, status, result, expected, extra=True, note=''):
        shape_ok = status != 200 or (len(result.get('top5', [])) == 5 and result.get('top1') == result['top5'][0])
        cases.append({'id':case,'status':status,'expected_status':expected,
                      'passed':status==expected and bool(extra) and shape_ok,'note':note,
                      'warning':result.get('warning')})

    status, result, _ = request_image(jpg)
    record('TC01',status,result,200,not result.get('warning', True),f'source {source.name}')
    (OUT / 'example_result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf8')
    status, result, _ = request_image(encode(image),'flower.png')
    record('TC02',status,result,200,not result.get('warning',True),'PNG converted from the same decoded image')
    exif = Image.Exif(); exif[274] = 6
    oriented = encode(image, 'JPEG', quality=95, exif=exif)
    status, result, _ = request_image(oriented, 'phone.jpg')
    canonical = Image.open(BytesIO(oriented)).convert('RGB').transpose(Image.Transpose.ROTATE_270)
    manual_status, manual, _ = request_image(encode(canonical),'manual.png')
    if status != 200 or manual_status != 200:
        raise AssertionError({'exif':result,'manual':manual})
    delta = max(abs(a['score']-b['score']) for a,b in zip(result['top5'],manual['top5']))
    record('TC03',status,result,200,manual_status==200 and result['top5']==manual['top5'],f'EXIF vs manually rotated decoded pixels; delta={delta}')
    alpha = image.convert('RGBA'); alpha.putalpha(180)
    status, result, _ = request_image(encode(alpha),'alpha.png')
    record('TC04',status,result,200,note='RGBA alpha=180 composited on white')
    status, result, _ = request_image(encode(image.convert('L')),'gray.png')
    record('TC05',status,result,200,note='grayscale replicated to RGB')
    for case,key,pathkey,folder in [('TC06','logits_unseen','paths_unseen','unseen_flower'),('TC07','logits_nonflower','paths_nonflower','non_flower')]:
        probs=tf.nn.softmax(archive[key]).numpy()
        reject=(probs.max(1)<thresholds['msp']) | (tf.reduce_logsumexp(archive[key],axis=1).numpy()<thresholds['energy'])
        choice=int(np.flatnonzero(reject)[0])
        file=ROOT/'data/ood'/folder/Path(archive[pathkey][choice]).name
        status,result,_=request_image(file.read_bytes(),file.name)
        record(case,status,result,200,result.get('warning',False),file.name)
        (OUT / f'{case}_response.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    status,result,_=request_image(b'plain text renamed jpg')
    record('TC08',status,result,422)
    status,result,_=request_image(b'x'*(10*1024*1024+1))
    record('TC09',status,result,400)
    status,result,_=request_image()
    record('TC10',status,result,400)
    # Compare 30 actual HTTP responses to saved notebook logits, including the images in the report.
    ids=[3,39,74,126,161,194,270,350,387,6982,204,6177,316,7273,821,1101,1355,7460]
    names=[Path(p).name for p in archive['id_paths']]
    chosen=[names.index(f'image_{i:05d}.jpg') for i in ids]
    chosen+= [i for i in range(len(names)) if i not in chosen][:12]
    matches=0; max_delta=0.; details=[]
    for i in chosen:
        status,result,_=request_image((ROOT/'data/oxford'/names[i]).read_bytes())
        if status!=200:raise RuntimeError(result)
        order=np.argsort(-reference[i],kind='stable')[:5]
        observed=[r['class_id'] for r in result['top5']]
        match=observed==order.tolist()
        matches+=match
        delta=max(abs(r['score']-float(reference[i,r['class_id']])) for r in result['top5'])
        max_delta=max(max_delta,delta)
        details.append({'image':names[i],'top5_match':match,'max_top5_score_delta':delta})
    # All 102 probabilities and exact preprocessing are compared to the notebook outside HTTP.
    model=tf.keras.models.load_model(ROOT/'artifacts/m2_seed42.keras',compile=False)
    all_delta=0.
    for i in chosen:
        content=(ROOT/'data/oxford'/names[i]).read_bytes()
        probabilities=tf.nn.softmax(model(prepare_jpeg(content)[None],training=False)).numpy()[0]
        all_delta=max(all_delta,float(np.max(np.abs(probabilities-reference[i]))))
    benchmark=[]
    for i in range(110):
        status,result,elapsed=request_image(jpg)
        if status!=200:raise RuntimeError(result)
        if i>=10:benchmark.append({'http_loopback_ms':elapsed,**result['timings_ms']})
    def stats(values):return {'mean':float(np.mean(values)),'median':float(np.median(values)),'p95':float(np.percentile(values,95))}
    measured={key:stats([r[key] for r in benchmark]) for key in benchmark[0]}
    environment={'python':sys.version,'tensorflow':tf.__version__,'platform':platform.platform(),
                 'processor':platform.processor(),'logical_cpu_count':__import__('os').cpu_count(),
                 'tf_inter_threads':tf.config.threading.get_inter_op_parallelism_threads(),
                 'tf_intra_threads':tf.config.threading.get_intra_op_parallelism_threads(),
                 'note':'thread values 0 mean TensorFlow runtime default; HTTP measured on loopback, not browser or remote network'}
    summary={'cases':cases,'passed':sum(r['passed'] for r in cases),'total':10,
             'consistency':{'images':len(chosen),'top5_matches':matches,'max_top5_score_delta':max_delta,
                            'all_102_softmax_max_delta':all_delta,'details':details},
             'benchmark':{'warmup':10,'requests':100,'ms':measured},'environment':environment}
    (OUT/'web_tests.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
    (OUT/'http_timings.json').write_text(json.dumps(benchmark,indent=2),encoding='utf8')
    print(json.dumps({k:v for k,v in summary.items() if k not in ['cases','environment']},ensure_ascii=False,indent=2),flush=True)
    assert summary['passed']==10 and matches==len(chosen) and all_delta<1e-4, summary


if __name__=='__main__':main()
