from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'outputs/p1_review'))
from merge_field_caches import fields, N

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

documents = [next(ROOT.glob(f'{v}_BaoCao*.docx')) for v in (50, 51)]
archives = [ZipFile(p) for p in documents]
trees = [E.fromstring(z.read('word/document.xml')) for z in archives]
changed_parts = [n for n in archives[0].namelist() if archives[0].read(n) != archives[1].read(n)]
assert set(changed_parts) == {'word/document.xml'} | {f'word/media/image{i}.png' for i in range(19, 26)}
source = ZipFile(ROOT / '41_BaoCaoKLTN_XuLy_G01_G10.docx')
for i in range(19, 26):
    name = f'word/media/image{i}.png'
    assert archives[1].read(name) == source.read(name)
cache_changes = []
for tree in trees:
    caches = [f for f in fields(tree) if re.match(r'\s*PAGEREF\s', f['code'])]
    cache_changes.append([(f['code'], f['text']) for f in caches])
    for field in caches:
        field['nodes'][0].text = '[PAGEREF]'
        for node in field['nodes'][1:]:
            node.text = ''
def paragraphs(tree):
    return [''.join(p.xpath('.//w:t/text() | .//*[local-name()="t" and namespace-uri()="http://schemas.openxmlformats.org/officeDocument/2006/math"]/text()', namespaces=N)) for p in tree.xpath('.//w:p', namespaces=N)]
assert paragraphs(trees[0]) == paragraphs(trees[1])
for expression in ('.//w:bookmarkStart | .//w:bookmarkEnd',):
    assert [E.tostring(e) for e in trees[0].xpath(expression, namespaces=N)] == [E.tostring(e) for e in trees[1].xpath(expression, namespaces=N)]
# Bibliography run formatting changes legitimately alter hyperlink child XML.
# Verify destination attributes and displayed text independently of formatting.
def hyperlinks(tree):
    return [(dict(e.attrib), ''.join(e.xpath('.//w:t/text()', namespaces=N))) for e in tree.xpath('.//w:hyperlink', namespaces=N)]
assert hyperlinks(trees[0]) == hyperlinks(trees[1])
baseline = json.loads((OUT / 'input_hashes.json').read_text(encoding='utf-8'))
changes = [p for p, sha in baseline.items() if not (ROOT / p).is_file() or digest(ROOT / p) != sha]
authorized = {'README.md', 'PROJECT_STRUCTURE.md', 'docs/IMPLEMENTATION_PLAN.md'}
assert {p.replace('\\', '/') for p in changes} <= authorized, changes
links = {}
for name in ['README.md', 'PROJECT_STRUCTURE.md', 'docs/IMPLEMENTATION_PLAN.md', 'KET_QUA_HOAN_THIEN_G24.md', 'KET_QUA_RA_SOAT_P2.md']:
    path = ROOT / name
    broken = []
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        target = target.strip('<>').split('#')[0]
        destination = path.parent / target
        generated_result = OUT / 'final_handoff_verification.json'
        if target and not re.match(r'\w+://', target) and destination.resolve() != generated_result.resolve() and not destination.exists():
            broken.append(target)
    links[name] = broken
assert not any(links.values()), links
result = {
    'status': 'chờ nhóm nghiệm thu',
    'sha256': {p.name: digest(p) for p in documents},
    'pdf_sha256': digest(OUT / '51_review_final.pdf'),
    'pdf_pages': len(PdfReader(OUT / '51_review_final.pdf').pages),
    'full_paragraph_text_equal_except_pageref': True,
    'paragraphs': len(paragraphs(trees[1])),
    'pageref_changes_50_to_51': sum(a != b for a, b in zip(*cache_changes)),
    'changed_package_parts': changed_parts,
    'drawing_elements': len(trees[1].xpath('.//w:drawing', namespaces=N)),
    'appendix_rows_including_header': len(trees[1].xpath('.//w:tbl', namespaces=N)[-1].findall('w:tr', N)),
    'files_checked': len(baseline),
    'authorized_documentation_changes': changes,
    'unexpected_changes': [],
    'broken_local_links': links,
}
(OUT / 'final_handoff_verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result, ensure_ascii=False, indent=2))
