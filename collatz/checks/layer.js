"use strict";
// node collatz/checks/layer.js
// BigInt arithmetic throughout the weight calculations.
const P=7, n=Array.from({length:P+1},(_,q)=>3**q);
const tw=t=>1n<<BigInt(t), three=q=>BigInt(n[q]);
const gcd=(a,b)=>b?gcd(b,a%b):a;
function frac(a,b){const d=gcd(a,b);return (a/d)+"/"+(b/d);}
function floor6(a,b){
  return String(a/b)+"."+String(1000000n*(a%b)/b).padStart(6,"0");
}
function check(b,s){if(!b)throw Error(s);}
function ok(t,j,tilt){
  return tilt?tw(63*t)>three(j)**64n:tw(t)>three(j);
}
function last(p,tilt){
  let h=0;while(!ok(h+1,p,tilt))h++;return h;
}
const table=(q,f)=>Array.from({length:n[q]},(_,z)=>f(z));
const child=(z,q)=>((2*z-1)/3)%n[q-1];

// Unrestricted sums on each residue. A cycle of doubling sums the
// geometric tail of the first gap. Recover other entries by recurrence.
const D=[1n], U=[[1n]];
for(let q=1;q<=P;q++){
  const L=2*n[q-1], c=tw(L)-1n;
  D[q]=D[q-1]*c;
  const odd=z=>z%3===2?3n*U[q-1][child(z,q)]:0n;
  let a=0n,z=1;
  for(let i=0;i<L;i++){
    a=2n*a+odd(z);z=2*z%n[q];
    check(i===L-1 || z!==1,"early return");
  }
  const row=table(q,()=>0n);
  for(let i=0;i<L;i++){
    row[z]=a;a=2n*a-c*odd(z);z=2*z%n[q];
  }
  check(z===1 && a===row[1] && row.every(x=>x>=0n),"doubling cycle");
  check(row.reduce((x,y)=>x+y)===three(q)*D[q],"unrestricted mean");
  U.push(row);
}

// q gaps still to go, p-q odd inverses already used by time t.
// After H the barrier can never rule out a further step.
function layer(p,tilt){
  const H=last(p,tilt);
  let rows=U.slice(0,p+1).map((row,q)=>row.map(a=>a*(D[p]/D[q])));
  for(let t=H-1;t>=0;t--){
    const prev=rows;
    rows=prev.map((row,q)=>table(q,z=>{
      const even=row[2*z%n[q]];
      if(q===0)return 2n*even;
      return even+(z%3===2 && ok(t+1,p-q+1,tilt)?
        3n*prev[q-1][child(z,q)]:0n);
    }));
  }
  return {a:rows[p],d:tw(H)*D[p]};
}
const A=[],B=[];
for(let p=0;p<=P;p++){A[p]=layer(p,false);B[p]=layer(p,true);}

// Independent finite decomposition at the minimum of the tilted score.
// Smaller depths use the strict barrier table B. Include the empty cut.
function cuts(p,z){
  const H=last(p,true), den=tw(H)*D[p];
  let total=B[p].a[z]*(den/B[p].d), k=0n;
  function rec(t,j,y,l,m){
    if(j===p || t===H)return;
    rec(t+1,j,2*y,l,m);
    if(y%3!==2 || !ok(t+1,j+1,false))return;
    const h=t+1,q=j+1,v=(2*y-1)/3,r=p-q;
    if(tw(63*(h-l))<three(q-m)**64n){
      const w=three(q)*tw(H-h);
      k+=w;
      const e=D[p]*w*B[r].a[v%n[r]];
      check(e%B[r].d===0n,"cut denominator");
      total+=e/B[r].d;
      rec(h,q,v,h,q);
    }else rec(h,q,v,l,m);
  }
  rec(0,0,z,0,0);
  check(A[p].a[z]*den===total*A[p].d,"minimum decomposition");
  return k;
}

// Guard losses at the next odd inverse. Only gap one can fail.
// The parent then has 1<W<=3/2. Enumerate all such parents directly.
function loss(p,z){
  let h=0;while(2n*tw(h+1)<=3n*three(p))h++;
  let c=0n;
  function paths(t,j,y){
    if(j===p){c+=tw(h-t);return;}
    if(t===h)return;
    paths(t+1,j,2*y);
    if(y%3===2 && ok(t+1,j+1,false))paths(t+1,j+1,(2*y-1)/3);
  }
  paths(0,0,z);
  return {a:c*three(p),d:tw(h+1)};
}
for(let p=0;p<=P;p++){
  const {a,d}=A[p];let sum=0n,peak=0,pk=0n,where=0;
  for(let z=0;z<n[p];z++){
    const k=cuts(p,z);
    if(k>pk){pk=k;where=z;}
    sum+=a[z];if(a[z]>a[peak])peak=z;
    if(p===P)continue;
    const next=A[p+1], kids=[0,1,2].map(i=>next.a[z+n[p]*i]);
    const l=loss(p,z);
    check(kids.reduce((x,y)=>x+y)*d*l.d===
      3n*next.d*(a[z]*l.d-d*l.a),"conditional drift");
    if(p===2 && z===1){
      check(l.a===0n && 7n*a[z]===8n*d && kids[1]>kids[0],"strict Jensen example");
      console.log("children of 1 mod 9",kids.map(v=>frac(v,next.d)).join(", "));
    }
  }
  console.log("depth, classes, mean, peak (floored to 6 places), first peak, cut sum peak (no empty), first cut peak",
    p,n[p],frac(sum,d*three(p)),floor6(a[peak],d),peak,frac(pk,tw(last(p,true))),where);
}
