import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
fig, ax = plt.subplots(figsize=(5.6, 6.4)); ax.set_xlim(0, 10); ax.set_ylim(0, 12.4); ax.axis('off')
K = dict(color='#1c3557', lw=1.2)
def term(x, y, t): ax.add_patch(FancyBboxPatch((x-1.2, y-0.4), 2.4, 0.8, boxstyle='round,pad=0.02,rounding_size=0.4', fc='white', **K)); ax.text(x, y, t, ha='center', va='center', fontsize=10)
def proc(x, y, t, w=4.8): ax.add_patch(Rectangle((x-w/2, y-0.42), w, 0.84, fc='white', **K)); ax.text(x, y, t, ha='center', va='center', fontsize=9, family='monospace')
def dec(x, y, t): ax.add_patch(Polygon([(x-1.9, y), (x, y+0.85), (x+1.9, y), (x, y-0.85)], fc='white', **K)); ax.text(x, y, t, ha='center', va='center', fontsize=9, family='monospace')
def arr(x1, y1, x2, y2): ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='-|>', color='#1c3557', lw=1.2))
X = 4.5
term(X, 11.8, 'START'); arr(X, 11.4, X, 10.9)
proc(X, 10.5, 'i = 1  (initialise)'); arr(X, 10.08, X, 9.45)
dec(X, 8.6, 'i <= 5 ?')                       # condition
arr(X, 7.75, X, 7.05); ax.text(X+0.15, 7.4, 'True', fontsize=9, va='center')
proc(X, 6.65, 'printf("%d ", i)  (body)', 4.8); arr(X, 6.23, X, 5.55)
proc(X, 5.15, 'i++  (update)'); 
ax.plot([X+2.4, 8.6, 8.6], [5.15, 5.15, 8.6], **K); arr(8.6, 8.6, X+1.9, 8.6)
ax.plot([X-1.9, 1.0, 1.0], [8.6, 8.6, 3.3], **K); ax.text(1.05, 6.0, 'False', fontsize=9, rotation=90, va='center')
arr(1.0, 3.3, X-1.2, 3.3) if False else None
ax.plot([1.0, X], [3.3, 3.3], **K); arr(X, 3.3, X, 2.9)
term(X, 2.5, 'STOP')
ax.text(8.75, 6.9, 'back to\ncondition', fontsize=8.5, ha='left', va='center')
plt.savefig('img/forloop_flow.png', dpi=200, bbox_inches='tight', facecolor='white')
