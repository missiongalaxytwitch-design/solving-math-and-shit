// node collatz/checks/tripling-series.js
// Every reported count and every comparison below uses exact integers.
"use strict";
const assert=require("node:assert/strict");
const limit=3*2**21;
const seen=new Uint8Array(limit+1);
seen[1]=1; seen[5]=2; // 1 means no visit to 5, 2 means a visit.
const step=x=>x%2?(3*x+1)/2:x/2;
for(let x=2;x<=limit;x++){
  if(seen[x]) continue;
  let y=x,t=0;
  while(y>limit || !seen[y]){
    assert(++t<5000 && Number.isSafeInteger(3*y+1));
    y=step(y);
  }
  const answer=seen[y];
  y=x;
  while(y>limit || !seen[y]){
    if(y<=limit) seen[y]=answer;
    y=step(y);
  }
}
function f(x){
  if(!(seen[x]>0)) throw Error("unresolved site "+x);
  return seen[x]-1;
}
for(let x=1;x<=limit;x++)
  if(step(x)<=limit) assert.equal(f(x)!==f(step(x)),x===5);

console.log("i, unit-pair changes, eligible v, v alone visits 5, triple alone visits 5");
for(let i=4;i<=20;i++){
  const N=2**i;
  let d=0,a=0,b=0,m=0;
  for(let x=N;x<2*N;x++){
    d+=Number(f(3*x+1)!==f(3*x+2));
    if(x%6!==5) continue;
    m++;
    assert.equal(f(x),f(3*x+1));
    if(f(x)>f(3*x)) ++a;
    if(f(x)<f(3*x)) ++b;
  }
  console.log(i,d,m,a,b);
}

// z is uniform on [1,2), y=2^(l-n) z. Each cell covers 4 units of y.
// U=f(floor(2^n y)), V_j=f(floor(3^j y)), B=majority(V_{n/2}).
// Count on the common grid of 2^n * 3^n subintervals per unit of y.
// All binomial expectations use another factor of 2^n in the denominator.
function checkBridge(l,n){
  const P=2**n,Q=3**n,R=P*Q,A=2**(l-n), grid=A*R;
  const choose=[1];
  for(let j=1;j<=n;j++) choose.push(choose[j-1]*(n+1-j)/j);
  assert.equal(choose.reduce((s,e)=>s+e,0),P);
  assert(Number.isSafeInteger(8*n*P*grid));
  let original=0,randomized=0,minority=0,errors=0,signed=0,points=0;
  for(let a=A;a<2*A;a+=4){
    // Node at time t with j odd outcomes represents x=2^(n-t) 3^j y.
    // Every mean is multiplied by the full count of grid points per cell.
    function mass(t,j){
      const slope=2**(n-t)*3**j;
      let count=0;
      for(let x=a*slope;x<(a+4)*slope;x++) count+=f(x);
      return count*(R/slope);
    }
    const B=Number(mass(n,n/2)>2*R);
    let row=[P], delta=0;
    for(let t=0;t<n;t++){
      let next=Array(t+2).fill(0);
      for(let j=0;j<=t;j++){
        const S=2**(n-t)*3**j;
        let odd=0,all=0;
        for(let x=a*S*3/2;x<(a+4)*S*3/2;x++){
          all+=f(x);
          if(x%3===2) odd+=f(x);
        }
        const err=2*mass(t,j)-mass(t+1,j)-mass(t+1,j+1);
        assert.equal(err,(3*odd-all)*(2*R/(3*S)));
        delta+=err*row[j]/2;
        errors+=Math.abs(err)*row[j]/2;
        next[j]+=row[j]/2;
        next[j+1]+=row[j]/2;
      }
      row=next;
    }
    assert.equal(delta,P*mass(0,0)-choose.reduce((s,c,j)=>s+c*mass(n,j),0));
    let direct=0;
    for(let p=a*R;p<(a+4)*R;p++){
      const u=f(Math.floor(p/Q)), v=f(Math.floor(p/(R/3**(n/2))));
      original+=P*(u^v);
      minority+=P*(v^B);
      direct+=P*(u^B);
      for(let j=0;j<=n;j++){
        const z=f(Math.floor(p/(R/3**j)));
        randomized+=choose[j]*(z^v);
        direct-=choose[j]*(z^B);
      }
      points++;
    }
    assert(direct===(1-2*B)*delta);
    signed+=direct;
  }
  assert.equal(points,grid);
  assert(Math.abs(signed)<=errors);
  assert(Math.abs(original-randomized-signed)<=2*minority);
  assert(Math.abs(original-randomized)<=2*minority+errors);
  console.log(l,n,points,original,randomized,minority,errors,P*grid);
}
console.log("l n grid original randomized minority total-error denominator");
for(const n of [2,4,6]) checkBridge(n+9,n);
