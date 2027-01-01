"use strict";
// node collatz/checks/paired-deadlines.js
// Exact dynamic programming for coalescing symmetric walks.
// Free starting sites are 0,2,...,8. A merged group flips one coin.
function must(q,s){if(!q)throw Error(s)}
const K=5,grid=Array.from({length:K},(_,i)=>2*i);
function advance(states){
  const next=new Map();
  for(const [key,mass] of states){
    const sites=key.split(",").map(Number);
    const group=sites.map((x)=>sites.indexOf(x));
    // Ignore redundant bits. This keeps a common denominator.
    for(let mask=0;mask<1<<K;mask++){
      const k=sites.map((x,i)=>x+2*((mask>>group[i])&1)-1).join(",");
      next.set(k,(next.get(k)||0n)+mass);
    }
  }
  return next;
}
function choose(n,k){
  if(k<0||k>n||!Number.isInteger(k))return 0n;
  let a=1n;
  for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);
  return a;
}
function reflection(n,start,cut){
  const f=(a,x)=>choose(n,(n+x-a)/2);
  let total=0n;
  for(let x=-n;x<=cut;x+=2)for(let y=x+2;y<=cut;y+=2)
    total+=f(start,x)*f(start+2,y)-f(start,y)*f(start+2,x);
  return total;
}
function audit(){
  let states=new Map([[grid.join(","),1n]]),tests=0,strict=0;
  for(let n=1;n<=9;n++){
    states=advance(states);
    const paths=2n**BigInt(K*n),den=2n**BigInt(n);
    must([...states.values()].reduce((a,b)=>a+b,0n)===paths,"mass");
    const rows=[...states].map(([k,m])=>[k.split(",").map(Number),m]);
    for(let cut=-n;cut<=n+8;cut+=2){
      let t=0n;
      for(let x=-n;x<=cut;x+=2)t+=choose(n,(n+x)/2);
      const hist=grid.map(()=>Array(K+1).fill(0n));
      for(const [v,mass] of rows){
        let rank=0;
        for(let i=0;i<K;i++){
          if(v[i]<=cut&&(i===0||v[i]!==v[i-1]))rank++;
          hist[i][rank]+=mass;
        }
      }
      const mean=hist.map(h=>h.reduce((a,b,i)=>a+BigInt(i)*b,0n));
      for(let j=1;j<K;j++){
        const dp=mean[j]-mean[j-1];
        must(dp*den*den===reflection(n,grid[j-1],cut)*paths,"killed pair");
        const second=hist[j].slice(2).reduce((a,b,i)=>a+b-hist[j-1][i+2],0n);
        must(second*den>=(den-t)*dp,"triple bound");
      }
      for(const [a,b] of [[0n,1n],[1n,3n],[1n,2n],[4n,5n],[1n,1n]]){
        const scale=b**BigInt(K);
        const hit=hist.map(h=>h.reduce((v,w,i)=>v+w*(scale-(b-a)**BigInt(i)*b**BigInt(K-i)),0n));
        for(let i=0;i<K;i++)for(let j=i+1;j<K;j++){
          const diff=(hit[j]-hit[i])*b*b;
          const upper=scale*a*(b-a)*(mean[j]-mean[i]);
          must(diff<=upper&&diff*den>=(den-t)*upper,"paired limits");
          tests++;
          if(diff>0n)strict++;
        }
      }
    }
  }
  console.log("exact walk comparisons",tests,"strict",strict);
}
// Finite Collatz illustration. Compare with a target that has known misses.
// Exact first-hit times. Floating point thresholds are kept away from ties.
function blocks(m,h){
  const X=2**m,D=2**h,theta=Math.log2(3),g=1-theta/2;
  const sig=theta*Math.sqrt(m)/(2*g**1.5);
  const specs=[1,2].map(L=>{
    const cut=m/g-L/2*sig, mass=D*Math.exp(-L*L*m/(8*h));
    for(const z of [cut,mass])must(Math.abs(z-Math.round(z))>1e-7,"rounding");
    return [Math.floor(cut),Math.ceil(mass)];
  });
  const counts=[[0,0,0,0],[0,0,0,0]];
  for(let t=X;t<2*X;t+=D){
    const hits=[[0,0],[0,0]];
    for(let v=t;v<t+D;v++){
      let x=v,five=Infinity,j=0;
      while(x!==1&&j<=specs[0][0]){
        if(x===5&&five===Infinity)five=j;
        must(Number.isSafeInteger(3*x+1),"integer step");
        x=x%2?(3*x+1)/2:x/2;j++;
      }
      for(let i=0;i<2;i++){
        hits[0][i]+=Number(x===1&&j<=specs[i][0]);
        hits[1][i]+=Number(five<=specs[i][0]);
      }
    }
    for(let k=0;k<2;k++){
      let mask=0;
      for(let i=0;i<2;i++)if(hits[k][i]>=specs[i][1])mask+=1<<i;
      counts[k][mask]++;
    }
  }
  console.log("m",m,"h",h,"time and count",JSON.stringify(specs),"neither/first only/second only/both for 1,5",JSON.stringify(counts));
}
audit();
for(let h of [4,6,8])blocks(16,h);