from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import re, json, hashlib

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
SOURCE = ROOT / '46_BaoCaoKLTN_KeThua_G07_G10_KhacPhuc_P0.docx'
DEST = ROOT / '47_BaoCaoKLTN_Sua_ThamChieu.docx'
N = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main', 'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math', 'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
def q(t): return '{'+N['w']+'}'+t
def text(p): return ''.join(p.xpath('.//w:t/text()', namespaces=N))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
z = ZipFile(SOURCE)
x = E.fromstring(z.read('word/document.xml'))
original = deepcopy(x)
ps = x.xpath('.//w:body//w:p', namespaces=N)
names = set(x.xpath('.//w:bookmarkStart/@w:name', namespaces=N))
fields = []
stack = []
section = ''
for pi,p in enumerate(ps,1):
    sty = p.xpath('./w:pPr/w:pStyle/@w:val', namespaces=N)
    if sty and sty[0] in ['2','3','4']: section = text(p)
    for e in p.iter():
        if e.tag == q('fldChar'):
            typ=e.get(q('fldCharType'))
            if typ=='begin': stack.append({'begin':e,'code':'','cache':'','separated':False,'p':pi,'section':section})
            elif typ=='separate' and stack: stack[-1]['separated']=True
            elif typ=='end' and stack:
                f=stack.pop(); f['end']=e; fields.append(f)
        elif stack and e.tag==q('instrText') and not stack[-1]['separated']: stack[-1]['code']+=e.text or ''
        elif stack and e.tag==q('t') and stack[-1]['separated']: stack[-1]['cache']+=e.text or ''
assert not stack
bad=[]
for f in fields:
    mat=re.match(r'\s*(REF|PAGEREF)\s+([^\s\\]+)', f['code'])
    if mat and mat[2] not in names:
        f['kind'],f['target']=mat.groups(); bad.append(f)
bad.sort(key=lambda f:(f['p'], list(ps[f['p']-1].iter()).index(f['begin'])))
assert len(bad)==73 and len({f['target'] for f in bad})==32

targets=[]
nextid=max(map(int,x.xpath('.//w:bookmarkStart/@w:id',namespaces=N)))+1
for name in sorted({f['target'] for f in bad}):
    kind,ch,num=name.split('_'); label=('Bảng' if kind=='Bang' else 'Hình')+' '+ch+'.'+num+'.'
    candidates=[(i,p) for i,p in enumerate(ps,1) if text(p).startswith(label) and p.xpath('./w:pPr/w:pStyle/@w:val',namespaces=N)==(['67'] if kind=='Bang' else ['68'])]
    assert len(candidates)==1,(name,len(candidates))
    pi,p=candidates[0]
    code=p.xpath('.//w:instrText/text()',namespaces=N)
    assert any('SEQ '+('Bang' if kind=='Bang' else 'Hinh')+'Chuong'+ch in c for c in code)
    runs=p.findall(q('r')); prefix=runs[0]; tt=prefix.find(q('t'))
    assert tt.text==('Bảng ' if kind=='Bang' else 'Hình ')+ch+'.'
    chapter=deepcopy(prefix); chapter.find(q('t')).text=ch+'.'
    tt.text='Bảng ' if kind=='Bang' else 'Hình '
    tt.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    p.insert(p.index(prefix)+1,chapter)
    bs=E.Element(q('bookmarkStart'));bs.set(q('id'),str(nextid));bs.set(q('name'),name)
    be=E.Element(q('bookmarkEnd'));be.set(q('id'),str(nextid))
    p.insert(p.index(chapter),bs)
    ending=next(r for r in runs if r.xpath('./w:fldChar[@w:fldCharType="end"]',namespaces=N))
    p.insert(p.index(ending)+1,be)
    targets.append({'name':name,'p':pi,'caption':text(p),'bookmark_text':ch+'.'+num,'id':nextid})
    nextid+=1

inventory=[]
for i,f in enumerate(bad,1):
    if f['target']=='Bang_4_1' and not f['cache']:
        # This paragraph explicitly cites Bảng 4.1 in static text, while the
        # empty REF was left at its end. Reuse that REF at the citation itself.
        p=ps[f['p']-1]; r=p.find(q('r')); t=r.find(q('t'))
        before,after=t.text.split('4.1',1)
        t.text=before;t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
        tail=deepcopy(r);tail.find(q('t')).text=after
        fruns=[c for c in list(p) if c is not r and c.tag==q('r')]
        assert len(fruns)==4
        for c in fruns:p.remove(c)
        at=p.index(r)+1
        for c in fruns[:3]:p.insert(at,c);at+=1
        cached=deepcopy(r);cached.find(q('t')).text='4.1';p.insert(at,cached);at+=1
        p.insert(at,fruns[3]);p.insert(at+1,tail)
        f['cache']='4.1'
    pending=not f['cache'].strip()
    if pending:
        # No displayed reference or grammatical citation: retain, but prevent F9
        # from injecting an unsubstantiated number into research prose.
        assert f['target']=='Bang_4_4'
        f['begin'].set(q('fldLock'),'true')
    inventory.append({'id':f'R{i:03d}','p46':f['p'],'section':f['section'],'target':f['target'],'code':f['code'],'cache46':f['cache'],'context':text(ps[f['p']-1]),'status':'pending_empty_locked' if pending else 'repaired_live','target_p46':next(t['p'] for t in targets if t['name']==f['target'])})
assert sum(r['status']=='pending_empty_locked' for r in inventory)==22
# Preservation: adding bookmarks/splitting caption runs does not alter a character.
assert text(x)==text(original)
for tag in ['m:oMath','a:blip','w:tbl']:
    assert len(x.xpath('.//'+tag,namespaces=N))==len(original.xpath('.//'+tag,namespaces=N))
assert [E.tostring(a) for a in x.xpath('.//m:oMath',namespaces=N)]==[E.tostring(a) for a in original.xpath('.//m:oMath',namespaces=N)]
assert [E.tostring(a) for a in x.xpath('.//w:tbl',namespaces=N)]==[E.tostring(a) for a in original.xpath('.//w:tbl',namespaces=N)]
assert [a.text for a in x.xpath('.//w:instrText',namespaces=N)]==[a.text for a in original.xpath('.//w:instrText',namespaces=N)]
assert not DEST.exists()
with ZipFile(DEST,'w',ZIP_DEFLATED) as out:
    for info in z.infolist():
        out.writestr(info,E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/document.xml' else z.read(info.filename))
checking=OUT/'47_KiemTra_Truong.docx'
checking.write_bytes(DEST.read_bytes())
result={'source':str(SOURCE),'source_sha256':sha(SOURCE),'output_sha256':sha(DEST),'missing_occurrences_before':73,'missing_targets_before':32,'restored_bookmarks':32,'repaired_live':51,'pending_empty_locked':22,'inventory':inventory,'targets':targets,'preservation':{'all_visible_text_identical':True,'all_table_xml_identical':True,'all_math_xml_identical':True,'all_field_instructions_identical':True,'other_zip_parts_identical':True}}
(OUT/'reference_inventory.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['inventory','targets']},ensure_ascii=False,indent=2))
