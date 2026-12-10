CSS='''
@page{size:A4}
*{box-sizing:border-box}
body{font-family:"Liberation Serif","Times New Roman",serif;font-size:10.3pt;line-height:1.5;color:#2a2a2a;margin:0}
h1{font-size:25pt;line-height:1.12;color:#3b2a1f;margin:0 0 4pt;text-transform:uppercase;letter-spacing:.2px}
.sub{font-size:11.5pt;color:#666;margin-bottom:6pt}
.rule{width:62pt;height:2pt;background:#b8561a;margin:6pt 0 12pt}
h2{font-size:15pt;color:#3b2a1f;margin:16pt 0 6pt;text-transform:uppercase;letter-spacing:.2px;page-break-after:avoid}
h3{font-size:11pt;color:#b8561a;margin:10pt 0 3pt;page-break-after:avoid}
p{margin:3pt 0 5pt}
ul{margin:2pt 0 6pt;padding-left:15pt}
li{margin:2.5pt 0}
b{color:#1d1d1d}
table{border-collapse:collapse;width:100%;margin:5pt 0 9pt;font-size:9.4pt;line-height:1.38;page-break-inside:avoid}
th{background:#3b2a1f;color:#fff;text-align:left;padding:4pt 6pt;font-weight:700}
td{border:.5pt solid #d8d0c8;padding:4pt 6pt;vertical-align:top}
tr:nth-child(even) td{background:#fbf8f4}
.call{background:#faf5ee;border-left:3pt solid #b8561a;padding:6pt 10pt;margin:7pt 0 9pt;page-break-inside:avoid}
.call .t{color:#b8561a;font-weight:700;margin-bottom:2pt}
.mem{background:#3b2a1f;color:#fff;padding:6pt 10pt;margin:7pt 0 9pt;page-break-inside:avoid}
.mem b{color:#ffd9b8}
.q{margin:8pt 0 2pt;font-weight:700;color:#3b2a1f;page-break-after:avoid}
.opts{margin:0 0 5pt 12pt;display:grid;grid-template-columns:1fr 1fr;gap:1pt 14pt;page-break-inside:avoid}
.ans{page-break-inside:avoid}
.long{border:.7pt solid #d8d0c8;padding:7pt 11pt;margin:8pt 0}
'''
def page(title,sub,body):
    return '<!DOCTYPE html><html><head><meta charset="utf-8"><title>%s</title><style>%s</style></head><body><h1>%s</h1><div class="sub">%s</div><div class="rule"></div>%s</body></html>'%(title,CSS,title,sub,body)
def sec(t): return '<h2>%s</h2>'%t
def sub(t): return '<h3>%s</h3>'%t
def p(t): return '<p>%s</p>'%t
def bl(items): return '<ul>'+''.join('<li>%s</li>'%i for i in items)+'</ul>'
def tbl(head,rows,w=None):
    ths=[]
    for i,x in enumerate(head):
        st=' style="width:%s"'%w[i] if w else ''
        ths.append('<th%s>%s</th>'%(st,x))
    h='<tr>'+''.join(ths)+'</tr>'
    body=''.join('<tr>'+''.join('<td>%s</td>'%c for c in r)+'</tr>' for r in rows)
    return '<table>'+h+body+'</table>'
def call(t,b): return '<div class="call"><div class="t">%s</div>%s</div>'%(t,b)
def mem(t,b): return '<div class="mem"><b>%s</b> %s</div>'%(t,b)
