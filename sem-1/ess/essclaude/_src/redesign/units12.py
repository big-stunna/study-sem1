"""Units 1-2: content is extracted from the original guides in ../../_old, figures are cropped from the teacher's decks.
usage: python units12.py <1|2>   (env ESS_BUILD = scratch dir, deck PDFs in $ESS_BUILD/pdf1, pdf2)"""
import os, re, sys, html, base64, glob
import pymupdf as fitz
from render import page, qa
from figures import FIGS
n = int(sys.argv[1]); here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(here + '/../..')
BOX = ''
FIX = [('C■H■■O■', 'C₆H₁₂O₆'), ('Al■(SO■)■', 'Al₂(SO₄)₃'), ('H■SO■', 'H₂SO₄'), ('CaCO■', 'CaCO₃'), ('Ca²■', 'Ca²⁺'), ('Mg²■', 'Mg²⁺'), ('Na■', 'Na⁺'),
       ('NO■■', 'NO₃⁻'), ('NH■■', 'NH₄⁺'), ('N■O', 'N₂O'), ('H■O', 'H₂O'), ('CO■', 'CO₂'), ('CH■', 'CH₄'), ('SO■', 'SO₂'), ('NO■', 'NO₂'), ('NH■', 'NH₃'),
       ('O■ (ozone', 'O₃ (ozone'), ('(O■)', '(O₃)'), ('N■', 'N₂'), ('O■', 'O₂')]
SUB = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789'); SUP = {'⁺': '+', '⁻': '−', '²': '2', '³': '3'}
def span(s):
    t = s['text']
    if s['font'] == 'ZapfDingbats': return '■' * len(t)
    t = html.escape(t, quote=False); f = s['font']
    if 'Oblique' in f: t = f'<i>{t}</i>'
    if 'Bold' in f and 'Courier' not in f: t = f'<b>{t}</b>'
    return t
def fix(t):
    t = t.replace('</b><b>', '').replace('</i><i>', '')
    t = re.sub(r'</b>(■+)<b>', r'\1', t)
    for a, b in FIX: t = t.replace(a, b)
    if n == 2: t = re.sub(r'O₂(?= \(ozone)', 'O₃', t)
    t = re.sub('[₀-₉]+', lambda m: '<sub>' + m.group().translate(SUB) + '</sub>', t)
    t = re.sub('[⁺⁻²³]+', lambda m: '<sup>' + ''.join(SUP[c] for c in m.group()) + '</sup>', t)
    return t.strip()
d = fitz.open(f'{root}/_old/ESS_Unit{n}_StudyGuide.pdf')
items = []   # [kind, text, extra]
last = None  # (page, y)
for pi, p in enumerate(d):
    if pi == 0: continue
    tabs = []
    for t in p.find_tables(strategy='lines').tables:
        e = t.extract()
        if len(e[0]) > 1 and len(e) > 1 and not any('Q' in (c or '') and '[' in (c or '') for c in e[0]) and e[0][0]: tabs.append([fitz.Rect(t.bbox), e, False])
    rows = {}
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            s0 = l['spans'][0]
            if round(s0['size']) == 8: continue
            y = round(l['bbox'][1] / 3)
            key = next((k for k in (y, y-1, y+1) if k in rows), y)
            rows.setdefault(key, []).append(l)
    for k in sorted(rows):
        ls = sorted(rows[k], key=lambda l: l['bbox'][0]); l = ls[0]
        x, y = l['bbox'][0], l['bbox'][1]
        hit = next((t for t in tabs if t[0].contains(fitz.Point(x+2, y+4))), None)
        if hit:
            if not hit[2]:
                hit[2] = True
                if items and items[-1][0] == 'table' and len(items[-1][1][0]) == len(hit[1][0]): items[-1][1].extend(hit[1])
                else: items.append(['table', hit[1], None])
                last = None
            continue
        raw = ''
        for li, ll in enumerate(ls):
            piece = ''.join(span(s) for s in ll['spans'])
            raw += (' ' if li and not raw.endswith(' ') else '') + piece
        plain = re.sub('<[^>]+>', '', raw).strip()
        if not plain: continue
        s0 = l['spans'][0]; sz = round(s0['size'])
        gap = None if last is None else (y - last[1] if last[0] == pi else -1)
        last = (pi, y)
        if sz == 16 and s0['color'] == 0xffffff:
            if items and items[-1][0] == 'h2' and gap is not None and gap < 24: items[-1][1] += ' ' + plain
            else: items.append(['h2', plain, None])
            continue
        if sz == 13 and 'Bold' in s0['font']: items.append(['h3', plain, None]); continue
        if plain.startswith('End of Unit'): continue
        m = re.match(r'Q\d+ \[(EASY|MEDIUM|HARD)\]', plain)
        if m:
            raw = re.sub(r'^.*?\[(EASY|MEDIUM|HARD)\](</b>)?', '', raw)
            items.append(['q', raw, {'EASY': 'e', 'MEDIUM': 'm', 'HARD': 'h'}[m.group(1)]]); continue
        prev = items[-1] if items else None
        if prev and prev[0] == 'q':
            if plain.startswith('Answer:'): items.append(['a', re.sub(r'^.*?Answer:(</b>)?', '', raw), None])
            else: prev[1] += ' ' + raw
            continue
        if prev and prev[0] == 'a' and x > 66: prev[1] += ' ' + raw; continue
        if plain.startswith('•'): items.append(['li', raw.replace('•', '', 1), None]); continue
        if re.match(r'\d+\. ', plain): items.append(['ol', re.sub(r'\d+\. ', '', raw, count=1), None]); continue
        if prev and prev[0] in ('p', 'li', 'ol') and gap is not None and (0 <= gap < 15.6 or (gap == -1 and not re.search(r'[.:!?]$', re.sub('<[^>]+>', '', prev[1]).strip()))):
            prev[1] += ' ' + raw; continue
        items.append(['p', raw, None])
# render
deck = fitz.open(glob.glob(f"{os.environ['ESS_BUILD']}/pdf{n}/*.pdf")[0]); fig_no = [0]
def figure(slide, cap, clip=(0, .115, 1, .945), w=86):
    pg = deck[slide-1]; r = pg.rect
    c = fitz.Rect(r.width*clip[0], r.height*clip[1], r.width*clip[2], r.height*clip[3])
    z = 1400 / c.width
    jpg = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=c).tobytes('jpeg', jpg_quality=82)
    fig_no[0] += 1
    return f'<figure><img style="width:{w}%" src="data:image/jpeg;base64,{base64.b64encode(jpg).decode()}"><figcaption>Figure {n}.{fig_no[0]} — {cap}</figcaption></figure>'
out = []; pending = []; used = set(); i = 0
def flush():
    for f in pending: out.append(figure(*f))
    pending.clear()
while i < len(items):
    k, t, e = items[i]
    if k in ('h2', 'h3'):
        flush(); out.append(f'<{k}>{fix(t)}</{k}>')
        num = t.split()[0]
        if num in FIGS[n]: pending.extend(FIGS[n][num]); used.add(num)
    elif k == 'q':
        flush()
        a = ''
        if i+1 < len(items) and items[i+1][0] == 'a': a = fix(items[i+1][1]); i += 1
        a = re.sub(r'\s*(?=Step \d+:)', '<br>', a)
        out.append(qa(e, fix(t), '<p><b class="al">Answer.</b> ' + a + '</p>'))
    elif k in ('li', 'ol'):
        tag = 'ul' if k == 'li' else 'ol'; lis = []
        while i < len(items) and items[i][0] == k: lis.append(f'<li>{fix(items[i][1])}</li>'); i += 1
        out.append(f'<{tag}>' + ''.join(lis) + f'</{tag}>'); continue
    elif k == 'table':
        rows = [[html.escape(' '.join((c or '').split()), quote=False) for c in r] for r in t]
        out.append('<table>' + ''.join('<tr>' + ''.join(f'<{"th" if j == 0 else "td"}>{fix(c)}</{"th" if j == 0 else "td"}>' for c in r) + '</tr>' for j, r in enumerate(rows)) + '</table>')
    elif k == 'p':
        txt = fix(t); plain = re.sub('<[^>]+>', '', txt)
        if plain.startswith('From source material'): flush()
        out.append(f'<h4>{plain}</h4>' if re.match(r'(Examples —|From source material|Numerical)', plain) and len(plain) < 90 else f'<p>{txt}</p>')
    i += 1
flush()
body = '\n'.join(out).replace('orbit her</td>', 'orbit here.</td>')
print('QAs:', body.count('class="qa '), 'figures:', fig_no[0], 'unused anchors:', set(FIGS[n]) - used, 'unresolved boxes:', re.findall('.{15}■.{10}', body))
page(n, {1: 'Environment Fundamentals', 2: 'Environmental Pollution, Monitoring and Control'}[n], body, f"{os.environ['ESS_BUILD']}/ESS_Unit{n}_StudyGuide.pdf")
