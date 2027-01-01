"use strict";
// node collatz/checks/reverse-bridges.js
// All words below run backwards from a target z.
// After i moves the site is (2^i z - offset)/3^j.
function check(ok,msg){if(!ok)throw Error(msg);}
const p2=[1], p3=[1];
for(let i=1;i<=30;i++){p2.push(2**i);p3.push(3**i);}
function mod(a,m){return (a%m+m)%m;}
function inverse2(t,m){
  let r=1;
  for(let s=0;s<t;s++)r=(r+(r%2)*m)/2;
  return r;
}
function solve(N,b,C){
  const n=N+b;
  let k=0;
  while(p3[k+1]<p2[n])k++;
  const inv=Array.from({length:n+1},(_,i)=>p3.slice(0,k+1).map(m=>inverse2(i,m)));
  function residue(i,j,d){
    const product=mod(d,p3[j])*inv[i][j];
    check(Number.isSafeInteger(product),"residue range");
    return mod(product,p3[j]);
  }
  const rivals=Array.from({length:k+1},()=>new Set());
  let rivalWords=0;
  function competing(i,j,d){
    if(p3[j]>=p2[i+b]){
      check(j<=k,"odd budget");
      rivals[j].add(residue(i,j,d));rivalWords++;return;
    }
    if(i+1>=N)return;
    competing(i+1,j,2*d);
    competing(i+1,j+1,2*d+p3[j]);
  }
  competing(0,0,0);
  const prefix=Array.from({length:n+1},()=>Array.from({length:k+1},()=>new Map()));
  let all=0, kept=0, safe=0, largest=0;
  const direct=new Map();
  function defeat(z,i,j){
    if(p3[j]>=p2[i+b])return true;
    if(i+1>=N)return false;
    if(defeat(2*z,i+1,j))return true;
    return z%3===2 && defeat((2*z-1)/3,i+1,j+1);
  }
  function paths(i,j,d,sum){
    if(j>k || j+n-i<k || p3[j]>p2[i])return;
    if(i===n){
      all++;
      if(sum>C*p2[n])return;
      kept++;
      const z=residue(n,k,d);
      let bad=false;
      for(let a=0;a<=k;a++)if(rivals[a].has(z%p3[a]))bad=true;
      if(N<=12){
        if(!direct.has(z))direct.set(z,defeat(z+p3[k],0,0));
        check(direct.get(z)===bad,"inverse tree disagrees");
      }
      if(!bad)safe++;
      return;
    }
    paths(i+1,j,2*d,2*sum+p3[j]);
    if(j<k && p3[j+1]<=p2[i+1]){
      const t=i+1,a=j+1,D=2*d+p3[j],S=2*sum+p3[a];
      if(S<=C*p2[t]){
        const table=prefix[t][a], z=residue(t,a,D);
        const count=(table.get(z)||0)+1;
        check((count-1)*3*p3[a]<=C*p2[t],"prefix packing");
        table.set(z,count);largest=Math.max(largest,count);
      }
      paths(t,a,D,S);
    }
  }
  paths(0,0,0,0);
  console.log("N,b,k,bridges,retained,rival words,safe,max prefix count,direct residues",
    N,b,k,all,kept,rivalWords,safe,largest,direct.size);
}
for(const N of [8,12,16,20])for(const b of [1,2,3])solve(N,b,6);