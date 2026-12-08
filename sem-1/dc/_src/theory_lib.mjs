// Builds a "theory guide" from an existing unit: keeps essentials, chapter openers, rules, figures and the revision sheet,
// adds new plain-language explanations, and 1 easy + 1 medium practice example per topic.
import { ex as mkEx, h, p } from "./lib.mjs";
export const P = text => p(text), H = title => h(title);
export const RL = title => ({ _rule: title }), FG = cap => ({ _fig: cap }), EX = n => ({ _ex: n }), NEW = o => mkEx({ ...o, src: "Practice" });
export function build(src, chapters, theoryMeta) {
  const out = [];
  const chIdx = src.map((b, i) => b.k === "chapter" ? i : -1).filter(i => i >= 0);
  out.push(src.find(b => b.k === "ess"));
  let k = 0;
  chapters.forEach((dirs, c) => {
    const start = chIdx[c], end = c + 1 < chIdx.length ? chIdx[c + 1] : src.length;
    const seg = src.slice(start, end);
    out.push(seg[0]);
    for (const d of dirs) {
      if (d._rule) { const b = seg.find(x => x.k === "rule" && x.title.startsWith(d._rule)); if (!b) throw new Error("no rule " + d._rule); out.push(b); }
      else if (d._fig) { const b = seg.find(x => x.k === "fig" && x.caption.startsWith(d._fig)); if (!b) throw new Error("no fig " + d._fig); out.push(b); }
      else if (d._ex) { const b = src.find(x => x.k === "ex" && x.n === d._ex); if (!b) throw new Error("no ex " + d._ex); out.push(relabel({ ...b, src: "Practice", n: ++k })); }
      else if (d.k === "ex") out.push({ ...d, n: ++k });
      else out.push(d);
    }
  });
  const rev = src.find(b => b.k === "rev"); if (rev) out.push(rev);
  return out;
}

// merged examples carry labels such as **Q1, Q2.** from the professor sheet: turn them into (i), (ii), ...
const ROM = ["(i)", "(ii)", "(iii)", "(iv)", "(v)"];
function relabel(b) {
  const re = /\*\*(Q[\dQ, ]+)\.\*\*/g;
  const map = new Map();
  for (const m of b.q.matchAll(re)) if (!map.has(m[1])) map.set(m[1], ROM[map.size]);
  const f = s => typeof s === "string" ? s.replace(re, (_, l) => map.has(l) ? `**${map.get(l)}**` : "").replace(/ \(matches the printed answer\)/g, "").replace(/ \(Prof's last two items[^\n]*?version\.\)/, "") : s;
  return { ...b, q: f(b.q), tip: f(b.tip), steps: b.steps.map(f), answer: f(b.answer) };
}
