import { classify, equiv, valid, minterms } from "./dmfig.mjs";
const imp=(a,b)=>!a||b, iff=(a,b)=>a===b; const PQ=["p","q"],PQR=["p","q","r"]; let bad=0;
const ck=(name,got,exp)=>{ if(got!==exp){bad++;console.log("MISMATCH",name,got,exp);} };
ck("Q1",classify(PQ,v=>imp(v.p,v.q)&&v.p&&!v.q),"Contradiction");
ck("Q2",classify(PQ,v=>imp(imp(v.p,v.q)&&v.p,v.q)),"Tautology");
ck("Q3",classify(PQ,v=>imp(v.p||v.q,v.p&&v.q)),"Contingency");
ck("Q4",classify(PQ,v=>iff(iff(v.p,v.q),iff(!v.p,!v.q))),"Tautology");
ck("Q5",classify(PQ,v=>imp((v.p||v.q)&&!v.p,!v.q)),"Contingency");
ck("Q6",equiv(PQR,v=>imp(v.p,v.q||v.r),v=>imp(v.p,v.q)||imp(v.p,v.r)),true);
ck("Q7",equiv(PQR,v=>imp(v.p,v.q&&v.r),v=>imp(v.p,v.q)&&imp(v.p,v.r)),true);
ck("Q8",equiv(PQ,v=>!iff(v.p,v.q),v=>iff(v.p,!v.q)),true);
ck("Q9",equiv(PQR,v=>imp(imp(v.p,v.q),v.r),v=>imp(v.p,imp(v.q,v.r))),false);
ck("Q10",equiv(PQ,v=>!(v.p||(!v.p&&v.q)),v=>!v.p&&!v.q),true);
const V=(vars,pr,c)=>valid(vars,pr,c);
ck("Q11",V(PQ,[v=>imp(v.p,v.q),v=>!v.p],v=>!v.q),false);
ck("Q12",V(PQ,[v=>imp(v.p,v.q),v=>!v.q],v=>!v.p),true);
ck("Q13",V(PQ,[v=>imp(v.p,v.q),v=>v.q],v=>v.p),false);
ck("Q14",V(PQ,[v=>v.p||v.q,v=>!v.p],v=>v.q),true);
ck("Q15",V(PQR,[v=>imp(v.p,v.q),v=>imp(v.q,v.r)],v=>imp(v.p,v.r)),true);
ck("Q16",V(PQR,[v=>imp(v.p,!v.q),v=>v.q||v.r,v=>v.p],v=>v.r),true);
ck("Q17",V(PQR,[v=>imp(!v.p,v.q),v=>imp(v.q,v.r),v=>!v.r],v=>v.p),true);
ck("Q18",V(PQR,[v=>imp(v.p,v.q),v=>imp(v.r,!v.q)],v=>imp(v.p,!v.r)),true);
ck("Q19",V(PQR,[v=>v.p||v.q,v=>imp(v.p,v.r),v=>!v.q],v=>v.r),true);
ck("Q20",V(PQR,[v=>imp(v.p,v.q||v.r),v=>!v.q,v=>v.p],v=>!v.r),false);
ck("tryit arg",V(PQR,[v=>v.p||v.q,v=>imp(!v.p,v.r)],v=>v.q||v.r),false);
ck("slide7",V(PQ,[v=>imp(v.p,!v.q),v=>!v.p],v=>v.q),false);
// proofs Q26-30: implication tautology
ck("Q26",classify(PQ,v=>imp(imp(v.p,v.q)&&v.p,v.q)),"Tautology");
ck("Q27",classify(PQ,v=>imp(imp(v.p,v.q)&&!v.q,!v.p)),"Tautology");
ck("Q28",classify(PQ,v=>imp((v.p||v.q)&&!v.p,v.q)),"Tautology");
ck("Q29",classify(PQR,v=>imp(imp(v.p,v.r)&&imp(v.q,v.r),imp(v.p||v.q,v.r))),"Tautology");
ck("Q30",classify(PQR,v=>imp(v.p&&imp(v.p,v.q)&&imp(v.q,v.r),v.r)),"Tautology");
// DNF/CNF answers
const E4=[
 ["Q31",["p","q"],v=>iff(v.p,v.q),v=>(v.p&&v.q)||(!v.p&&!v.q)],
 ["Q32",PQR,v=>imp(v.p,imp(v.q,v.r)),v=>!v.p||!v.q||v.r],
 ["Q33",PQR,v=>!(v.p&&(v.q||!v.r)),v=>!v.p||(!v.q&&v.r)],
 ["Q34",PQR,v=>(v.p||v.q)&&(!v.p||v.r),v=>(v.p&&v.r)||(!v.p&&v.q)||(v.q&&v.r)],
 ["Q35",PQR,v=>!imp(v.p,v.q)||(v.p&&v.r),v=>(v.p&&!v.q)||(v.p&&v.r)],
 ["Q36",PQ,v=>iff(v.p,v.q),v=>(!v.p||v.q)&&(!v.q||v.p)],
 ["Q37",PQR,v=>imp(v.p&&v.q,v.r),v=>!v.p||!v.q||v.r],
 ["Q38",PQ,v=>!iff(v.p,v.q),v=>(v.p||v.q)&&(!v.p||!v.q)],
 ["Q39",PQR,v=>imp(v.p,v.q)&&imp(v.q,v.r),v=>(!v.p||v.q)&&(!v.q||v.r)],
 ["Q40",["p","q","r","s"],v=>(v.p&&!v.q)||(v.r&&v.s),v=>(v.p||v.r)&&(v.p||v.s)&&(!v.q||v.r)&&(!v.q||v.s)],
 ["slideCNF1",PQR,v=>imp(v.p,v.q&&v.r),v=>(!v.p||v.q)&&(!v.p||v.r)],
 ["slideCNF2",["p","q","r","s","t","v"],v=>!imp(v.p,v.q)||imp(v.r||v.s,v.q||v.t)||imp(!v.p,!v.v),v=>(!v.r||v.p||v.q||v.t||!v.v)&&(!v.s||v.p||v.q||v.t||!v.v)],
 ["try DNF",PQR,v=>imp(v.p||v.q,v.r),v=>(!v.p&&!v.q)||v.r],
 ["try CNF",PQR,v=>v.p||(v.q&&!v.r),v=>(v.p||v.q)&&(v.p||!v.r)],
 ["Q10 contr",PQ,v=>imp(v.p&&v.q,v.p||v.q),v=>true],
 ["resolution",PQ,v=>(v.p||v.q)&&(!v.p||v.q),v=>v.q],
];
E4.forEach(([n,vars,f,g])=>ck(n,equiv(vars,f,g),true));
// Boolean algebra (values in {0,1})
const B=(n,f)=>{for(let i=0;i<1<<n;i++){const a=[...Array(n)].map((_,k)=>(i>>k)&1); if(!f(...a)){bad++;console.log("BOOL FAIL",f.toString().slice(0,60),a);return;}}};
const nt=a=>1-a;
B(2,(x,y)=> (nt(Math.max(Math.min(x,nt(y)),Math.min(nt(x),nt(y)))), true));
// E2 = ((x y' z + y)' + x z)' == x'y + y z'
B(3,(x,y,z)=>{const A=Math.max(Math.min(x,nt(y),z),y); const E=nt(Math.max(nt(A),Math.min(x,z))); return E===Math.max(Math.min(nt(x),y),Math.min(y,nt(z)));});
// E1 = x + y'z' + xyz' + x'y'  vs x+y'z'+x'y'
B(3,(x,y,z)=>Math.max(x,Math.min(nt(y),nt(z)),Math.min(x,y,nt(z)),Math.min(nt(x),nt(y)))===Math.max(x,Math.min(nt(y),nt(z)),Math.min(nt(x),nt(y))));
// consensus laws
B(3,(x,y,z)=>Math.max(Math.min(x,y),Math.min(nt(x),z),Math.min(y,z))===Math.max(Math.min(x,y),Math.min(nt(x),z)));
// x + x'y = x + y ; (a+b)'+a'b = a'
B(2,(a,b)=>Math.max(a,Math.min(nt(a),b))===Math.max(a,b)); B(2,(a,b)=>Math.max(nt(Math.max(a,b)),Math.min(nt(a),b))===nt(a));
// (x+y)(x'+z) = xz + x'y
B(3,(x,y,z)=>Math.min(Math.max(x,y),Math.max(nt(x),z))===Math.max(Math.min(x,z),Math.min(nt(x),y)));
// Q6: m(1,3,4,6) = x'z + xz'
B(3,(x,y,z)=>{const m=x*4+y*2+z; return ([1,3,4,6].includes(m)?1:0)===Math.max(Math.min(nt(x),z),Math.min(x,nt(z)));});
// Q8 majority ; Q14 ; E= xy'+xyz'+x'yz' = xy'+yz'
B(3,(a,b,c)=>{const m=a*4+b*2+c; return ([3,5,6,7].includes(m)?1:0)===Math.max(Math.min(a,b),Math.min(b,c),Math.min(a,c));});
B(3,(x,y,z)=>{const m=x*4+y*2+z; return ([2,4,5,7].includes(m)?1:0)===Math.max(Math.min(nt(x),y,nt(z)),Math.min(x,nt(y)),Math.min(x,z));});
B(3,(x,y,z)=>Math.max(Math.min(x,nt(y)),Math.min(x,y,nt(z)),Math.min(nt(x),y,nt(z)))===Math.max(Math.min(x,nt(y)),Math.min(y,nt(z))));
// Q19 : A'D + CD covers 1,3,7,11,15 and no 0-cells (0,2,5 dc)
const F19=[1,3,7,11,15],DC=[0,2,5]; for(let m=0;m<16;m++){const A=(m>>3)&1,C=(m>>1)&1,D=m&1; const g=Math.max(Math.min(nt(A),D),Math.min(C,D)); if(F19.includes(m)&&!g){bad++;console.log("Q19 miss",m);} if(g&&!F19.includes(m)&&!DC.includes(m)){bad++;console.log("Q19 extra",m);} }
// NAND circuit: (AB)'+(A'+C)' == A'+B'+C'
B(3,(a,b,c)=>Math.max(nt(Math.min(a,b)),nt(Math.max(nt(a),c)))===Math.max(nt(a),nt(b),nt(c)));
// D6, D70 square-free & D12 complement failure
const g=(a,b)=>b?g(b,a%b):a, l=(a,b)=>a*b/g(a,b);
const isBool=n=>{const D=[...Array(n)].map((_,i)=>i+1).filter(d=>n%d===0); return D.every(a=>g(a,n/a)===1&&l(a,n/a)===n);};
ck("D6",isBool(6),true); ck("D70",isBool(70),true); ck("D12",isBool(12),false);
// sets SOP
B(3,(a,b,c)=>Math.min(a,Math.max(nt(b),c))===Math.max(Math.min(a,b,c),Math.min(a,nt(b),c),Math.min(a,nt(b),nt(c))));
B(3,(a,b,c)=>Math.min(Math.max(a,nt(b)),Math.max(b,c))===Math.max(Math.min(a,b,c),Math.min(a,b,nt(c)),Math.min(a,nt(b),c),Math.min(nt(a),nt(b),c)));
console.log(bad? "FAILED "+bad : "ALL CHECKS PASSED");
