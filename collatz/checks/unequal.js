"use strict";
// Exact search for prefixes of 10000, 110^14, 110^13 10^5
// concatenations. BigInt for the final answer, bounded truncation for pruning.
function check(ok,what="check failed") { if(!ok) throw Error(what); }
const tiles=["10000","11"+"0".repeat(14),"11"+"0".repeat(13)+"100000"];
const lengths=tiles.map(s=>s.length);
function search(N,d,bits,limit) {
    check(d>=1 && d+20<=N && N<=400 && bits>=2 && bits<=24);
    const M=8n**BigInt(N), mask=M-1n;
    const power=52, U=2**power, bins=2**bits, width=U/bins;
    check(N<width && limit>=1 && limit<=width);
    let inv=1n;
    while((inv*9n&mask)!==1n) inv=(inv*(2n-9n*inv))&mask;
    let z=(-inv)&mask;
    const exact=[], low=new Float64Array(N+21);
    for(let i=0;i<N;++i) {
        exact.push(z);
        low[i]=Number(z>>BigInt(3*N-power));
        z=(8n*inv*z)&mask;
    }
    // Residues of 1s at offsets 0, then 1, then 15, taken when present.
    function add(a,b) { const s=a+b; return s>=U ? s-U : s; }
    const w1=new Float64Array(N), w2=new Float64Array(N);
    for(let i=0;i<N;++i) {
        w1[i]=add(low[i],low[i+1]);
        w2[i]=add(w1[i],low[i+15]);
    }
    const cost=[low,w1,w2];
    // full[n] counts complete lists, pref[n] counts distinct prefixes.
    const full=[1], pref=[1,1];
    for(let n=1;n<=N;++n) {
        full[n]=(full[n-5]??0)+(full[n-16]??0)+(full[n-21]??0);
        if(n>=2) pref[n]=(pref[n-5]??1)+(n<=15?1:(pref[n-16]??1)+(pref[n-21]??1));
    }
    check(Number.isSafeInteger(pref[N]) && pref[N-d]<2**31);
    const head=new Int32Array(bins), next=new Int32Array(pref[N-d]);
    const val=new Float64Array(pref[N-d]);
    let count=0, covered=0, finalists=0, best=M+1n, bestWord="";
    const left=[];
    function put(x) {
        const h=Math.floor(x/width);
        val[count]=x;
        next[count]=head[h];
        head[h]=++count; // links use one-based indices, zero ends a chain
    }
    function right(i,x) {
        const n=N-i;
        if(n<=1) return put(n===1?add(x,low[i]):x);
        right(i+5,add(x,low[i]));
        if(n<=15) return put(add(x,w1[i]));
        right(i+16,add(x,w1[i]));
        right(i+21,add(x,w2[i]));
    }
    // Convert a stored right index back to its unique distinct prefix.
    function decode(n,j) {
        if(n<=1) { check(j===0); return n?"1":""; }
        const na=pref[n-5]??1, nb=pref[n-16]??1;
        const k=j<na?0:(j<na+nb?1:2);
        if(k>0) j-=na;
        if(k>1) j-=nb;
        const t=tiles[k];
        if(n<=t.length) { check(j===0); return t.slice(0,n); }
        return t+decode(n-t.length,j);
    }
    function compare(j,end,tail,s) {
        const word=left.join("")+tail+decode(N-end,j);
        check(word.length===N);
        let a=0n;
        for(let i=0;i<N;++i) if(word[i]==="1") a+=exact[i];
        const x=1n+((a-1n)&mask);
        const diff=(x*BigInt(U)-BigInt(s)*M)&(BigInt(U)*M-1n);
        check(diff<BigInt(N)*M);
        ++finalists;
        if(x<best) { best=x; bestWord=word; }
    }
    function probe(x,end,tail) {
        const bin=Math.floor((x?U-x:0)/width);
        covered+=count;
        for(let b=bin-1; b<=bin+1; ++b) {
            for(let p=head[b&(bins-1)]; p; p=next[p-1]) {
                const s=add(x,val[p-1]);
                if(s<limit || s>=U-N) compare(p-1,end,tail,s);
            }
        }
    }
    function visit(i,x,target,end,k) {
        if(i===target) return probe(add(x,cost[k][i]),end,tiles[k]);
        for(let j=0; j<3; ++j) {
            const h=i+lengths[j];
            if(h>target || !full[target-h]) continue;
            left.push(tiles[j]);
            visit(h,add(x,cost[j][i]),target,end,k);
            left.pop();
        }
    }
    for(let end=d;end<=d+20;++end) {
        head.fill(0); count=0;
        right(end,0);
        check(count===pref[N-end]);
        for(let k=0;k<3;++k) {
            const target=end-lengths[k];
            if(target>=0 && target<d && full[target]) visit(0,0,target,end,k);
        }
    }
    check(covered===pref[N],"prefix count");
    check(best*BigInt(U)<M*BigInt(limit),"increase search threshold");
    return {best,bestWord,covered,finalists};
}

// Separate small-length test. Enumerate words directly, reduce the
// entire numerator, and solve the congruence one bit at a time.
function brute(N) {
    const words=new Set();
    function extend(s) {
        if(s.length>=N) words.add(s.slice(0,N));
        else for(const t of tiles) extend(s+t);
    }
    extend("");
    const M=8n**BigInt(N), A=9n**BigInt(N);
    let best=M;
    for(const w of words) {
        let q=1n, offset=0n;
        for(const ch of w) {
            offset=9n*offset+BigInt(ch)*q;
            q*=8n;
        }
        let x=0n;
        for(let b=1n;b<M;b*=2n) if((A*x+offset)&b) x+=b;
        if(x && x<best) best=x;
    }
    return [best,words.size];
}
let tests=0;
for(let n=44;n<=75;n++) {
    const [b,count]=brute(n);
    for(const d of [12,Math.floor(n/2),n-20]) {
        const r=search(n,d,2,2**50);
        check(b===r.best && count===r.covered);
        ++tests;
    }
}
console.log("Small searches verified",tests);

// Independently reconstruct the answer by the actual shortcut trajectory.
function replay(m,N) {
    let x=3n*m-7n, word="";
    for(let i=0;i<N;++i) {
        let s="";
        for(let j=0;j<3;++j) {
            s+=(x&1n)?"O":"E";
            x=(x&1n)?(3n*x+1n)/2n:x/2n;
        }
        check(s==="OEO" || s==="EOO");
        const digit=+(s==="EOO");
        word+=digit;
        check((9n*m+BigInt(digit))%8n===0n);
        m=(9n*m+BigInt(digit))/8n;
        check(x===3n*m-7n);
    }
    check(((-9n*m)&7n)===3n);
    let j=0;
    while(j<N) {
        const t=tiles.find(t=>word.startsWith(t,j)||t.startsWith(word.slice(j)));
        check(t!==undefined);
        j+=t.length;
    }
    return word;
}
const minimum=11876680827427107126638729823221470250613220183937482216783113522099129788271904524498581053182241019886937081427813921117080031353579596397393397223761719767531564366162069909815147099521670345777900202566620911238250111494441824616657137290444947542475579681017377159038143082947722625805363442196148679n;
check(minimum>(1n<<1010n) && minimum<(1n<<1011n));
const labels=replay(minimum,352);
console.log("352 labels replayed, next required digit 3");
const args=typeof process==="undefined" ? [] : process.argv;
if(!args.includes("--small")) {
    const alt=args.includes("--alternate");
    const out=alt?search(352,184,23,2**14):search(352,186,22,2**18);
    check(out.best===minimum && out.bestWord===labels && out.covered===173219534102866);
    console.log("Prefixes, full comparisons",out.covered,out.finalists);
    console.log("Minimum",String(out.best));
}
