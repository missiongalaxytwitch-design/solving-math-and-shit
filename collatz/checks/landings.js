"use strict";
// Finite demonstrations for Note 041. Constants in the theorem are not used.
function check(ok) { if (!ok) throw Error("verification failed"); }
const X=2**18, W=16;
// Ordinary and shortcut trajectory scans. Ignore small even states.
function landing(x,M,shortcut) {
    let tau=0, odds=0;
    while(x%2===0 || x>M) {
        if(x%2) {
            x=3*x+1; ++odds;
            if(shortcut) { x/=2; ++tau; }
        } else x/=2;
        ++tau;
        check(Number.isSafeInteger(x) && tau<5000);
    }
    return [x,tau,odds];
}
for(const M of [5,11]) {
    const groups=new Map();
    let prev="",run=0;
    for(let x=X;x<2*X;++x) {
        const data=landing(x,M,false),[z,t]=data;
        check(data.join()===landing(x,M,true).join());
        const key=data.join();
        if(key!==prev) { run=0; prev=key; }
        if(++run<W) continue;
        run=0;
        if(!groups.has(z)) groups.set(z,new Map());
        const byTime=groups.get(z);
        byTime.set(t,(byTime.get(t)??0)+1);
    }
    for(let a=1;a<=M;a+=2) if(a%3) {
        const byTime=groups.get(a);
        const counts=[...byTime.values()].sort((a,b)=>b-a);
        const total=counts.reduce((x,y)=>x+y,0);
        const surviving=total-counts[0]-counts[1]-counts[2];
        check(surviving>0);
        console.log("M, target, blocks, times, after deleting three",M,a,total,byTime.size,surviving);
    }
}

// Enumerate short inverse words independently of the real bounds in (2).
let checked=0;
function visit(R,k,d,num,word) {
    if(k>0 && (R*2**d-num)%3**k===0) {
        let x=R;
        for(const e of word) {
            x=(2**e*x-1)/3;
            check(Number.isSafeInteger(x) && x>0 && x%2===1);
        }
        check(x===(R*2**d-num)/3**k);
        let halves=0;
        for(let i=k-1;i>=0;--i) {
            x=3*x+1;
            let e=0;
            while(x%2===0) { x/=2; ++e; }
            check(e===word[i]);
            halves+=e;
        }
        check(x===R && halves===d);
        ++checked;
    }
    if(k<4) for(let e=1;e<=4;++e)
        visit(R,k+1,d+e,num*2**e+3**k,[...word,e]);
}
for(let R=1;R<=100;R+=2) if(R%3) visit(R,0,0,0,[]);
console.log("integral inverse paths checked",checked);
