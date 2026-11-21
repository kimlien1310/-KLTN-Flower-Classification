"""Draw diagrams of the implemented system, with no generated experimental imagery."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

OUT=Path(__file__).resolve().parents[1]/'outputs/g01_g10'
FONT='C:/Windows/Fonts/arial.ttf'

def diagram(name, nodes, arrows, size=(1600,900)):
    im=Image.new('RGB',size,'white');d=ImageDraw.Draw(im)
    font=ImageFont.truetype(FONT,29)
    for start,end in arrows:
        a=nodes[start];b=nodes[end]
        x1,y1=(a[0]+a[2])/2,(a[1]+a[3])/2
        x2,y2=(b[0]+b[2])/2,(b[1]+b[3])/2
        dx,dy=x2-x1,y2-y1
        scale1=min((a[2]-a[0])/2/abs(dx) if dx else 1e6,(a[3]-a[1])/2/abs(dy) if dy else 1e6)
        scale2=min((b[2]-b[0])/2/abs(dx) if dx else 1e6,(b[3]-b[1])/2/abs(dy) if dy else 1e6)
        p=(x1+dx*scale1,y1+dy*scale1);q=(x2-dx*scale2,y2-dy*scale2)
        d.line([p,q],fill='black',width=3)
        angle=math.atan2(dy,dx)
        tri=[q,(q[0]-18*math.cos(angle-.4),q[1]-18*math.sin(angle-.4)),(q[0]-18*math.cos(angle+.4),q[1]-18*math.sin(angle+.4))]
        d.polygon(tri,fill='black')
    for x1,y1,x2,y2,text in nodes:
        d.rounded_rectangle((x1,y1,x2,y2),radius=18,fill='white',outline='black',width=3)
        box=d.multiline_textbbox((0,0),text,font=font,spacing=14,align='center')
        d.multiline_text(((x1+x2-box[2])/2,(y1+y2-box[3])/2),text,font=font,fill='black',spacing=14,align='center')
    im.save(OUT/name)

diagram('use_cases.png',[
 (80,350,360,530,'Người dùng'),(600,80,1460,220,'Chọn và xem trước một ảnh'),
 (600,280,1460,420,'Gửi yêu cầu nhận diện'),(600,480,1460,620,'Xem Top-1, Top-5 và tên hoa'),
 (600,680,1460,820,'Xem cảnh báo hoặc thông báo lỗi')],[(0,1),(0,2),(0,3),(0,4)])
diagram('architecture.png',[
 (80,80,650,240,'Trình duyệt\nHTML · CSS · JavaScript'),
 (950,80,1520,240,'Flask\n/ · /predict · /health'),
 (950,370,1520,560,'Mô-đun suy luận\nGiải mã → cắt giữa → M2'),
 (80,370,650,560,'Hiện vật nạp một lần\n.keras · labels.json · thresholds.json'),
 (950,690,1520,850,'Hậu xử lý\nTop-5 · cảnh báo · JSON')],[(0,1),(1,2),(3,2),(2,4),(4,0)])
diagram('sequence.png',[
 (90,50,1510,150,'1. Trình duyệt gửi POST /predict với trường image'),
 (90,250,1510,350,'2. Flask kiểm tra tệp → lỗi 400 nếu yêu cầu không hợp lệ'),
 (90,450,1510,550,'3. Giải mã → lỗi 422 nếu hỏng → tiền xử lý → M2'),
 (90,650,1510,750,'4. Softmax → Top-5 → so ngưỡng → JSON → giao diện')],[(0,1),(1,2),(2,3)],(1600,820))

# UML-style lifelines and messages for an actual request, rather than a flowchart.
im=Image.new('RGB',(1600,1050),'white');d=ImageDraw.Draw(im)
font=ImageFont.truetype(FONT,27)
columns=[(180,'Trình duyệt'),(620,'Flask'),(1060,'Suy luận'),(1450,'Hiện vật')]
for x,label in columns:
    d.rectangle((x-125,35,x+125,105),outline='black',width=3)
    d.text((x,70),label,font=font,anchor='mm',fill='black')
    for y in range(120,1000,22):d.line((x,y,x,y+12),fill='#777777',width=2)
messages=[(1450,1060,170,'Nạp .keras, nhãn, ngưỡng khi khởi động'),
          (180,620,300,'POST /predict + ảnh'),(620,1060,430,'Kiểm tra tệp; gọi predict'),
          (1060,1060,550,'Giải mã → tiền xử lý → M2'),
          (1060,1060,665,'Top-5 và cảnh báo'),(1060,620,790,'Kết quả hoặc lỗi'),
          (620,180,920,'JSON / HTTP status')]
for x1,x2,y,label in messages:
    if x1==x2:
        d.line((x1,y,x1+140,y,x1+140,y+48,x1,y+48),fill='black',width=3)
        d.polygon([(x1,y+48),(x1+17,y+40),(x1+17,y+56)],fill='black')
        d.text((x1+150,y+15),label,font=ImageFont.truetype(FONT,23),fill='black')
    else:
        d.line((x1,y,x2,y),fill='black',width=3)
        sign=1 if x2>x1 else -1
        d.polygon([(x2,y),(x2-sign*18,y-9),(x2-sign*18,y+9)],fill='black')
        d.text(((x1+x2)/2,y-25),label,font=font,anchor='mm',fill='black')
im.save(OUT/'sequence.png')

im=Image.new('RGB',(1600,900),'white');d=ImageDraw.Draw(im)
font=ImageFont.truetype(FONT,30)
d.rectangle((500,30,1550,870),outline='black',width=3)
d.text((1025,65),'Ứng dụng nhận diện 102 lớp hoa',font=font,anchor='mm',fill='black')
d.ellipse((170,300,260,390),outline='black',width=4)
d.line((215,390,215,580),fill='black',width=4)
d.line((100,450,330,450),fill='black',width=4)
d.line((215,580,120,700),fill='black',width=4)
d.line((215,580,310,700),fill='black',width=4)
d.text((215,760),'Người dùng',font=font,anchor='mm',fill='black')
for y,text in [(180,'Chọn và xem trước ảnh'),(370,'Yêu cầu nhận diện'),(560,'Xem tên và Top-5'),(750,'Xem cảnh báo hoặc lỗi')]:
    d.line((330,450,650,y),fill='black',width=2)
    d.ellipse((650,y-65,1430,y+65),fill='white',outline='black',width=3)
    d.text((1040,y),text,font=font,anchor='mm',fill='black')
im.save(OUT/'use_cases.png')
