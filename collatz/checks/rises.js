"use strict";
// Recompute the transitions of all 86 heads from the sieve in Note 044.
const heads=[1,704623,837799,1126015,1256699,1564063,1723519,2585279,3428767,3542887,4063723,5314331,5649499,5978623,6355687,6649279,8400511,9533531,9973919,10011263,10386151,10725223,10998599,12499963,12600767,13002751,13348351,13421671,14062459,14664799,14960879,15016895,15761255,15820267,16497899,18901151,19504127,19925503,19947839,21015007,22441319,23339111,23641883,25201535,26597119,28351727,29921759,30957503,31522511,31720091,33661979,35184731,35685103,37802303,37869727,39582823,39895679,40075007,41276671,42293455,42527591,43587199,44481895,44882639,46436255,46912975,47283767,51032815,51160955,52818791,53433343,53527655,53823983,53911711,55644487,56703455,59338495,59374235,59843519,60356327,61915007,63440183,63791387,64040575,66117247,66722843];
function ok(condition) { if(!condition) throw Error("check failed"); }
function T(x) {
    const y=x%2?(3*x+1)/2:x/2;
    ok(Number.isSafeInteger(y)); return y;
}
function tilt(x) {
    let z=x,best=BigInt(x)**16n,t=0,k=0;
    while((1n<<BigInt(k))<=best) {
        ++k;
        x=T(x);
        const value=(BigInt(x)**16n)<<BigInt(k);
        if(value<best) { best=value;t=k;z=x; }
    }
    return [z,t];
}
function predecessor(y) {
    if(y%9===2||y%9===8) return (2*y-1)/3;
    if(y%27===13||y%27===22) return (8*y-5)/9;
    return 0;
}
const slopes=[];
for(let t=1;t<=12;t++) for(let j=1;j<=t;j++) {
    const a=3n**BigInt(j),b=2n**BigInt(t);
    if(a<b) ok(8*j<=5*t);
    if(t<=10 && a>b && (2n*a)**16n*2n**BigInt(t-1)<=(3n*b)**16n)
        slopes.push(t+"/"+j);
}
ok(slopes.join()==="1/1,3/2");
ok(3n**53n>2n**84n && 3n**16n<2n**26n);
ok(12289n**323n<4096n**323n * 2n**512n);
for(let x=1;x<=4096;++x) {
    let y=x,n=0;
    while(y!==1 && n<1000) { y=T(y);++n; }
    ok(y===1);
}
const incoming=new Map(),freq=[0,0,0,0];
for(const z of heads) {
    ok(z%3 && tilt(z)[1]===0);
    const [y,s]=tilt(T(z)),t=s+1;
    ok(y%3 && tilt(y)[1]===0);
    let r=z,j=0;
    for(let i=0;i<t;++i) { j+=r%2;r=T(r); }
    ok(r===y);
    if(y<=z) { ok(8*j<=5*t); ++freq[y===z?3:2];continue; }
    if(t===1) { ok(z%8===7&&2*y===3*z+1);++freq[0]; }
    else { ok(t===3&&z%32===27&&8*y===9*z+5);++freq[1]; }
    ok(!incoming.has(y) && predecessor(y)===z);
    incoming.set(y,z);
}
for(const y of heads) ok(predecessor(y)===(incoming.get(y)||0));
console.log("one-step rises, three-step rises, falls, ties",freq.join(","));
console.log("internal rises",heads.filter(y=>incoming.has(y)).length);

// One period of the congruence problem. No head assumption in this loop.
for(let k=1;k<=6;++k) {
    const period=4*3**(2*k+1);
    let eligible=0,pass=0;
    for(let v=3;v<period;v+=4) if(v%3) {
        ++eligible;
        let z=v;
        for(let i=0;i<k && z;++i) {
            const y=z;
            z=predecessor(y);
            if(z) {
                ok(z%4===3 && z%3 && z<y);
                if(T(z)!==y) ok(T(T(T(z)))===y);
            }
        }
        if(z) ++pass;
    }
    ok(pass===2*4**k && eligible===2*9**k);
    console.log("rises, passed, eligible",k,pass,eligible);
}
