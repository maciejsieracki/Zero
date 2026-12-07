# Generator PDF tekstu audiobooka E01 z pliku .md (ReportLab + DejaVuSans, polskie znaki).
# Uzycie: python3 narzedzia/audiobook_md_do_pdf.py docs/audiobook/ZERO-AUDIO-001-e01-audiobook/e01_audiobook.md docs/audiobook/ZERO-AUDIO-001-e01-audiobook/e01_audiobook.pdf
# Wymaga: pip install reportlab, czcionki fonts-dejavu-core. (ECHO-150)
import sys
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DejaVuSans','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuSans-Bold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
src,out=sys.argv[1],sys.argv[2]
body=ParagraphStyle('b',fontName='DejaVuSans',fontSize=11.5,leading=17,spaceAfter=8)
dlg=ParagraphStyle('d',parent=body,leftIndent=12)
h1=ParagraphStyle('h1',fontName='DejaVuSans-Bold',fontSize=17,leading=22,spaceAfter=10)
h2=ParagraphStyle('h2',fontName='DejaVuSans-Bold',fontSize=12,leading=16,spaceBefore=8,spaceAfter=6)
story=[]
for line in open(src,encoding='utf-8').read().split('\n'):
    t=line.strip()
    if not t: continue
    if t.startswith('## '): story.append(Paragraph(escape(t[3:]),h2))
    elif t.startswith('# '): story.append(Paragraph(escape(t[2:]),h1))
    elif t.startswith('—'): story.append(Paragraph(escape(t),dlg))
    else: story.append(Paragraph(escape(t),body))
doc=SimpleDocTemplate(out,pagesize=A4,leftMargin=25*mm,rightMargin=25*mm,topMargin=22*mm,bottomMargin=22*mm,
    title='ZERO. Odcinek pierwszy: Adam — tekst audiobooka',author='Maciej Sieracki')
def _f(c,d): c.setFont('DejaVuSans',11.5)
from reportlab.pdfgen.canvas import Canvas
class C(Canvas):
    def __init__(s,*a,**k):
        k['initialFontName']='DejaVuSans'; k['initialFontSize']=11.5; Canvas.__init__(s,*a,**k)
doc.build(story,onFirstPage=_f,onLaterPages=_f,canvasmaker=C)
