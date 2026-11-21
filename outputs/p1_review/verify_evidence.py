"""P1: read existing research artifacts; write only under outputs/p1_review."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,hashlib,re,io
import numpy as np
import pandas as pd

R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(4*1024*1024),b''):h.update(block)
 return h.hexdigest()
def tx(p):return ''.join(p.xpath('.//w:t/text()',namespaces=N))
baseline=O/'input_hashes.json'
assert not baseline.exists()
files=[]
for p in R.iterdir():
 if p.is_file():files.append(p)
for folder in ['data','artifacts','web','tests','tools']:
 files.extend(p for p in (R/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
files.extend(p for p in (R/'outputs/g01_g10').rglob('*') if p.is_file())
hashes={str(p.relative_to(R)):sha(p) for p in files}
baseline.write_text(json.dumps(hashes,ensure_ascii=False,indent=2),encoding='utf-8')
print('Baseline recorded',len(hashes),'files',flush=True)
report=R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx';x=E.fromstring(ZipFile(report).read('word/document.xml'));ps=x.xpath('.//w:body//w:p',namespaces=N)
q=json.loads((R/'outputs/reference_completion/verification.json').read_text(encoding='utf-8'))
assert sha(report)==q['output_sha256']
accept={'source_sha256':sha(report),'ref':q['preserved_live_ref'],'pageref':q['pageref_verified'],'locked':q['locked_reference_fields'],'missing':q['missing_targets'],'physical_pages':q['physical_pages_after'],'accepted_without_rework':True}
(O/'p01_acceptance.json').write_text(json.dumps(accept,indent=2),encoding='utf-8')

# G14: the archive's original manifest and split are the primary comparison.
archive=next(R.glob('Oxford102_TN2*.zip'));z=ZipFile(archive)
manifest_name=next(n for n in z.namelist() if n.endswith('manifest_seed42.csv'))
split_name=next(n for n in z.namelist() if n.endswith('split_seed42.npz'))
old=pd.read_csv(z.open(manifest_name));local=pd.read_csv(R/'data/manifest.csv')
keys=['image_id','original_label','class_id','split']
pd.testing.assert_frame_equal(old[keys].sort_values('image_id').reset_index(drop=True),local[keys].sort_values('image_id').reset_index(drop=True))
splits=np.load(io.BytesIO(z.read(split_name)),allow_pickle=False)
assert len(local)==8189 and local.image_id.nunique()==8189
assert set(local.class_id)==set(range(102))
for name,key in [('train','train_ids'),('validation','val_ids'),('test','test_ids')]:
 assert set(local.loc[local.split==name,'image_id'])==set(splits[key].tolist())
pairs=pd.read_csv(R/'outputs/g01_g10/dhash_visual_review.csv');hashes_df=pd.read_csv(R/'outputs/g01_g10/dhash_inventory.csv',dtype={'dhash':str}).set_index('image_id');lookup=local.set_index('image_id')
assert len(pairs)==6 and (pairs.visual_decision=='confirmed_near_duplicate').all()
for p in pairs.itertuples():
 for suffix in ['left','right']:
  image_id=int(getattr(p,'image_id_'+suffix));assert lookup.loc[image_id,'split']==getattr(p,'split_'+suffix)
  assert lookup.loc[image_id,'class_id']==getattr(p,'class_'+suffix)
 dist=(int(hashes_df.loc[p.image_id_left,'dhash'],16)^int(hashes_df.loc[p.image_id_right,'dhash'],16)).bit_count()
 assert dist==p.hamming and dist<=5
removed=sorted(set(pairs.loc[pairs.split_left=='test','image_id_left'])|set(pairs.loc[pairs.split_right=='test','image_id_right']))
assert removed==[1676,4737,5191]
test=local[local.split=='test'];retained=test[~test.image_id.isin(removed)]
assert len(test)==819 and len(retained)==816 and retained.class_id.nunique()==102
counts=local.groupby(['class_id','split']).size().unstack(fill_value=0).reindex(range(102));counts['test_after_exclusion']=retained.groupby('class_id').size().reindex(range(102),fill_value=0);counts['test_excluded']=counts['test']-counts['test_after_exclusion']
counts.to_csv(O/'g14_class_counts.csv')
word_counts={};start=next(i for i,p in enumerate(ps) if tx(p).startswith('Sau khi loại ba ảnh Test, số ảnh còn lại'))
for p in ps[start+1:]:
 m=re.fullmatch(r'(\d+) ảnh/lớp: ([\d, ]+)\.',tx(p))
 if not m:break
 for key in map(int,m[2].split(',')):
  assert key not in word_counts;word_counts[key]=int(m[1])
assert set(word_counts)==set(range(102))
mismatches=[{'class_id':i,'word':word_counts[i],'actual':int(counts.loc[i,'test_after_exclusion'])} for i in range(102) if word_counts[i]!=counts.loc[i,'test_after_exclusion']]

# Independent re-aggregation from saved prediction CSVs; never inference.
predzip=ZipFile(next(R.glob('TN1_ALL_RESULTS*.zip')));acc=[]
for model in ['M0','M1','M2','M3']:
 for seed in [42,52,62]:
  member=next(n for n in predzip.namelist() if n.endswith(f'{model}/seed_{seed}/predictions.csv'))
  p=pd.read_csv(predzip.open(member));assert set(p.image_id)==set(test.image_id)
  assert all(int(r.y_true)==int(lookup.loc[r.image_id,'class_id']) for r in p.itertuples())
  sub=p[~p.image_id.isin(removed)];assert len(sub)==816
  acc.append({'model':model,'seed':seed,'original_n':819,'remaining_n':816,'accuracy_original':float((p.y_true==p.y_pred).mean()),'accuracy_without_dhash_candidates':float((sub.y_true==sub.y_pred).mean())})
acc=pd.DataFrame(acc);saved=pd.read_csv(R/'outputs/g01_g10/dhash_sensitivity.csv')
joined=acc.merge(saved,on=['model','seed'],suffixes=('_new','_old'))
for col in ['accuracy_original','accuracy_without_dhash_candidates']:assert np.allclose(joined[col+'_new'],joined[col+'_old'],atol=1e-14,rtol=0)
acc.to_csv(O/'g14_accuracy_recheck.csv',index=False)
acc.groupby('model')[['accuracy_original','accuracy_without_dhash_candidates']].agg(['mean','std']).to_csv(O/'g14_accuracy_mean_sd.csv')
g14={'manifest_local_archive_match':True,'split_npz_ids_match':True,'original_split_counts':local.split.value_counts().to_dict(),'original_test_n':819,'supplementary_test_n':816,'classes_remaining':102,'excluded_ids':removed,'saved_confirmed_pairs':6,'saved_hash_distances_verified':True,'word_class_ids':len(word_counts),'class_count_mismatches':mismatches,'recomputed_saved_accuracy_matches':True,'archive_manifest_member':manifest_name,'archive_split_member':split_name,'limitation':'Read-only supplementary evaluation; no deletion or alteration of the original Test split. Historical HF revision remains unconfirmed.'}
(O/'g14_verification.json').write_text(json.dumps(g14,ensure_ascii=False,indent=2),encoding='utf-8')
print('G14',g14,flush=True)

# G16: extract already printed FT0 values; aggregate FT1-FT3 saved CSV.
nb=json.loads((R/'VER4.ipynb').read_text(encoding='utf-8'));records=[]
for seed,index in [(42,82),(52,91),(62,100)]:
 cell=nb['cells'][index];outs=''.join(''.join(o.get('text',[])) for o in cell.get('outputs',[]) if o.get('output_type')=='stream')
 values={k:float(re.search(r'(?m)^'+k+r':\s*([\d.]+)',outs)[1]) for k in ['val_accuracy','val_mca','val_macro_precision','val_macro_f1','val_top5']}
 records.append({'variant':'FT0','seed':seed,'source':'VER4.ipynb','cell_index_zero_based':index,**values})
pd.DataFrame(records).to_csv(O/'g16_ft0_source_extract.csv',index=False)
tn3=ZipFile(next(R.glob('Oxford102_TN3*.zip')));member=next(n for n in tn3.namelist() if n.endswith('TN3_final_9results.csv'));ft=pd.read_csv(tn3.open(member));ft.to_csv(O/'g16_ft1_ft3_source_extract.csv',index=False)
(O/'g16_sources.json').write_text(json.dumps({'ft0':records,'tn3_zip':str(next(R.glob('Oxford102_TN3*.zip')).name),'tn3_csv_member':member,'columns':list(ft.columns),'rows':ft.to_dict('records')},ensure_ascii=False,indent=2),encoding='utf-8')
print('G16 CSV columns',list(ft.columns),flush=True)

# G24: two-way citation inventory, excluding feedback and TOC.
start=next(i for i,p in enumerate(ps) if tx(p)=='CHƯƠNG 1 TỔNG QUAN VÀ ĐẶT VẤN ĐỀ');end=next(i for i in range(start,len(ps)) if tx(ps[i])=='TÀI LIỆU THAM KHẢO');app=next(i for i in range(end+1,len(ps)) if tx(ps[i]).startswith('PHỤ LỤC A BẢNG ÁNH XẠ'))
references={};used={};first=[]
for p in ps[end+1:app]:
 mat=re.match(r'^\[(\d+)\]\s*(.*)',tx(p))
 if mat:references[int(mat[1])]=mat[2]
for i in list(range(start,end))+list(range(app,len(ps))):
 p=ps[i]
 if p.xpath('.//w:color[@w:val="FF0000"]',namespaces=N):continue
 t=tx(p)
 t=re.sub(r'\[(\d+)\]\s*[–−-]\s*\[(\d+)\]',lambda m:' '.join(f'[{k}]' for k in range(int(m[1]),int(m[2])+1)),t)
 for mat in re.finditer(r'\[(\d+)\]',t):
  key=int(mat[1])
  if key not in used:first.append(key)
  used.setdefault(key,[]).append(i+1)
citations={'references_count':len(references),'references':references,'used_locations':used,'unused':sorted(set(references)-set(used)),'undefined':sorted(set(used)-set(references)),'first_appearance_order':first,'sequential_first_appearance':first==list(range(1,94))}
(O/'g24_citation_inventory.json').write_text(json.dumps(citations,ensure_ascii=False,indent=2),encoding='utf-8')
print('G24 citations',len(references),'unused',citations['unused'],'undefined',citations['undefined'],'first-order',citations['sequential_first_appearance'],flush=True)
