"""Read-only audit of TN1 and dHash candidates from the reconstructed source."""
import io
import json
from pathlib import Path
import zipfile

import numpy as np
import pandas as pd
from PIL import Image
from scipy.stats import binomtest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'outputs' / 'g01_g10'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(next(ROOT.glob('TN1_ALL_RESULTS*.zip'))) as archive:
        predictions = {}
        for model in ('M0', 'M1', 'M2', 'M3'):
            for seed in (42, 52, 62):
                suffix = f'{model}/seed_{seed}/predictions.csv'
                filename = next(n for n in archive.namelist() if n.endswith(suffix))
                predictions[model, seed] = pd.read_csv(archive.open(filename)).set_index('image_id').sort_index()
        tests = []
        for seed in (42, 52, 62):
            m1, m2 = predictions['M1', seed], predictions['M2', seed]
            if not m1.y_true.equals(m2.y_true):
                raise ValueError('Test labels or image order mismatch')
            correct1, correct2 = m1.y_pred == m1.y_true, m2.y_pred == m2.y_true
            only1, only2 = int((correct1 & ~correct2).sum()), int((correct2 & ~correct1).sum())
            tests.append({'seed': seed, 'only_m1_correct': only1, 'only_m2_correct': only2,
                          'p_two_sided': binomtest(only2, only1+only2).pvalue,
                          'm2_minus_m1_pp': float((correct2.mean()-correct1.mean())*100)})
        pd.DataFrame(tests).to_csv(OUT / 'mcnemar_m2_m1.csv', index=False)
    manifest = pd.read_csv(ROOT / 'data/manifest.csv').sort_values('image_id')
    hash_file = OUT / 'dhash_inventory.csv'
    if hash_file.exists():
        inventory = pd.read_csv(hash_file, dtype={'dhash': str})
        hashes = np.array([int(v, 16) for v in inventory.dhash], dtype=np.uint64)
    else:
        hashes = []
        for i in manifest.image_id:
            with Image.open(ROOT / 'data/oxford' / f'image_{i:05d}.jpg') as image:
                a = np.array(image.convert('L').resize((9, 8), Image.Resampling.LANCZOS))
            hashes.append(int.from_bytes(np.packbits(a[:, :-1] > a[:, 1:]).tobytes(), 'big'))
        hashes = np.array(hashes, dtype=np.uint64)
        inventory = manifest[['image_id', 'split', 'class_id']].copy()
        inventory['dhash'] = [f'{int(v):016x}' for v in hashes]
        inventory.to_csv(hash_file, index=False)
    pairs = []
    for left, right in [('train', 'test'), ('train', 'validation'), ('validation', 'test')]:
        ix = np.flatnonzero(manifest.split.to_numpy() == left)
        iy = np.flatnonzero(manifest.split.to_numpy() == right)
        for offset in range(0, len(ix), 128):
            block = ix[offset:offset+128]
            distances = np.bitwise_count(hashes[block, None] ^ hashes[iy][None, :])
            for a,b in zip(*np.where(distances <= 5)):
                first, second = manifest.iloc[block[a]], manifest.iloc[iy[b]]
                pairs.append({'split_left': left, 'split_right': right,
                              'image_id_left': int(first.image_id), 'image_id_right': int(second.image_id),
                              'class_left': int(first.class_id), 'class_right': int(second.class_id),
                              'hamming': int(distances[a,b]), 'visual_decision': 'pending'})
    columns = ['split_left','split_right','image_id_left','image_id_right','class_left','class_right','hamming','visual_decision']
    table = pd.DataFrame(pairs, columns=columns)
    review_path=OUT / 'dhash_visual_review.csv'
    if review_path.exists():
        review=pd.read_csv(review_path)
        decisions={(int(r.image_id_left),int(r.image_id_right)):r.visual_decision for r in review.itertuples()}
        table['visual_decision']=[decisions.get((int(a),int(b)),'pending') for a,b in zip(table.image_id_left,table.image_id_right)]
    table.to_csv(OUT / 'dhash_candidates_delta5.csv', index=False)
    candidate_test_ids = set(table.loc[table.split_right=='test', 'image_id_right'])
    sensitivity = []
    for (model, seed), pred in predictions.items():
        subset = pred[~pred.index.isin(candidate_test_ids)]
        sensitivity.append({'model':model,'seed':seed,'original_n':len(pred),
                            'remaining_n':len(subset),'removed_candidate_images':len(pred)-len(subset),
                            'accuracy_original':float((pred.y_true==pred.y_pred).mean()),
                            'accuracy_without_dhash_candidates':float((subset.y_true==subset.y_pred).mean()),
                            'interpretation':'sensitivity analysis; visual decisions recorded separately in dhash_visual_review.csv'})
    pd.DataFrame(sensitivity).to_csv(OUT / 'dhash_sensitivity.csv', index=False)
    report = {'hash':'dHash 64-bit','grayscale_resize':'9x8 LANCZOS','delta':5,
              'candidate_pairs':len(pairs),'candidate_test_images':len(candidate_test_ids),
              'visual_review':table.visual_decision.value_counts().to_dict(),'mcnemar':tests}
    (OUT / 'existing_audit.json').write_text(json.dumps(report, indent=2), encoding='utf8')
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
