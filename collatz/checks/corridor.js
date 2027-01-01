"use strict";
// node collatz/checks/corridor.js
function check(ok,msg){if(!ok)throw Error(msg);}

// B=P/Q.  Phase bins are ((h-1)/G,h/G]. Only B=8 and B=32/3 here.
function certificate(P,Q,G,n,d){
  const queue=[],seen=new Map(),edges=[];
  let date=0,layer=0,odd=0,diameter=0;
  function add(h,nodes,prev,v,from){
    if(!nodes.length)return;
    check(h>G/2 && h<=G,"bin range");
    nodes.sort(([x],[y])=>x-y);
    const a=nodes[0][0];
    const rows=nodes.map(([x,m])=>[x-a,m]);
    const hist=[];
    for(let r=0;r<=3;r++){
      const here=rows.filter(([,m])=>m>=r).length;
      const prior=r>=v?prev[r-v]:0;
      hist[r]=here+prior;
      date=Math.max(date,hist[r]);
      odd=Math.max(odd,rows.filter(([,m])=>m===r).length);
    }
    layer=Math.max(layer,rows.length);
    diameter=Math.max(diameter,rows[rows.length-1][0]);
    const carry=hist.slice(0,3);
    const id=JSON.stringify([h,rows,carry]);
    if(prev.length){
      const to=seen.has(id)?seen.get(id):queue.length;
      const weight=d*rows.reduce((s,[,m])=>s+m+1,0)-n*v;
      edges.push([from,to,weight]);
    }
    if(seen.has(id))return;
    check(seen.size<3000 && diameter<100,"guard exceeded");
    seen.set(id,queue.length);queue.push([h,rows,carry]);
  }
  // D_0=3 and the normalized origin is 8z.
  add(Math.ceil(8*G*Q/P),[[0,3]],[],4);
  for(let i=0;i<queue.length;i++){
    const [h,rows,prev]=queue[i],v=4*h<=3*G?2:1,f=2**v;
    const lo=Math.floor((h-1)*f/3)+1,hi=Math.ceil(h*f/3);
    for(let l=lo;l<=hi;l++)for(let t=0;t<3;t++){
      const nodes=[];
      for(const [x,m] of rows)for(let r=v-1;r<=m+v-1;r++){
        if(G*Q*2**r>=P*l)continue;
        const num=f*(x+t)-2**r;
        if(num%3===0)nodes.push([num/3,r]);
      }
      add(l,nodes,prev,v,i);
    }
  }
  // Certify every transition by an integer potential.
  let pot=Array(queue.length).fill(-Infinity);pot[0]=0;
  for(let it=0;it<=100;it++){
    const a=pot.slice();let change=false;
    for(const [i,j,w] of edges)if(pot[i]+w>a[j]){a[j]=pot[i]+w;change=true;}
    if(!change){
      check(pot.every(Number.isSafeInteger) && pot[0]===0,"finite potential");
      for(const [i,j,w] of edges)check(w<=pot[j]-pot[i],"edge");
      const stats=[P,Q,G,queue.length,edges.length,date,layer,odd,diameter,
        it,Math.min(...pot),Math.max(...pot),pot.reduce((x,y)=>x+y,0)];
      console.log(...stats);
      return stats.join();
    }
    pot=a;
  }
  throw Error("potential did not stabilize");
}
console.log("P Q bins states edges date layer odd diameter rounds min max sum");
check(certificate(8,1,48,10,3)==="8,1,48,155,571,4,3,1,2,12,-26,8,-1487","width 8");
check(certificate(32,3,48,31,4)==="32,3,48,1882,8563,12,7,3,26,47,-673,0,-741418","width 32/3");

// Independent inverse enumeration followed by forward replay.
const T=x=>(x%2n?3n*x+1n:x)/2n;
function checkPath(x,z,t,P,Q){
  let u=x,states=[],powers=1n;
  for(let i=0;i<t;i++){states.push(u);u=T(u);}
  check(u===z,"endpoint");
  let a=1n,p=0;
  while(states.length){
    if(states.pop()%2n){powers*=3n;p++;}
    a*=2n;
    check(a>powers && a*Q<=powers*P,"suffix range");
  }
  return p;
}
function witness(z,t,P,Q){
  let paths=[[z,1n]],a=1n;
  for(let i=1;i<=t;i++){
    a*=2n;
    const next=[];
    for(const [x,b] of paths){
      if(a>b && a*Q<=P*b)next.push([2n*x,b]);
      if(a>3n*b && a*Q<=3n*P*b && x%3n===2n)
        next.push([(2n*x-1n)/3n,3n*b]);
    }
    paths=next;
  }
  const totals={},odds={};
  for(const [x] of paths){
    const p=checkPath(x,z,t,P,Q);
    totals[p]=(totals[p]||0)+1;
    if(x%2n)odds[p]=(odds[p]||0)+1;
  }
  check(paths.length===new Set(paths.map(v=>v[0])).size,"distinct starts");
  console.log(z.toString(),t,paths.length,JSON.stringify(totals),JSON.stringify(odds));
  return [paths.length,Math.max(...Object.values(totals)),Math.max(...Object.values(odds))];
}
console.log("target t starts counts_by_p odd_starts_by_p");
const Z=5557007415885008122n;
check(witness(10n,6,8n,1n)[0]===4,"small date");
check(witness(10n,7,8n,1n)[1]===3,"small fixed count");
const big=witness(Z,65,32n,3n);
check(big[0]===12 && big[2]===3,"large date");
check(witness(Z,66,32n,3n)[1]===7,"large fixed count");

// Two different odd starts sharing a date and count just above eight.
function pair(t,blocks,P,Q){
  let a=1n,b=1n,pre=[],last=0;
  for(let i=1;i<=t;i++){
    a*=2n;
    if(a>3n*b){pre.push(i-last);last=i;b*=3n;}
  }
  check(last===t && 8n*a>9n*b && 5n*a<6n*b && 64n*a*Q<9n*b*P,"phase");
  const left=pre.slice(),right=pre.slice();
  right[right.length-1]+=2;
  left.push(2,1,3,2);right.push(1,1,3,1);
  a*=256n;b*=81n;
  for(let i=0;i<blocks;i++){
    if(2n*a>=3n*b){
      left.push(1,2);right.push(2,1);a*=8n;b*=9n;
    }else{
      left.push(3,1,1);right.push(2,1,2);a*=32n;b*=27n;
    }
  }
  const affine=gs=>{let e=0n,p=1n,d=1n;
    for(const g of gs){e=e*2n**BigInt(g)+p;p*=3n;d*=2n**BigInt(g);}
    return [d,p,e];
  };
  const [d,p,e]=affine(left),[f,q,h]=affine(right);
  check(d===f && p===q && d===a && p===b && e-h===2n*p,"pair identity");
  const date=d.toString(2).length-1;
  let z=e%p;
  for(let i=0;i<date;i++)z=(z%2n?z+p:z)/2n;
  z+=p*(1n+e/(d*p));
  const x=(z*d-e)/p;
  check(x>0n && x%2n===1n && d*z===p*x+e,"positive odd");
  check(checkPath(x,z,date,P,Q)===left.length,"left replay");
  check(checkPath(x+2n,z,date,P,Q)===left.length,"right replay");
  console.log(P.toString(),Q.toString(),t,blocks,date,left.length,z.toString(2).length);
}
console.log("P Q split blocks t p target_bits");
pair(62,100,81n,10n);
pair(482,300,801n,100n);
