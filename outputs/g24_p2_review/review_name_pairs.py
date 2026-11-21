from pathlib import Path
import json,re,csv
O=Path(__file__).resolve().parent
rows=json.loads((O/'class_source_links.json').read_text(encoding='utf-8'));dec=json.loads((O/'source_decisions.json').read_text(encoding='utf-8'))
byref={r['ref']:r for r in dec['decisions']}
# Precise evidence locators for the name pairs already read in primary sources.
locations={2:'Viet Nam Creatures, đoạn Lan hài lá cứng/Paphiopedilum micranthum',3:'PPD Đan Mạch, p2, mục37',4:'VNUA2018, Bảng5,p298',5:'BotanyVN hồ sơ Calendula officinalis, trường tên Việt',6:'BotanyVN hồ sơ Lilium lancifolium, Vietnamese name',7:'AGI danh mục2009,mục14',8:'PPD Nhật,p6,mục151',9:'UMP hồ sơ Aconitum',11:'PPD Hàn Quốc,p3,mục67',12:'Tra cứu Dược liệu hồ sơ Tussilago farfara',17:'PDF TNU,p406,mục11',18:'PPD Hà Lan,p4,mục18, Alstroemeria hybrids',19:'VNUA2024,p1323,tóm tắt',20:'PDF New Zealand bản lưu,p5,mục1',24:'BotanyVN hồ sơ Alpinia purpurata',26:'BotanyVN hồ sơ Papaver rhoeas',29:'PPD Hà Lan,p1,mục1,Cynara scolymus',30:'PPD Hà Lan,p2,mục32,Dianthus barbatus',31:'PPD Hà Lan,p2,mục33,Dianthus caryophyllus',32:'PPD Nhật,p6,mục150,Phlox paniculata',34:'PPD Nhật,p6,mục146,Cosmos bipinnatus',39:'VAFS2015,p3771,mục20',41:'PPD Úc,p3,mục77',43:'VAAS2021,PDF trang in7–13,Gladiolus sp.',44:'PPD Đan Mạch,p4,mục10',47:'Kiểm lâm AG hồ sơ2723,Tagetes erecta và chi Tagetes',50:'Tra cứu Dược liệu,Taraxacum officinale',51:'PPD Hà Lan,p2,mục37,Petunia spp.',52:'PPD Nhật,p3,mục80,Viola tricolor',54:'VNUA2024,Hướng dương/Helianthus annuus (P1)',55:'Tóm tắt khóa luận2017,phần mở đầu Pelargonium (P1)',63:'PPD Nhật,p4,mục95,Rudbeckia hirta',72:'VAFS2014,p3334–3342,cấp chi Rhododendron (P1)',73:'HCMCOUJS2023,Bảng4,Nymphaea (P1)',74:'PPD Đan Mạch,p4,mục7,Rosa spp.',75:'BotanyVN hồ sơ Datura stramonium',77:'VNUA2022,p425,Đặt vấn đề: Chi Lạc tiên Passiflora',78:'BotanyVN bài159,khối Tên phổ thông/Tên khoa học',80:'BotanyVN chi Anthurium,trường tên Việt',81:'TDTU,Đại/Sứ,Plumeria rubra (P1)',83:'NTTU2022,tiêu đề và nội dung chi Hibiscus (P1)',84:'BotanyVN chi Aquilegia,trường tên Việt',85:'PPD Đan Mạch,p3,mục66,Adenium obesum',87:'BotanyVN bộ Magnoliales,phần giải thích chi Mộc lan Magnolia',89:'Tra cứu Dược liệu,Nasturtium officinale',90:'CTU2014,Canna/Dong riềng (P1)',91:'VNUA đề tài4923,tiêu đề chi Lan huệ/Hippeastrum (P1)',94:'Tra cứu Dược liệu,Digitalis purpurea',95:'BotanyVN chi Bougainvillea,trường tên Việt',96:'BotanyVN chi Camellia,trường tên Việt',98:'DLU1330,metadata Ruellia simplex/Chiều tím (P1)',101:'Sách2005,p172,Mỹ châu lăng tiêu/Campsis radicans (P1)',102:'Tra cứu Dược liệu,Belamcanda chinensis,Rẻ quạt-Xạ can'}
out=[]
for row in rows:
 if row['vietnamese']=='Chưa xác minh':status='Giữ chưa xác minh; không thêm tên Việt';loc='';proof=[]
 else:
  assert row['oxford_id'] in locations;loc=locations[row['oxford_id']];proof=[l['url'] for l in row['links'] if l['column']==5]
  status='Có đoạn/bảng đối chiếu tên ở phạm vi ghi rõ; không định danh mọi ảnh'
  if row['oxford_id']==20:status='Có cặp tên trong bản lưu; chưa xác minh xuất xứ bản PPD chính thức'
  if row['oxford_id']==98:status='Đối chiếu metadata nguồn chính qua lập chỉ mục P1; chưa xác minh trực tiếp toàn văn'
 out.append({**{k:row[k] for k in ['oxford_id','class_id','english','scientific','vietnamese']},'status':status,'evidence_location':loc,'source_urls':proof})
assert len(out)==102 and len(locations)==53
(O/'name_pair_review_102.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
with (O/'name_pair_review_102.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
for r in dec['decisions']:
 if r['ref']==53:r.update(level='content',finding='Đã đọc đoạn Lan hài lá cứng/Paphiopedilum micranthum trong bài Viet Nam Creatures; hỗ trợ cặp tên, không định danh ảnh Oxford.')
 if r['ref']==56:r.update(level='content',finding=r['finding']+' Bổ sung: các trang BotanyVN đã tải trực tiếp trong kiểm kê URL; đã đọc trường tên Việt của các hồ sơ dùng, lưu text theo mã URL.')
 if r['ref']==87:r.update(level='content',finding='VNUA20(4),425–435,2022; p425 ghi trực tiếp Chi Lạc tiên Passiflora thuộc họ Lạc tiên Passifloraceae. Bản văn PDF bị mã hóa dấu tiếng Việt, đã đối chiếu đúng đoạn, không đổi taxon hoặc tên.')
(O/'source_decisions.json').write_text(json.dumps(dec,ensure_ascii=False,indent=2),encoding='utf-8')
print('102 rows reviewed; 53 existing Vietnamese names traced, 49 left explicitly unverified; no names or class mappings changed')
