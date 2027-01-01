"use strict";
// Run with node collatz/checks/ranked.js
function assert(ok,msg) { if(!ok) throw Error(msg); }

// Bound log((r+1)/(r-1)) by 18 terms and a geometric remainder.
const U=10n**17n;
function logInterval(r) {
  let a=0n;
  for(let j=1n;j<=35n;j+=2n) a+=2n*U/(j*r**j);
  return [a,a+19n+2n*U*r*r/(37n*r**37n*(r*r-1n))];
}
const [a,b]=logInterval(7n),[c,e]=logInterval(3n);
function dates(m) {
  const g=1-Math.log2(3)/2;
  const n=Math.floor((m-m**0.9)/g),N=Math.floor(m/g);
  function ok(j,numerator,denominator,early){
    const r=BigInt(m)*denominator-BigInt(j)*numerator;
    if(!early) return r>=0n;
    return r>=0n && r**10n>=BigInt(m)**9n*denominator**10n;
  }
  for(const [j,early] of [[n,true],[N,false]]) {
    assert(ok(j,b,2n*c,early) && !ok(j+1,a,2n*e,early),"floor");
  }
  const k=Math.floor(Math.sqrt(N));
  assert(k*k<=N && N<(k+1)**2 && n<N && N<250,"range");
  return [n,N,k];
}

// Dictionary of parity words, indexed by the least positive starting site.
function inverse(k) {
  const inv=new Map();
  for(let x=1;x<=2**k;x++){
    let word="",y=x;
    for(let i=0;i<k;i++){
      word+=String(y%2);
      y=y%2?(3*y+1)/2:y/2;
    }
    assert(!inv.has(word),"parity bijection");
    inv.set(word,x);
  }
  return inv;
}
function octave(m){
  const X=2**m,[n,N,k]=dates(m);
  const cutoff=[];
  // A later score beats the previous record iff 3^extraOdds < 2^extraSteps.
  for(let j=0;j<=N;j++) cutoff[j]=(3n**BigInt(j)).toString(2).length;
  const row=()=>({J:new Uint8Array(N+1),s:new Uint8Array(N+1)});
  function fill(x,r){
    let y=x,j=0,s=0;
    r.x=x; r.t=N+1;
    for(let i=1;i<=N;i++){
      if(y%2){y=3*y+1; j++;}
      assert(Number.isSafeInteger(y),"unsafe step");
      y/=2;
      if(y===1 && r.t>N) r.t=i;
      r.J[i]=j;
      if(i-s>=cutoff[j-r.J[s]]) s=i;
      r.s[i]=s;
    }
  }
  let l=row(),r=row();
  fill(X,l);
  let total=0,large=0,old=0,both=0,peak=0,latest=0,example;
  const bins=[0,0,0],words=new Map(),inv=inverse(k);
  for(let x=X;x<2*X;x++){
    fill(x+1,r);
    const H=l.J[n]>r.J[n]?l:r, L=H===l?r:l;
    const q=H.J[n]-L.J[n], t=H.t;
    if(16*q*q>=N && t>n && t<=N){
      total++;
      const d=L.J[t]-H.J[t],s=L.s[t];
      bins[d>0?0:2*d>=-q?1:2]++;
      if(d>=13) large++;
      if(t-s>=k){
        old++;
        if(d>=13) both++;
        assert(L.t>t && d>0,"late neighbor");
        let word="";
        for(let j=1;j<=k;j++){
          word+=String(L.J[s+j]-L.J[s+j-1]);
          assert(j<cutoff[L.J[s+j]-L.J[s]],"strict ballot");
        }
        const site=inv.get(word);
        assert(site>0,"missing word");
        const size=1+(words.get(site)||0);
        words.set(site,size); peak=Math.max(peak,size);
        if(t-s>latest) {
          latest=t-s; example=[H.x,L.x,n,q,t,d,s,t-s,word];
        }
      }
    }
    const swap=l; l=r; r=swap;
  }
  assert(total===bins[0]+bins[1]+bins[2],"partition");
  console.log(m,n,N,k,total,...bins,large,old,both,words.size,peak);
  return example;
}
console.log("m n N k selected positive middle negativeBeyondHalf d>=13 age>=k both words peak");
let ex;
for(const m of [12,16,18,20])ex=octave(m);
console.log("H L n q t d s age word",...ex);

// Follow both examples separately past the observation window.
// BigInt for exact heights and a direct check of the record.
function inspect(x,stop) {
  const m=x.toString(2).length-1,[n,N,k]=dates(m);
  let j=0,y=x,s=0,u=1n,v=1n,best=1n,den=1n;
  const row=[];
  for(let i=0;i<=2000;i++){
    if(u*den>best*v) {s=i; best=u; den=v;}
    if(i===n || i===stop || y===1n) {
      row.push([i,y,j,s]);
      console.log(x.toString(),i,y.toString(),j,s);
    }
    if(y===1n) return row;
    if(y%2n){y=3n*y+1n; j++; v*=3n;}
    y/=2n; u*=2n;
  }
  throw Error("example did not finish");
}
console.log("x i height odd record");
for(const [H,L,t,d,finish] of [[1370767n,1370768n,95,15,195],
    [1008133956391n,1008133956390n,143,24,308]]) {
  const h=inspect(H,t),l=inspect(L,t);
  const [n,N,k]=dates(H.toString(2).length-1);
  const q=h[0][2]-l[0][2];
  assert(q>0 && 16*q*q>=N && n<t && t<=N && h[1][1]===1n,"selection");
  assert(l[1][2]-h[1][2]===d && t-l[1][3]>=k && l[2][0]===finish,"delay");
}
