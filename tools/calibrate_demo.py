"""Verify M2 against archived TN4, then calibrate warnings using ID Validation only."""
import hashlib
import json
from pathlib import Path
import sys
import time
import zipfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import tensorflow as tf
from web.model import build_m2, prepare_jpeg

DATA = ROOT / 'data'
ARTIFACTS = ROOT / 'artifacts'
OUT = ROOT / 'outputs' / 'g01_g10'


def infer_paths(model, paths):
    ds = tf.data.Dataset.from_tensor_slices([str(p) for p in paths])
    ds = ds.map(lambda p: prepare_jpeg(tf.io.read_file(p)), num_parallel_calls=2).batch(8).prefetch(1)
    results = []
    for i, images in enumerate(ds):
        results.append(model(images, training=False).numpy())
        if i % 30 == 0:
            print(f'Inference {min((i+1)*8, len(paths))}/{len(paths)}', flush=True)
    return np.concatenate(results)


def scores(logits):
    return np.max(tf.nn.softmax(logits).numpy(), axis=1), tf.reduce_logsumexp(logits, axis=1).numpy()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    temporary = OUT / 'temporary'
    temporary.mkdir(exist_ok=True)
    tempfile.tempdir = str(temporary)
    archive = np.load(DATA / 'tn4_seed42_logits.npz', allow_pickle=False)
    test_ids = [Path(p).name for p in archive['id_paths']]
    model = build_m2()
    model.load_weights(ARTIFACTS / 'm2_seed42.weights.h5')
    local_paths = [DATA / 'oxford' / name for name in test_ids]
    sample = infer_paths(model, local_paths[:32])
    same = int((sample.argmax(1) == archive['logits_id'][:32].argmax(1)).sum())
    delta = float(np.max(np.abs(tf.nn.softmax(sample).numpy() - tf.nn.softmax(archive['logits_id'][:32]).numpy())))
    print('Reference check', same, '/32', 'Softmax delta', delta, flush=True)
    if same != 32 or delta >= 1e-4:
        raise RuntimeError('M2/source reconstruction does not match saved TN4. Do not publish a model yet.')
    test_file = OUT / 'test_logits_local.npz'
    if test_file.exists():
        local_test = np.load(test_file)['logits']
    else:
        local_test = infer_paths(model, local_paths)
        np.savez_compressed(test_file, logits=local_test, image_names=test_ids)
    original = archive['logits_id']
    verification = {
        'images': len(local_test),
        'top1_matches': int((local_test.argmax(1) == original.argmax(1)).sum()),
        'softmax_max_delta': float(np.max(np.abs(tf.nn.softmax(local_test).numpy()-tf.nn.softmax(original).numpy()))),
        'top5_sets_matches': int(np.all(np.sort(np.argsort(local_test,axis=1)[:,-5:],axis=1)==np.sort(np.argsort(original,axis=1)[:,-5:],axis=1),axis=1).sum()),
    }
    if verification['top1_matches'] != 819 or verification['softmax_max_delta'] >= 1e-4:
        raise RuntimeError(f'Full test reconstruction mismatch: {verification}')
    manifest = pd.read_csv(DATA / 'manifest.csv')
    val = manifest[manifest.split == 'validation'].sort_values('image_id')
    val_file = OUT / 'validation_logits_local.npz'
    if val_file.exists():
        val_logits = np.load(val_file)['logits']
    else:
        val_logits = infer_paths(model, [DATA / 'oxford' / f'image_{i:05d}.jpg' for i in val.image_id])
        np.savez_compressed(val_file, logits=val_logits, image_ids=val.image_id.to_numpy())
    val_msp, val_energy = scores(val_logits)
    rules = {
        'msp': {'msp': float(np.quantile(val_msp, .05, method='linear'))},
        'energy': {'energy': float(np.quantile(val_energy, .05, method='linear'))},
        'combined': {'msp': float(np.quantile(val_msp, .025, method='linear')),
                     'energy': float(np.quantile(val_energy, .025, method='linear'))},
    }
    table = []
    for name, thresholds in rules.items():
        row = {'rule': name, **thresholds}
        for group, logits in [('id', archive['logits_id']), ('near', archive['logits_unseen']), ('far', archive['logits_nonflower'])]:
            msp, energy = scores(logits)
            accepted = (msp >= thresholds.get('msp', -np.inf)) & (energy >= thresholds.get('energy', -np.inf))
            row[f'n_{group}'] = len(logits)
            row[f'accepted_{group}'] = int(accepted.sum())
            row[f'acceptance_{group}'] = float(accepted.mean())
            if group == 'id':
                row['accepted_id_accuracy'] = float((logits.argmax(1)[accepted] == archive['id_labels'][accepted]).mean()) if accepted.any() else None
        table.append(row)
    pd.DataFrame(table).to_csv(OUT / 'warning_rules_seed42.csv', index=False)
    # GVHD asks for the combined rule in the web. Compare all three without tuning on Test/OOD.
    selected = 'combined'
    model.save(ARTIFACTS / 'm2_seed42.keras')
    thresholds = {
        'model_id': 'M2_A1_FT3_seed42', 'seed': 42,
        'model_sha256': hashlib.sha256((ARTIFACTS / 'm2_seed42.keras').read_bytes()).hexdigest(),
        'calibration_split': 'validation', 'n_calibration': len(val),
        'quantile_method': 'linear', 'warning_comparison': '<',
        'selected_rule': selected, 'selection_basis': 'Combined rule requested in GVHD algorithm 5.1; not selected by Test performance',
        'rules': rules,
    }
    (ARTIFACTS / 'thresholds.json').write_text(json.dumps(thresholds, indent=2), encoding='utf8')
    (OUT / 'model_verification.json').write_text(json.dumps(verification, indent=2), encoding='utf8')
    print(json.dumps({'verification': verification, 'rules': table}, indent=2), flush=True)


if __name__ == '__main__':
    main()
