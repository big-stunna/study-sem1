"""Builder for the CP solutions look: Noto Serif body, navy headings, numbered gutter,
syntax-highlighted code on light grey, output on a dark navy panel (beside short code, below long)."""
import re, os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, XPreformatted,
                                CondPageBreak, Image as RLImage, HRFlowable, KeepTogether)
from reportlab.platypus import Indenter
from pygments import lex
from pygments.lexers import CLexer
from pygments.token import Token

FD = '/usr/share/fonts/noto/'
for k, f in {'Serif': 'NotoSerif-Regular', 'Serif-B': 'NotoSerif-Bold', 'Serif-I': 'NotoSerif-Italic', 'Serif-BI': 'NotoSerif-BoldItalic',
             'Sans': 'NotoSans-Regular', 'Sans-B': 'NotoSans-Bold', 'Mono': 'NotoSansMono-Regular', 'Mono-B': 'NotoSansMono-Bold', 'Math': 'NotoSansMath-Regular'}.items():
    pdfmetrics.registerFont(TTFont(k, FD + f + '.ttf'))
pdfmetrics.registerFontFamily('Serif', normal='Serif', bold='Serif-B', italic='Serif-I', boldItalic='Serif-BI')
pdfmetrics.registerFontFamily('Mono', normal='Mono', bold='Mono-B', italic='Mono', boldItalic='Mono-B')
NAVY = colors.HexColor('#1c3557'); PANEL = colors.HexColor('#23263a'); CODEBG = colors.HexColor('#f3f4f8'); GREY = colors.HexColor('#6b7280')
RULE = colors.HexColor('#d9dce3'); RED = '#a3262a'
W = A4[0] - 36 * mm; GUT = 11 * mm; CW = W - GUT
PROBLEMS = []

def esc(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return re.sub('([\u2192\u2248\u2261\u2265])', r'<font name="Math">\1</font>', t)
def T(s):
    """text: `code` -> red mono; <b>, <i> kept; everything else escaped."""
    out = []; parts = s.split('`')
    if len(parts) % 2 == 0: PROBLEMS.append('unbalanced backtick: ' + s[:50])
    for i, p in enumerate(parts):
        if i % 2: out.append(f'<font name="Mono" size="8.8" color="{RED}">{esc(p)}</font>')
        else:
            seg = re.split(r'(</?[bi]>)', p)
            out.append(''.join(x if re.fullmatch(r'</?[bi]>', x) else esc(x) for x in seg))
    return ''.join(out)
def ST(name, **kw):
    b = dict(fontName='Serif', fontSize=9.6, leading=14, textColor=colors.HexColor('#1a1a1a'), spaceAfter=3); b.update(kw); return ParagraphStyle(name, **b)
BODY = ST('body'); BUL = ST('bul', leftIndent=11, bulletIndent=1, spaceAfter=1.5, bulletFontName='Serif')
CELL = ST('cell', fontSize=8.8, leading=12, spaceAfter=0); CELLH = ST('cellh', fontName='Sans-B', fontSize=8.6, leading=11.5, textColor=colors.white, spaceAfter=0)

COL = {Token.Comment: '#8a8f98', Token.Comment.Single: '#8a8f98', Token.Comment.Multiline: '#8a8f98', Token.Comment.Preproc: '#7e57c2', Token.Comment.PreprocFile: '#7e57c2',
       Token.Literal.String: '#2e8b3e', Token.Literal.String.Char: '#2e8b3e', Token.Literal.String.Escape: '#2e8b3e', Token.Literal.Number.Integer: '#c76a15',
       Token.Literal.Number.Float: '#c76a15', Token.Literal.Number: '#c76a15', Token.Literal.Number.Hex: '#c76a15', Token.Keyword: '#1c3557', Token.Keyword.Type: '#1c3557'}
def hl(code):
    out = ''
    for tok, val in lex(code, CLexer()):
        t = esc(val)
        c = None; tt = tok
        while tt is not Token and c is None: c = COL.get(tt); tt = tt.parent
        if c and val.strip():
            bold = tok in Token.Keyword
            t = f'<font color="{c}">{"<b>" + t + "</b>" if bold else t}</font>'
        out += t
    return out.rstrip('\n')
CODE_ST = ParagraphStyle('code', fontName='Mono', fontSize=8.2, leading=11.3, textColor=colors.HexColor('#222222'))
OUT_ST = ParagraphStyle('out', fontName='Mono', fontSize=8.2, leading=11.3, textColor=colors.HexColor('#e8eaf2'))
def _xp(text, st, markup=False):
    plain = re.sub(r'<[^>]+>', '', text) if markup else text
    for ln in plain.split('\n'):
        if len(ln) > 98: PROBLEMS.append('long line: ' + ln[:40])
    return XPreformatted(text if markup else esc(text), st)
def CODE(src, out=None, side=None):
    """src: C source; out: expected output. side=True/False forces placement; default: beside if short."""
    src = src.strip('\n'); code = _xp(hl(src), CODE_ST, True)
    if out is None: return [_tb([[code]], [CW], CODEBG), Spacer(1, 5)]
    out = out.strip('\n'); lines = out.split('\n'); wide = max(len(l) for l in lines)
    sl = src.split('\n'); ow0 = max(30 * mm, min(46 * mm, (wide + 3) * 4.95 + 12)); fit = max(len(l) for l in sl) * 4.95 + 12 <= CW - ow0 - 4 * mm
    side = (len(lines) <= len(sl) and wide <= 26 and len(sl) <= 30 and fit) if side is None else side
    o = _xp(out, OUT_ST)
    if side:
        ow = max(30 * mm, min(46 * mm, (wide + 3) * 4.95 + 12))
        t = Table([[code, '', o]], colWidths=[CW - ow - 4 * mm, 4 * mm, ow])
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (0, 0), CODEBG), ('BACKGROUND', (2, 0), (2, 0), PANEL), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                               ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
                               ('LEFTPADDING', (1, 0), (1, 0), 0), ('RIGHTPADDING', (1, 0), (1, 0), 0)]))
        return [t, Spacer(1, 6)]
    return [_tb([[code]], [CW], CODEBG), Spacer(1, 3), _tb([[o]], [CW], PANEL), Spacer(1, 6)]
def _tb(data, widths, bg):
    t = Table(data, colWidths=widths); t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), bg), ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                                                              ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)])); return t
def SNIP(text): return [_tb([[_xp(hl(text.strip('\n')), CODE_ST, True)]], [CW], CODEBG), Spacer(1, 5)]
def OUTBOX(text): return [_tb([[_xp(text.strip('\n'), OUT_ST)]], [CW], PANEL), Spacer(1, 6)]
def P(t): return Paragraph(T(t), BODY)
def B(items): return [Paragraph(T(x), BUL, bulletText='•') for x in items]
def N(items): return [Paragraph(T(x), BUL, bulletText=f'{i}.') for i, x in enumerate(items, 1)]
def TABLE(rows, widths=None):
    data = [[Paragraph(T(str(x)), CELLH if r == 0 else CELL) for x in row] for r, row in enumerate(rows)]
    widths = widths or [1] * len(rows[0]); tot = float(sum(widths))
    t = Table(data, colWidths=[CW * w / tot for w in widths], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), PANEL), ('LINEBELOW', (0, 1), (-1, -1), 0.3, RULE), ('LINEBELOW', (0, -1), (-1, -1), 0.6, RULE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 5), ('TOPPADDING', (0, 0), (-1, -1), 3.2), ('BOTTOMPADDING', (0, 0), (-1, -1), 3.2)]))
    return [t, Spacer(1, 6)]
QST = ST('ques', fontName='Serif-I', fontSize=9.2, leading=13, textColor=colors.HexColor('#333b4d'), spaceAfter=0)
QCODE = ParagraphStyle('qcode', fontName='Mono', fontSize=8.2, leading=11.3, textColor=colors.HexColor('#333b4d'))
def QUES(text, code=None):
    """the exam question, quoted in a light box with a navy bar on the left"""
    cells = [Paragraph(T(text), QST)]
    if code: cells += [Spacer(1, 3), _xp(code.strip('\n'), QCODE)]
    t = Table([[cells]], colWidths=[CW]); t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#eef1f6')), ('LINEBEFORE', (0, 0), (0, -1), 2.2, NAVY),
        ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 6), ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    return [t, Spacer(1, 5)]
def ITEM(label, title, *flow, need=42):
    """one numbered item: bold sans title with navy number in the gutter, body indented, thin rule above."""
    h = Paragraph(T(title), ST('h', fontName='Sans-B', fontSize=10, leading=13.5, leftIndent=GUT, bulletIndent=0, bulletFontName='Sans-B', bulletFontSize=11.5, bulletColor=NAVY,
                               spaceBefore=1, spaceAfter=3, keepWithNext=1), bulletText=label)
    out = [CondPageBreak(need * mm), HRFlowable(width='100%', thickness=0.5, color=RULE, spaceBefore=3, spaceAfter=7), h, Indenter(left=GUT)]
    for f in flow: out += f if isinstance(f, list) else [f]
    out.append(Indenter(left=-GUT)); return out
def SECTION(title, marks):
    p = Paragraph(T(title), ST('sec', fontName='Sans-B', fontSize=12.5, leading=16, textColor=NAVY, spaceAfter=0))
    m = Paragraph(marks, ST('secm', fontName='Sans', fontSize=8.6, textColor=GREY, alignment=2, spaceAfter=0))
    t = Table([[p, m]], colWidths=[W - 85 * mm, 85 * mm]); t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -1), 1.6, NAVY), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 4), ('VALIGN', (0, 0), (-1, -1), 'BOTTOM')]))
    return [CondPageBreak(70 * mm), Spacer(1, 10), t, Spacer(1, 2)]
def IMG(path, width_mm):
    from PIL import Image
    w, h = Image.open(path).size; return RLImage(path, width=width_mm * mm, height=width_mm * mm * h / w)

def build(path, title_bold, title_light, sub, story, footer):
    def deco(cv, doc):
        cv.saveState(); cv.setFont('Sans', 7.8); cv.setFillColor(GREY)
        cv.drawString(18 * mm, 10 * mm, footer); cv.drawRightString(A4[0] - 18 * mm, 10 * mm, str(doc.page)); cv.restoreState()
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=18 * mm, title=f'{title_bold} {title_light}', author='CP study notes')
    doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=deco)])
    head = Paragraph(f'<font name="Sans-B" size="20" color="#1c3557">{esc(title_bold)}</font> <font name="Sans" size="11" color="#6b7280">{esc(title_light)}</font>', ST('t', leading=24, spaceAfter=1))
    subp = Paragraph(esc(sub), ST('s', fontName='Sans', fontSize=8.4, textColor=GREY, spaceAfter=0))
    t = Table([[[head, subp]]], colWidths=[W]); t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -1), 2, NAVY), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    flat = []
    for x in story: flat += x if isinstance(x, list) else [x]
    doc.build([t, Spacer(1, 4)] + flat)
    if PROBLEMS: print('PROBLEMS:'); [print(' -', p) for p in dict.fromkeys(PROBLEMS)]; return False
    return True
