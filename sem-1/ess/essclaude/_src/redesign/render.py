"""Shared ESS guide design: HTML + CSS, printed to PDF with headless Brave."""
import os, re, subprocess, tempfile
ACC = {1: '#1f6f50', 2: '#1d5c8f', 3: '#8a4b1f', 4: '#4d6b1c'}
CSS = r'''
@page { size: A4; margin: 16mm 17mm 18mm;
  @bottom-left { content: "ESS  ·  Unit %(n)s"; font: 8pt "Noto Sans"; color: #777; }
  @bottom-right { content: counter(page); font: 8pt "Noto Sans"; color: #777; } }
:root { --a: %(acc)s; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font: 10pt/1.5 "Noto Sans", sans-serif; color: #1c1c1c; }
header { border-top: 5px solid var(--a); padding-top: 12px; }
header .u { font-size: 9pt; font-weight: 700; letter-spacing: .2em; color: var(--a); }
header h1 { font-size: 25pt; line-height: 1.15; margin: 4px 0 6px; letter-spacing: -.01em; }
header .s { color: #666; font-size: 10pt; }
.legend { display: flex; gap: 8px; align-items: center; margin: 14px 0; font-size: 8.5pt; color: #555; }
.toc { columns: 2; column-gap: 24px; border-block: 1px solid #ddd; padding: 10px 0; margin-bottom: 8px; font-size: 9pt; }
.toc a { display: block; color: #1c1c1c; text-decoration: none; padding: 2px 0; }
h2 { font-size: 15pt; line-height: 1.25; margin: 22px 0 9px; padding: 7px 11px; background: color-mix(in srgb, var(--a) 9%%, white);
  border-left: 4px solid var(--a); break-after: avoid; }
h3 { font-size: 11.5pt; color: var(--a); margin: 16px 0 5px; padding-bottom: 3px; border-bottom: 1px solid #e3e3e3; break-after: avoid; }
h4 { font-size: 10pt; margin: 10px 0 3px; break-after: avoid; }
p { margin: 0 0 6px; }
ul, ol { margin: 0 0 7px; padding-left: 19px; } li { margin: 2px 0; } li::marker { color: var(--a); }
sub, sup { line-height: 0; }
code { font: 9pt "Noto Sans Mono", monospace; }
table { width: 100%%; border-collapse: collapse; margin: 6px 0 11px; font-size: 8.8pt; line-height: 1.38; }
th { background: var(--a); color: #fff; text-align: left; padding: 5px 7px; }
td { padding: 5px 7px; border-bottom: 1px solid #e2e2e2; vertical-align: top; }
tr { break-inside: avoid; } tr:nth-child(odd) td { background: #f8f8f7; }
.box { border: 1px solid color-mix(in srgb, var(--a) 35%%, white); background: color-mix(in srgb, var(--a) 5%%, white); border-radius: 7px; padding: 8px 12px; margin: 9px 0; break-inside: avoid; }
.box .l { font-size: 7.5pt; font-weight: 700; letter-spacing: .14em; color: var(--a); margin-bottom: 3px; }
.box p, .box ul { margin-bottom: 2px; }
figure { margin: 10px 0 13px; text-align: center; break-inside: avoid; }
figure img { max-width: 100%%; border: 1px solid #e0e0e0; border-radius: 6px; }
figcaption { font-size: 8.3pt; color: #666; margin-top: 3px; }
.row { display: flex; gap: 10px; break-inside: avoid; } .row figure { flex: 1; margin-top: 6px; }
.qa { --c: #2e7d32; --t: #f1f8f1; border: 1px solid color-mix(in srgb, var(--c) 28%%, white); border-left: 4px solid var(--c);
  border-radius: 7px; margin: 9px 0; break-inside: avoid; }
.qa.m { --c: #a86e00; --t: #fdf7e8; } .qa.h { --c: #c0392b; --t: #fcefee; }
.qa .q { background: var(--t); padding: 6px 11px; font-weight: 600; border-radius: 0 6px 0 0; }
.qa .a { padding: 6px 11px 3px; font-size: 9.5pt; } .qa .a b.al { color: var(--c); }
.tag { display: inline-block; font-size: 7pt; font-weight: 700; letter-spacing: .1em; color: #fff; background: var(--c, #2e7d32);
  border-radius: 99px; padding: 1px 7px; margin-right: 7px; vertical-align: 1.5px; }
pre { font: 8.3pt/1.5 "Noto Sans Mono", monospace; background: #f4f4f3; border-radius: 5px; padding: 7px 9px; margin: 4px 0 7px; white-space: pre-wrap; }
'''
COMPACT = r'''
@page { margin: 10mm 10mm 12mm; }
body { font-size: 8.6pt; line-height: 1.33; }
.content { columns: 2; column-gap: 7mm; column-rule: 1px solid #e5e5e5; }
header { border-top-width: 3px; padding-top: 6px; } header h1 { font-size: 17pt; margin: 2px 0 3px; }
.legend { margin: 6px 0; } .toc { columns: 3; padding: 5px 0; font-size: 7.8pt; margin-bottom: 6px; } .toc a { padding: 0; }
h2 { font-size: 10.8pt; margin: 9px 0 5px; padding: 4px 7px; border-left-width: 3px; }
h3 { font-size: 9.4pt; margin: 7px 0 3px; padding-bottom: 1px; } h4 { font-size: 8.6pt; margin: 5px 0 2px; }
p { margin-bottom: 3px; } ul, ol { margin-bottom: 4px; padding-left: 14px; } li { margin: 0; }
table { font-size: 7.6pt; line-height: 1.25; margin: 4px 0 6px; } th, td { padding: 2.5px 4px; }
.box { padding: 5px 7px; margin: 5px 0; border-radius: 5px; }
figure { margin: 5px 0 6px; } figure img { max-width: 100% !important; width: auto !important; max-height: 58mm !important; border-radius: 4px; }
figcaption { font-size: 7.2pt; margin-top: 1px; } .row { gap: 5px; }
.qa { margin: 5px 0; border-left-width: 3px; border-radius: 5px; }
.qa .q { padding: 3px 6px; } .qa .a { padding: 3px 6px 1px; font-size: 8.3pt; }
.tag { font-size: 6.2pt; padding: 0 5px; margin-right: 5px; }
pre { font-size: 6.7pt; line-height: 1.35; padding: 4px 5px; margin: 2px 0 4px; }
'''
def page(n, title, body, out):
    toc = []
    def anchor(m):
        toc.append(m.group(1)); return f'<h2 id="t{len(toc)}">{m.group(1)}</h2>'
    body = re.sub(r'<h2>(.*?)</h2>', anchor, body, flags=re.S)
    links = ''.join(f'<a href="#t{i}">{t}</a>' for i, t in enumerate(toc, 1))
    html = f'''<!DOCTYPE html><meta charset="utf-8"><title>ESS Unit {n} Study Guide</title><style>{CSS % dict(n=n, acc=ACC[n])}{COMPACT}</style>
<header><div class="u">UNIT {n}</div><h1>{title}</h1><div class="s">Environmental Science &amp; Sustainability  ·  Exam Study Guide</div></header>
<div class="legend"><span>Practice questions:</span><span class="tag">EASY</span>recall
<span class="tag" style="--c:#a86e00">MEDIUM</span>explain, compare<span class="tag" style="--c:#c0392b">HARD</span>numericals, multi-step</div>
<nav class="toc">{links}</nav><div class="content">{body}</div>'''
    d = os.environ['ESS_BUILD']; h = f'{d}/u{n}.html'
    open(h, 'w').write(html)
    with tempfile.TemporaryDirectory(dir=d) as prof:
        subprocess.run(['brave', '--headless', f'--user-data-dir={prof}', '--no-pdf-header-footer', '--generate-pdf-document-outline',
                        f'--print-to-pdf={out}', 'file://' + h], check=True, capture_output=True, timeout=180)
    print('wrote', out)
def qa(level, q, a):
    name = {'e': 'EASY', 'm': 'MEDIUM', 'h': 'HARD'}[level]
    return f'<div class="qa {level}"><div class="q"><span class="tag">{name}</span>{q}</div><div class="a">{a}</div></div>'
