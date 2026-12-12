from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, KeepTogether, PageBreak, ListFlowable, ListItem)
NAVY=colors.HexColor("#1F3A6E")
S=lambda n,**k: ParagraphStyle(n,fontName=k.pop('fn','Helvetica'),**k)
st=dict(
 title=S('t',fontSize=26,leading=30,alignment=1,textColor=NAVY,fn='Helvetica-Bold'),
 sub=S('s',fontSize=15,leading=19,alignment=1,textColor=NAVY),
 tag=S('tg',fontSize=10.5,leading=14,alignment=1,spaceBefore=14),
 small=S('sm',fontSize=8,leading=11,textColor=colors.HexColor("#444444")),
 h1=S('h1',fontSize=15,leading=19,textColor=NAVY,fn='Helvetica-Bold',spaceBefore=12,spaceAfter=5),
 h2=S('h2',fontSize=11.5,leading=15,textColor=NAVY,fn='Helvetica-Bold',spaceBefore=8,spaceAfter=3),
 p=S('p',fontSize=9.5,leading=13,spaceAfter=4),
 b=S('b',fontSize=9.5,leading=13,leftIndent=14,bulletIndent=3,spaceAfter=2),
 c=S('c',fontSize=8.6,leading=11.6),
 ch=S('ch',fontSize=8.6,leading=11.6,fn='Helvetica-Bold'),
 q=S('q',fontSize=9.5,leading=12.5,fn='Helvetica-Bold',spaceAfter=3),
 a=S('a',fontSize=8.8,leading=12),
 lab=S('l',fontSize=8,leading=10,fn='Helvetica-Bold'),
)
LV={'EASY':("#E8F6E8","#2E8B2E"),'MEDIUM':("#FFF6D6","#B8860B"),'HARD':("#FBE3E3","#C0392B")}
def clean(t):
    for a,b in [("→","->"),("₹","Rs. "),("≈","~"),("■",""),("✓","")]: t=t.replace(a,b)
    return t
class Doc:
    def __init__(s,path,title,sub,tag):
        s.path=path; s.f=[]; s.qn=0
        s.f+=[Spacer(1,60*mm),Paragraph("Professional Communication",st['title']),Paragraph(clean(title),st['sub']),
              Paragraph(clean(tag),st['tag']),Spacer(1,14*mm),Paragraph("<b>Question Difficulty Legend</b>",S('lg',fontSize=8.5,alignment=1,spaceAfter=4))]
        row=[[Paragraph(x,S('x',fontSize=8,alignment=1,textColor=colors.HexColor(LV[x][1]))) for x in LV]]
        t=Table(row,colWidths=[57*mm]*3,rowHeights=9*mm)
        t.setStyle(TableStyle([('BACKGROUND',(i,0),(i,0),colors.HexColor(LV[k][0])) for i,k in enumerate(LV)]+
            [('BOX',(i,0),(i,0),0.7,colors.HexColor(LV[k][1])) for i,k in enumerate(LV)]+[('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
        s.f+=[t,Spacer(1,22*mm),Paragraph(clean(sub),st['small']),PageBreak()]
    def h1(s,t): s.f.append(Paragraph(clean(t),st['h1']))
    def h2(s,t): s.f.append(Paragraph(clean(t),st['h2']))
    def p(s,t): s.f.append(Paragraph(clean(t),st['p']))
    def bl(s,items):
        for i in items: s.f.append(Paragraph(clean(i),st['b'],bulletText='•'))
    def box(s,t,bg="#EEF2FA",bd="#1F3A6E"):
        tb=Table([[Paragraph(clean(t),st['c'])]],colWidths=[174*mm])
        tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),('BOX',(0,0),(-1,-1),0.8,colors.HexColor(bd)),('LEFTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
        s.f+=[KeepTogether(tb),Spacer(1,5)]
    def table(s,rows,widths):
        d=[[Paragraph(clean(c),st['ch'] if (i==0 or j==0) else st['c']) for j,c in enumerate(r)] for i,r in enumerate(rows)]
        t=Table(d,colWidths=[w*mm for w in widths],repeatRows=1)
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor("#DCE5F5")),('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#9AA9C6")),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
        s.f+=[t,Spacer(1,6)]
    def cmp(s,title,bad,good,why_bad,why_good):
        s.h2("Bad vs Good: "+title)
        for lab,txt,why,bg,bd in (("BAD",bad,why_bad,"#FBE3E3","#C0392B"),("GOOD",good,why_good,"#E8F6E8","#2E8B2E")):
            body=[Paragraph(f"<b>{lab}</b>",S('x',fontSize=8,textColor=colors.HexColor(bd)))]
            body+=[Paragraph(clean(x),st['c']) for x in txt]
            body.append(Paragraph("<i><b>Why:</b> "+clean(why)+"</i>",st['c']))
            tb=Table([[body]],colWidths=[174*mm])
            tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),('BOX',(0,0),(-1,-1),0.8,colors.HexColor(bd)),('LEFTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
            s.f+=[KeepTogether(tb),Spacer(1,4)]
    def q(s,lv,q,a):
        s.qn+=1; bg,bd=LV[lv]
        body=[Paragraph(f"Q{s.qn} &nbsp;&middot;&nbsp; <font color='{bd}'><b>{lv}</b></font>",st['lab']),Spacer(1,3),
              Paragraph(clean(q),st['q']),Paragraph("<b>Answer:</b> "+clean(a),st['a'])]
        tb=Table([[body]],colWidths=[174*mm])
        tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),('BOX',(0,0),(-1,-1),0.9,colors.HexColor(bd)),('LEFTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
        s.f+=[KeepTogether(tb),Spacer(1,6)]
    def build(s):
        def foot(c,d):
            c.setFont('Helvetica',8); c.setFillColor(colors.grey)
            if d.page>1: c.drawCentredString(A4[0]/2,10*mm,f"Professional Communication  |  page {d.page}")
        doc=BaseDocTemplate(s.path,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=16*mm,bottomMargin=18*mm)
        doc.addPageTemplates([PageTemplate(frames=[Frame(18*mm,18*mm,174*mm,A4[1]-34*mm,id='f',leftPadding=0,rightPadding=0)],onPage=foot)])
        doc.build(s.f)
