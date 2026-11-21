"""Prepare existing experiment artifacts and fetch the recorded HF image source."""
import argparse
import ast
import hashlib
import io
import json
from pathlib import Path
import re
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / 'artifacts'
DATA = ROOT / 'data'


def read_member(pattern, suffix):
    with zipfile.ZipFile(next(ROOT.glob(pattern))) as archive:
        names = [n for n in archive.namelist() if n.endswith(suffix)]
        if len(names) != 1:
            raise ValueError(f'Expected one member: {suffix}, found {names}')
        return archive.read(names[0])


def prepare_local():
    import openpyxl
    ARTIFACTS.mkdir(exist_ok=True)
    DATA.mkdir(exist_ok=True)
    (ARTIFACTS / 'm2_seed42.weights.h5').write_bytes(read_member(
        'Oxford102_TN3_FINAL*.zip', 'TN3_FT3_seed42/selected_best.weights.h5'))
    (DATA / 'manifest.csv').write_bytes(read_member(
        'Oxford102_TN2_3SEEDS_FINAL*.zip', 'manifest_seed42.csv'))
    (DATA / 'tn4_seed42_logits.npz').write_bytes(read_member(
        'TN4_STEP4_OOD*.zip', 'TN4_M2_seed42_logits.npz'))
    notebook = json.loads((ROOT / 'test-code-ten-hoa-chuannn.ipynb').read_text(encoding='utf8'))
    log = ''.join(''.join(o.get('text', [])) for o in notebook['cells'][22]['outputs'])
    vocabularies = [ast.literal_eval(s) for s in re.findall(r'ClassLabel\(names=(\[[^\]]+\])\)', log)]
    if len(vocabularies) < 2 or vocabularies[0] != vocabularies[1]:
        raise ValueError('Recorded label vocabularies are missing or inconsistent')
    vocabulary = vocabularies[0]
    workbook = openpyxl.load_workbook(ROOT / 'tên_chuẩn.xlsx', read_only=True, data_only=True)
    rows = list(workbook['Ánh xạ 102 lớp'].values)
    columns = list(rows[0])
    table = {int(r[columns.index('Mã Oxford')]): dict(zip(columns, r)) for r in rows[1:]}
    labels = []
    for model_id, oxford_id in enumerate(vocabulary):
        row = table[int(oxford_id)]
        labels.append({
            'class_id': model_id, 'oxford_id': int(oxford_id),
            'display_name': row['Tên dùng trên web'], 'english_name': row['Tên tiếng Anh'],
            'scientific_name': row['Tên khoa học'] or None,
            'vietnamese_name': row['Tên tiếng Việt đối chiếu'] or None,
            'status': row['Trạng thái'],
        })
    (ARTIFACTS / 'labels.json').write_text(json.dumps(labels, ensure_ascii=False, indent=2), encoding='utf8')
    (ARTIFACTS / 'class_label_names.json').write_text(json.dumps(vocabulary), encoding='utf8')
    (ARTIFACTS / 'provenance.json').write_text(json.dumps({
        'model_id': 'M2_A1_FT3_seed42', 'label_source': 'test-code-ten-hoa-chuannn.ipynb cell index 22 saved output',
        'checkpoint_sha256': hashlib.sha256((ARTIFACTS / 'm2_seed42.weights.h5').read_bytes()).hexdigest(),
        'historical_dataset_revision': None,
    }, indent=2), encoding='utf8')
    with zipfile.ZipFile(next(ROOT.glob('TN4_OOD_600_IMAGES*.zip'))) as archive:
        for name in archive.namelist():
            if not name.startswith('ood_dataset/') or name.endswith('/'):
                continue
            dest = DATA / 'ood' / name.split('ood_dataset/', 1)[1]
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(archive.read(name))
    print('Prepared checkpoint, labels, manifest and archived OOD scores', flush=True)


def download_source():
    import pyarrow.parquet as pq
    from PIL import Image
    source = 'nkirschi/oxford-flowers'
    with urllib.request.urlopen(f'https://huggingface.co/api/datasets/{source}', timeout=60) as response:
        info = json.load(response)
    revision = info['sha']
    files = [r['rfilename'] for r in info['siblings'] if r['rfilename'].endswith('.parquet')]
    files.sort(key=lambda name: ('train' not in name, name))
    folder = DATA / 'oxford'
    folder.mkdir(exist_ok=True)
    image_id = 0
    source_labels = []
    for name in files:
        cache = DATA / Path(name).name
        if not cache.exists():
            print('Downloading', name, flush=True)
            partial = cache.with_suffix('.partial')
            urllib.request.urlretrieve(f'https://huggingface.co/datasets/{source}/resolve/{revision}/{name}', partial)
            partial.replace(cache)
        parquet = pq.ParquetFile(cache)
        for batch in parquet.iter_batches(batch_size=100):
            for row in batch.to_pylist():
                image_id += 1
                source_labels.append(int(row['label']))
                dest = folder / f'image_{image_id:05d}.jpg'
                if not dest.exists():
                    with Image.open(io.BytesIO(row['image']['bytes'])) as image:
                        image.convert('RGB').save(dest, quality=95)
    if image_id != 8189:
        raise ValueError(f'Expected 8189 images, got {image_id}')
    import csv
    with (DATA / 'manifest.csv').open(encoding='utf-8-sig') as stream:
        manifest = list(csv.DictReader(stream))
    if any(source_labels[int(r['image_id']) - 1] != int(r['class_id']) for r in manifest):
        raise ValueError('Downloaded source ordering does not match original manifest')
    report = {'source': source, 'download_revision': revision, 'historical_revision_confirmed': False,
              'images': image_id, 'manifest_labels_matched': 8189,
              'split_order': ['train', 'test'], 'jpeg_quality': 95}
    (DATA / 'source_provenance.json').write_text(json.dumps(report, indent=2), encoding='utf8')
    print('Matched 8189/8189 source labels to experiment manifest', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--download', action='store_true')
    args = parser.parse_args()
    prepare_local()
    if args.download:
        download_source()
