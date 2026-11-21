from pathlib import Path
from PIL import Image,ImageDraw
from pypdf import PdfReader
import subprocess,json
O=Path(__file__).resolve().parent
exe=Path('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1118-904-0_26.1118.904.0_x64__3k8sg7r9htsxt/dependencies/native/poppler/Library/bin/pdftoppm.exe')
assert exe.is_file()
pdf=O/'49_word_review_final.pdf';out=O/'rendered';out.mkdir(exist_ok=True)
subprocess.run([str(exe),'-r','100','-png',pdf.name,'rendered/page'],cwd=O,check=True,capture_output=True)
pages=sorted(out.glob('page-*.png'));assert len(pages)==len(PdfReader(pdf).pages)
for j in range(0,len(pages),20):
 sheet=Image.new('RGB',(1500,5*454),'#dddddd');draw=ImageDraw.Draw(sheet)
 for k,p in enumerate(pages[j:j+20]):
  im=Image.open(p).convert('RGB');im.thumbnail((367,423));x=(k%4)*375;y=(k//4)*454
  sheet.paste(im,(x,y+23));draw.text((x+8,y+5),f'Page {j+k+1}',fill='black')
 sheet.save(out/f'contact-{j//20+1:02}.png')
print('Rendered',len(pages),'page PNGs and',len(list(out.glob('contact-*.png'))),'overview sheets')
