"use strict";
// Integer comparisons and a separate count of the lists in Note 152.
const ok=b=>{if(!b)throw Error("comparison failed");};
const h={228:280,229:183,230:178,231:171,233:161,236:154};
const H=i=>Math.max(0,...Object.keys(h).filter(j=>+j>=i).map(j=>h[j]));
// One-run list length vectors, including all divisors of a shift.
function inventory(N,f,w,D){
  const top=N+1+w, divs=[], endings=[];
  for(let t=0;t<=top;t++){
    divs[t]=[];endings[t]=[];
    for(let a=2;a<=t+1;a++){
      if(t%a===0)divs[t].push([a,200*t-317*t/a]);
      for(let k=1;(k-1)*a<t;k++)endings[t].push(k*(200*a-317));
    }
    endings[t].sort((a,b)=>a-b);
  }
  function count(t,p,end,credit){
    const b=credit-200*D[p];
    if(t<=0 || b<=83)return 0;
    const costs=endings[t];
    let lo=0,hi=costs.length;
    while(lo<hi){
      const x=(lo+hi)>>1;
      if(costs[x]<b)lo=x+1;else hi=x;
    }
    if(p===end)return lo;
    let total=lo;
    for(let s=2;s<t;s++)for(const entry of divs[s]){
      const c=entry[1];
      if(c>=b)continue;
      total+=count(t-s,p+1,end,credit-c);
      if(p+2<=end)for(let v=1;v<t-s;v++)
        total+=count(t-s-v,p+2,end,credit-c+117*v);
    }
    return total;
  }
  if(D.length===9){
    let dd=0,ddd=0,dud=0,empty=0,direct=0,reverse=0,prior=0;
    let before=Infinity;
    for(let m=f;m<top;m++){
      const M=top-m, start=ddd+dud;
      // A separating rise after two falls uses any earlier DD.
      for(let r=f;r<=Math.min(m,N);r++){
        for(let i=2;i<M;i++)for(const [a,x] of divs[i]){
          if(x>=117*r-200*D[2])continue;
          for(let s=2;i+s<M;s++)for(const [b,y] of divs[s]){
            if(r<m){
              if(x+y<117*m-200*D[4])++dud;
              continue;
            }
            if(a===b || x+y>=117*m-200*D[3])continue;
            ++dd;
            for(let t=2;i+s+t<M;t++)for(const [c,z] of divs[t]){
              if(c!==b && x+y+z<117*m-200*D[4])++ddd;
            }
          }
        }
      }
      if(start<ddd+dud)before=Math.min(before,m);
      if(m<=N)empty+=count(M,2,4,117*m);
      if(prior || start<ddd+dud)direct+=count(M,5,8,117*m);
      if(m>51)reverse+=count(M,6,8,117*m);
      prior=dd;
    }
    ok(before>=51);
    console.log({dd,ddd,dud,empty,direct,reverse});
    ok(dd===416558 && ddd===6290760 && dud===18963511);
    ok(empty===32758885 && direct===200824271 && reverse===6812729);
    return;
  }
  let left=0,right=0;
  for(let m=f;m<top;m++){
    const M=top-m;
    if(m>f)right+=count(M,4,7,117*m)+count(M,5,7,117*m);
    if(m>N)continue;
    right+=count(M,2,3,117*m)+count(M,4,7,117*m);
    ++left;
    const b=117*m-200*D[2];
    for(let i=2;i<M;i++)for(const [a,x] of divs[i]){
      if(x>=b)continue;
      ++left;
      for(let l=2;l+i<M;l++)for(const [c,y] of divs[l])
        if(a!==c && x+y<b)left+=2;
    }
  }
  console.log(N,w,left,right);return [left,right];
}

const rows=[
 [237,132,39,36,280,[22,22,29,29,39,46,51]],
 [238,103,88,28,178,[51,51,51,58,58,68],3205,154036],
 [239,98,59,29,171,[34,56,56,56,63,63],60480,52192],
 [240,93,18,26,161,[10,39,61,61,61,68],345619,18663],
 [241,87,20,41,161,[11,16,45,67,67,67],377316,178308]
];
for(const [j,N,f,w,B,offsets,left,right] of rows){
  const D=[0,0,...offsets], cut=D.length;
  for(let p=2;p<cut;p++)ok(N+D[p]<=H(j-p));
  ok(200*N+117*(f-1)-83<=200*H(j-2));
  ok(317*N-815<=200*B && B<=H(j-cut));
  ok(200*N+117*(N+w)-83*Math.ceil(cut/2)<=200*B);
  const inv=inventory(N,f,w,D);
  if(cut===8)ok(inv[0]===left && inv[1]===right);
  h[j]=N;
}
for(const [j,N,E,f,A] of [[242,82,43,20,93],[243,78,52,15,87]]){
  ok(H(j-2)>=A && 200*N+117*(f-1)-83<=200*A);
  ok(317*N-815<=200*H(j-7) && 317*N+117*E-249<=200*H(j-7));
  h[j]=N;
}
// Recover the internal-rise control by exact rational inversion.
const signedLeft=(h,word,M)=>{let n=0n,d=1n,v=0,F=0
  for(let a of [...word].reverse()){
    n=(n<<BigInt(a))+d*(1n-(1n<<BigInt(a-1)));d*=3n;
    if(a>1){v++;F+=a}
  }
  n*=3n**BigInt(v);d*=3n**BigInt(h);
  let den=1n<<BigInt(M+F),out=0n;
  for(let b=1n;b<den;b*=2n)if((n-d*out)&b)out+=b;
  return {out,den,F,v};
};
const {out,den,F,v}=signedLeft(45,[2,2,1,1,1,1,1,1,4,4],49);
ok(F===12 && v===4 && den===2n**61n);
ok(8n*(den-out)===0x7394279e34056f28n);
ok(8n*(den-out+7n*3n**4n)===0x7394279e340580e0n);
console.log("Height inequalities and internal rise control pass");

// Period comparisons. Check strict rational charges in millionths.
const G=262,J=G-13;
const less=(k,n,s,q)=>ok((BigInt(k)*2n**BigInt(s)+BigInt(n))*1000000n<BigInt(q)*2n**BigInt(s));
ok(G<358);
less(56,206,11,63677546);ok(G-56<=207);
less(22,240,11,23905350);ok(H(J+10-22)>=81);
for(const [b,q] of [[81,157857],[82,105552],[83,53247],[89,942]]){
  less(0,G,b-70,q);ok(H(J-10)>=b);
}
ok(262n*10n**27n<2n**108n && H(J-19)>=178);
ok(H(J+5-14)>=93 && H(J-10)>=93);
less(6*16+8,248,19,8038504*16);
less(16+8,252,16,210163*128);
// Short arcs by convexity, 131 stages in total, at most 65 individually.
const den65=200n**65n;
ok(93n*200n*131n*(65n*117n*den65+200n*(317n**65n-den65)) <
   8000000000000000n*83n*65n*117n*den65);
ok(10000n*200n*(2n*200n**4n+317n*200n**3n+317n**2n*200n**2n+
  317n**3n*200n+317n**4n)<400000n*83n*200n**4n);
for(const [j,c] of [[249,[77,77,77,77,78,82,87,93,98,103,132]],
                    [247,[77,77,78,82,87,93,98,103,132]]])
  c.forEach((v,i)=>ok(Math.max(77,H(j-i-2))>=v));
for(const [B,k,n] of [[74,105,6],[77,102,5]]){
  ok(317*B<200*132 && 200*B+117*k-200*n<200*132);
}
console.log("Period charges, lengths and opening lists pass");
