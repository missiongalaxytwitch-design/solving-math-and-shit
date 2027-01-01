"use strict";
// node collatz/checks/one-date.js
function check(ok, label) {
  if (!ok) throw Error(label);
}
function date(m) {
  // n*gamma <= m iff 4^n <= 4^m 3^n.
  let a = 1n, b = 4n**BigInt(m), n = 0;
  while (4n*a <= 3n*b) { n++; a *= 4n; b *= 3n; }
  return n;
}
function percent(a, b) {
  const u = (BigInt(a)*1000000n+BigInt(b)/2n)/BigInt(b);
  return String(u/10000n)+"."+String(u%10000n).padStart(4,"0")+"%";
}
function octave(m) {
  const X = 2**m, n = date(m);
  check(n >= 49 && n <= 98304**2, "finite range");
  const hist = Array(n+1).fill(0);
  const scoreBounds = hist.map((_,j) => (1n << BigInt(n))/(16n*3n**BigInt(j)));
  let small = 0, wide = 0, highCount = 0, hits = 0;
  for (let x = X; x < 2*X; x++) {
    let y = x, j = 0, hit = false;
    for (let t = 0; t < n; t++) {
      if (y%2) { y = 3*y+1; j++; }
      check(Number.isSafeInteger(y), "exact path");
      y /= 2;
      if (y === 1) hit = true;
    }
    hist[j]++;
    const d = n-2*j;
    const pass = d > 0 && d*d >= n;
    const high = BigInt(x) <= scoreBounds[j];
    if (pass) wide++;
    if (d >= 7) small++;
    if (high) highCount++;
    if (hit) hits++;
    check(!pass || d >= 7, "nested thresholds");
    check(d < 7 || high, "score");
    check(!pass || hit, "arrival by N");
  }
  let fair = 0n, total = 0n, c = 1n, fromHist = 0;
  for (let j = 0; j <= n; j++) {
    if (2*j <= n && (n-2*j)**2 >= n) {
      fair += c;
      fromHist += hist[j];
    }
    total += c;
    c = c*BigInt(n-j)/BigInt(j+1);
  }
  check(total === 2n**BigInt(n) && fromHist === wide, "binomial comparison");
  console.log(m,n,small,wide,percent(wide,X),percent(fair,total),highCount,hits);
}
check(3**4 > 2**6 && 3**5 < 2**8, "theta");
console.log("m N A B B/X fair scoreAtLeast16 hitByN");
for (const m of [11,12,14,16,18,20]) octave(m);
