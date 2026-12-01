// Helpers for DM notes: computed truth tables, K-map SVGs, logic-circuit SVGs.
import katex from "katex";

const raw = h => "\u0001" + h + "\u0001";
const tex = s => katex.renderToString(s, { throwOnError: true, strict: "ignore" });
export const imp = (a, b) => !a || b;
export const iff = (a, b) => a === b;

// ---------------- truth tables ----------------
// vars: ["p","q"]; cols: [[texLabel, fn(v) -> bool, {sep?:true}]]; opts.hl(row, vals) -> "hl" | "bad" | ""
export function rows(vars) {
  const n = vars.length, out = [];
  for (let i = 0; i < (1 << n); i++) { const v = {}; vars.forEach((x, k) => v[x] = !!((i >> (n - 1 - k)) & 1) ? false : true); out.push(v); }
  return out; // T first (textbook order): TT, TF, FT, FF
}
export function tt(vars, cols, opts = {}) {
  const rs = rows(vars);
  const head = vars.map(v => `<th>${tex(v)}</th>`).join("") + cols.map(c => `<th class="${c[2]?.sep ? "sep" : ""}">${tex(c[0])}</th>`).join("");
  const body = rs.map(v => {
    const vals = cols.map(c => c[1](v));
    const cls = opts.hl ? opts.hl(v, vals) : "";
    return `<tr class="${cls}">` + vars.map(x => `<td class="${v[x] ? "T" : "F"}">${v[x] ? "T" : "F"}</td>`).join("") +
      vals.map((b, i) => `<td class="${b ? "T" : "F"}${cols[i][2]?.sep ? " sep" : ""}">${b ? "T" : "F"}</td>`).join("") + "</tr>";
  }).join("");
  return raw(`<table class="tt"><tr>${head}</tr>${body}</table>`);
}
// brute-force helpers (used by verification)
export const all = (vars, f) => rows(vars).every(f);
export const some = (vars, f) => rows(vars).some(f);
export const classify = (vars, f) => all(vars, f) ? "Tautology" : (all(vars, v => !f(v)) ? "Contradiction" : "Contingency");
export const equiv = (vars, f, g) => all(vars, v => f(v) === g(v));
export const valid = (vars, prem, concl) => all(vars, v => !prem.every(p => p(v)) || concl(v));

// binary truth table (0/1) for Boolean functions; vars like ["x","y","z"]
export function bt(vars, cols, opts = {}) {
  const n = vars.length, out = [];
  for (let i = 0; i < (1 << n); i++) { const v = {}; vars.forEach((x, k) => v[x] = (i >> (n - 1 - k)) & 1); out.push(v); }
  const head = (opts.idx ? "<th>m</th>" : "") + vars.map(v => `<th>${tex(v)}</th>`).join("") + cols.map(c => `<th class="${c[2]?.sep ? "sep" : ""}">${tex(c[0])}</th>`).join("");
  const body = out.map((v, i) => {
    const vals = cols.map(c => c[1](v) ? 1 : 0);
    const cls = opts.hl ? opts.hl(v, vals, i) : "";
    return `<tr class="${cls}">` + (opts.idx ? `<td>${i}</td>` : "") + vars.map(x => `<td>${v[x]}</td>`).join("") +
      vals.map((b, k) => `<td class="${b ? "T" : "F"}${cols[k][2]?.sep ? " sep" : ""}">${b}</td>`).join("") + "</tr>";
  }).join("");
  return raw(`<table class="tt"><tr>${head}</tr>${body}</table>`);
}
export const minterms = (vars, f) => { const n = vars.length, r = []; for (let i = 0; i < (1 << n); i++) { const v = {}; vars.forEach((x, k) => v[x] = (i >> (n - 1 - k)) & 1); if (f(v)) r.push(i); } return r; };

// ---------------- Karnaugh maps ----------------
const COL = ["#e4572e", "#1b9aaa", "#7b4fd6", "#f2a900", "#2e9d5b"];
const GRAY2 = ["0", "1"], GRAY4 = ["00", "01", "11", "10"];
// n=2|3|4, names e.g. ["x","y"]; ones: minterm indices; dc: don't-care indices; groups:[{cells:[minterm idx], label}]
export function kmap(n, names, ones, groups = [], dc = []) {
  let R, C, rn, cn, rl, cl;
  if (n === 2) { R = 2; C = 2; rl = GRAY2; cl = GRAY2; rn = names[0]; cn = names[1]; }
  else if (n === 3) { R = 2; C = 4; rl = GRAY2; cl = GRAY4; rn = names[0]; cn = names[1] + names[2]; }
  else { R = 4; C = 4; rl = GRAY4; cl = GRAY4; rn = names[0] + names[1]; cn = names[2] + names[3]; }
  const idx = (r, c) => parseInt(rl[r] + cl[c], 2), S = 46, X0 = 52, Y0 = 34;
  const pos = {}; for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) pos[idx(r, c)] = [r, c];
  const W = X0 + C * S + (groups.length ? 150 : 14), H = Y0 + R * S + 10;
  let s = `<svg viewBox="0 0 ${W} ${H}" width="${Math.min(W, 380)}" fill="none" stroke="currentColor" stroke-width="1" font-family="Noto Sans,sans-serif">`;
  s += `<text x="6" y="16" font-size="10" fill="currentColor" stroke="none">${rn}\\${cn}</text>`;
  cl.forEach((l, c) => s += `<text x="${X0 + c * S + S / 2}" y="${Y0 - 6}" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">${l}</text>`);
  rl.forEach((l, r) => s += `<text x="${X0 - 8}" y="${Y0 + r * S + S / 2 + 4}" font-size="11" text-anchor="end" fill="currentColor" stroke="none">${l}</text>`);
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
    const m = idx(r, c), x = X0 + c * S, y = Y0 + r * S;
    s += `<rect x="${x}" y="${y}" width="${S}" height="${S}" stroke-width="1.2"/>`;
    s += `<text x="${x + 3}" y="${y + 9}" font-size="7" fill="#999" stroke="none">${m}</text>`;
    const v = ones.includes(m) ? "1" : dc.includes(m) ? "×" : "0";
    s += `<text x="${x + S / 2}" y="${y + S / 2 + 6}" font-size="${v === "0" ? 12 : 16}" font-weight="${v === "0" ? 400 : 700}" text-anchor="middle" fill="${v === "0" ? "#bbb" : "currentColor"}" stroke="none">${v}</text>`;
  }
  groups.forEach((g, gi) => {
    const col = COL[gi % COL.length], ins = 3.5 + gi * 3, set = new Set(g.cells.map(m => pos[m].join(",")));
    const has = (r, c) => set.has(((r + R) % R) + "," + ((c + C) % C));
    const seg = (x1, y1, x2, y2) => s += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}" stroke-width="2.2" stroke-linecap="round"/>`;
    g.cells.forEach(m => {
      const [r, c] = pos[m], x = X0 + c * S, y = Y0 + r * S, a = x + ins, b = x + S - ins, t = y + ins, d = y + S - ins;
      if (!has(r - 1, c)) seg(has(r, c - 1) && !has(r - 1, c - 1) ? x : a, t, has(r, c + 1) && !has(r - 1, c + 1) ? x + S : b, t);
      if (!has(r + 1, c)) seg(has(r, c - 1) && !has(r + 1, c - 1) ? x : a, d, has(r, c + 1) && !has(r + 1, c + 1) ? x + S : b, d);
      if (!has(r, c - 1)) seg(a, has(r - 1, c) && !has(r - 1, c - 1) ? y : t, a, has(r + 1, c) && !has(r + 1, c - 1) ? y + S : d);
      if (!has(r, c + 1)) seg(b, has(r - 1, c) && !has(r - 1, c + 1) ? y : t, b, has(r + 1, c) && !has(r + 1, c + 1) ? y + S : d);
    });
    const ly = Y0 + 8 + gi * 22;
    s += `<line x1="${X0 + C * S + 18}" y1="${ly}" x2="${X0 + C * S + 36}" y2="${ly}" stroke="${col}" stroke-width="3" stroke-linecap="round"/>`;
    s += `<text x="${X0 + C * S + 42}" y="${ly + 4}" font-size="11" fill="currentColor" stroke="none">${g.label}</text>`;
  });
  return raw(`<div class="fx">${s}</svg></div>`);
}

// ---------------- logic circuits ----------------
// spec: { inputs:["A","B"], gates:[{id,type:"AND|OR|NOT|NAND|NOR|XOR", in:[inputName|gateId...]}], out:"gateId", label:"Y" }
export function circuit(spec) {
  const gw = 30, gh = 30, RX0 = 26, RS = 20;
  const inIdx = Object.fromEntries(spec.inputs.map((n, i) => [n, i]));
  const byId = Object.fromEntries(spec.gates.map(g => [g.id, g]));
  const lvl = g => g._l ??= 1 + Math.max(0, ...g.in.map(i => byId[i] ? lvl(byId[i]) : 0));
  spec.gates.forEach(g => { delete g._l; }); spec.gates.forEach(lvl);
  const maxL = Math.max(...spec.gates.map(g => g._l));
  const gx0 = RX0 + spec.inputs.length * RS + 30, colW = 100;
  const used = {};
  spec.gates.forEach(g => {
    const srcY = g.in.filter(i => byId[i]).map(i => byId[i]._y).filter(v => v != null);
    let y = srcY.length ? srcY.reduce((a, b) => a + b, 0) / srcY.length : null;
    const taken = used[g._l] ??= [];
    if (y == null) y = 50 + taken.length * 54;
    while (taken.some(t => Math.abs(t - y) < 50)) y += 54;
    taken.push(y); g._y = y; g._x = gx0 + (g._l - 1) * colW;
  });
  const H = Math.max(...spec.gates.map(g => g._y)) + 50, W = gx0 + maxL * colW + 70;
  let s = `<svg viewBox="0 0 ${W} ${H}" width="${Math.min(Math.round(W * 1.3), 520)}" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Noto Sans,sans-serif">`;
  const rail = n => RX0 + inIdx[n] * RS;
  spec.inputs.forEach(n => { s += `<text x="${rail(n)}" y="14" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">${n}</text><line x1="${rail(n)}" y1="20" x2="${rail(n)}" y2="${H - 14}"/>`; });
  const shape = (g) => {
    const x = g._x, y = g._y, t = g.type, bub = /^(NAND|NOR|NOT)$/.test(t);
    let p = "";
    if (t === "AND" || t === "NAND") p = `<path d="M${x},${y - 15} H${x + 15} A15,15 0 0 1 ${x + 15},${y + 15} H${x} Z"/>`;
    else if (t === "OR" || t === "NOR") p = `<path d="M${x},${y - 15} Q${x + 18},${y - 15} ${x + 32},${y} Q${x + 18},${y + 15} ${x},${y + 15} Q${x + 9},${y} ${x},${y - 15} Z"/>`;
    else if (t === "XOR") p = `<path d="M${x + 4},${y - 15} Q${x + 22},${y - 15} ${x + 34},${y} Q${x + 22},${y + 15} ${x + 4},${y + 15} Q${x + 13},${y} ${x + 4},${y - 15} Z"/><path d="M${x - 2},${y - 15} Q${x + 7},${y} ${x - 2},${y + 15}"/>`;
    else p = `<path d="M${x},${y - 12} L${x + 24},${y} L${x},${y + 12} Z"/>`;
    const w = t === "NOT" ? 24 : (t === "OR" || t === "NOR") ? 32 : t === "XOR" ? 34 : 30;
    const ox = x + w + (bub ? 7 : 0);
    if (bub) p += `<circle cx="${x + w + 3.5}" cy="${y}" r="3.5" fill="white"/>`;
    p += `<text x="${x + 13}" y="${y + 3}" font-size="9" text-anchor="middle" fill="currentColor" stroke="none">${t === "NOT" ? "" : t}</text>`;
    g._ox = ox; return p;
  };
  spec.gates.forEach(g => { s += shape(g); });
  spec.gates.forEach(g => {
    const n = g.in.length;
    g.in.forEach((src, k) => {
      const py = g._y + (n === 1 ? 0 : n === 2 ? [-8, 8][k] : [-10, 0, 10][k]);
      const px = g._x;
      if (byId[src]) {
        const sg = byId[src], xm = px - 14;
        s += `<polyline points="${sg._ox},${sg._y} ${xm},${sg._y} ${xm},${py} ${px},${py}"/>`;
      } else {
        s += `<line x1="${rail(src)}" y1="${py}" x2="${px}" y2="${py}"/><circle cx="${rail(src)}" cy="${py}" r="2.4" fill="currentColor"/>`;
      }
    });
  });
  const og = byId[spec.out];
  s += `<line x1="${og._ox}" y1="${og._y}" x2="${og._ox + 36}" y2="${og._y}"/><text x="${og._ox + 42}" y="${og._y + 4}" font-size="12" font-weight="600" fill="currentColor" stroke="none">${spec.label || "Y"}</text>`;
  return raw(`<div class="fx">${s}</svg></div>`);
}

// merge table/figure-only steps into the previous step so numbering stays meaningful
export const mergeSteps = steps => steps.reduce((acc, s) => {
  const isFig = typeof s === "string" && s.startsWith("\u0001");
  if (isFig && acc.length) acc[acc.length - 1] += s; else acc.push(s);
  return acc;
}, []);

// 3-set Venn diagram, shading the regions whose minterm index (A B C bits) is in `shade`
export function venn3(shade, names = ["A", "B", "C"]) {
  const cs = [[68, 62, 46], [112, 62, 46], [90, 100, 46]];
  const inC = (x, y, k) => (x - cs[k][0]) ** 2 + (y - cs[k][1]) ** 2 <= cs[k][2] ** 2;
  let s = `<svg viewBox="0 0 180 160" width="190" font-family="Noto Sans,sans-serif">`;
  s += `<rect x="1" y="1" width="178" height="158" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>`;
  const st = 2;
  for (let x = 8; x < 172; x += st) for (let y = 8; y < 152; y += st) {
    const m = (inC(x, y, 0) ? 4 : 0) + (inC(x, y, 1) ? 2 : 0) + (inC(x, y, 2) ? 1 : 0);
    if (shade.includes(m)) s += `<rect x="${x}" y="${y}" width="${st}" height="${st}" fill="#7bc8a0"/>`;
  }
  cs.forEach(([cx, cy, r], k) => { s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="currentColor" stroke-width="1.6"/>`; });
  s += `<text x="40" y="26" font-size="13" font-weight="700" fill="currentColor">${names[0]}</text><text x="138" y="26" font-size="13" font-weight="700" fill="currentColor">${names[1]}</text><text x="86" y="156" font-size="13" font-weight="700" fill="currentColor">${names[2]}</text>`;
  return raw(`<div class="fx">${s}</svg></div>`);
}
