from pathlib import Path
from pypdf import PdfReader
import subprocess,sys
O=Path(__file__).resolve().parent;v=sys.argv[1];assert v in ['50','51']
exe=Path('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1118-904-0_26.1118.904.0_x64__3k8sg7r9htsxt/dependencies/native/poppler/Library/bin/pdftoppm.exe')
folder=O/('render51final' if v=='51' else 'render50');folder.mkdir(exist_ok=True)
pdf='51_review_final.pdf' if v=='51' else '50_review.pdf'
subprocess.run([str(exe),'-r','100','-png',pdf,folder.name+'/page'],cwd=O,check=True,capture_output=True)
assert len(list(folder.glob('page-*.png')))==len(PdfReader(O/pdf).pages)
print(v,':',len(list(folder.glob('page-*.png'))),'pages rendered at100dpi')
