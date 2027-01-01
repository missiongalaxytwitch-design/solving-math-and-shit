"use strict";
// Exhaust the affine binary codes of Note 040 and certify exact peaks.
function check(ok) { if(!ok) throw Error("certificate failed"); }
const tiles=["10000","11"+"0".repeat(14),"11"+"0".repeat(13)+"100000"];
const segments=new Set(), supports=[];
function extend(s) {
    if(s.length>=35) segments.add(s);
    else for(const t of tiles) extend(s+t);
}
for(const t of tiles) for(let i=0; i<t.length; ++i) extend(t.slice(i));
const excluded=new Set([6,7,20,21]);
for(let d=0; d<40; ++d) if(excluded.has(d)) {
    excluded.add(d+5);
    excluded.add(d+16);
}
for(let d=35;d<40;++d) check(excluded.has(d));
let nodes=0;
for(let d=0;d<=34;++d) {
    if(excluded.has(d)) continue;
    const w=[...new Set([...segments].map(s=>s.slice(0,d+1)))].map(s=>[...s].map(Number));
    const rows=w.map(v=>[v,true]);
    // Short differences are redundant but expose finite intervals sooner.
    for(let i=0;i<w.length;++i) for(let j=0;j<i;++j) {
        const v=w[i].map((x,k)=>x-w[j][k]);
        if(v.filter(Boolean).length<=2) rows.push([v,false]);
    }
    const p=Array(d+1).fill(null);
    function visit(b) {
        ++nodes;
        const lo=p.map(()=>-Infinity),hi=p.map(()=>Infinity);
        row: for(const [v,bit] of rows) {
            let sum=bit?b:0, j=-1;
            for(let i=0;i<=d;++i) if(v[i]) {
                if(p[i]!==null) sum+=v[i]*p[i];
                else if(j>=0) continue row;
                else j=i;
            }
            check(Number.isSafeInteger(sum));
            const l=(bit?0:-1)-sum,h=1-sum;
            if(j<0) { if(l>0 || h<0) return; continue; }
            lo[j]=Math.max(lo[j],v[j]>0?l:-h);
            hi[j]=Math.min(hi[j],v[j]>0?h:-l);
            if(lo[j]>hi[j]) return;
        }
        if(!p.includes(null)) {
            check(b===0 && p.every(x=>x===0 || x===1));
            supports.push(p.flatMap((x,i)=>x?[i]:[]));
            return;
        }
        const widths=lo.map((x,i)=>hi[i]-x);
        const j=widths.indexOf(Math.min(...widths));
        check(widths[j]<=2 && Number.isSafeInteger(lo[j]) && Number.isSafeInteger(hi[j]));
        for(let x=lo[j];x<=hi[j];++x) { p[j]=x; visit(b); }
        p[j]=null;
    }
    for(const b of [-1,0,1,2]) for(const a of d?[1,-1]:[1]) {
        p[0]=1; p[d]=a; visit(b);
    }
}
console.log("segments, search nodes, supports",segments.size,nodes,supports.length);
check(supports.length===17);
function fixed(s) {
    let u=0n,v=1n;
    for(let i=s.length-1;i>=0;--i) {u=BigInt(s[i])*v+8n*u;v*=9n;}
    return [u,v-8n**BigInt(s.length)];
}
function cmp([a,b],[c,d]) {return a*d<c*b?-1:a*d>c*b?1:0;}
const [A,B,C]=tiles.map(fixed);
check(cmp(B,A)<0 && cmp(A,C)<0);
function score(p,s,[u,v]) {
    let h=0n;
    for(let i=s.length-1;i>=0;--i) {
        const bit=BigInt(s[i]);
        u=bit*v+8n*u; v*=9n;
        h=9n*h+(p.includes(i)?u-bit*v:0n);
    }
    return [h<0n?-h:h,8n*v];
}
const peaks=supports.map(p=>{
    let best=[0n,1n];
    for(const s of segments) for(const f of [B,C]) {
        const val=score(p,s,f);
        if(cmp(val,best)>0) best=val;
    }
    return [best,p];
}).sort(([a],[b])=>cmp(a,b));
check(peaks[0][1].join()==="0,4,8" && cmp(peaks[0][0],peaks[1][0])<0);
check(cmp(peaks[0][0],score([0,4,8],tiles[1].slice(1),B))===0);
check(cmp(peaks[0][0],[7746281084457n,92443836008305n])===0);
check(cmp(peaks[1][0],[7753835255337n,92443836008305n])===0);
check(cmp(peaks[0][0],[1n,16n])>0 && cmp(peaks[0][0],[1n,9n])<0);
for(const [[u,v],p] of peaks) console.log(p.join(),String(10n**18n*u/v));
