#!/usr/bin/env python3
"""Independent full smaller-start endpoint audit for expanded blocks."""
import importlib,sys
C=importlib.import_module('safe-prototype-controls')
R=importlib.import_module('block-prototype-reach')
states={tuple(map(int,l.split()[:2])) for l in open(sys.argv[1])}
active={int(l.split()[0]) for l in open(sys.argv[2]) if tuple(map(int,l.split()[4:6])) in states}
prot=[m for m in (0,1,3,6,7,9,12,15,16,18,19,21,24,25) if m not in active]
# Short new blocks and concatenations; all intermediate native shortcut endpoints.
words=[R.WLIST[2],R.WLIST[3],R.WLIST[4],R.WLIST[2]+R.WLIST[1],R.WLIST[1]+R.WLIST[2]]
cases=steps=deep=maxM=0
for m in prot:
    for W in words:
        for L in (1,2):
            # One lift at L=2 and two at L=1; all source seeds are explicit.
            for lift in range(2 if L==1 else 1):
                M=C.Mlift(m,W,L,lift)
                a,b=C.literal(M,W,L)
                cases+=1;steps+=a;deep+=b;maxM=max(maxM,M)
print('protected prototypes',len(prot),'full literal cases',cases,
      'forward steps',steps,'deeper meetings',deep,'largest M',maxM)
