"""Complete the fixed-threshold table for the other two archived M2 runs."""
import io
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'tools'))
import numpy as np
import pandas as pd
import tensorflow as tf
from calibrate_demo import infer_paths, scores, OUT, DATA
from web.model import build_m2


def main():
    manifest = pd.read_csv(DATA / 'manifest.csv')
    val = manifest[manifest.split == 'validation'].sort_values('image_id')
    combined = []
    first = pd.read_csv(OUT / 'warning_rules_seed42.csv')
    first['seed'] = 42
    combined.extend(first.to_dict('records'))
    with zipfile.ZipFile(next(ROOT.glob('Oxford102_TN3_FINAL*.zip'))) as checkpoints, zipfile.ZipFile(next(ROOT.glob('TN4_STEP4_OOD*.zip'))) as archive:
        for seed in (52, 62):
            tf.keras.backend.clear_session()
            weights = DATA / f'm2_seed{seed}.weights.h5'
            weights.write_bytes(checkpoints.read(next(n for n in checkpoints.namelist() if n.endswith(f'TN3_FT3_seed{seed}/selected_best.weights.h5'))))
            model = build_m2(seed)
            model.load_weights(weights)
            source = np.load(io.BytesIO(archive.read(next(n for n in archive.namelist() if n.endswith(f'M2_seed{seed}_logits.npz')))))
            local = [DATA / 'oxford' / Path(p).name for p in source['id_paths'][:32]]
            check = infer_paths(model, local)
            delta = float(np.max(np.abs(tf.nn.softmax(check).numpy()-tf.nn.softmax(source['logits_id'][:32]).numpy())))
            if delta >= 1e-4:
                raise RuntimeError(f'Seed {seed} reference mismatch {delta}')
            saved = OUT / f'validation_logits_seed{seed}.npz'
            if saved.exists():
                logits = np.load(saved)['logits']
            else:
                logits = infer_paths(model, [DATA / 'oxford' / f'image_{i:05d}.jpg' for i in val.image_id])
                np.savez_compressed(saved, logits=logits, image_ids=val.image_id.to_numpy())
            msp, energy = scores(logits)
            rules = {
                'msp':{'msp':float(np.quantile(msp,.05,method='linear'))},
                'energy':{'energy':float(np.quantile(energy,.05,method='linear'))},
                'combined':{'msp':float(np.quantile(msp,.025,method='linear')),'energy':float(np.quantile(energy,.025,method='linear'))},
            }
            for name,threshold in rules.items():
                row={'seed':seed,'rule':name,**threshold}
                for group,key in [('id','logits_id'),('near','logits_unseen_flower'),('far','logits_non_flower')]:
                    sm,se=scores(source[key])
                    accept=(sm>=threshold.get('msp',-np.inf))&(se>=threshold.get('energy',-np.inf))
                    row[f'n_{group}']=len(accept)
                    row[f'accepted_{group}']=int(accept.sum())
                    row[f'acceptance_{group}']=float(accept.mean())
                    if group=='id':
                        row['accepted_id_accuracy']=float((source[key].argmax(1)[accept]==source['id_labels'][accept]).mean()) if accept.any() else None
                combined.append(row)
            print('Completed seed',seed,flush=True)
    table=pd.DataFrame(combined)
    table.to_csv(OUT/'warning_rules_all_seeds.csv',index=False)
    summary=table.groupby('rule')[['acceptance_id','acceptance_near','acceptance_far','accepted_id_accuracy']].agg(['mean','std'])*100
    summary.to_csv(OUT/'warning_rules_mean_std.csv')
    print(summary.round(3).to_string(),flush=True)


if __name__=='__main__':main()
