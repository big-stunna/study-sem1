import { chapter, h, p, rule, ex, tryit, mistakes, revision, essentials, fig } from "./lib.mjs";
import { bt, kmap, circuit, mergeSteps, minterms, venn3 } from "./dmfig.mjs";
const r = String.raw;

export const meta = {
  eyebrow: "Discrete Mathematics · Unit 5",
  title: "Boolean Algebra",
  subtitle: "Boolean algebras, duality, sum-of-products forms, prime implicants, logic gates and circuits, and Karnaugh maps. Every slide example, tutorial question and practice problem is solved inside its topic.",
  foot: "Adani University · CSAM (Sem-I) · End-semester notes",
  pfoot: "Adani University · Discrete Mathematics",
  header: "Discrete Mathematics · Unit 5 · Boolean Algebra",
};

let N = 0;
const E = o => ex({ n: ++N, ...o, steps: mergeSteps(o.steps) });

// ---- self-checking helpers ----
const parseTerm = (label, names) => { // "B′D′" -> {A:1,...}
  const req = {}; const toks = label.replace(/\s/g, "").match(/[A-Za-z]′?/g) || [];
  toks.forEach(t => { const v = t[0]; if (!names.includes(v)) throw new Error("bad var " + v + " in " + label); req[v] = t.endsWith("′") ? 0 : 1; });
  return req;
};
const covers = (label, names) => { const n = names.length, req = parseTerm(label, names), out = [];
  for (let i = 0; i < (1 << n); i++) if (names.every((v, k) => req[v] === undefined || req[v] === ((i >> (n - 1 - k)) & 1))) out.push(i); return out.sort((a, b) => a - b); };
// groups: [label] ; ones, dc : minterm arrays. Verifies each group is all ones/dc and that every one is covered.
const km = (names, ones, labels, dc = []) => {
  const groups = labels.map(l => ({ label: l, cells: covers(l, names) }));
  groups.forEach(g => { if (!g.cells.every(c => ones.includes(c) || dc.includes(c))) throw new Error(`K-map group ${g.label} covers a zero cell`); });
  const cov = new Set(groups.flatMap(g => g.cells)); ones.forEach(o => { if (!cov.has(o)) throw new Error(`minterm ${o} uncovered by ${labels}`); });
  return kmap(names.length, names, ones, groups, dc);
};
const gate = { AND: v => v.every(Boolean), OR: v => v.some(Boolean), NOT: v => !v[0], NAND: v => !v.every(Boolean), NOR: v => !v.some(Boolean), XOR: v => v.filter(Boolean).length % 2 === 1 };
const ckt = (spec, f) => { // f: (inputsObj) -> bool expected
  const n = spec.inputs.length;
  for (let i = 0; i < (1 << n); i++) { const val = {}; spec.inputs.forEach((x, k) => val[x] = !!((i >> (n - 1 - k)) & 1));
    const memo = {}; const ev = id => id in val ? val[id] : (memo[id] ??= (g => gate[g.type](g.in.map(ev)))(spec.gates.find(g => g.id === id)));
    if (ev(spec.out) !== !!f(val)) throw new Error("circuit mismatch at row " + i + " for " + spec.label); }
  return circuit(spec);
};

export const blocks = [
  essentials("Rules you need for this unit", [
    rule("Axioms of a Boolean algebra $\\langle B,+,\\cdot,{}',0,1\\rangle$", [
      r`Commutative: $a+b=b+a$, $ab=ba$. Distributive: $a(b+c)=ab+ac$ and $a+bc=(a+b)(a+c)$.`,
      r`Identity: $a+0=a$, $a\cdot1=a$. Complement: $a+a'=1$, $aa'=0$. Precedence: $'$ first, then $\cdot$, then $+$.`,
    ]),
    rule("Theorems (each pair is dual)", [
      r`Idempotent: $a+a=a$, $aa=a$. Bound: $a+1=1$, $a0=0$. Absorption: $a+ab=a$, $a(a+b)=a$. Involution $(a')'=a$, $0'=1$, $1'=0$.`,
      r`De Morgan: $(a+b)'=a'b'$, $(ab)'=a'+b'$. Consensus: $ab+a'c+bc=ab+a'c$. Duality: swap $+\leftrightarrow\cdot$ and $0\leftrightarrow1$.`,
    ]),
    rule("Forms and minimisation", [
      r`Literal $x$ or $x'$. Fundamental product: literals of distinct variables. Minterm: product containing every variable. Complete SOP: sum of minterms (unique).`,
      r`Prime implicant: a fundamental product $P$ with $P+E=E$ and no shorter product contained in it has this property. Consensus of $xP_1$ and $x'P_2$ is $P_1P_2$.`,
      r`$n$ variables: $2^n$ minterms and $2^{2^n}$ Boolean functions.`,
    ]),
    rule("Gates", [
      r`AND $ab$, OR $a+b$, NOT $a'$, NAND $(ab)'=a'+b'$, NOR $(a+b)'=a'b'$, XOR $a\oplus b=a'b+ab'$ (1 when the inputs differ).`,
      r`K-map: groups are rectangles of $1,2,4,8$ adjacent cells (edges wrap); take the largest groups; each group gives the literals that stay constant.`,
    ]),
  ]),

  // ============ 1 ============
  chapter("Boolean Algebras", { glance: {
    formula: r`A Boolean algebra is a set $B$ with $+,\cdot,{}'$ and elements $0\ne1$ satisfying the commutative, distributive, identity and complement laws.`,
    use: r`You must show a given structure is a Boolean algebra, or evaluate sums, products and complements in it.`,
    trap: r`Both distributive laws are required. $a+bc=(a+b)(a+c)$ is not an ordinary algebra identity.` } }),
  p(r`Let $B$ be a nonempty set with two binary operations $+$ (sum) and $\cdot$ (product), a unary operation $'$ (complement) and two distinct elements $0$ and $1$. $B$ is a **Boolean algebra** if for all $a,b,c\in B$: **[B1]** $a+b=b+a$, $ab=ba$; **[B2]** $a+bc=(a+b)(a+c)$, $a(b+c)=ab+ac$; **[B3]** $a+0=a$, $a\cdot1=a$; **[B4]** $a+a'=1$, $aa'=0$. We write $ab$ for $a\cdot b$.`),
  rule("Standard examples", [
    r`$B=\{0,1\}$ with OR, AND, NOT. $\ B^n$ ($n$-bit strings) with the operations done bit by bit. The power set $\mathcal P(S)$ with $\cup,\cap$, complement, $\varnothing$, $S$. Divisors of a square-free $n$ with lcm, gcd, $n/a$.`,
  ]),
  E({ level: "Easy", src: "Slides · B = {0,1}", q: r`Show $B=\{0,1\}$ with $a+b=\max$, $ab=\min$, $0'=1$, $1'=0$ is a Boolean algebra.`,
    steps: [r`This is OR, AND, NOT on bits, so we check the axioms on the finitely many cases.`, bt(["a", "b"], [[r`a+b`, v => v.a | v.b], [r`ab`, v => v.a & v.b], [r`a'`, v => !v.a]]), r`[B1] The tables are symmetric in $a,b$, so $a+b=b+a$, $ab=ba$.`, r`[B2] For $a=1,b=0,c=1$: $a+bc=1+0=1$ and $(a+b)(a+c)=1\cdot1=1$; $a(b+c)=1\cdot1=1$ and $ab+ac=0+1=1$. (Other triples work in the same way.)`, r`[B3] $a+0=a$, $a\cdot1=a$ for $a=0,1$. [B4] $0+0'=0+1=1$, $1+1'=1+0=1$, $0\cdot0'=0\cdot1=0$, $1\cdot1'=1\cdot0=0$.`],
    answer: r`All laws hold, so $B=\{0,1\}$ is a Boolean algebra.`, formula: [r`Check [B1]–[B4] case by case`] }),
  E({ level: "Easy", src: "Slides · Bₙ", q: r`In $B^6$ with bitwise operations, let $x=110011$, $y=111000$. Find $x+y$, $xy$, $x'$.`,
    steps: [r`Bit by bit: sum = OR, product = AND, complement = flip.`, r`$x+y=111011$, $\ xy=110000$, $\ x'=001100$.`],
    answer: r`$x+y=111011$, $xy=110000$, $x'=001100$.`, formula: [r`Operations act componentwise`] }),
  E({ level: "Medium", src: "Slides · D₇₀", q: r`$D_{70}=\{1,2,5,7,10,14,35,70\}$ with $a+b=\operatorname{lcm}(a,b)$, $a\cdot b=\gcd(a,b)$, $a'=70/a$. Is it a Boolean algebra?`,
    steps: [r`[B1] $\operatorname{lcm}$ and $\gcd$ are symmetric.`, r`[B2] Take $a=2,b=5,c=7$. $a+bc=\operatorname{lcm}(2,\gcd(5,7))=\operatorname{lcm}(2,1)=2$ and $(a+b)(a+c)=\gcd(10,14)=2$. $a(b+c)=\gcd(2,35)=1$ and $ab+ac=\operatorname{lcm}(1,1)=1$.`, r`[B3] The zero is $1$, since $\operatorname{lcm}(a,1)=a$. The unit is $70$, since $\gcd(a,70)=a$.`, r`[B4] $a+a'=\operatorname{lcm}(a,70/a)=70$ and $aa'=\gcd(a,70/a)=1$. E.g. $2'=35$: $\operatorname{lcm}(2,35)=70$, $\gcd(2,35)=1$; $10'=7$: $\operatorname{lcm}(10,7)=70$, $\gcd(10,7)=1$.`],
    answer: r`Yes, $D_{70}$ is a Boolean algebra (zero $1$, unit $70$), because $70=2\cdot5\cdot7$ is square-free.`, formula: [r`Zero $=1$, unit $=70$`, r`$a'=70/a$`] }),
  E({ level: "Medium", src: "Practice Q12", q: r`Does $D_6=\{1,2,3,6\}$ form a Boolean algebra under lcm and gcd?`,
    steps: [r`Zero element $1$ (lcm$(a,1)=a$), unit element $6$ (gcd$(a,6)=a$). Complement $a'=6/a$: $1'=6$, $2'=3$, $3'=2$, $6'=1$.`, r`[B4]: $\operatorname{lcm}(2,3)=6$, $\gcd(2,3)=1$; $\operatorname{lcm}(1,6)=6$, $\gcd(1,6)=1$. ✓`, r`[B2]: $a=2,b=3,c=6$: $a+bc=\operatorname{lcm}(2,3)=6$ and $(a+b)(a+c)=\gcd(6,6)=6$; $a(b+c)=\gcd(2,6)=2$ and $ab+ac=\operatorname{lcm}(1,2)=2$. ✓ [B1] is clear.`, r`$D_6$ is a copy of $B^2$: $1\mapsto00$, $2\mapsto10$, $3\mapsto01$, $6\mapsto11$.`],
    answer: r`Yes ($6=2\cdot3$ is square-free).`, formula: [r`$D_n$ is Boolean iff $n$ is square-free`] }),
  tryit([
    { q: r`Is $D_{12}$ (divisors of 12) a Boolean algebra under lcm, gcd, $12/a$?`, a: r`No: $12=2^2\cdot3$ is not square-free; e.g. $2$ has no complement ($\gcd(2,6)\ne1$).` },
  ]),
  mistakes([
    r`Checking only one distributive law. Both [B2] laws are needed.`,
    r`Forgetting that the zero element of $D_n$ is $1$ and the unit is $n$.`,
  ]),

  // ============ 2 ============
  chapter("Duality and Basic Laws", { glance: {
    formula: r`The dual of a statement swaps $+\leftrightarrow\cdot$ and $0\leftrightarrow1$. If a theorem holds, its dual holds too.`,
    use: r`You are asked for a dual, to prove an identity, or to simplify an expression.`,
    trap: r`Do not complement variables when forming the dual; only operations and constants change.` } }),
  p(r`**Principle of duality:** the dual of any theorem in a Boolean algebra is also a theorem. So every law below comes as a pair. Simplification uses absorption $a+ab=a$, the complement law $a+a'=1$, and De Morgan.`),
  E({ level: "Easy", src: "Tut Q1", q: r`Write the dual of (a) $x+0=x$, (b) $x\cdot1=x$, (c) $x+x'=1$, (d) $x(y+z)=xy+xz$.`,
    steps: [r`Swap $+$ and $\cdot$, and $0$ and $1$.`, r`(a) $x\cdot1=x$. (b) $x+0=x$. (c) $x\cdot x'=0$. (d) $x+yz=(x+y)(x+z)$.`],
    answer: r`(a) $x\cdot1=x$; (b) $x+0=x$; (c) $xx'=0$; (d) $x+yz=(x+y)(x+z)$.`, formula: [r`Dual: $+\leftrightarrow\cdot$, $0\leftrightarrow1$`] }),
  E({ level: "Easy", src: "Practice Q3", q: r`Find the dual of $a+b\cdot0=a$.`,
    steps: [r`Replace $+$ by $\cdot$, $\cdot$ by $+$, and $0$ by $1$: $a\cdot(b+1)=a$.`],
    answer: r`$a\cdot(b+1)=a$ (true, since $b+1=1$).`, formula: [r`Dual: $+\leftrightarrow\cdot$, $0\leftrightarrow1$`] }),
  E({ level: "Easy", src: "Practice Q1", q: r`Verify De Morgan's laws for $a=1$, $b=0$.`,
    steps: [r`$(a+b)'=(1+0)'=1'=0$ and $a'b'=0\cdot1=0$. ✓`, r`$(ab)'=(1\cdot0)'=0'=1$ and $a'+b'=0+1=1$. ✓`],
    answer: r`Both sides agree in each law.`, formula: [r`$(a+b)'=a'b'$, $(ab)'=a'+b'$`] }),
  E({ level: "Easy", src: "Tut Q2(a),(b) · Practice Q2, Q4", q: r`Prove $a+ab=a$ and its dual $a(a+b)=a$.`,
    steps: [r`$a+ab=a\cdot1+ab$ (identity) $=a(1+b)$ (distributive) $=a\cdot1$ (bound law $1+b=1$) $=a$.`, r`Dual proof: $a(a+b)=a\cdot a+ab=a+ab=a$ by idempotent law and the first part.`],
    answer: r`$a+ab=a$ and $a(a+b)=a$ (absorption laws).`, formula: [r`$1+b=1$`, r`Distributive law`] }),
  E({ level: "Easy", src: "Practice Q5", q: r`Simplify $(a+b)(a+b')$.`,
    steps: [r`Use the distributive law $a+bc=(a+b)(a+c)$ backwards: $(a+b)(a+b')=a+bb'$.`, r`$bb'=0$, so the result is $a+0=a$.`],
    answer: r`$a$`, formula: [r`$(a+b)(a+c)=a+bc$`, r`$bb'=0$`] }),
  E({ level: "Medium", src: "Practice Q13", q: r`Simplify $(a+b)'+a'b$.`,
    steps: [r`$(a+b)'=a'b'$ (De Morgan), so the expression is $a'b'+a'b$.`, r`$=a'(b'+b)=a'\cdot1=a'$.`],
    answer: r`$a'$`, formula: [r`De Morgan`, r`$b+b'=1$`] }),
  E({ level: "Medium", src: "Tut Q2(c)", q: r`Prove $xy+x'z+yz=xy+x'z$ (consensus law).`,
    steps: [r`Insert $x+x'=1$ into the last term: $yz=yz(x+x')=xyz+x'yz$.`, r`$xy+x'z+xyz+x'yz=xy(1+z)+x'z(1+y)$.`, r`$=xy+x'z$ since $1+z=1$ and $1+y=1$.`],
    answer: r`$xy+x'z+yz=xy+x'z$. $\blacksquare$`, formula: [r`$a+a'=1$`, r`$1+z=1$`] }),
  E({ level: "Hard", src: "Tut Q2(d)", q: r`Prove De Morgan's law $(xy)'=x'+y'$.`,
    steps: [r`**Uniqueness of the complement.** If $ab=0,\ a+b=1$ and $ac=0,\ a+c=1$, then $b=b(a+c)=ba+bc=bc$ and $c=c(a+b)=ca+cb=bc$, so $b=c$. Hence it is enough to show $x'+y'$ is a complement of $xy$.`, r`Product: $xy(x'+y')=xyx'+xyy'=0+0=0$.`, r`Sum: $xy+x'+y'=(x+x'+y')(y+x'+y')$ (distributive) $=1\cdot1=1$.`],
    answer: r`$(xy)'=x'+y'$. The dual proof gives $(x+y)'=x'y'$. $\blacksquare$`, formula: [r`Complement is unique: $ab=0,\ a+b=1$`] }),
  E({ level: "Hard", src: "Tut Q3", q: r`Which of these hold in every Boolean algebra? Order: $a\le b$ means $a+b=b$ (equivalently $ab=a$). (a) $x+y=0\Rightarrow x=0,y=0$. (b) $xy=1\Rightarrow x=y=1$. (c) $x+y=x\Rightarrow y\le x$. (d) $xy=x\Rightarrow x\le y$.`,
    steps: [r`(a) $x=x(x+y)$ by absorption $=x\cdot0=0$; similarly $y=0$. **True.**`, r`(b) $x=x+xy$ by absorption $=x+1=1$; similarly $y=1$. **True.**`, r`(c) $x+y=x$ says exactly $y\le x$ (swap names in the definition $a+b=b$). **True.**`, r`(d) $xy=x$ is the definition of $x\le y$. **True.**`, r`(The two forms of $\le$ agree: if $a+b=b$ then $ab=a(a+b)=a$; if $ab=a$ then $a+b=ab+b=b$.)`],
    answer: r`All four statements are true in every Boolean algebra.`, formula: [r`Absorption`, r`$a\le b\iff a+b=b\iff ab=a$`] }),
  tryit([
    { q: r`Simplify $x+x'y$.`, a: r`$x+y$ (since $x+x'y=(x+x')(x+y)=x+y$).` },
    { q: r`Prove $(x+y)(x'+z)=xz+x'y$.`, a: r`Expand: $xx'+xz+x'y+yz=xz+x'y+yz$, and $yz$ is the consensus term, so it drops out.` },
  ]),
  mistakes([
    r`Complementing the variables when writing the dual.`,
    r`Applying $(a+b)'=a'+b'$. De Morgan changes the operation: $(a+b)'=a'b'$.`,
  ]),

  // ============ 3 ============
  chapter("Boolean Expressions and Sum-of-Products Form", { glance: {
    formula: r`A minterm contains every variable once. Every nonzero Boolean function has a unique complete SOP (sum of minterms).`,
    use: r`You must write a function as a sum of products, find minterm numbers, or read a function from its truth table.`,
    trap: r`A sum of products is an SOP expression only if no product contains (is absorbed by) another.` } }),
  p(r`A **Boolean expression** $E(x_1,\dots,x_n)$ is built from variables with $+,\cdot,{}'$. A **literal** is $x$ or $x'$. A **fundamental product** is a product of literals with no variable repeated (e.g. $xy'z$). A **minterm** is a fundamental product with all $n$ variables. $E$ is a **sum-of-products (SOP) expression** if it is a fundamental product, or a sum of fundamental products none of which is contained in another. Each product becomes an AND gate and the sum an OR gate, giving a two-level circuit.`),
  rule("Complete SOP (canonical form)", [
    r`Multiply every product missing a variable $v$ by $(v+v')=1$ until all products are minterms, then delete repeated minterms (idempotent law).`,
    r`Minterm number: read the literals as bits ($x=1$, $x'=0$) in the order of the variables; e.g. for $(x,y,z)$, $xy'z=101=m_5$. $F=\sum m(\dots)$.`,
  ]),
  E({ level: "Easy", src: "Practice Q6 (Numericals)", q: r`Convert $x(y+z')$ into SOP form.`,
    steps: [r`Distribute: $x(y+z')=xy+xz'$.`],
    answer: r`$xy+xz'$`, formula: [r`$a(b+c)=ab+ac$`] }),
  E({ level: "Medium", src: "Slides · SOP expression", q: r`Is $E_1=x+y'z'+xyz'+x'y'$ an SOP expression? And find an SOP for $E_2=((xy'z+y)'+xz)'$.`,
    steps: [r`$E_1$: the product $xyz'$ contains $x$, so it is absorbed: $x+xyz'=x$. Hence $E_1$ is not an SOP expression as written; deleting it gives $x+y'z'+x'y'$.`, r`$E_2$: first $(xy'z+y)'=(xy'z)'\,y'=(x'+y+z')y'=x'y'+y'z'$ (since $yy'=0$).`, r`Then $E_2=(x'y'+y'z'+xz)'=(x+y)(y+z)(x'+z')$ by De Morgan.`, r`$(x+y)(y+z)=y+xz$, so $E_2=(y+xz)(x'+z')=x'y+yz'+xzx'+xzz'=x'y+yz'$.`],
    answer: r`$E_1$ is not an SOP expression (use $x+y'z'+x'y'$); $E_2=x'y+yz'$.`, formula: [r`Absorption: $P+PQ=P$`, r`De Morgan`] }),
  E({ level: "Medium", src: "Slides · SOP expression, Ex. 2", q: r`Convert $E=xz'+y'z+xyz'$ to an SOP expression.`,
    steps: [r`$xyz'$ contains $xz'$ (same literals plus $y$), so absorption gives $xz'+xyz'=xz'$.`, r`$y'z$ is not contained in any other product, so it stays.`],
    answer: r`$E=xz'+y'z$`, formula: [r`$P+PQ=P$`] }),
  E({ level: "Medium", src: "Slides · Complete SOP", q: r`Find the complete SOP of $E=x(y'+z)$ in $x,y,z$.`,
    steps: [r`Distribute: $E=xy'+xz$.`, r`$xy'$ misses $z$: $xy'(z+z')=xy'z+xy'z'$. $\ xz$ misses $y$: $xz(y+y')=xyz+xy'z$.`, r`Combine and drop the repeat $xy'z$: $E=xyz+xy'z+xy'z'$.`],
    answer: r`$E=xyz+xy'z+xy'z'=m_7+m_5+m_4$`, formula: [r`Multiply by $v+v'=1$`, r`$a+a=a$`] }),
  E({ level: "Easy", src: "Practice Q7 (Numericals)", q: r`Find the complete SOP of $xz$ in the variables $x,y,z$.`,
    steps: [r`$y$ is missing: $xz=xz(y+y')=xyz+xy'z$.`],
    answer: r`$xyz+xy'z$ ($=m_7+m_5$)`, formula: [r`Multiply by $y+y'=1$`] }),
  h(r`Sum-of-products form for sets`),
  p(r`The power set $\mathcal P(U)$ with $\cup$ as $+$, $\cap$ as $\cdot$, complement as $'$, $\varnothing$ as $0$ and $U$ as $1$ is a Boolean algebra. A set expression in $A,B,C$ is written as a union of intersections of sets and their complements; the **minterms** are the Venn-diagram regions such as $A\cap B'\cap C$. The complete SOP is the union of the regions where the expression holds, and it is unique.`),
  E({ level: "Easy", src: "Syllabus · SOP for sets", q: r`Write $(A\cup B)'$ in sum-of-products form for the sets $A,B$.`,
    steps: [r`By De Morgan, $(A\cup B)'=A'\cap B'$, which is already a fundamental product (one region of the Venn diagram: outside both sets).`],
    answer: r`$A'\cap B'$ (written $A'B'$)`, formula: [r`De Morgan: $(A\cup B)'=A'B'$`] }),
  E({ level: "Medium", src: "Syllabus · SOP for sets", q: r`Find the complete SOP of $E=A\cap(B'\cup C)$ in the sets $A,B,C$ and shade it.`,
    steps: [r`Distribute: $E=AB'\cup AC$.`, r`$AB'$ misses $C$: $AB'(C\cup C')=AB'C\cup AB'C'$. $\ AC$ misses $B$: $AC(B\cup B')=ABC\cup AB'C$.`, r`Union without repeats: $E=ABC\cup AB'C\cup AB'C'$.`, venn3([7, 5, 4])],
    answer: r`$E=ABC\cup AB'C\cup AB'C'$ (three of the eight regions)`, formula: [r`Multiply by $C\cup C'=U$`] }),
  E({ level: "Medium", src: "Syllabus · SOP for sets", q: r`Find the complete SOP of $E=(A\cup B')\cap(B\cup C)$ in $A,B,C$.`,
    steps: [r`Expand: $E=AB\cup AC\cup B'B\cup B'C=AB\cup AC\cup B'C$, since $B'B=\varnothing$.`, r`$AB=ABC\cup ABC'$, $\ AC=ABC\cup AB'C$, $\ B'C=AB'C\cup A'B'C$.`, r`Union without repeats: $E=ABC\cup ABC'\cup AB'C\cup A'B'C$.`, venn3([7, 6, 5, 1])],
    answer: r`$E=ABC\cup ABC'\cup AB'C\cup A'B'C$`, formula: [r`$BB'=\varnothing$`, r`Complete SOP = union of Venn regions`] }),
  E({ level: "Medium", src: "Tut Q4", q: r`For $F(x,y,z)=xy+x'z$ write the SOP expression and construct its truth table.`,
    steps: [r`$F=xy+x'z$ is already an SOP expression (neither product contains the other).`, bt(["x", "y", "z"], [[r`xy`, v => v.x & v.y], [r`x'z`, v => !v.x & v.z], [r`F`, v => (v.x & v.y) | (!v.x & v.z), { sep: true }]], { idx: true }), r`$F=1$ for $m_1,m_3,m_6,m_7$.`],
    answer: r`$F=xy+x'z=\sum m(1,3,6,7)$`, formula: [r`Minterm number = binary value of $xyz$`] }),
  E({ level: "Medium", src: "Tut Q5", q: r`Write the canonical SOP (decimal minterms) of (a) $F(x,y)=x+y'$, (b) $F(x,y,z)=xy+x'z$, (c) $F(x,y,z)=x'y'+yz$.`,
    steps: [r`(a) $x$ is 1 for $10,11$; $y'$ is 1 for $00,10$. Union: $00,10,11$, so $F=\sum m(0,2,3)=x'y'+xy'+xy$.`, r`(b) $xy$: $110,111$; $x'z$: $001,011$. $F=\sum m(1,3,6,7)$.`, r`(c) $x'y'$: $000,001$; $yz$: $011,111$. $F=\sum m(0,1,3,7)$.`],
    answer: r`(a) $\sum m(0,2,3)$; (b) $\sum m(1,3,6,7)$; (c) $\sum m(0,1,3,7)$.`, formula: [r`Expand each product to the cells where it equals 1`] }),
  E({ level: "Medium", src: "Tut Q6", q: r`Find the canonical SOP of the function that is $1$ exactly for $(x,y,z)=(0,0,1),(0,1,1),(1,0,0),(1,1,0)$, and simplify.`,
    steps: [r`These are $m_1,m_3,m_4,m_6$: $F=x'y'z+x'yz+xy'z'+xyz'$.`, r`Group in pairs: $x'z(y'+y)+xz'(y'+y)=x'z+xz'$.`],
    answer: r`Canonical: $x'y'z+x'yz+xy'z'+xyz'$. Simplified: $F=x'z+xz'$ (this is $x\oplus z$).`, formula: [r`$y+y'=1$`] }),
  E({ level: "Easy", src: "Tut Q7", q: r`Explain canonical versus minimal SOP and give an example where the canonical form is longer.`,
    steps: [r`A **canonical** SOP lists every minterm of the function, so each product has all $n$ literals. A **minimal** SOP has the fewest products and, among those, the fewest literals.`, r`Example: $F=xyz+xyz'$ is canonical (2 terms, 6 literals), but $xyz+xyz'=xy(z+z')=xy$ (1 term, 2 literals).`],
    answer: r`Canonical is unique and complete; minimal is shorter and may not be unique. $xyz+xyz'$ reduces to $xy$.`, formula: [r`Canonical = sum of minterms`] }),
  E({ level: "Medium", src: "Tut Q8", q: r`Find a minimal SOP of $F(a,b,c)=a'bc+ab'c+abc+abc'$ with algebra steps.`,
    steps: [r`Use $abc$ three times (idempotent law $abc=abc+abc+abc$):`, r`$a'bc+abc=bc(a'+a)=bc$, $\quad ab'c+abc=ac(b'+b)=ac$, $\quad abc'+abc=ab(c'+c)=ab$.`, r`So $F=ab+bc+ac$. Check with the K-map: every group is needed.`, km(["a", "b", "c"], [3, 5, 6, 7], ["ab", "bc", "ac"])],
    answer: r`$F=ab+bc+ac$ (the majority function).`, formula: [r`$a+a=a$`, r`$xy+xy'=x$`] }),
  E({ level: "Easy", src: "Tut Q10", q: r`What is a Boolean function? How many Boolean functions of $n$ variables are there? Find the numbers for $n=2,3$.`,
    steps: [r`A **Boolean function** $f:\{0,1\}^n\to\{0,1\}$ assigns 0 or 1 to each of the $2^n$ input rows.`, r`Each row has 2 choices of output, independent of the others, so there are $2^{2^n}$ functions.`, r`$n=2$: $2^{4}=16$. $\ n=3$: $2^{8}=256$.`],
    answer: r`$2^{2^n}$ functions: $16$ for $n=2$, $256$ for $n=3$.`, formula: [r`$2^n$ rows, 2 outputs each`] }),
  E({ level: "Easy", src: "Tut Q11", q: r`Construct truth tables for (a) $F=x'y+xy'$, (b) $G=(x+y)z'$, (c) $H=xy+x'z$.`,
    steps: [r`(a)`, bt(["x", "y"], [[r`F`, v => (!v.x & v.y) | (v.x & !v.y)]]), r`(b)`, bt(["x", "y", "z"], [[r`G`, v => (v.x | v.y) & !v.z]]), r`(c)`, bt(["x", "y", "z"], [[r`H`, v => (v.x & v.y) | (!v.x & v.z)]])],
    answer: r`(a) $F=1$ iff $x\ne y$. (b) $G=1$ for $xyz=100,010,110$. (c) $H=1$ for $001,011,110,111$.`, formula: [r`Evaluate each product, then the sum`] }),
  E({ level: "Easy", src: "Practice Q10 (Numericals)", q: r`Construct the truth table for $Y=AB+A'C$.`,
    steps: [bt(["A", "B", "C"], [[r`AB`, v => v.A & v.B], [r`A'C`, v => !v.A & v.C], [r`Y`, v => (v.A & v.B) | (!v.A & v.C), { sep: true }]])],
    answer: r`$Y=1$ for $ABC=001,011,110,111$.`, formula: [r`$Y=1$ when either product is 1`] }),
  E({ level: "Medium", src: "Practice Q14 (Numericals)", q: r`Find the Boolean function with truth table output $00101101$ (rows $xyz=000,\dots,111$).`,
    steps: [r`Outputs are 1 in rows $2,4,5,7$: $F=\sum m(2,4,5,7)=x'yz'+xy'z'+xy'z+xyz$.`, r`$xy'z'+xy'z=xy'$, and with $xyz$: $xy'z+xyz=xz$. So $F=x'yz'+xy'+xz$.`, km(["x", "y", "z"], [2, 4, 5, 7], ["x′yz′", "xy′", "xz"])],
    answer: r`$F=\sum m(2,4,5,7)=x'yz'+xy'+xz$`, formula: [r`Read the minterms where the output is 1`] }),
  tryit([
    { q: r`Find the complete SOP of $x+y$ in $x,y$ and the minterm numbers.`, a: r`$xy+xy'+x'y=\sum m(1,2,3)$.` },
    { q: r`How many 4-variable Boolean functions exist?`, a: r`$2^{16}=65536$.` },
  ]),
  mistakes([
    r`Writing a minterm number with the variables in a different order from the one specified.`,
    r`Leaving a product that contains another one, so the SOP is not reduced.`,
  ]),

  // ============ 4 ============
  chapter("Prime Implicants and the Consensus Method", { glance: {
    formula: r`Consensus of $xP_1$ and $x'P_2$ is $P_1P_2$, and $xP_1+x'P_2+P_1P_2=xP_1+x'P_2$. Prime implicants are the largest products inside $E$.`,
    use: r`You are asked for the prime implicants of an expression, or for its minimal sum.`,
    trap: r`Consensus exists only when **exactly one** variable appears complemented in one product and plain in the other.` } }),
  p(r`A fundamental product $P$ is an **implicant** of $E$ if $P+E=E$ (i.e. $P\le E$). $P$ is a **prime implicant** if no shorter product contained in $P$ is also an implicant. On a K-map, a prime implicant is a group of adjacent 1s that cannot be enlarged. **Consensus method:** (1) delete any product that contains another; (2) add the consensus of any two products that have one; repeat until nothing changes. The products that remain are all the prime implicants.`),
  E({ level: "Medium", src: "Slides · Prime implicant", q: r`Show $xz'$ is a prime implicant of $E=xy'+xyz'+x'yz'$.`,
    steps: [r`$xz'=xyz'+xy'z'$. Both minterms lie in $E$ ($xyz'$ appears; $xy'z'\le xy'$), so $xz'+E=E$.`, r`Try shorter products inside $xz'$: $x+E\ne E$ since $xyz$ is not in $E$; $z'+E\ne E$ since $x'y'z'$ is not in $E$.`],
    answer: r`$xz'$ is an implicant and neither $x$ nor $z'$ is, so $xz'$ is a prime implicant.`, formula: [r`$P+E=E\iff P\le E$`] }),
  E({ level: "Medium", src: "Slides · Consensus", q: r`Find the consensus $Q$ of $P_1,P_2$: (a) $xyz's$ and $xy't$; (b) $xy'$ and $y$; (c) $x'yz$ and $x'yt$; (d) $x'yz$ and $xyz'$.`,
    steps: [r`(a) Only $y$ is plain in one and complemented in the other. Delete $y,y'$ and multiply the rest without repeats: $Q=xz'st$.`, r`(b) Delete $y',y$: $Q=x$.`, r`(c) No variable is plain in one product and complemented in the other: **no consensus**.`, r`(d) Both $x$ and $z$ clash: **no consensus** (needs exactly one clash).`],
    answer: r`(a) $xz'st$; (b) $x$; (c) none; (d) none.`, formula: [r`$xP_1,\ x'P_2\ \Rightarrow\ P_1P_2$`] }),
  E({ level: "Easy", src: "Practice Q9 (Numericals)", q: r`Find the consensus of $P_1=xyz'$ and $P_2=xy'z'$.`,
    steps: [r`Only $y$ clashes. Delete $y,y'$: the remaining literals are $x,z'$ from $P_1$ and $x,z'$ from $P_2$. Without repeats: $xz'$.`],
    answer: r`$Q=xz'$`, formula: [r`Delete the clashing variable, multiply the rest`] }),
  E({ level: "Medium", src: "Practice Q8 (Numericals)", q: r`Find the prime implicants of $E=xy+xyz'+x'y$.`,
    steps: [r`$xyz'$ contains $xy$, so delete it: $E=xy+x'y$.`, r`Consensus of $xy$ and $x'y$ (clash on $x$) is $y$. Add it: $E=xy+x'y+y$.`, r`$xy$ and $x'y$ both contain $y$, so delete them: $E=y$.`],
    answer: r`$E=y$; the only prime implicant is $y$.`, formula: [r`Consensus then absorption`] }),
  E({ level: "Hard", src: "Slides · Consensus method", q: r`Find all prime implicants of $E=xy'+xyz'+x'yz'$ and a minimal sum.`,
    steps: [r`Consensus of $xy'$ and $xyz'$ (clash on $y$) is $xz'$. Add it; $xyz'$ contains $xz'$, so delete $xyz'$: $E=xy'+xz'+x'yz'$.`, r`Consensus of $xz'$ and $x'yz'$ (clash on $x$) is $yz'$. Add it; $x'yz'$ contains $yz'$, so delete it: $E=xy'+xz'+yz'$.`, r`No new consensus appears, so the prime implicants are $xy',\ xz',\ yz'$.`, r`Minimal sum: write each in minterms. $xy'=xy'z+xy'z'$, $xz'=xyz'+xy'z'$, $yz'=xyz'+x'yz'$. The minterms of $xz'$ are covered by the other two, so drop it.`],
    answer: r`Prime implicants $xy',xz',yz'$. Minimal sum $E=xy'+yz'$.`, formula: [r`Consensus, then delete products that contain another`, r`Drop a prime implicant whose minterms are covered`] }),
  E({ level: "Medium", src: "Tut Q9", q: r`Define implicant and prime implicant. For $F(x,y,z)=\sum m(1,3,5,7)$ list the prime implicants and the essential ones.`,
    steps: [r`An **implicant** is a product $P$ with $P\le F$; a **prime implicant** is an implicant that is not contained in a larger implicant (not shortenable). An **essential** prime implicant covers a minterm that no other prime implicant covers.`, r`$F=x'y'z+x'yz+xy'z+xyz=z$ (all cells with $z=1$). Implicants include the minterms, the pairs $x'z,y'z,yz,xz$ and the product $z$.`, km(["x", "y", "z"], [1, 3, 5, 7], ["z"])],
    answer: r`Only prime implicant: $z$ (it covers all four 1s, so it is essential). $F=z$.`, formula: [r`Prime implicant = largest group on the K-map`] }),
  tryit([
    { q: r`Find the consensus of $xy$ and $x'z$.`, a: r`$yz$.` },
    { q: r`Find all prime implicants of $xy+x'z+yz$.`, a: r`No product contains another and the consensus of $xy,x'z$ is $yz$, already present. So $xy,\ x'z,\ yz$ are all prime implicants (a minimal sum drops $yz$: $xy+x'z$).` },
  ]),
  mistakes([
    r`Forming a consensus when two variables clash.`,
    r`Stopping the consensus method too early: repeat until no new consensus term appears.`,
  ]),

  // ============ 5 ============
  chapter("Logic Gates and Circuits", { glance: {
    formula: r`AND, OR and NOT gates realise $\cdot,+,{}'$. A circuit reads left to right: write each gate's output as an expression in its inputs.`,
    use: r`You must read an expression off a circuit, draw a circuit for an expression, or design one from a truth table.`,
    trap: r`A small circle on a gate output means complement: NAND is AND then NOT.` } }),
  p(r`A **logic circuit** is built from AND, OR and NOT gates (a dot marks a place where a line splits). The gates behave exactly like $\land,\lor,\neg$ with $1/0$ for $T/F$, so logic circuits form a Boolean algebra. Two more gates: **NAND** $=(AB)'$ (output 0 only if all inputs are 1), **NOR** $=(A+B)'$ (output 1 only if all inputs are 0). **XOR**: $A\oplus B=A'B+AB'$ is 1 when the inputs differ.`),
  fig(bt(["A", "B"], [[r`AB`, v => v.A & v.B], [r`A+B`, v => v.A | v.B], [r`(AB)'`, v => !(v.A & v.B)], [r`(A+B)'`, v => !(v.A | v.B)], [r`A\oplus B`, v => v.A ^ v.B]]).replaceAll("\u0001", ""), r`Truth tables of the gates (inputs $A,B$)`),
  E({ level: "Easy", src: "Slides · AND-OR circuit", q: r`A circuit has inputs $A,B,C$ and AND gates with inputs $(A,B,C)$, $(A,B',C)$, $(A',B)$ feeding an OR gate. Write $Y$ and draw it.`,
    steps: [r`Outputs of the AND gates: $ABC$, $AB'C$, $A'B$. The OR gate adds them.`, ckt({ inputs: ["A", "B", "C"], label: "Y", out: "g4", gates: [{ id: "n1", type: "NOT", in: ["B"] }, { id: "n2", type: "NOT", in: ["A"] }, { id: "g1", type: "AND", in: ["A", "B", "C"] }, { id: "g2", type: "AND", in: ["A", "n1", "C"] }, { id: "g3", type: "AND", in: ["n2", "B"] }, { id: "g4", type: "OR", in: ["g1", "g2", "g3"] }] }, v => (v.A && v.B && v.C) || (v.A && !v.B && v.C) || (!v.A && v.B))],
    answer: r`$Y=ABC+AB'C+A'B$`, formula: [r`AND $\to$ product, OR $\to$ sum, NOT $\to$ complement`] }),
  E({ level: "Medium", src: "Slides · NAND/NOR", q: r`Draw a circuit for $Y=(AB)'+(A'+C)'$.`,
    steps: [r`$(AB)'$ is a NAND gate on $A,B$. $A'$ comes from a NOT gate, and $(A'+C)'$ is a NOR gate on $A'$ and $C$. An OR gate adds them.`, ckt({ inputs: ["A", "B", "C"], label: "Y", out: "g3", gates: [{ id: "g1", type: "NAND", in: ["A", "B"] }, { id: "n1", type: "NOT", in: ["A"] }, { id: "g2", type: "NOR", in: ["n1", "C"] }, { id: "g3", type: "OR", in: ["g1", "g2"] }] }, v => !(v.A && v.B) || !(!v.A || v.C)), r`Simplify: $(A'+C)'=AC'$, so $Y=A'+B'+AC'=A'+B'+C'$ (using $A'+AC'=A'+C'$).`],
    answer: r`$Y=(AB)'+(A'+C)'=A'+B'+C'$ (it is $(ABC)'$)`, formula: [r`NAND $=(AB)'$, NOR $=(A+B)'$`, r`$a+a'b=a+b$`] }),
  E({ level: "Easy", src: "Tut Q12", q: r`Draw the circuit for $F(x,y,z)=(x+y')z+x'y$ and label every intermediate output.`,
    steps: [r`Intermediate outputs: $y'$ (NOT), $x+y'$ (OR), $(x+y')z$ (AND), $x'$ (NOT), $x'y$ (AND), and the final OR.`, ckt({ inputs: ["x", "y", "z"], label: "F", out: "g5", gates: [{ id: "n1", type: "NOT", in: ["y"] }, { id: "g1", type: "OR", in: ["x", "n1"] }, { id: "g2", type: "AND", in: ["g1", "z"] }, { id: "n2", type: "NOT", in: ["x"] }, { id: "g4", type: "AND", in: ["n2", "y"] }, { id: "g5", type: "OR", in: ["g2", "g4"] }] }, v => ((v.x || !v.y) && v.z) || (!v.x && v.y)), r`Gate outputs in order: $n_1=y'$, $g_1=x+y'$, $g_2=(x+y')z$, $n_2=x'$, $g_4=x'y$, $F=g_2+g_4$.`],
    answer: r`Six gates: 2 NOT, 2 AND, 2 OR, output $F=(x+y')z+x'y$.`, formula: [r`Build the circuit inside-out from the expression`] }),
  E({ level: "Medium", src: "Tut Q13", q: r`An alarm turns on if the door sensor $D$ is active, or if both the window sensor $W$ and the motion sensor $M$ are active. Give (a) the expression, (b) the truth table, (c) the circuit.`,
    steps: [r`(a) $\text{Alarm}=D+WM$.`, r`(b)`, bt(["D", "W", "M"], [[r`WM`, v => v.W & v.M], [r`D+WM`, v => v.D | (v.W & v.M), { sep: true }]]), r`(c) One AND gate for $WM$, then an OR gate with $D$.`, ckt({ inputs: ["D", "W", "M"], label: "Alarm", out: "g2", gates: [{ id: "g1", type: "AND", in: ["W", "M"] }, { id: "g2", type: "OR", in: ["D", "g1"] }] }, v => v.D || (v.W && v.M))],
    answer: r`$\text{Alarm}=D+WM$; the alarm is off only when $D=0$ and not both $W,M$ are 1.`, formula: [r`"or" $\to+$, "both" $\to\cdot$`] }),
  E({ level: "Easy", src: "Tut Q14", q: r`Inputs $A,B$, output $Y=1$ when the inputs differ and $0$ when equal. Give the truth table, SOP form and the gate.`,
    steps: [r`(a)`, bt(["A", "B"], [[r`Y`, v => v.A ^ v.B]]), r`(b) $Y=1$ for $01$ and $10$: $Y=A'B+AB'$.`, r`(c) This is the **XOR** gate, $Y=A\oplus B$.`, ckt({ inputs: ["A", "B"], label: "Y", out: "g3", gates: [{ id: "n1", type: "NOT", in: ["A"] }, { id: "n2", type: "NOT", in: ["B"] }, { id: "g1", type: "AND", in: ["n1", "B"] }, { id: "g2", type: "AND", in: ["A", "n2"] }, { id: "g3", type: "OR", in: ["g1", "g2"] }] }, v => v.A !== v.B)],
    answer: r`$Y=A'B+AB'=A\oplus B$ (XOR gate).`, formula: [r`XOR: 1 iff inputs differ`] }),
  E({ level: "Medium", src: "Practice Q15 (Numericals)", q: r`Design a minimal AND-OR circuit for $Y=A'B+AC$.`,
    steps: [r`Check the K-map: the groups are $A'B$ (cells $2,3$) and $AC$ (cells $5,7$). They are already the largest groups, so the SOP is minimal.`, km(["A", "B", "C"], [2, 3, 5, 7], ["A′B", "AC"]), r`Circuit: one NOT, two AND gates and one OR gate.`, ckt({ inputs: ["A", "B", "C"], label: "Y", out: "g3", gates: [{ id: "n1", type: "NOT", in: ["A"] }, { id: "g1", type: "AND", in: ["n1", "B"] }, { id: "g2", type: "AND", in: ["A", "C"] }, { id: "g3", type: "OR", in: ["g1", "g2"] }] }, v => (!v.A && v.B) || (v.A && v.C))],
    answer: r`$Y=A'B+AC$: NOT, AND, AND, OR (4 gates). The consensus term $BC$ is redundant.`, formula: [r`Minimal SOP $\to$ two-level AND-OR circuit`] }),
  tryit([
    { q: r`Write the output of a NOR gate with inputs $A,B$ in terms of AND/NOT.`, a: r`$(A+B)'=A'B'$.` },
  ]),
  mistakes([
    r`Forgetting the NOT gates for complemented inputs.`,
    r`Reading a bubble on a gate output as part of the input. It complements the output.`,
  ]),

  // ============ 6 ============
  chapter("Karnaugh Maps", { glance: {
    formula: r`A K-map lays out minterms so that neighbouring cells differ in one literal. A group of $2^k$ adjacent 1s gives a product with $n-k$ literals.`,
    use: r`You must minimise a function of 2, 3 or 4 variables, find prime implicants, or use don't-care conditions.`,
    trap: r`Rows and columns are in Gray-code order ($00,01,11,10$), and the left and right edges (and top and bottom) are adjacent.` } }),
  p(r`Two fundamental products are **adjacent** if they have the same variables and differ in exactly one literal; their sum drops that variable, e.g. $xyz'+xy'z'=xz'$. A **Karnaugh map** has one cell per minterm. The small number in each cell is its minterm number.`),
  rule("Grouping rules", [
    r`1. Mark each 1 (and $\times$ for don't-care). 2. Group 1s in rectangles of size $1,2,4,8,16$, as large as possible; groups may overlap and wrap around the edges.`,
    r`3. Cover every 1 with the fewest groups; a group containing a 1 that no other group covers is **essential**. 4. Each group gives the product of the literals that do not change inside it; the minimal sum is the sum of these products.`,
    r`Don't-care cells ($\times$) may be used inside a group when they enlarge it, but need not be covered.`,
  ]),
  E({ level: "Easy", src: "Slides · Adjacent products", q: r`Find the sum of adjacent products $P_1+P_2$: (a) $xyz'+xy'z'$, (b) $x'yzt+x'yz't$. Are (c) $x'yzt$ and $xyz't$ adjacent? (d) $xyz'$ and $xyzt$?`,
    steps: [r`(a) $xz'(y+y')=xz'$. (b) $x'yt(z+z')=x'yt$.`, r`(c) They differ in two literals ($x$ and $z$): **not adjacent**, so their sum does not simplify to one product.`, r`(d) Different variable sets: not adjacent.`],
    answer: r`(a) $xz'$; (b) $x'yt$; (c), (d) not adjacent.`, formula: [r`$P(v+v')=P$`] }),
  E({ level: "Easy", src: "Slides · Two variables", q: r`Find the prime implicants and a minimal sum for (a) $E_1=xy+xy'$, (b) $E_2=xy+x'y+x'y'$, (c) $E_3=xy+x'y'$.`,
    steps: [r`(a) Cells $xy,xy'$ form one pair, constant literal $x$.`, km(["x", "y"], [2, 3], ["x"]), r`(b) Cells $xy,x'y,x'y'$: vertical pair $y$ and horizontal pair $x'$.`, km(["x", "y"], [3, 1, 0], ["y", "x′"]), r`(c) Cells $xy$ and $x'y'$ are diagonal, so not adjacent: two isolated squares.`, km(["x", "y"], [3, 0], ["xy", "x′y′"])],
    answer: r`(a) $E_1=x$. (b) $E_2=x'+y$ (prime implicants $x',y$). (c) $E_3=xy+x'y'$ (prime implicants $xy,x'y'$).`, formula: [r`Group of 2 drops one variable`] }),
  E({ level: "Medium", src: "Slides · Three variables", q: r`Find prime implicants and a minimal sum: (a) $E_1=xyz+xyz'+x'yz'+x'y'z$; (b) $E_2=xyz+xyz'+xy'z+x'yz+x'y'z$; (c) $E_3=xyz+xyz'+x'yz'+x'y'z'+x'y'z$.`,
    steps: [r`(a) Prime implicants $xy,\ yz',\ x'y'z$; all three are needed.`, km(["x", "y", "z"], [7, 6, 2, 1], ["xy", "yz′", "x′y′z"]), r`$E_1=xy+yz'+x'y'z$.`, r`(b) Pair $xy$ (cells 6,7) and the 2×2 block $z$ (cells 1,3,5,7, wrapping the edge).`, km(["x", "y", "z"], [7, 6, 5, 3, 1], ["xy", "z"]), r`$E_2=xy+z$.`, r`(c) Four prime implicants $xy,yz',x'z',x'y'$; only one of $yz'$, $x'z'$ is needed.`, km(["x", "y", "z"], [7, 6, 2, 0, 1], ["xy", "yz′", "x′y′"]), r`$E_3=xy+yz'+x'y'=xy+x'z'+x'y'$ (two minimal sums).`],
    answer: r`(a) $xy+yz'+x'y'z$; (b) $xy+z$; (c) $xy+yz'+x'y'$ or $xy+x'z'+x'y'$.`, formula: [r`Groups of 4 wrap around the left and right edges`] }),
  E({ level: "Hard", src: "Slides · Four variables", q: r`Use a K-map to find a minimal sum for $E=xy'+xyz+x'y'z'+x'yzt'$ (variables $x,y,z,t$).`,
    steps: [r`Mark every cell of each product: $xy'$ (4 cells), $xyz$ (2), $x'y'z'$ (2), $x'yzt'$ (1). So $E=\sum m(0,1,6,8,9,10,11,14,15)$.`, km(["x", "y", "z", "t"], [0, 1, 6, 8, 9, 10, 11, 14, 15], ["xz", "y′z′", "yzt′"]), r`$2\times2$ block $xz$ (cells $10,11,14,15$); $2\times2$ block $y'z'$ (cells $0,1,8,9$, wrapping top to bottom); pair $yzt'$ (cells $6,14$).`],
    answer: r`$E=xz+y'z'+yzt'$`, formula: [r`Group of 4 drops two variables`] }),
  E({ level: "Easy", src: "Tut Q15", q: r`Explain the purpose of a K-map. Draw the 2-variable and 3-variable maps.`,
    steps: [r`A K-map is a picture of a truth table arranged so adjacent cells differ in one variable. It lets us simplify a Boolean function visually, by grouping neighbouring 1s instead of applying algebra.`, r`Two variables $(x,y)$ and three variables $(x,y,z)$, with minterm numbers in the cells:`, kmap(2, ["x", "y"], [], []), kmap(3, ["x", "y", "z"], [], [])],
    answer: r`A K-map minimises a function by grouping adjacent 1s. The $2\times2$ and $2\times4$ maps are shown (column labels in Gray code $00,01,11,10$).`, formula: [r`Gray code order keeps neighbours 1 bit apart`] }),
  E({ level: "Medium", src: "Tut Q16", q: r`Use a 3-variable K-map to simplify $F(A,B,C)=\sum m(1,3,5,7)$.`,
    steps: [r`Cells $1,3,5,7$ all have $C=1$. They form one $2\times2$ block (wrapping around the edge).`, km(["A", "B", "C"], [1, 3, 5, 7], ["C"])],
    answer: r`$F=C$`, formula: [r`Group of 4 in 3 variables leaves one literal`] }),
  E({ level: "Hard", src: "Tut Q17", q: r`Minimise $F(A,B,C,D)=\sum m(0,2,5,7,8,10,13,15)$ with a 4-variable K-map.`,
    steps: [r`Gray-code order for both $AB$ and $CD$: $00,01,11,10$.`, km(["A", "B", "C", "D"], [0, 2, 5, 7, 8, 10, 13, 15], ["B′D′", "BD"]), r`Four corners $0,2,8,10$ form one group (the edges wrap both ways): $B'D'$. The middle block $5,7,13,15$: $BD$.`],
    answer: r`$F=B'D'+BD$ (this is $B\odot D$, XNOR).`, formula: [r`The four corners are one group`] }),
  E({ level: "Hard", src: "Tut Q18", q: r`Find a minimal SOP for $F(A,B,C,D)=\sum m(0,1,2,3,8,9,10,11,14,15)$ and identify essential prime implicants.`,
    steps: [km(["A", "B", "C", "D"], [0, 1, 2, 3, 8, 9, 10, 11, 14, 15], ["B′", "AC"]), r`Rows $AB=00$ and $AB=10$ are full, so cells $0,1,2,3,8,9,10,11$ form a $2\times4$ block: $B'$. Cells $10,11,14,15$ form a $2\times2$ block: $AC$.`, r`$B'$ is essential (only it covers $0$). $AC$ is essential (only it covers $14$ and $15$).`],
    answer: r`$F=B'+AC$; both prime implicants are essential.`, formula: [r`Group of 8 leaves one literal`, r`Essential: covers a 1 no other group covers`] }),
  E({ level: "Hard", src: "Tut Q19", q: r`Simplify $F(A,B,C,D)=\sum m(1,3,7,11,15)+d(0,2,5)$ using the don't-cares.`,
    steps: [r`Mark 1s at $1,3,7,11,15$ and $\times$ at $0,2,5$.`, km(["A", "B", "C", "D"], [1, 3, 7, 11, 15], ["A′D", "CD"], [0, 2, 5]), r`Block $CD$: cells $3,7,11,15$. Block $A'D$: cells $1,3,5,7$, using the don't-care $5$. Together they cover every 1.`, r`Without don't-cares the cell $1$ would pair only with $3$, giving a larger expression. Using $\times$ as 1 enlarges the group. (An equally good choice is $A'B'$ with $CD$.)`],
    answer: r`$F=A'D+CD$ $(=D(A'+C))$`, formula: [r`Treat $\times$ as 1 only when it enlarges a group`] }),
  E({ level: "Medium", src: "Tut Q20", q: r`A 4-variable function is 1 for $m(0,1,4,5,8,9,12,13)$. Find its minimal form and verify.`,
    steps: [km(["A", "B", "C", "D"], [0, 1, 4, 5, 8, 9, 12, 13], ["C′"]), r`The eight 1s fill the two columns where $C=0$ (columns $CD=00$ and $01$): one group of 8, constant literal $C'$.`, r`Check: the minterms with $C=0$ are $0000,0001,0100,0101,1000,1001,1100,1101=0,1,4,5,8,9,12,13$. ✓`],
    answer: r`$F=C'$`, formula: [r`Group of 8 in 4 variables leaves one literal`] }),
  E({ level: "Easy", src: "Practice Q11 (Numericals)", q: r`Find the minimal SOP of $E=xy+xy'$ using a K-map.`,
    steps: [km(["x", "y"], [2, 3], ["x"]), r`The pair $xy,xy'$ gives $x$.`],
    answer: r`$E=x$`, formula: [r`$xy+xy'=x(y+y')=x$`] }),
  tryit([
    { q: r`Minimise $\sum m(0,1,2,5,6,7)$ over $x,y,z$.`, a: r`Two minimal sums: $x'y'+yz'+xz$ and $x'z'+y'z+xy$.` },
    { q: r`Minimise $\sum m(1,3,5,7,9,11,13,15)$ over $A,B,C,D$.`, a: r`$D$ (all cells with $D=1$).` },
  ]),
  mistakes([
    r`Using the binary order $00,01,10,11$ for the labels. It must be Gray code $00,01,11,10$.`,
    r`Forgetting that the edges wrap, so corner cells can be grouped.`,
    r`Making a group of 3, 5 or 6 cells. Groups have $1,2,4,8,16$ cells.`,
  ]),

  revision("One-page revision sheet · Unit 5", [
    [r`Axioms`, r`Commutative, both distributive laws, identity ($a+0=a$, $a1=a$), complement ($a+a'=1$, $aa'=0$).`],
    [r`Laws`, r`Idempotent, bound, absorption $a+ab=a$, involution, De Morgan, consensus $ab+a'c+bc=ab+a'c$.`],
    [r`Duality`, r`Swap $+\leftrightarrow\cdot$ and $0\leftrightarrow1$; duals of theorems are theorems.`],
    [r`Examples`, r`$\{0,1\}$, $B^n$, $\mathcal P(S)$, $D_n$ with lcm, gcd, $n/a$ for square-free $n$.`],
    [r`SOP`, r`Fundamental product, minterm, complete SOP (unique). $F=\sum m(\dots)$; $2^{2^n}$ functions of $n$ variables.`],
    [r`Prime implicants`, r`Consensus method: delete products that contain another, add consensus, repeat.`],
    [r`Gates`, r`AND, OR, NOT, NAND $(ab)'$, NOR $(a+b)'$, XOR $a'b+ab'$. Read circuits left to right.`],
    [r`K-map`, r`Gray-code labels, wrap-around, groups of $1,2,4,8$, essential groups, don't-cares as 1 only when useful.`],
  ]),
];
