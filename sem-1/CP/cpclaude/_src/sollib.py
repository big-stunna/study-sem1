"""Compact answer-sheet builder for CP assignment solutions.
Design: serif answer text, sans question line, number in a left gutter, code beside its output.
Reuses lib.py for markup, C highlighting and real compile-and-run."""
import re
from lib import *
from lib import _esc
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable

for k, f in {'Serif': 'NotoSerif-Regular.ttf', 'Serif-B': 'NotoSerif-Bold.ttf', 'Serif-I': 'NotoSerif-Italic.ttf',
             'Serif-BI': 'NotoSerif-BoldItalic.ttf'}.items():
    pdfmetrics.registerFont(TTFont(k, FD + f))
    CMAPS[k] = set(TTFont(k, FD + f).face.charToGlyph.keys())
pdfmetrics.registerFontFamily('Serif', normal='Serif', bold='Serif-B', italic='Serif-I', boldItalic='Serif-BI')

AC = {'c': colors.HexColor('#1f3a5f')}
GUT = 11 * mm
BW = W - GUT                       # body width

def _st(name, **kw):
    b = dict(fontName='Serif', fontSize=9, leading=12.6, textColor=INK, spaceAfter=2.5)
    b.update(kw); return ParagraphStyle(name, **b)
A_ = _st('a'); AB = _st('ab', leftIndent=11, bulletIndent=1, spaceAfter=1.5, bulletFontName='Serif')
QS = _st('qs', fontName='Sans-B', fontSize=9.2, leading=12.4, spaceAfter=3)
NS = _st('ns', fontName='Sans-B', fontSize=12, leading=14, spaceAfter=0, alignment=0)
CS = _st('cs', fontName='Sans', fontSize=8, leading=11)
KS = _st('ks', fontName='Sans-B', fontSize=8, leading=11, textColor=colors.white)
ANS = _st('ans', backColor=colors.HexColor('#eef3f9'), borderPadding=(3, 5, 3, 5), leftIndent=5, rightIndent=5,
          spaceBefore=2, spaceAfter=5)
CODE_S = ParagraphStyle('c2', fontName='Mono', fontSize=7.9, leading=10.6, textColor=INK, spaceAfter=0)
OUT_S = ParagraphStyle('o2', parent=CODE_S, textColor=colors.HexColor('#e6e8f0'))
CODE_BG = colors.HexColor('#f4f5f8'); OUT_BG = colors.HexColor('#23263a')

def para(t, st=None): return Paragraph(M(t), st or A_)

def bullets(items):
    return [Paragraph(M(it), AB, bulletText='•') for it in items] + [SP(2)]

def steps(items):
    return [Paragraph(M(t), AB, bulletText=f'{i}.') for i, t in enumerate(items, 1)] + [SP(2)]

def ans(t): return [Paragraph(M(t), ANS)]

def tbl(rows, widths=None):
    n = len(rows[0]); widths = widths or [1] * n; tot = float(sum(widths)); cw = [BW * w / tot for w in widths]
    data = [[Paragraph(M(str(x)), KS if r == 0 else CS) for x in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=cw, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), AC['c']), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LINEBELOW', (0, 1), (-1, -1), 0.3, colors.HexColor('#cfd3dc')), ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4), ('TOPPADDING', (0, 0), (-1, -1), 2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]))
    return [t, SP(4)]

def code(src, run=False, stdin='', out=None, warn_ok=False, show=None, maxout=0, instr=None):
    """src is compiled and run when run=True. `show` lets the printed code differ (e.g. the
    original assignment text); `out` gives hand-verified output when it can't be run."""
    src = src.strip('\n'); shown = (show if show is not None else src).strip('\n')
    check(shown, ['Mono'], 'code ' + shown[:30])
    if run:
        o = run_c(src, stdin, warn_ok)
        out = o if o is not None else '<<COMPILE FAILED>>'
    cl = shown.split('\n')
    for ln in cl:
        if len(ln) > 90: PROBLEMS.append(f'code line long: {ln[:50]}')
    if out is not None: check(out, ['Mono'], 'out')
    ol = out.rstrip('\n').expandtabs(8).split('\n') if out else None
    if maxout and ol is not None and len(ol) > maxout:
        ol = ol[:maxout] + ['...']
    if (stdin or instr) and ol is not None:
        ol = ['» ' + (instr or stdin.strip().replace('\n', ' / '))] + ol
    cm = max(len(l) for l in cl)
    cp = XPreformatted(hl(shown), CODE_S)
    pad = [('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 4),
           ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4)]
    if ol is None:
        t = Table([[cp]], colWidths=[BW]); t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), CODE_BG)] + pad))
        return [t, SP(4)]
    om = max(len(l) for l in ol)
    op = XPreformatted(_esc('\n'.join(ol)), OUT_S)
    cwp = 4.75
    need_c = cm * cwp + 14; need_o = om * cwp + 14
    if need_c + need_o <= BW:
        t = Table([[cp, op]], colWidths=[BW - need_o, need_o])
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (0, 0), CODE_BG), ('BACKGROUND', (1, 0), (1, 0), OUT_BG),
                               ('VALIGN', (0, 0), (-1, -1), 'TOP')] + pad))
    else:
        t = Table([[cp], [op]], colWidths=[BW])
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (0, 0), CODE_BG), ('BACKGROUND', (0, 1), (0, 1), OUT_BG)] + pad))
    return [t, SP(4)]

def work(txt):
    w = txt.strip('\n'); check(w, ['Mono'], 'work')
    return [XPreformatted(_esc(w), ParagraphStyle('w2', parent=CODE_S, backColor=CODE_BG, borderPadding=(3, 5, 3, 5),
        leftIndent=5, rightIndent=5, spaceBefore=2, spaceAfter=6))]

def flowbox(lines, flow):
    """algorithm (left) + flowchart (right), compact"""
    left = []
    for ln in lines:
        ind = len(ln) - len(ln.lstrip(' '))
        left.append(Paragraph(M(ln.strip()), ParagraphStyle('al2', parent=A_, leftIndent=ind * 3, fontSize=8.6, leading=11.5, spaceAfter=1)))
    fd = FLOW(flow, width=200)
    t = Table([[left, fd]], colWidths=[BW - 205, 205])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 2),
        ('TOPPADDING', (0, 0), (-1, -1), 2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]))
    return [t, SP(3)]

def _cell(flowables, widths):
    t = Table([flowables], colWidths=widths)
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP')] + [(a, (0, 0), (-1, -1), 0) for a in
        ('LEFTPADDING', 'RIGHTPADDING', 'TOPPADDING', 'BOTTOMPADDING')]))
    return t

def Q(num, text, *body):
    """one question. body items: str | list-of-flowables | ('b',[..]) | ('s',[..]) | ('a',text)"""
    flow = []
    for b in body:
        if isinstance(b, str): flow.append(para(b))
        elif isinstance(b, tuple) and b[0] == 'b': flow += bullets(b[1])
        elif isinstance(b, tuple) and b[0] == 's': flow += steps(b[1])
        elif isinstance(b, tuple) and b[0] == 'a': flow += ans(b[1])
        elif isinstance(b, list): flow += b
        else: flow.append(b)
    col = AC['c'].hexval().replace('0x', '#')
    nm = Paragraph(f'<font color="{col}">{num}</font>', NS)
    head = Paragraph(M(text), QS)
    out = [SP(5)]
    first = _cell([nm, [head] + flow[:1]], [GUT, BW])
    first.keepWithNext = len(flow) > 1
    out.append(first)
    if len(flow) > 1:
        out.append(_cell(['', flow[1:]], [GUT, BW]))
    out.append(HRFlowable(width='100%', thickness=0.3, color=colors.HexColor('#d9dce4'), spaceBefore=2, spaceAfter=0))
    return out

def SEC(t):
    tb = Table([[Paragraph(f'<font name="Sans-B" size="8.5" color="white">{M(t).upper()}</font>', _st('sc', spaceAfter=0))]], colWidths=[W])
    tb.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), AC['c']), ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5)]))
    tb.keepWithNext = True
    return [CondPageBreak(35 * mm), SP(8), tb]

def build_sheet(path, n, unit_title, color, story, nq):
    AC['c'] = colors.HexColor(color); THEME['c'] = colors.HexColor(color)
    def deco(cv, doc):
        cv.saveState(); cv.setFont('Sans', 7.5); cv.setFillColor(GREY)
        cv.drawString(18 * mm, 9 * mm, f'CP · Assignment {n} solutions')
        cv.drawRightString(A4[0] - 18 * mm, 9 * mm, str(doc.page)); cv.restoreState()
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=16 * mm,
                          title=f'CP Assignment {n} Solutions', author='CP study notes')
    doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f',
                          leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=deco)])
    head = [Paragraph(f'<font name="Sans-B" size="17" color="{color}">Assignment {n}</font> '
                      f'<font name="Sans" size="11" color="#5f6368">  {M(unit_title)}</font>', _st('t', leading=22, spaceAfter=1)),
            Paragraph(f'<font size="8" color="#5f6368">Short exam-ready answers · every program compiled and run · {nq}</font>', _st('t2', fontName='Sans', spaceAfter=2)),
            HRFlowable(width='100%', thickness=1.4, color=colors.HexColor(color), spaceAfter=0)]
    flat = []
    for x in story: flat += x if isinstance(x, list) else [x]
    doc.build(head + flat)
    if PROBLEMS:
        print('PROBLEMS:'); [print(' -', p) for p in dict.fromkeys(PROBLEMS)]; return False
    return True
