"""Check WEBP/error branches and full-vector consistency in the serving predictor."""
from io import BytesIO
import json
from pathlib import Path
import sys
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from check_demo import request_image
from PIL import Image
import numpy as np
import tensorflow as tf
from web.inference import Predictor
from web.model import prepare_jpeg

out=ROOT/'outputs/g01_g10'
previous=json.loads((out/'web_tests.json').read_text(encoding='utf8'))
archive=np.load(ROOT/'data/tn4_seed42_logits.npz')
names=[Path(p).name for p in archive['id_paths']]
sample=ROOT/'data/oxford'/previous['consistency']['details'][0]['image']
buffer=BytesIO()
with Image.open(sample) as image:image.convert('RGB').save(buffer,format='WEBP')
webp_status,webp,_=request_image(buffer.getvalue(),'flower.webp')
wrong_status,_,_=request_image(sample.read_bytes(),'flower.bmp')
empty_status,_,_=request_image(b'','flower.jpg')
with urllib.request.urlopen('http://127.0.0.1:5000/health',timeout=30) as response:
    health=json.load(response)
predictor=Predictor(ROOT/'artifacts')
max_delta=0.;top5=0
for row in previous['consistency']['details']:
    index=names.index(row['image'])
    reference=tf.nn.softmax(archive['logits_id'][index]).numpy()
    logits=predictor.infer(prepare_jpeg((ROOT/'data/oxford'/row['image']).read_bytes())[None])[0]
    actual=tf.nn.softmax(logits).numpy()
    max_delta=max(max_delta,float(np.max(np.abs(reference-actual))))
    top5+=np.array_equal(np.argsort(-reference,kind='stable')[:5],np.argsort(-actual,kind='stable')[:5])
result={'webp_http_status':webp_status,'webp_top5_count':len(webp.get('top5',[])),
        'unsupported_extension_status':wrong_status,'empty_file_status':empty_status,'health':health,
        'compiled_serving_predictor_full_102':{'images':30,'top5_order_matches':int(top5),'max_softmax_delta':max_delta,
        'scope':'local Predictor.infer using the same tf.function as the server; not a full-vector HTTP response'}}
(out/'additional_tests.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(result,ensure_ascii=False,indent=2))
assert webp_status==200 and len(webp['top5'])==5 and wrong_status==400 and empty_status==400
assert health['classes']==102 and health['status']=='ready' and top5==30 and max_delta<1e-4
