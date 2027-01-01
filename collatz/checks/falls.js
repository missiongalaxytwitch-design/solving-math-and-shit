"use strict";
// Run with node collatz/checks/falls.js. All comparisons use integers.
function check(cond, msg) { if (!cond) throw Error(msg); }
const Y = 1n << 26n, D = 5000, scale = 10n ** 12n;
check(3n**53n > 2n**84n && 5n**59n < 2n**137n, "log bounds");
check(15*31*59*42 > 16*84*(19*42+59), "exponent 1/42");
check(300n**200n < 2n*299n**200n, "geometric tail");
check(24n**16n < 2n*23n**16n, "affine tail");
check((3n*Y + 1n)**16n < (2n*Y)**16n*1024n, "mean duration");

function root(n, d) {
  let lo = 0n, hi = scale;
  check(n < hi**d, "root bracket");
  while (lo+1n < hi) {
    const mid = (lo+hi)/2n;
    if (mid**d <= n) lo = mid;
    else hi = mid;
  }
  return lo;
}
function term(c, t, j, a, d) {
  // Floor of scale * c * 3^(-j) * (3^j/2^t)^(a/d).
  return root(((c*scale)**d >> (a*BigInt(t))) / 3n**((d-a)*BigInt(j)), d);
}
const p = 3n**16n, y16 = Y**16n, buffer = (Y-12n)**16n;
let m = 0, pToM = 1n, two = 1n;
let counts = [1n], sum = 0n, denom = 1n;
let upper = 0n, lower58 = 0n, lower1 = 0n;
const events = new Map();
for (let t=1; t<=D; t++) {
  two <<= 15n;
  if (pToM*p < two) {
    ++m;
    pToM *= p;
    counts.push(0n);
  } else {
    // One more odd step crosses the line from the previous top row.
    const c = counts[m], j = m+1;
    events.set(t, [j,c]);
    upper += term(c,t,j,7n,10n)+1n;
    if (t<=600) {
      lower58 += term(c,t,j,5n,8n);
      lower1 += term(c,t,j,1n,1n);
    }
    if (t<=150) {
      const a = 3n**BigInt(j);
      sum = sum*(a/denom)+c;
      denom = a;
    }
  }
  check(pToM*y16 < two*buffer && two < pToM*p, "margin at " + t);
  for (let j=m; j>0; j--) counts[j] += counts[j-1];
  if ([5,8,149,150].includes(t)) {
    console.log("through",t,"mass",String(sum)+"/"+denom,"floor x 10^12",String(sum*scale/denom));
    check((sum < denom) === (t<150), "cutoff");
  }
}
console.log("in units of 10^-12, finite upper at .7",String(upper),
            "lower at .625 and 1",String(lower58),String(lower1));
const full = upper + (1200n*scale >> 25n) + 1n;
check(full*1000n*(3n*Y+1n)**11n < 757n*scale*(3n*Y)**11n, "0.757");
check(lower58*1000n > 757n*scale && lower1*1000n > 757n*scale, "minimum");

// Forward words independently tested by scanning each from right to left.
for (let t=1; t<=16; t++) {
  let n = 0n;
  const words = [];
  outer: for (let w=0; w<2**t; w++) {
    let num = 1n;
    for (let i=0; i<t; i++) {
      if ((w>>i)&1) num *= p;
      if ((num > (1n<<BigInt(15*(i+1)))) !== (i===t-1)) continue outer;
    }
    n++;
    if (t<=8) words.push(w.toString(2).padStart(t,"0").replace(/1/g,"O").replace(/0/g,"E"));
  }
  check(n === (events.get(t)?.[1] ?? 0n), "brute force at " + t);
  if (words.length) console.log(t,words.join(" "));
}

// Earliest minimum among dates i >= start (0 or 1).
function landing(x,start) {
  let best = null, hit;
  for (let i=0; best===null || (1n << BigInt(i))<=best; i++) {
    const value = (x**16n)<<BigInt(i);
    if (i>=start && (best===null || value<best)) {
      best = value;
      hit = [x,i];
    }
    x = x%2n ? (3n*x+1n)/2n : x/2n;
  }
  return hit;
}
for (const [z,w] of [[26597119n,"O"],[47283767n,"OOOEE"]]) {
  const [y,t] = landing(z,1);
  check(z%3n && landing(z,0)[1]===0 && y===39895679n && t===w.length,"head move");
  let x=z;
  for (const step of w) {
    check((x%2n ? "O" : "E")===step,"parity");
    x=x%2n ? (3n*x+1n)/2n : x/2n;
  }
  check(x===y && y%3n && landing(y,0)[1]===0,"common endpoint");
}
check(757n**100n * scale < 1000n**100n,"example");
console.log("verified both predecessors and the 100-move bound");
