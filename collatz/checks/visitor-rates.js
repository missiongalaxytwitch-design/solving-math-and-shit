"use strict";
// node collatz/checks/visitor-rates.js
// Exact numerators for one period of every unit class. The means
// include zero mass on nonunits. Decimals in the table are truncated.
const ok=(v,msg)=>{if(!v)throw Error(msg);};
const pow=(x,n)=>BigInt(x)**BigInt(n), four=n=>pow(4,n);
const show=(a,b)=>{const z=String(a*100000000n/b).padStart(9,"0");
  return z.slice(0,-8)+"."+z.slice(-8);};
let N=[1n],D=1n,small=[0],peak=[[1n,1n]];
let cells=0,direct=0, series=0n, seriesDen=1n;
console.log("n min upper-median max*(4/9)^n longest-cheapest-cost");
for(let n=1;n<=8;n++) {
  const mod=3**n,K=mod*2/3,rep=four(K)-1n;
  const prev=N,old=small,oldPeak=peak,base=mod/3;
  N=Array(mod).fill(0n);small=Array(mod).fill(Infinity);
  peak=Array(mod).fill(null);
  D*=rep;
  const units=[];
  for(let i=0,z=1;i<K;i++,z=(2*z)%mod) units.push(z);
  ok(new Set(units).size===K,"period");
  function period(u) {
    let z=u,s=0n,c=Infinity;
    for(let e=1;e<=K;e++){
      z=z*2%mod;s*=4n;
      if(z%3===1) {
        const a=(z-1)/3;
        s+=9n*prev[a]; c=Math.min(c,e+old[a]);
      }
    }
    return [s,c];
  }
  N[1]=period(1)[0];
  for(let i=0;i<K;i++) {
    const z=units[i],next=units[(i+1)%K];
    const t=4n*N[z]-(z%3===2?9n*rep*prev[((2*z-1)/3)%base]:0n);
    if(next===1)ok(t===N[1],"closure");else N[next]=t;
  }
  for(let i=2*K-1;i>=0;i--) {
    const z=units[i%K],next=units[(i+1)%K];
    small[z]=1+Math.min(small[next],z%3===2?old[((2*z-1)/3)%base]:Infinity);
  }
  const A=pow(9,n),B=four(n);
  let sum=0n,sum2=0n,min=null,longest=0;
  for(let i=0;i<K;i++) {
    const z=units[i],a=N[z],l=small[z];++cells;
    if(n<=5 || i%131===0 || z===mod-1) {
      const [v,c]=period(z);++direct;
      ok(v===a && c===l,"independent sum and cost");
    }
    if(z!==mod-1)ok(2n*a*B<=D*A,"other classes");
    else ok(a*B>=D*A && a*B*15n<=17n*D*A,"maximum");
    const [p,q]=oldPeak[z%base];
    const [r,s]=A*q>four(l)*p?[A,four(l)]:[p,q];
    peak[z]=[r,s];
    ok(3n*a*s<=BigInt(4+2*n)*r*D,"peak packing");
    ok(four(l)*a>=A*D,"single word");
    ok(a*(z%3===2?1n:4n)<=N[mod-1],"row bound");
    min=min===null||min>a?a:min;sum+=a;sum2+=a*a;
    longest=Math.max(longest,l);
  }
  ok(sum===BigInt(mod)*D,"mean");
  ok(sum2*pow(5,n)>=BigInt(mod)*D*D*A,"second moment");
  const ordered=units.map(u=>N[u]).sort((x,y)=>x<y?-1:x>y?1:0);
  const mx=N[mod-1]*B,md=D*A;
  ok(mx*seriesDen>=series*md,"monotone maximum");
  series=mx;seriesDen=md;
  console.log(n,show(min,D),show(ordered[K/2],D),show(mx,md),longest);
}
console.log("unit classes",cells,"direct checks",direct);
// At the negative root skip the initial e=1 loop. Subsequent e=1
// moves decrease the magnitude, so the depth-limited-by-excess DFS ends.
const B=23,cnt=Array(B+1).fill(0);
function neg(w,d) {
  if(w%3===0)return;
  for(let e=w===1?3:w%3;e-1+d<=B;e+=2) {
    const next=(2**e*w+1)/3,j=d+e-1;
    ok(Number.isSafeInteger(next)&&next>1&&3*(next-1)<=2*(2**j-1),"negative tree");
    ++cnt[j];neg(next,j);
  }
}
neg(1,0);
let a=four(B);
for(let d=1;d<=B;d++) {
  ok(cnt[d]<=Math.floor((2**d-1)/3),"coefficient");
  a+=BigInt(cnt[d])*four(B-d);
}
const b=four(B),top=3n*a+pow(2,B);
ok(a*10000000000n>10681111890n*b && top*10000000000n<10681112288n*3n*b,"limit bracket");
ok(top*15n*1000000000n<1001354277n*16n*3n*b,"ratio bracket");
console.log("negative endpoints",cnt.reduce((x,y)=>x+y,0),"partial sum",a.toString()+"/"+b.toString());
