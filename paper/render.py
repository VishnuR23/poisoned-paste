"""Small two-column PDF builder (no LaTeX on this machine)."""
import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image, Table, TableStyle, NextPageTemplate, FrameBreak, KeepTogether
W,H=letter; MX,MY=.78*inch,.8*inch; GAP=.28*inch; CW=(W-2*MX-GAP)/2
body=PS("b",fontName="Times-Roman",fontSize=10,leading=12.1,alignment=4,spaceAfter=5)
st=dict(b=body,h=PS("h",parent=body,fontName="Times-Bold",fontSize=12,leading=14,alignment=0,spaceBefore=7,spaceAfter=4,keepWithNext=1),
 s=PS("s",parent=body,fontName="Times-Bold",fontSize=10.3,leading=12.4,alignment=0,spaceBefore=3,spaceAfter=2,keepWithNext=1),
 l=PS("l",parent=body,leftIndent=11,bulletIndent=2,spaceAfter=2.5),c=PS("c",parent=body,fontSize=8.7,leading=10.3,alignment=0,spaceBefore=3,spaceAfter=8),
 q=PS("q",parent=body,fontSize=8.8,leading=10.6,leftIndent=8,rightIndent=6,alignment=0),r=PS("r",parent=body,fontSize=8.5,leading=10,leftIndent=11,firstLineIndent=-11,alignment=0,spaceAfter=2.5),
 t=PS("t",fontName="Times-Bold",fontSize=17,leading=20,alignment=1),a=PS("a",fontName="Times-Roman",fontSize=11,leading=13.5,alignment=1),
 ab=PS("ab",parent=body,fontSize=9.6,leading=11.6,leftIndent=.35*inch,rightIndent=.35*inch))
cell=PS("cell",fontName="Times-Roman",fontSize=8.5,leading=9.9); cellb=PS("cellb",parent=cell,fontName="Times-Bold")
def P(x,k="b"): return Paragraph(x,st[k])
def bullets(xs): return [Paragraph(x,st["l"],bulletText="\u2022") for x in xs]
def fig(path,cap,w=CW):
    iw,ih=ImageReader(path).getSize(); return KeepTogether([Image(path,w,w*ih/iw),P(cap,"c")])
def table(rows,widths,cap):
    d=[[Paragraph(str(c),cellb if i==0 else cell) for c in r] for i,r in enumerate(rows)]
    t=Table(d,[CW*w for w in widths]); t.setStyle(TableStyle([("LINEABOVE",(0,0),(-1,0),.8,colors.black),("LINEBELOW",(0,0),(-1,0),.5,colors.black),("LINEBELOW",(0,-1),(-1,-1),.8,colors.black),("LEFTPADDING",(0,0),(-1,-1),2),("RIGHTPADDING",(0,0),(-1,-1),2),("TOPPADDING",(0,0),(-1,-1),1.5),("BOTTOMPADDING",(0,0),(-1,-1),1.8),("VALIGN",(0,0),(-1,-1),"TOP")]))
    return KeepTogether([P(cap,"c"),t,Spacer(1,8)])
def build(out,title,abstract,story,top_h):
    def foot(c,d): c.setFont("Times-Roman",9); c.drawCentredString(W/2,.45*inch,str(d.page))
    col=lambda x,h,i:Frame(x,MY,CW,h,0,0,0,0,id=i); full=H-2*MY
    doc=BaseDocTemplate(out,pagesize=letter,title=title,author="Vishnu Rajeev")
    doc.addPageTemplates([PageTemplate("first",[Frame(MX,H-MY-top_h,W-2*MX,top_h,0,0,0,0,id="top"),col(MX,full-top_h,"a"),col(MX+CW+GAP,full-top_h,"b")],onPage=foot),PageTemplate("rest",[col(MX,full,"c"),col(MX+CW+GAP,full,"d")],onPage=foot)])
    head=[P(title,"t"),Spacer(1,7),P("Vishnu Rajeev<br/>University of California, Berkeley<br/>22 December 2026 \u00b7 Draft","a"),Spacer(1,9),P("<b>Abstract.</b> "+abstract,"ab"),NextPageTemplate("rest"),FrameBreak()]
    doc.build(head+story); from pypdf import PdfReader; return len(PdfReader(out).pages)
