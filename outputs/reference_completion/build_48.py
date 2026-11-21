from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json,hashlib,re
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
S=R/'47_BaoCaoKLTN_Sua_ThamChieu.docx';D=R/'48_BaoCaoKLTN_HoanThien_ThamChieu.docx'
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def q(t):return '{'+N['w']+'}'+t
def tx(p):return ''.join(p.xpath('.//w:t/text()|.//m:t/text()',namespaces=N))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
z=ZipFile(S);x=E.fromstring(z.read('word/document.xml'));before=deepcopy(x);ps=x.xpath('.//w:body//w:p',namespaces=N)
inv=json.loads((R/'outputs/reference_review/reference_inventory.json').read_text(encoding='utf-8'))
pending=[r for r in inv['inventory'] if r['status']=='pending_empty_locked'];assert len(pending)==22
decisions=[]
for row in pending:
    p=ps[row['p46']-1];assert tx(p)==row['context']
    chars=p.xpath('.//w:fldChar',namespaces=N);assert len(chars)==3
    assert [c.get(q('fldCharType')) for c in chars]==['begin','separate','end']
    assert chars[0].get(q('fldLock')) in ['1','true']
    assert p.xpath('.//w:instrText/text()',namespaces=N)==[' REF Bang_4_4 \\h ']
    a=p.index(chars[0].getparent());b=p.index(chars[-1].getparent())
    nodes=list(p)[a:b+1]
    assert len(nodes)==4 and all(c.tag==q('r') for c in nodes)
    assert not any(c.xpath('.//w:t|.//m:oMath|.//w:drawing|.//w:bookmarkStart|.//w:bookmarkEnd',namespaces=N) for c in nodes)
    assert b==len(p)-1 # Standalone, empty field after the complete prose.
    for c in nodes:p.remove(c)
    assert tx(p)==row['context']
    reason=('Danh sách số ảnh theo class_id; trường ở sau dấu kết câu, không thuộc một câu dẫn. Bảng 4.4 là bảng chỉ số mô hình, không phải bảng phân bố lớp.' if row['id'] in [f'R{i:03}' for i in range(13,32)] else 'Đoạn chú giải ngay dưới Bảng 4.4; không có nhãn/câu dẫn chứa trường. Xóa trường rỗng không làm mất chú giải hoặc liên kết trong câu.' if row['id'] in ['R049','R050'] else 'Đoạn ngưỡng của §4.5.4 liên quan Bảng 4.16 đã được dẫn ở đoạn trước; trường rỗng Bang_4_4 ở cuối đoạn không phục vụ câu dẫn đó.')
    decisions.append({'id':row['id'],'p47':row['p46'],'section':row['section'],'text':row['context'],'action':'removed_empty_redundant_field','reason':reason,'visible_text_preserved':True})

front=[]
for label,target in [('DANH MỤC HÌNH ẢNH','Truoc_205'),('DANH MỤC BẢNG BIỂU','Truoc_227'),('DANH MỤC CÁC THUẬT NGỮ VIẾT TẮT','Truoc_257')]:
    p=next(p for p in ps if tx(p).startswith(label) and p.findall(q('hyperlink')))
    links=p.findall(q('hyperlink'));assert len(links)==2 and all(a.get(q('anchor'))==target for a in links)
    target_node=x.xpath('.//w:bookmarkStart[@w:name="'+target+'"]',namespaces=N);assert len(target_node)==1
    assert tx(target_node[0].getparent())==label
    page_link=links[1];old=tx(page_link);at=p.index(page_link)
    rr=page_link.find(q('r'));fmt=rr.find(q('rPr'))
    def run(child):
        r=E.Element(q('r'))
        if fmt is not None:r.append(deepcopy(fmt))
        r.append(child);return r
    parts=[]
    for typ in ['begin','code','separate','cache','end']:
        if typ in ['begin','separate','end']:
            e=E.Element(q('fldChar'));e.set(q('fldCharType'),typ)
            if typ=='begin':e.set(q('dirty'),'true')
        elif typ=='code':
            e=E.Element(q('instrText'));e.set('{http://www.w3.org/XML/1998/namespace}space','preserve');e.text=f' PAGEREF {target} \\* roman \\h '
        else:e=E.Element(q('t'));e.text=''
        parts.append(run(e))
    p.remove(page_link)
    for j,r in enumerate(parts):p.insert(at+j,r)
    front.append({'label':label,'target':target,'old_static_page':old,'field':f'PAGEREF {target} \\* roman \\h','result':'awaiting_Word_update'})

def body(x):
    ps=x.xpath('.//w:body//w:p',namespaces=N);j=next(i for i,p in enumerate(ps) if tx(p).startswith('NHẬN XÉT VÀ GÓP Ý'));return ps[j:]
assert list(map(tx,body(x)))==list(map(tx,body(before)))
for tag in ['w:tbl','m:oMath','a:blip']:
    assert [E.tostring(e) for e in x.xpath('.//'+tag,namespaces=N)]==[E.tostring(e) for e in before.xpath('.//'+tag,namespaces=N)]
assert len(x.xpath('.//w:fldChar[@w:fldLock]',namespaces=N))==0
assert not D.exists()
with ZipFile(D,'w',ZIP_DEFLATED) as out:
    for info in z.infolist():out.writestr(info,E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/document.xml' else z.read(info.filename))
(O/'48_KiemTra_Word.docx').write_bytes(D.read_bytes())
baseline={str(p):sha(p) for p in [S,R/'KET_QUA_SUA_THAM_CHIEU.md',R/'46_BaoCaoKLTN_KeThua_G07_G10_KhacPhuc_P0.docx']}
result={'source_sha256':sha(S),'baseline_hashes':baseline,'removed':decisions,'moved':0,'unresolved':0,'new_pagerefs':front,'preserved':{'body_text':True,'table_xml':True,'math_xml':True,'drawing_xml':True,'other_zip_parts':True}}
(O/'changes.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('Built 48: removed 22 isolated empty fields; inserted 3 live PAGEREF fields without hard-coded replacement page values; all body text, tables, math and drawings unchanged.')
