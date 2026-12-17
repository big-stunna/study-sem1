"""Units 3-4: runs the existing content scripts (../unit3_ess.py, ../unit4_ess.py) against an HTML stand-in for esslib.
usage: python units34.py <3|4>   (env ESS_BUILD = scratch dir)"""
import os, re, sys, html, io, base64, types
from PIL import Image
from render import page, qa
n = int(sys.argv[1]); src = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..')
TAG = r'(</?(?:b|i|u|sub|super|br/?)>)'
def M(s):
    out = []
    for i, p in enumerate(html.unescape(str(s)).split('`')):
        if i % 2: out.append('<code>' + html.escape(p, quote=False) + '</code>')
        else: out.append(''.join(x if j % 2 else html.escape(x, quote=False) for j, x in enumerate(re.split(TAG, p))).replace('super>', 'sup>'))
    return ''.join(out)
m = types.ModuleType('esslib')
class Story(list):
    def __iadd__(self, x):
        self.extend([x] if isinstance(x, str) else x); return self
def P(t, style='p'): return f'<p>{M(t)}</p>'
def H1(t): return [f'<h2>{M(t)}</h2>']
def H2(t): return f'<h3>{M(t)}</h3>'
def H3(t): return f'<h4>{M(t)}</h4>'
def SP(h=5): return ''
def lis(items): return ''.join(lis_(x) for x in items)
def lis_(x): return '<ul>' + lis(x) + '</ul>' if isinstance(x, (list, tuple)) else f'<li>{M(x)}</li>'
def BUL(items, depth=0): return ['<ul>' + lis(items) + '</ul>']
def NUM(items): return ['<ol>' + lis(items) + '</ol>']
def TABLE(rows, widths=None):
    return ['<table>' + ''.join('<tr>' + ''.join(f'<{"td" if r else "th"}>{M(c)}</{"td" if r else "th"}>' for c in row) + '</tr>' for r, row in enumerate(rows)) + '</table>']
def BOX(label, body):
    if label == 'HOW TO USE THIS GUIDE': return []
    return [f'<div class="box"><div class="l">{M(label)}</div>' + ''.join(f'<p>{M(x)}</p>' for x in (body if isinstance(body, list) else [body])) + '</div>']
def KEY(t): return BOX('KEY POINT', t)
def FORMULA(t): return BOX('FORMULA', t)
def RECALL(items): return ['<div class="box"><div class="l">QUICK RECALL</div>' + BUL(items)[0] + '</div>']
def fig(path, caption, maxw, maxh):
    im = Image.open(f'{src}/{path}')
    if im.mode in ('RGBA', 'LA', 'P'):
        rgba = im.convert('RGBA'); im = Image.new('RGB', im.size, 'white'); im.paste(rgba, mask=rgba.split()[3])
    im = im.convert('RGB'); im.thumbnail((1400, 1400)); b = io.BytesIO(); im.save(b, 'JPEG', quality=82)
    return f'<figure><img style="max-width:min(100%,{maxw}cm);max-height:{maxh}cm" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"><figcaption>{M(caption)}</figcaption></figure>'
def FIG(path, caption, maxw=15.5, maxh=9.2): return [fig(path, caption, maxw, maxh)]
def FIGROW(items, maxw=7.6, maxh=5.6): return ['<div class="row">' + ''.join(fig(p, c, maxw, maxh) for p, c in items) + '</div>']
def QA(level, q, sol):
    items = [sol] if isinstance(sol, (str, tuple)) else sol
    lab = '<b class="al">Answer.</b> '; a = []
    for k, it in enumerate(items):
        if isinstance(it, str): a.append(f'<p>{lab if k == 0 else ""}{M(it)}</p>'); continue
        if k == 0: a.append(f'<p>{lab}</p>')
        kind, data = it
        if kind == 'work': a.append('<pre>' + html.escape(data.strip('\n'), quote=False) + '</pre>')
        else: a += NUM(data) if kind == 'steps' else BUL(data)
    return [qa(level, M(q), ''.join(a))]
def build(path, unit, title, intro, story):
    flat = []
    def walk(x):
        if isinstance(x, str): flat.append(x)
        else: [walk(y) for y in x]
    walk(story)
    body = f'<p>{M(intro)}</p>' + '\n'.join(flat)
    print('QAs:', body.count('class="qa '), 'figures:', body.count('<figure>'))
    page(n, title, body, f"{os.environ['ESS_BUILD']}/ESS_Unit{n}_StudyGuide.pdf"); return True
def S(name, **kw): return None
def Paragraph(t, style=None): return f'<p style="margin-left:20px">{t}</p>'
for k, v in list(globals().items()):
    if k[0].isupper() or k == 'build': setattr(m, k, v)
m.__all__ = 'Story P H1 H2 H3 SP BUL NUM TABLE BOX KEY FORMULA RECALL FIG FIGROW QA M S Paragraph build'.split()
sys.modules['esslib'] = m
exec(compile(open(f'{src}/unit{n}_ess.py').read(), f'unit{n}_ess.py', 'exec'), {'__name__': '__main__'})
